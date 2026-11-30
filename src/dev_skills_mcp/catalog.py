"""Load Agent Skills, their categories, and the reasons that tie them into one catalog."""

from __future__ import annotations

import hashlib
import math
import os
import re
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
CATEGORIES_FILE = "categories.yaml"
VENDOR_FILE = ".dev-skills.yaml"
SOURCE_FIELDS = ("repository", "revision", "path", "license", "copyright")
PAGE_SIZE = 100
MAX_NAME = 64
MAX_DESCRIPTION = 1024
MAX_SKILL_LINES = 160

MIME_BY_SUFFIX = {
    ".md": "text/markdown",
    ".json": "application/json",
    ".py": "text/x-python",
    ".txt": "text/plain",
    ".sh": "text/x-shellscript",
}


class CatalogError(Exception):
    """The on-disk catalog does not match the skill rules."""


@dataclass(frozen=True)
class Subcategory:
    key: str
    label: str
    label_ja: str
    description: str


@dataclass(frozen=True)
class Category:
    key: str
    label: str
    label_ja: str
    description: str
    subcategories: tuple[Subcategory, ...]

    def subcategory(self, key: str) -> Subcategory:
        for item in self.subcategories:
            if item.key == key:
                return item
        raise KeyError(key)


@dataclass(frozen=True)
class SkillFile:
    relative: str
    raw: bytes

    @property
    def digest(self) -> str:
        return "sha256:" + hashlib.sha256(self.raw).hexdigest()

    @property
    def size(self) -> int:
        return len(self.raw)

    @property
    def text(self) -> str:
        return self.raw.decode("utf-8")


@dataclass(frozen=True)
class Skill:
    name: str
    category: str
    subcategory: str
    frontmatter: dict[str, Any]
    files: tuple[SkillFile, ...]
    metadata: dict[str, Any]
    source: dict[str, str] | None = None

    @property
    def path(self) -> str:
        return f"{self.category}/{self.subcategory}/{self.name}"

    @property
    def uri(self) -> str:
        return skill_file_uri(self.path, "SKILL.md")

    @property
    def manual_only(self) -> bool:
        return self.frontmatter.get("disable-model-invocation") is True

    def file(self, relative: str) -> SkillFile:
        for item in self.files:
            if item.relative == relative:
                return item
        raise KeyError(relative)

    def entry(self) -> dict[str, Any]:
        return {
            "uri": self.uri,
            "frontmatter": self.frontmatter,
            "resources": [
                {"uri": skill_file_uri(self.path, item.relative), "digest": item.digest, "size": item.size}
                for item in self.files
            ],
        }


@dataclass(frozen=True)
class Catalog:
    categories: tuple[Category, ...]
    skills: tuple[Skill, ...]

    def category(self, key: str) -> Category:
        for item in self.categories:
            if item.key == key:
                return item
        raise KeyError(key)

    def by_name(self, name: str) -> Skill:
        for skill in self.skills:
            if skill.name == name:
                return skill
        raise KeyError(name)

    def by_skill_uri(self, uri: str) -> Skill:
        for skill in self.skills:
            if skill.uri == uri:
                return skill
        raise KeyError(uri)

    def file_by_uri(self, uri: str) -> tuple[Skill, SkillFile]:
        for skill in self.skills:
            prefix = f"skill://{skill.path}/"
            if uri.startswith(prefix):
                return skill, skill.file(uri[len(prefix) :])
        raise KeyError(uri)

    def in_category(self, scope: str) -> tuple[Skill, ...]:
        """Skills under `category` or `category/subcategory`. Raises KeyError for an unknown scope."""
        key, _, sub = scope.strip().strip("/").partition("/")
        category = self.category(key)
        if sub:
            category.subcategory(sub)
        return tuple(
            skill for skill in self.skills if skill.category == key and (not sub or skill.subcategory == sub)
        )

    def excluding_offensive(self) -> Catalog:
        """A catalog that omits cybersecurity skills whose procedure is an attack."""
        from dev_skills_mcp.policy import is_offensive_skill

        kept = tuple(
            skill
            for skill in self.skills
            if not is_offensive_skill(skill.category, skill.subcategory, skill.name)
        )
        return Catalog(self.categories, kept)

    def matching(self, query: str | None, category: str | None = None) -> tuple[Skill, ...]:
        pool = self.in_category(category) if category else self.skills
        if query is None or not query.strip():
            return pool
        needle = query.casefold()
        found: list[Skill] = []
        for skill in pool:
            meta = skill.metadata
            group = self.category(skill.category)
            sub = group.subcategory(skill.subcategory)
            haystack = "\n".join(
                [
                    skill.path,
                    str(skill.frontmatter["description"]),
                    str(meta["reason"]),
                    str(meta["reason_ja"]),
                    " ".join(meta["practices"]),
                    " ".join(link["name"] for link in meta["relates_to"]),
                    group.label,
                    group.label_ja,
                    sub.label,
                    sub.label_ja,
                ]
            )
            if needle in haystack.casefold():
                found.append(skill)
        return tuple(found)

    def directory(self, uri: str) -> list[dict[str, Any]]:
        """Direct children of a category, subcategory, or skill directory. Raises KeyError otherwise."""
        children = _directory_index(self).get(uri.rstrip("/"))
        if children is None:
            raise KeyError(uri)
        return children

    @classmethod
    def load(cls, root: Path | None = None) -> Catalog:
        skills_root = root or skills_dir()
        if not skills_root.is_dir():
            raise CatalogError(f"skills directory not found: {skills_root}")
        categories = _load_categories(skills_root / CATEGORIES_FILE)
        errors: list[str] = []
        skills: list[Skill] = []
        for skill_md in sorted(skills_root.rglob("SKILL.md")):
            relative = skill_md.relative_to(skills_root)
            if any(part.startswith(".") for part in relative.parts):
                continue
            if len(relative.parts) != 4:
                errors.append(f"{relative.as_posix()}: must be at <category>/<subcategory>/<skill-name>/SKILL.md")
                continue
            category_key, sub_key, _, _ = relative.parts
            try:
                category_def = next(item for item in categories if item.key == category_key)
                category_def.subcategory(sub_key)
            except (StopIteration, KeyError):
                errors.append(f"{relative.as_posix()}: {category_key}/{sub_key} is not defined in {CATEGORIES_FILE}")
                continue
            try:
                skills.append(_load_skill(skill_md.parent, category_key, sub_key))
            except CatalogError as exc:
                errors.append(str(exc))
        if not skills and not errors:
            errors.append(f"no skills found in {skills_root}")
        if not errors:
            errors.extend(_cross_check(categories, skills))
        if errors:
            raise CatalogError("\n".join(errors))
        return cls(categories, tuple(skills))


def skills_dir() -> Path:
    override = os.environ.get("DEV_SKILLS_ROOT")
    if override:
        return Path(override)
    return Path(__file__).resolve().parents[2] / "skills"


def skill_file_uri(path: str, relative: str) -> str:
    return f"skill://{path}/{relative}"


def paginate[T](items: Sequence[T], cursor: str | None, page_size: int = PAGE_SIZE) -> tuple[list[T], str | None]:
    """Return one page and an opaque cursor for the next page."""
    if page_size < 1:
        raise ValueError("page_size must be positive")
    start = 0
    if cursor:
        if not cursor.isdigit():
            raise ValueError("invalid cursor")
        start = int(cursor)
        if start > len(items):
            raise ValueError("cursor out of range")
    end = min(start + page_size, len(items))
    next_cursor = str(end) if end < len(items) else None
    return list(items[start:end]), next_cursor


def render_catalog(catalog: Catalog) -> str:
    lines = [
        "# 開発スキルのカタログ",
        "",
        "各スキルは dev-skills MCP サーバが配る。ローカルの skills ディレクトリには置かない。",
        "",
        "スキルは `カテゴリー/サブカテゴリー/スキル名` に置かれ、そのパスが `skill://` URI になる。"
        "関連理由は、そのスキルをこのカタログに入れた理由。続くリンクは、次に読むスキルとその理由。",
        "",
        f"全 {len(catalog.skills)} スキル。",
        "",
        "## 目次",
        "",
    ]
    for category in catalog.categories:
        count = len(catalog.in_category(category.key))
        lines.append(f"- {category.label_ja} / {category.label} (`{category.key}`): {count}")
        for sub in category.subcategories:
            names = ", ".join(f"`{skill.name}`" for skill in catalog.in_category(f"{category.key}/{sub.key}"))
            lines.append(f"  - {sub.label_ja} (`{category.key}/{sub.key}`): {names}")
    lines.append("")
    for category in catalog.categories:
        lines.append(f"## {category.label_ja} / {category.label} (`{category.key}`)")
        lines.append("")
        lines.append(category.description)
        lines.append("")
        for sub in category.subcategories:
            lines.append(f"### {sub.label_ja} / {sub.label} (`{category.key}/{sub.key}`)")
            lines.append("")
            lines.append(sub.description)
            lines.append("")
            for skill in catalog.in_category(f"{category.key}/{sub.key}"):
                meta = skill.metadata
                lines.append(f"#### {skill.name}")
                lines.append("")
                lines.append(str(meta["reason_ja"]))
                lines.append("")
                lines.append(str(meta["reason"]))
                lines.append("")
                practices = ", ".join(str(item) for item in meta["practices"])
                lines.append(f"Practices: {practices}")
                lines.append("")
                if skill.source:
                    source = skill.source
                    lines.append(
                        f"Source: [{source['repository']}]({source['repository']}) `{source['path']}` "
                        f"@ `{source['revision']}` ({source['license']}, {source['copyright']})"
                    )
                    lines.append("")
                if skill.manual_only:
                    lines.append("ユーザーが明示的に呼んだときだけ使う (`disable-model-invocation: true`)。")
                    lines.append("")
                for link in meta["relates_to"]:
                    lines.append(f"- `{link['name']}`: {link['because']}")
                lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _load_categories(path: Path) -> tuple[Category, ...]:
    if not path.is_file():
        raise CatalogError(f"{CATEGORIES_FILE} not found next to the skills")
    try:
        loaded = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise CatalogError(f"{CATEGORIES_FILE}: invalid YAML: {exc}") from exc
    if not isinstance(loaded, dict) or not loaded:
        raise CatalogError(f"{CATEGORIES_FILE}: must map category keys to definitions")
    categories: list[Category] = []
    for key, body in loaded.items():
        where = f"{CATEGORIES_FILE}: {key}"
        labels = _labels(where, key, body)
        subs = body.get("subcategories")
        if not isinstance(subs, dict) or not subs:
            raise CatalogError(f"{where}: subcategories must be a non-empty mapping")
        subcategories = tuple(
            Subcategory(sub_key, *_labels(f"{where}/{sub_key}", sub_key, sub)) for sub_key, sub in subs.items()
        )
        categories.append(Category(key, *labels, subcategories))
    return tuple(categories)


def _labels(where: str, key: Any, body: Any) -> tuple[str, str, str]:
    if not isinstance(key, str) or not NAME_RE.fullmatch(key):
        raise CatalogError(f"{where}: key must be lowercase letters, numbers, and hyphens")
    if not isinstance(body, dict):
        raise CatalogError(f"{where}: definition must be a mapping")
    values = []
    for field in ("label", "label_ja", "description"):
        value = body.get(field)
        if not isinstance(value, str) or not value.strip():
            raise CatalogError(f"{where}: {field} is required")
        values.append(value)
    return values[0], values[1], values[2]


def _load_skill(directory: Path, category: str, subcategory: str) -> Skill:
    """Load one skill. A skill with a vendor file is upstream text kept verbatim; its catalog metadata lives there."""
    where = f"{category}/{subcategory}/{directory.name}"
    raw = (directory / "SKILL.md").read_bytes()
    vendored = (directory / VENDOR_FILE).is_file()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise CatalogError(f"{where}: SKILL.md is not UTF-8") from exc
    if not vendored and text.count("\n") + (0 if text.endswith("\n") else 1) > MAX_SKILL_LINES:
        raise CatalogError(f"{where}: SKILL.md exceeds {MAX_SKILL_LINES} lines")
    match = FRONTMATTER_RE.match(text)
    if match is None:
        raise CatalogError(f"{where}: SKILL.md must start with YAML frontmatter")
    try:
        loaded = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        raise CatalogError(f"{where}: invalid YAML frontmatter: {exc}") from exc
    if not isinstance(loaded, dict):
        raise CatalogError(f"{where}: frontmatter must be a mapping")
    _json_safe(loaded, where)
    _validate_frontmatter(where, directory.name, loaded, require_use_when=not vendored)
    if not text[match.end() :].strip():
        raise CatalogError(f"{where}: SKILL.md body is empty")
    files = _skill_files(directory)
    source: dict[str, str] | None = None
    if vendored:
        metadata = _load_vendor_file(where, directory / VENDOR_FILE)
        source = _validate_source(where, metadata.pop("source", None))
        if not any(item.relative.startswith("LICENSE") for item in files):
            raise CatalogError(f"{where}: a vendored skill must ship its upstream LICENSE file")
    else:
        metadata = loaded.get("metadata")
    _validate_catalog_metadata(where, loaded["name"], metadata)
    return Skill(
        name=loaded["name"],
        category=category,
        subcategory=subcategory,
        frontmatter=loaded,
        files=files,
        metadata=metadata,
        source=source,
    )


def _load_vendor_file(where: str, path: Path) -> dict[str, Any]:
    try:
        loaded = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise CatalogError(f"{where}: invalid {VENDOR_FILE}: {exc}") from exc
    if not isinstance(loaded, dict):
        raise CatalogError(f"{where}: {VENDOR_FILE} must be a mapping")
    _json_safe(loaded, where)
    return loaded


def _validate_source(where: str, source: Any) -> dict[str, str]:
    if not isinstance(source, dict):
        raise CatalogError(f"{where}: {VENDOR_FILE} needs a source mapping")
    for field in SOURCE_FIELDS:
        value = source.get(field)
        if not isinstance(value, str) or not value.strip():
            raise CatalogError(f"{where}: source.{field} is required")
    return {field: source[field] for field in SOURCE_FIELDS}


def _skill_files(directory: Path) -> tuple[SkillFile, ...]:
    found: list[SkillFile] = []
    for path in sorted(directory.rglob("*")):
        if not path.is_file() or any(part.startswith(".") for part in path.relative_to(directory).parts):
            continue
        found.append(SkillFile(relative=path.relative_to(directory).as_posix(), raw=path.read_bytes()))
    found.sort(key=lambda item: (item.relative != "SKILL.md", item.relative))
    return tuple(found)


def _validate_frontmatter(where: str, folder: str, frontmatter: dict[str, Any], *, require_use_when: bool) -> None:
    name = frontmatter.get("name")
    description = frontmatter.get("description")
    if not isinstance(name, str) or not NAME_RE.fullmatch(name) or len(name) > MAX_NAME:
        raise CatalogError(f"{where}: name must be 1-{MAX_NAME} lowercase letters, numbers, and hyphens")
    if name != folder:
        raise CatalogError(f"{where}: folder name must match frontmatter name {name!r}")
    if not isinstance(description, str) or not description.strip():
        raise CatalogError(f"{where}: description is required")
    # Vendored skills keep the upstream description, which can exceed the authoring cap.
    if require_use_when and len(description) > MAX_DESCRIPTION:
        raise CatalogError(f"{where}: description exceeds {MAX_DESCRIPTION} characters")
    if require_use_when and "Use when" not in description:
        raise CatalogError(f"{where}: description must say when to use the skill")


def _validate_catalog_metadata(where: str, name: str, metadata: Any) -> None:
    if not isinstance(metadata, dict):
        raise CatalogError(f"{where}: metadata mapping is required")
    practices = metadata.get("practices")
    if not isinstance(practices, list) or not practices or not all(isinstance(p, str) and p.strip() for p in practices):
        raise CatalogError(f"{where}: metadata.practices must be a non-empty list of strings")
    for key in ("reason", "reason_ja"):
        value = metadata.get(key)
        if not isinstance(value, str) or not value.strip():
            raise CatalogError(f"{where}: metadata.{key} is required")
    links = metadata.get("relates_to")
    if not isinstance(links, list) or not links:
        raise CatalogError(f"{where}: metadata.relates_to must list at least one skill")
    seen: set[str] = set()
    for index, link in enumerate(links):
        if not isinstance(link, dict):
            raise CatalogError(f"{where}: relates_to[{index}] must be a mapping")
        target = link.get("name")
        because = link.get("because")
        if not isinstance(target, str) or not NAME_RE.fullmatch(target):
            raise CatalogError(f"{where}: relates_to[{index}].name is invalid")
        if target == name:
            raise CatalogError(f"{where}: a skill cannot relate to itself")
        if target in seen:
            raise CatalogError(f"{where}: duplicate relation to {target}")
        seen.add(target)
        if not isinstance(because, str) or not because.strip():
            raise CatalogError(f"{where}: relates_to[{index}].because is required")


def _json_safe(value: Any, where: str) -> None:
    if value is None or isinstance(value, (str, int, bool)):
        return
    if isinstance(value, float):
        if not math.isfinite(value):
            raise CatalogError(f"{where}: frontmatter contains a non-finite number")
        return
    if isinstance(value, list):
        for item in value:
            _json_safe(item, where)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise CatalogError(f"{where}: frontmatter key is not a string")
            _json_safe(item, where)
        return
    raise CatalogError(f"{where}: frontmatter value is not JSON-safe ({type(value).__name__})")


def _cross_check(categories: tuple[Category, ...], skills: list[Skill]) -> list[str]:
    errors: list[str] = []
    seen: dict[str, str] = {}
    for skill in skills:
        if skill.name in seen:
            errors.append(f"skill name {skill.name} is used by both {seen[skill.name]} and {skill.path}")
        seen[skill.name] = skill.path
    for category in categories:
        for sub in category.subcategories:
            if not any(s.category == category.key and s.subcategory == sub.key for s in skills):
                errors.append(f"{category.key}/{sub.key}: subcategory has no skills")
    if errors:
        return errors
    names = set(seen)
    for skill in skills:
        for link in skill.metadata["relates_to"]:
            if link["name"] not in names:
                errors.append(f"{skill.path}: related skill {link['name']} does not exist")
    if errors:
        return errors
    # Connectivity is required only among authored skills. Vendored skills (source set) carry
    # upstream text with machine-generated neighbor links, so they are not expected to join one graph.
    core = {skill.name for skill in skills if skill.source is None}
    if not core:
        return errors
    graph: dict[str, set[str]] = {name: set() for name in core}
    for skill in skills:
        if skill.source is not None:
            continue
        for link in skill.metadata["relates_to"]:
            target = link["name"]
            if target in core:
                graph[skill.name].add(target)
                graph[target].add(skill.name)
    start = next(iter(core))
    reached = {start}
    stack = [start]
    while stack:
        for nxt in graph[stack.pop()]:
            if nxt not in reached:
                reached.add(nxt)
                stack.append(nxt)
    if reached != core:
        errors.append(
            f"authored-skill graph is disconnected; unreachable: {', '.join(sorted(core - reached))}"
        )
    return errors


def _directory_index(catalog: Catalog) -> dict[str, list[dict[str, Any]]]:
    index: dict[str, dict[str, dict[str, Any]]] = {}
    for skill in catalog.skills:
        for item in skill.files:
            parts = [*skill.path.split("/"), *item.relative.split("/")]
            for depth in range(1, len(parts) - 1):
                parent_uri = "skill://" + "/".join(parts[:depth])
                child_uri = "skill://" + "/".join(parts[: depth + 1])
                child: dict[str, Any] = {"uri": child_uri, "name": parts[depth], "mimeType": "inode/directory"}
                description = _directory_description(catalog, parts[: depth + 1])
                if description:
                    child["description"] = description
                index.setdefault(parent_uri, {})[parts[depth]] = child
                index.setdefault(child_uri, {})
            parent_uri = "skill://" + "/".join(parts[:-1])
            entry: dict[str, Any] = {
                "uri": skill_file_uri(skill.path, item.relative),
                "name": skill.name if item.relative == "SKILL.md" else parts[-1],
                "mimeType": mime_type(item.relative),
            }
            if item.relative == "SKILL.md":
                entry["description"] = skill.frontmatter["description"]
            index.setdefault(parent_uri, {})[parts[-1]] = entry
    return {uri: [children[key] for key in sorted(children)] for uri, children in index.items()}


def _directory_description(catalog: Catalog, parts: list[str]) -> str | None:
    if len(parts) == 2:
        category = catalog.category(parts[0])
        sub = category.subcategory(parts[1])
        return f"{sub.label_ja} / {sub.label}: {sub.description}"
    return None


def mime_type(relative: str) -> str:
    return MIME_BY_SUFFIX.get(Path(relative).suffix.lower(), "text/plain")
