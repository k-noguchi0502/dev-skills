"""The server speaks the Skills extension and the Cursor tool fallback."""

from __future__ import annotations

import asyncio
import hashlib
import os
import unittest
from pathlib import Path
from typing import Any, Literal

from mcp import Client
from mcp.client.stdio import StdioServerParameters
from mcp.shared.exceptions import MCPError
from mcp_types import PaginatedRequestParams, Request, RequestParams
from pydantic import BaseModel, ConfigDict

from dev_skills_mcp.catalog import PAGE_SIZE, Catalog
from dev_skills_mcp.server import INSTRUCTIONS, build_server

ROOT = Path(__file__).resolve().parents[1]


class Loose(BaseModel):
    model_config = ConfigDict(extra="allow")


class SkillsListRequest(Request[PaginatedRequestParams | None, Literal["skills/list"]]):
    method: Literal["skills/list"] = "skills/list"
    params: PaginatedRequestParams | None = None


class UriParams(RequestParams):
    uri: str


class SkillsGetRequest(Request[UriParams, Literal["skills/get"]]):
    method: Literal["skills/get"] = "skills/get"
    params: UriParams


class DirectoryReadRequest(Request[UriParams, Literal["resources/directory/read"]]):
    method: Literal["resources/directory/read"] = "resources/directory/read"
    params: UriParams


class ProtocolTests(unittest.TestCase):
    def test_modern_and_legacy_sessions_serve_the_catalog(self) -> None:
        asyncio.run(self._exercise("auto"))
        asyncio.run(self._exercise("legacy"))

    def test_stdio_process_lists_tools(self) -> None:
        asyncio.run(self._stdio())

    async def _exercise(self, mode: str) -> None:
        catalog = Catalog.load(ROOT / "skills")
        async with Client(build_server(catalog, deny_offensive=False), mode=mode) as client:
            self.assertIsNotNone(client.server_capabilities.resources)
            self.assertIn("list_skills", INSTRUCTIONS)
            self.assertIn("~/.cursor/skills", INSTRUCTIONS)
            # SEP-2133 extensions are advertised on the 2026 discover result.
            # The 2025 handshake schema drops unknown capability fields, so the
            # same methods are still callable there without that advertisement.
            if mode == "auto":
                extensions = client.server_capabilities.extensions or {}
                self.assertEqual(extensions["io.modelcontextprotocol/skills"], {"directoryRead": True})

            listed = await client.session.send_request(SkillsListRequest(), Loose)
            skills = list(_field(listed, "skills"))
            self.assertEqual(len(skills), PAGE_SIZE)
            if mode == "auto":
                self.assertEqual(_field(listed, "resultType"), "complete")
                self.assertEqual(_field(listed, "cacheScope"), "public")
                self.assertGreater(_field(listed, "ttlMs"), 0)
            cursor = _optional(listed, "nextCursor")
            while cursor is not None:
                listed = await client.session.send_request(
                    SkillsListRequest(params=PaginatedRequestParams(cursor=cursor)),
                    Loose,
                )
                skills.extend(_field(listed, "skills"))
                cursor = _optional(listed, "nextCursor")
            self.assertEqual(len(skills), len(catalog.skills))

            sample = next(item for item in skills if item["frontmatter"]["name"] == "commit-message")
            self.assertEqual(sample["uri"], "skill://collaboration/git/commit-message/SKILL.md")
            self.assertTrue(sample["frontmatter"]["metadata"]["reason_ja"])
            manifest = sample["resources"]
            self.assertEqual(manifest[0]["uri"], sample["uri"])

            fetched = await client.session.send_request(
                SkillsGetRequest(params=UriParams(uri=sample["uri"])),
                Loose,
            )
            self.assertEqual(_field(fetched, "skill")["uri"], sample["uri"])

            with self.assertRaises(MCPError):
                await client.session.send_request(
                    SkillsGetRequest(params=UriParams(uri="skill://missing/SKILL.md")),
                    Loose,
                )

            category = await client.session.send_request(
                DirectoryReadRequest(params=UriParams(uri="skill://security")),
                Loose,
            )
            subs = {item["name"]: item for item in _field(category, "resources")}
            self.assertEqual(subs["appsec"]["mimeType"], "inode/directory")
            self.assertIn("アプリケーションセキュリティ", subs["appsec"]["description"])

            adr = "skill://architecture/decisions/architecture-decision"
            directory = await client.session.send_request(DirectoryReadRequest(params=UriParams(uri=adr)), Loose)
            children = {item["name"]: item["mimeType"] for item in _field(directory, "resources")}
            self.assertEqual(children["architecture-decision"], "text/markdown")
            self.assertEqual(children["templates"], "inode/directory")

            nested = await client.session.send_request(
                DirectoryReadRequest(params=UriParams(uri=f"{adr}/templates")),
                Loose,
            )
            self.assertEqual(_field(nested, "resources")[0]["uri"], f"{adr}/templates/adr.md")

            read = await client.read_resource(sample["uri"])
            text = read.contents[0].text
            digest = manifest[0]["digest"]
            self.assertEqual(digest, "sha256:" + hashlib.sha256(text.encode()).hexdigest())
            self.assertIn("name: commit-message", text)

            tools = {tool.name for tool in (await client.list_tools()).tools}
            self.assertEqual(tools, {"list_categories", "list_skills", "read_skill", "read_skill_file"})

            groups = (await client.call_tool("list_categories", {})).structured_content["categories"]
            security = next(group for group in groups if group["key"] == "security")
            self.assertEqual(security["label_ja"], "セキュリティ")
            appsec = next(sub for sub in security["subcategories"] if sub["key"] == "security/appsec")
            self.assertIn("xss-prevention", appsec["skills"])

            found = await client.call_tool("list_skills", {"query": "conventional commits"})
            summaries = found.structured_content["skills"]
            self.assertTrue(any(item["name"] == "commit-message" for item in summaries))
            self.assertIn("reason_ja", summaries[0])

            web_http = await client.call_tool("list_skills", {"category": "web/http"})
            paths = [item["subcategory"] for item in web_http.structured_content["skills"]]
            self.assertTrue(paths and all(path == "web/http" for path in paths))

            unknown = await client.call_tool("list_skills", {"category": "nope"})
            self.assertTrue(unknown.is_error)

            loaded = await client.call_tool("read_skill", {"name": "commit-message"})
            self.assertIn("## Steps", loaded.structured_content["content"])

            template = await client.call_tool(
                "read_skill_file",
                {"uri": f"{adr}/templates/adr.md"},
            )
            self.assertIn("## Decision", template.structured_content["content"])

            missing = await client.call_tool("read_skill", {"name": "not-a-skill"})
            self.assertTrue(missing.is_error)

    async def _stdio(self) -> None:
        python = ROOT / ".venv" / "bin" / "python"
        env = dict(os.environ)
        env["PYTHONPATH"] = str(ROOT / "src")
        params = StdioServerParameters(
            command=str(python),
            args=["-m", "dev_skills_mcp"],
            env=env,
        )
        async with Client(params) as client:
            tools = {tool.name for tool in (await client.list_tools()).tools}
            self.assertIn("read_skill", tools)
            result = await client.session.send_request(SkillsListRequest(), Loose)
            self.assertGreater(len(_field(result, "skills")), 20)


def _field(model: BaseModel, name: str) -> Any:
    extra = getattr(model, "__pydantic_extra__", None) or {}
    if name in extra:
        return extra[name]
    return getattr(model, name)


def _optional(model: BaseModel, name: str) -> Any:
    extra = getattr(model, "__pydantic_extra__", None) or {}
    if name in extra:
        return extra[name]
    return getattr(model, name, None)


if __name__ == "__main__":
    unittest.main()
