"""Replace vendored skills when their upstream repository has a new revision.

Reads every ``.dev-skills.yaml``. For each source repository, compares the
recorded revision with upstream. Repositories in ``vendor-sources.yaml`` can
also gain and lose skills. Local reasons and ``relates_to`` stay; ``source.revision``
is the field that moves. Injected ``LICENSE*`` files stay when upstream has none.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
POLICY_PATH = Path(__file__).resolve().parent / "vendor-sources.yaml"
REPORT_PATH = Path(os.environ.get("SYNC_REPORT", "/tmp/dev-skills-sync-report.md"))
SKIP_SUFFIXES = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".ico",
    ".tar",
    ".gz",
    ".tgz",
    ".zip",
    ".woff",
    ".woff2",
    ".ttf",
    ".otf",
    ".pdf",
    ".mp4",
}
TAG_RE = re.compile(
    r"^(?:v\.?|drizzle-kit@)?(\d+)\.(\d+)\.(\d+)(?:-(alpha|beta|rc)\.?(\d+)?)?$"
)
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
REVISION_RE = re.compile(r"^(\s*revision:\s*)['\"]?[^'\"\n]+['\"]?\s*$", re.MULTILINE)


def version_key(tag: str) -> tuple[int, int, int, int, int] | None:
    """Order ``v1.0.0-rc.6`` above ``v1.0.0-rc.5`` and above ``v1.0.0-beta.7``."""
    name = tag.removeprefix("refs/tags/").removesuffix("^{}")
    match = TAG_RE.fullmatch(name)
    if match is None:
        return None
    rank = {None: 3, "rc": 2, "beta": 1, "alpha": 0}[match.group(4)]
    pre = int(match.group(5) or 0)
    return (int(match.group(1)), int(match.group(2)), int(match.group(3)), rank, pre)


def looks_like_sha(value: str) -> bool:
    return len(value) >= 12 and all(character in "0123456789abcdef" for character in value)


def refresh_revision(text: str, old: str, new: str) -> str:
    """Point ``source.revision`` at ``new`` without rewriting the rest of the file."""
    updated, count = REVISION_RE.subn(lambda match: match.group(1) + new, text, count=1)
    if count != 1:
        raise RuntimeError("source.revision line was not found")
    if looks_like_sha(old) and old[:12] != new[:12]:
        updated = updated.replace(f"at {old[:12]}", f"at {new[:12]}")
    return updated


def sync_tree(src: Path, dest: Path) -> bool:
    """Copy upstream files over ``dest``. Keep ``.dev-skills.yaml`` and extra LICENSE files."""
    dest.mkdir(parents=True, exist_ok=True)
    upstream: dict[str, bytes] = {}
    for path in src.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(src)
        if any(part.startswith(".") for part in relative.parts):
            continue
        if relative.suffix.lower() in SKIP_SUFFIXES:
            continue
        upstream[relative.as_posix()] = path.read_bytes()
    changed = False
    for path in list(dest.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(dest)
        if any(part.startswith(".") for part in relative.parts):
            continue
        key = relative.as_posix()
        if key in upstream:
            continue
        if path.name.startswith("LICENSE"):
            continue
        path.unlink()
        changed = True
    for key, payload in upstream.items():
        target = dest / key
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists() or target.read_bytes() != payload:
            target.write_bytes(payload)
            changed = True
    for directory in sorted((path for path in dest.rglob("*") if path.is_dir()), reverse=True):
        if not any(directory.iterdir()):
            directory.rmdir()
    return changed


def skill_dirs(root: Path) -> dict[str, Path]:
    found: dict[str, Path] = {}
    for path in root.rglob("SKILL.md"):
        if any(part.startswith(".") for part in path.relative_to(root).parts):
            continue
        found[path.parent.name] = path.parent
    return found


def load_policy() -> dict[str, dict[str, Any]]:
    loaded = yaml.safe_load(POLICY_PATH.read_text(encoding="utf-8")) or {}
    if not isinstance(loaded, dict):
        raise SystemExit(f"{POLICY_PATH} must be a mapping of repository URLs")
    return loaded


def load_vendored() -> dict[str, list[dict[str, Any]]]:
    grouped: dict[str, list[dict[str, Any]]] = {}
    for path in sorted(SKILLS.rglob(".dev-skills.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        source = data["source"]
        grouped.setdefault(source["repository"], []).append(
            {
                "dir": path.parent,
                "data": data,
                "path": source["path"],
                "revision": source["revision"],
                "name": path.parent.name,
            }
        )
    return grouped


def run(command: list[str]) -> str:
    completed = subprocess.run(command, check=True, text=True, capture_output=True)
    return completed.stdout


def ls_remote_head(url: str) -> str:
    line = run(["git", "ls-remote", url, "HEAD"]).splitlines()[0]
    return line.split()[0]


def tag_commits(url: str) -> list[tuple[str, str]]:
    """Newest version tag first, as ``(tag, commit)``."""
    ranked: dict[str, tuple[tuple[int, int, int, int, int], str]] = {}
    for line in run(["git", "ls-remote", "--tags", url]).splitlines():
        sha, ref = line.split()
        if ref.endswith("^{}"):
            tag = ref.removeprefix("refs/tags/").removesuffix("^{}")
            key = version_key(tag)
            if key is not None:
                ranked[tag] = (key, sha)
        else:
            tag = ref.removeprefix("refs/tags/")
            key = version_key(tag)
            if key is not None and tag not in ranked:
                ranked[tag] = (key, sha)
    ordered = sorted(ranked.items(), key=lambda item: item[1][0], reverse=True)
    return [(tag, commit) for tag, (key, commit) in ordered]


def github_repo(url: str) -> str:
    path = url.removeprefix("https://github.com/").removesuffix(".git").strip("/")
    return path


def github_has_file(url: str, ref: str, file_path: str) -> bool:
    api = f"https://api.github.com/repos/{github_repo(url)}/contents/{file_path}?ref={ref}"
    request = urllib.request.Request(api, headers={"Accept": "application/vnd.github+json", "User-Agent": "dev-skills-sync"})
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.status == 200
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return False
        raise


def resolve_ref(url: str, policy: dict[str, Any]) -> tuple[str, str]:
    """Return ``(commit, git clone ref)``. The clone ref is ``HEAD`` or a tag name."""
    head = ls_remote_head(url)
    if policy.get("resolve") != "head-or-tag":
        return head, "HEAD"
    skill_file = policy["skill_path"].rstrip("/") + "/SKILL.md"
    if github_has_file(url, head, skill_file):
        return head, "HEAD"
    for tag, commit in tag_commits(url)[:12]:
        if github_has_file(url, commit, skill_file):
            return commit, tag
    raise RuntimeError(f"{url}: no tag contains {skill_file}")


def checkout(url: str, ref: str, paths: list[str]) -> Path:
    destination = Path(tempfile.mkdtemp(prefix="dev-skills-upstream-"))
    command = ["git", "clone", "--depth", "1", "--filter=blob:none", "--sparse"]
    if ref != "HEAD":
        command += ["--branch", ref]
    command += [url, str(destination)]
    run(command)
    if paths:
        run(["git", "-C", str(destination), "sparse-checkout", "set", *paths])
    # Root LICENSE is a file, so cone mode will not take it in the directory set above.
    subprocess.run(["git", "-C", str(destination), "checkout", "HEAD", "--", "LICENSE"], check=False, capture_output=True)
    return destination


def inject_license(upstream_root: Path, skill_dir: Path) -> None:
    if any(path.name.startswith("LICENSE") for path in skill_dir.rglob("*") if path.is_file()):
        return
    for name in ("LICENSE", "LICENSE.txt", "LICENSE.md"):
        source = upstream_root / name
        if source.is_file():
            (skill_dir / name).write_bytes(source.read_bytes())
            return


def frontmatter(path: Path) -> dict[str, Any]:
    match = FRONTMATTER_RE.match(path.read_text(encoding="utf-8"))
    if match is None:
        return {}
    loaded = yaml.safe_load(match.group(1))
    return loaded if isinstance(loaded, dict) else {}


def write_new_vendor(
    skill_dir: Path,
    sibling: dict[str, Any],
    *,
    upstream_path: str,
    revision: str,
    relates_to: str,
    because: str,
) -> None:
    source = dict(sibling["source"])
    source["path"] = upstream_path
    source["revision"] = revision
    document = {
        "practices": list(sibling["practices"]),
        "reason": sibling["reason"],
        "reason_ja": sibling["reason_ja"],
        "relates_to": [{"name": relates_to, "because": because}],
        "source": source,
    }
    skill_dir.mkdir(parents=True, exist_ok=True)
    (skill_dir / ".dev-skills.yaml").write_text(
        yaml.safe_dump(document, sort_keys=False, allow_unicode=True, width=100),
        encoding="utf-8",
    )


def retarget_links(links: list[dict[str, Any]], missing: set[str], fallback: str, self_name: str) -> list[dict[str, Any]]:
    seen: set[str] = set()
    kept: list[dict[str, Any]] = []
    for link in links:
        name = fallback if link["name"] in missing else link["name"]
        if name == self_name or name in seen:
            continue
        seen.add(name)
        kept.append({**link, "name": name})
    if not kept:
        kept.append({"name": fallback, "because": "The previous related skill was removed upstream."})
    return kept


def repair_relations(missing: set[str], fallback: str) -> None:
    if not missing:
        return
    for path in SKILLS.rglob(".dev-skills.yaml"):
        text = path.read_text(encoding="utf-8")
        data = yaml.safe_load(text)
        links = data.get("relates_to") or []
        if not any(link["name"] in missing for link in links):
            continue
        data["relates_to"] = retarget_links(links, missing, fallback, path.parent.name)
        path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100), encoding="utf-8")
    for path in SKILLS.rglob("SKILL.md"):
        text = path.read_text(encoding="utf-8")
        match = FRONTMATTER_RE.match(text)
        if match is None:
            continue
        loaded = yaml.safe_load(match.group(1))
        metadata = loaded.get("metadata") if isinstance(loaded, dict) else None
        links = metadata.get("relates_to") if isinstance(metadata, dict) else None
        if not isinstance(links, list) or not any(isinstance(link, dict) and link.get("name") in missing for link in links):
            continue
        metadata["relates_to"] = retarget_links(links, missing, fallback, path.parent.name)
        replacement = yaml.safe_dump(loaded, sort_keys=False, allow_unicode=True, width=100).strip()
        path.write_text(f"---\n{replacement}\n---\n" + text[match.end() :], encoding="utf-8")


def update_existing(skill: dict[str, Any], upstream_root: Path, revision: str) -> str:
    source_dir = upstream_root / skill["path"]
    if not (source_dir / "SKILL.md").is_file():
        return "removed"
    changed = sync_tree(source_dir, skill["dir"])
    inject_license(upstream_root, skill["dir"])
    vendor = skill["dir"] / ".dev-skills.yaml"
    vendor.write_text(refresh_revision(vendor.read_text(encoding="utf-8"), skill["revision"], revision), encoding="utf-8")
    return "updated" if changed or skill["revision"] != revision else "unchanged"


def mirror_destinations(policy: dict[str, Any], upstream_skill: Path) -> Path | None:
    name = upstream_skill.name
    meta = frontmatter(upstream_skill / "SKILL.md")
    if meta.get("name") != name:
        return None
    if policy.get("layout") == "subdomain":
        subdomain = meta.get("subdomain")
        if not isinstance(subdomain, str) or not subdomain:
            return None
        allowed = policy.get("subdomains")
        if allowed is not None and subdomain not in allowed:
            return None
        return SKILLS / policy["destination"] / subdomain / name
    return SKILLS / policy["destination"] / name


def cybersecurity_subdomains() -> set[str]:
    loaded = yaml.safe_load((SKILLS / "categories.yaml").read_text(encoding="utf-8"))
    return set(loaded["cybersecurity"]["subcategories"])


def apply_repository(url: str, skills: list[dict[str, Any]], policy: dict[str, Any]) -> tuple[list[str], bool]:
    revision, ref = resolve_ref(url, policy)
    if all(skill["revision"] == revision for skill in skills):
        return [f"{url}: already at `{revision[:12]}`"], False
    paths = [policy["prefix"]] if policy.get("add_remove") else [skill["path"] for skill in skills]
    checkout_dir = checkout(url, ref, paths)
    try:
        notes = [f"{url}: `{skills[0]['revision'][:12]}` → `{revision[:12]}`"]
        updated = 0
        removed: list[str] = []
        if policy.get("add_remove"):
            prefix_dir = checkout_dir / policy["prefix"]
            if not prefix_dir.is_dir():
                raise RuntimeError(f"{url}: {policy['prefix']} is not in {revision}; local skills were left unchanged")
            upstream_dirs = {
                path.name: path for path in prefix_dir.iterdir() if path.is_dir() and (path / "SKILL.md").is_file()
            }
            known = {skill["name"]: skill for skill in skills}
            for skill in skills:
                upstream_path = upstream_dirs.get(skill["name"])
                if upstream_path is None:
                    shutil.rmtree(skill["dir"])
                    removed.append(skill["name"])
                    continue
                state = update_existing(
                    {**skill, "path": upstream_path.relative_to(checkout_dir).as_posix()},
                    checkout_dir,
                    revision,
                )
                if state == "updated":
                    updated += 1
            names = skill_dirs(SKILLS)
            sibling = next((skill["data"] for skill in skills if skill["name"] not in removed), None)
            because = policy.get("because", "Same upstream catalog.")
            relate = next((name for name in known if name not in removed), "infrastructure-as-code")
            for name, upstream_path in sorted(upstream_dirs.items()):
                if name in known:
                    continue
                if name in names:
                    notes.append(f"- skipped `{name}` because that name is already another skill")
                    continue
                destination = mirror_destinations(policy, upstream_path)
                if destination is None or sibling is None:
                    notes.append(f"- skipped `{name}` because its folder does not match a category")
                    continue
                if destination.exists():
                    notes.append(f"- skipped `{name}` because {destination.relative_to(ROOT)} already exists")
                    continue
                sync_tree(upstream_path, destination)
                inject_license(checkout_dir, destination)
                write_new_vendor(
                    destination,
                    sibling,
                    upstream_path=upstream_path.relative_to(checkout_dir).as_posix(),
                    revision=revision,
                    relates_to=relate,
                    because=because,
                )
                notes.append(f"- added `{name}`")
            if removed:
                repair_relations(set(removed), relate)
                notes.extend(f"- removed `{name}`" for name in removed)
        else:
            for skill in skills:
                state = update_existing(skill, checkout_dir, revision)
                if state == "removed":
                    shutil.rmtree(skill["dir"])
                    removed.append(skill["name"])
                    repair_relations({skill["name"]}, "infrastructure-as-code")
                    notes.append(f"- removed `{skill['name']}`")
                elif state == "updated":
                    updated += 1
        if updated:
            notes.append(f"- updated {updated} skills")
        return notes, True
    finally:
        shutil.rmtree(checkout_dir, ignore_errors=True)


def render_catalog() -> None:
    sys.path.insert(0, str(ROOT / "src"))
    from dev_skills_mcp.catalog import Catalog, render_catalog

    (ROOT / "CATALOG.md").write_text(render_catalog(Catalog.load(SKILLS)), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    only = {args[index + 1] for index, arg in enumerate(args) if arg == "--only" and index + 1 < len(args)}
    policy = load_policy()
    if policy.get("https://github.com/mukul975/Anthropic-Cybersecurity-Skills", {}).get("layout") == "subdomain":
        policy["https://github.com/mukul975/Anthropic-Cybersecurity-Skills"]["subdomains"] = cybersecurity_subdomains()
    grouped = load_vendored()
    notes: list[str] = []
    dirty = False
    for url, skills in sorted(grouped.items()):
        if only and url not in only:
            continue
        print(f"checking {url}", flush=True)
        try:
            repo_notes, changed = apply_repository(url, skills, policy.get(url, {}))
        except (subprocess.CalledProcessError, urllib.error.URLError, RuntimeError) as exc:
            print(f"dev-skills: {url}: {exc}", file=sys.stderr)
            return 1
        notes.extend(repo_notes)
        dirty = dirty or changed
    if dirty:
        render_catalog()
    report = ["# Upstream skill sync", ""]
    report.extend(notes or ["No repositories selected."])
    report.append("")
    REPORT_PATH.write_text("\n".join(report), encoding="utf-8")
    print("\n".join(notes))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
