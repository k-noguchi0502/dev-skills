"""Catalog rules: categories, reasons, relations, and the human-readable index."""

from __future__ import annotations

import tempfile
import textwrap
import unittest
from pathlib import Path

from dev_skills_mcp.catalog import PAGE_SIZE, Catalog, CatalogError, paginate, render_catalog

ROOT = Path(__file__).resolve().parents[1]

CATEGORIES = """\
git:
  label: Git
  label_ja: Git
  description: Commits.
  subcategories:
    basics:
      label: Basics
      label_ja: 基本
      description: Basics.
"""


def skill_md(name: str, *, reason: bool = True, relates: str = "other") -> str:
    reason_lines = "  reason: Because.\n  reason_ja: 理由。\n" if reason else ""
    return (
        textwrap.dedent(
            f"""\
            ---
            name: {name}
            description: Does a thing. Use when testing.
            metadata:
              practices: [fixture]
            """
        )
        + reason_lines
        + textwrap.dedent(
            f"""\
              relates_to:
                - name: {relates}
                  because: Fixture link.
            ---

            # {name}

            Body.
            """
        )
    )


UPSTREAM_MD = "---\nname: one\ndescription: Upstream wording without the local phrase.\n---\n\nBody.\n"


def vendor_yaml(*, copyright_line: bool = True) -> str:
    text = textwrap.dedent(
        """\
        practices: [fixture]
        reason: Because.
        reason_ja: 理由。
        relates_to:
          - name: two
            because: Fixture link.
        source:
          repository: https://example.com/repo
          revision: abc
          path: skills/one
          license: MIT
        """
    )
    return text + ("  copyright: Copyright (c) Example\n" if copyright_line else "")


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.catalog = Catalog.load(ROOT / "skills")

    def test_catalog_is_large_and_every_subcategory_is_used(self) -> None:
        self.assertGreaterEqual(len(self.catalog.skills), 70)
        for category in self.catalog.categories:
            for sub in category.subcategories:
                self.assertTrue(self.catalog.in_category(f"{category.key}/{sub.key}"))

    def test_security_and_web_are_split_into_subcategories(self) -> None:
        security = {sub.key for sub in self.catalog.category("security").subcategories}
        self.assertEqual(security, {"appsec", "identity", "secrets-crypto", "supply-chain", "secops", "audit"})
        web = {sub.key for sub in self.catalog.category("web").subcategories}
        self.assertEqual(web, {"frontend", "design", "inclusive", "http"})
        self.assertGreaterEqual(len(self.catalog.in_category("security")), 15)
        self.assertGreaterEqual(len(self.catalog.in_category("web")), 12)

    def test_skill_uri_carries_the_category_path(self) -> None:
        skill = self.catalog.by_name("xss-prevention")
        self.assertEqual(skill.uri, "skill://security/appsec/xss-prevention/SKILL.md")

    def test_every_skill_has_a_reason_and_a_practice(self) -> None:
        for skill in self.catalog.skills:
            meta = skill.metadata
            self.assertTrue(str(meta["reason"]).strip())
            self.assertTrue(str(meta["reason_ja"]).strip())
            if skill.source is None:
                self.assertIn("Use when", skill.frontmatter["description"])
            self.assertTrue(meta["practices"])

    def test_stack_covers_the_requested_tools(self) -> None:
        stack = {sub.key for sub in self.catalog.category("stack").subcategories}
        self.assertEqual(stack, {"typescript", "react", "react-native", "styling", "server", "orm", "auth", "next", "svelte", "backend", "agents", "elixir"})
        expected = {
            "stack/typescript": {"typescript-project-setup", "typescript-strict", "typescript-build-references",
                                 "typescript-update", "typescript-publish-types", "typescript-report-issue"},
            "stack/react": {"react-components", "react-aria-components", "vercel-composition-patterns", "vercel-react-best-practices", "vercel-react-view-transitions"},
            "stack/react-native": {"vercel-react-native-skills"},
            "stack/styling": {"tailwind-css"},
            "stack/server": {"hono", "hono-jsx", "hono-void", "elysia"},
            "stack/orm": {"drizzle", "prisma-orm-setup", "prisma-cli", "prisma-client-api",
                          "prisma-upgrade-v7", "prisma-postgres-setup", "prisma-postgres-upgrade"},
            "stack/auth": {"better-auth", "keycloak"},
            "stack/next": {"next-dev-loop", "next-cache-components-adoption", "next-cache-components-optimizer",
                           "next-partial-prefetching-adoption", "next-partial-prefetching-optimizer",
                           "next-bundle-optimizer"},
            "stack/svelte": {"svelte-core-bestpractices", "svelte-code-writer"},
            "stack/backend": {"supabase", "supabase-postgres-best-practices"},
            "stack/agents": {"mcp-builder", "claude-api", "ai-sdk"},
            "stack/elixir": {"phoenix-liveview"},
        }
        for scope, names in expected.items():
            self.assertEqual({skill.name for skill in self.catalog.in_category(scope)}, names)

    def test_vendored_skills_are_verbatim_and_licensed(self) -> None:
        vendored = [skill for skill in self.catalog.skills if skill.source]
        self.assertEqual(len(vendored), 1258)
        for name, path in {
            "terraform-style-guide": "delivery/terraform/terraform-style-guide",
            "aws-lambda": "delivery/hosting/aws-lambda",
            "deploy": "delivery/hosting/deploy",
            "use-railway": "delivery/hosting/use-railway",
            "deploy-to-vercel": "delivery/hosting/deploy-to-vercel",
            "gcloud": "delivery/gcp/gcloud",
            "gh": "collaboration/git/gh",
        }.items():
            self.assertEqual(self.catalog.by_name(name).path, path)
        cyber = self.catalog.in_category("cybersecurity")
        self.assertEqual(len(cyber), 818)
        roasted = self.catalog.by_name("performing-kerberoasting-attack")
        self.assertEqual(roasted.path, "cybersecurity/red-teaming/performing-kerberoasting-attack")
        self.assertEqual(roasted.source["license"], "Apache-2.0")
        for skill in vendored:
            self.assertTrue(any(item.relative.startswith("LICENSE") for item in skill.files))
            self.assertFalse(any(item.relative.startswith(".") for item in skill.files))
        strict = self.catalog.by_name("typescript-strict")
        self.assertEqual(strict.source["copyright"], "Copyright (c) Microsoft Corporation.")
        self.assertEqual(set(strict.frontmatter), {"name", "description"})
        self.assertTrue(self.catalog.by_name("typescript-report-issue").manual_only)
        self.assertFalse(strict.manual_only)

    def test_category_filter_and_query(self) -> None:
        found = {skill.name for skill in self.catalog.matching("csrf", "security")}
        self.assertIn("csrf-protection", found)
        http = self.catalog.matching(None, "web/http")
        self.assertTrue(all(skill.path.startswith("web/http/") for skill in http))
        by_label = {skill.name for skill in self.catalog.matching("認証・認可")}
        self.assertIn("access-control", by_label)
        with self.assertRaises(KeyError):
            self.catalog.matching(None, "nope")

    def test_catalog_document_matches_the_reasons(self) -> None:
        document = (ROOT / "CATALOG.md").read_text(encoding="utf-8")
        self.assertEqual(document, render_catalog(self.catalog))

    def test_directory_reads_cover_categories_and_skills(self) -> None:
        subs = {item["name"] for item in self.catalog.directory("skill://security")}
        self.assertIn("appsec", subs)
        names = {item["name"] for item in self.catalog.directory("skill://security/appsec")}
        self.assertIn("xss-prevention", names)
        files = self.catalog.directory("skill://architecture/decisions/architecture-decision")
        self.assertEqual({item["name"] for item in files}, {"architecture-decision", "templates"})

    def test_pagination_cursor_is_opaque_and_covers_every_item(self) -> None:
        items = list(range(5))
        page, cursor = paginate(items, None, 2)
        self.assertEqual(page, [0, 1])
        page, cursor = paginate(items, cursor, 2)
        self.assertEqual(page, [2, 3])
        page, cursor = paginate(items, cursor, 2)
        self.assertEqual(page, [4])
        self.assertIsNone(cursor)
        with self.assertRaises(ValueError):
            paginate(items, "nope", PAGE_SIZE)

    def test_rejections(self) -> None:
        cases = {
            "metadata.reason": {"git/basics/one": skill_md("one", reason=False, relates="two"),
                                "git/basics/two": skill_md("two", relates="one")},
            "is not defined": {"web/basics/one": skill_md("one", relates="two"),
                               "git/basics/two": skill_md("two", relates="one")},
            "must be at": {"git/one": skill_md("one", relates="two"),
                           "git/basics/two": skill_md("two", relates="one")},
            "does not exist": {"git/basics/one": skill_md("one", relates="missing")},
            "upstream LICENSE": {"git/basics/one": UPSTREAM_MD,
                                 "git/basics/one/.dev-skills.yaml": vendor_yaml(),
                                 "git/basics/two": skill_md("two", relates="one")},
            "source.copyright": {"git/basics/one": UPSTREAM_MD,
                                 "git/basics/one/.dev-skills.yaml": vendor_yaml(copyright_line=False),
                                 "git/basics/one/LICENSE": "MIT",
                                 "git/basics/two": skill_md("two", relates="one")},
        }
        for message, files in cases.items():
            with self.subTest(message=message), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                (root / "categories.yaml").write_text(CATEGORIES, encoding="utf-8")
                for folder, text in files.items():
                    target = root / folder
                    if not target.suffix and target.name != "LICENSE":
                        target = target / "SKILL.md"
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_text(text, encoding="utf-8")
                with self.assertRaises(CatalogError) as caught:
                    Catalog.load(root)
                self.assertIn(message, str(caught.exception))


if __name__ == "__main__":
    unittest.main()
