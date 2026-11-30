"""Updater rules that do not need a network call."""

from __future__ import annotations

import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import sync_upstream  # noqa: E402


class SyncUpstreamTests(unittest.TestCase):
    def test_release_tags_sort_above_older_prereleases(self) -> None:
        tags = ["v1.0.0-beta.7", "v1.0.0-rc.5", "v1.0.0-rc.6", "v0.31.7", "drizzle-kit@0.31.11"]
        ordered = sorted(tags, key=sync_upstream.version_key, reverse=True)
        self.assertEqual(ordered[0], "v1.0.0-rc.6")
        self.assertLess(sync_upstream.version_key("v1.0.0-beta.22"), sync_upstream.version_key("v1.0.0-rc.6"))

    def test_revision_line_changes_without_touching_the_new_sha(self) -> None:
        old = "111111111111aaaaaaaa"
        new = "222222222222bbbbbbbb"
        text = textwrap.dedent(
            f"""\
            reason: vendored at {old[:12]} so the agent follows upstream.
            source:
              revision: {old}
            """
        )
        updated = sync_upstream.refresh_revision(text, old, new)
        self.assertIn(f"revision: {new}", updated)
        self.assertIn(f"at {new[:12]}", updated)
        self.assertEqual(updated.count(new), 1)

    def test_sync_keeps_license_and_vendor_file_and_skips_images(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root / "src"
            dest = root / "dest"
            (src).mkdir()
            (src / "SKILL.md").write_text("new\n", encoding="utf-8")
            (src / "icon.png").write_bytes(b"png")
            dest.mkdir()
            (dest / "SKILL.md").write_text("old\n", encoding="utf-8")
            (dest / "gone.md").write_text("bye\n", encoding="utf-8")
            (dest / "LICENSE").write_text("keep\n", encoding="utf-8")
            (dest / ".dev-skills.yaml").write_text("local: true\n", encoding="utf-8")
            changed = sync_upstream.sync_tree(src, dest)
            self.assertTrue(changed)
            self.assertEqual((dest / "SKILL.md").read_text(encoding="utf-8"), "new\n")
            self.assertFalse((dest / "gone.md").exists())
            self.assertFalse((dest / "icon.png").exists())
            self.assertEqual((dest / "LICENSE").read_text(encoding="utf-8"), "keep\n")
            self.assertEqual((dest / ".dev-skills.yaml").read_text(encoding="utf-8"), "local: true\n")

    def test_removed_relation_is_replaced_once(self) -> None:
        links = [
            {"name": "gone", "because": "Old."},
            {"name": "stays", "because": "Keep."},
        ]
        repaired = sync_upstream.retarget_links(links, {"gone"}, "stays", "self")
        self.assertEqual([link["name"] for link in repaired], ["stays"])

    def test_policy_repositories_are_already_vendored(self) -> None:
        policy = yaml.safe_load((ROOT / "scripts" / "vendor-sources.yaml").read_text(encoding="utf-8"))
        repos: set[str] = set()
        for path in (ROOT / "skills").rglob(".dev-skills.yaml"):
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
            repos.add(data["source"]["repository"])
        for url in policy:
            self.assertIn(url, repos)


if __name__ == "__main__":
    unittest.main()
