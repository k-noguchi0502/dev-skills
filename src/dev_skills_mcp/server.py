"""MCP server: one connection publishes the whole development catalog."""

from __future__ import annotations

from mcp.server.mcpserver import MCPServer

from dev_skills_mcp.catalog import Catalog
from dev_skills_mcp.extension import (
    SkillsOverMcp,
    categories_for_tool,
    list_for_tool,
    read_file_for_tool,
    read_for_tool,
)
from dev_skills_mcp.policy import deny_offensive_enabled

INSTRUCTIONS = """\
This server is the only distribution point for this development-skill catalog (MCP Skills extension io.modelcontextprotocol/skills). Do not copy a skill into ~/.cursor/skills, .cursor/skills, or ~/.agents/skills. Adding this one server is the install.

Skills are grouped as category/subcategory, for example security/appsec, web/http, stack/typescript, or cybersecurity/threat-hunting. The group is the skill:// URI prefix. The stack category holds skills for specific tools (TypeScript, React, React Aria, Tailwind CSS, shadcn/ui, Hono, Elysia, Phoenix LiveView, Drizzle, Prisma, Supabase, Next.js, Svelte, Better Auth, Keycloak, the Vercel AI SDK, MCP, and the Claude API); use one together with the general skill it relates to. Playwright's CLI skill is under quality/testing. Terraform, AWS, Railway, and Vercel skills are under delivery/terraform and delivery/hosting. GitHub CLI skills gh and gh-skill are under collaboration/git, next to the commit and pull-request skills. The cybersecurity category is a vendored community collection of operational workflows, including attacker-side procedures; use those only on systems the user is authorized to test, and prefer the security category for defensive development work.

Before development work, choose the skill whose description matches the task and whose related reason explains why. Follow that skill. Read a supporting file only when the skill names it. When the diff crosses a trust boundary, also check the security category.

Hosts that implement the extension use skills/list and skills/get, then resources/read. Other hosts, including Cursor, call list_categories or list_skills (optionally with category), then read_skill, then read_skill_file. reason is why the skill is in the catalog. relates_to is why another skill comes next. A skill with source is upstream text served verbatim under the license file in its directory. A skill with manual_only runs only when the user asks for it by name.

このサーバだけで開発スキルを配布する。スキルをローカルの skills ディレクトリへ追加しない。カテゴリー（例: security/appsec、web/http、stack/typescript、cybersecurity/threat-hunting）と説明、関連理由でスキルを選び、本文を読んでから作業する。cybersecurity はコミュニティ製の運用手順で攻撃側も含む。許可を得た対象に限って使い、開発中の防御は security を優先する。manual_only のスキルはユーザーが名前で頼んだときだけ使う。

Set DEV_SKILLS_DENY_OFFENSIVE=1 in this server's env inside mcp.json to withhold offensive cybersecurity skills (attack, exploit, and attack-simulation procedures). Detection, investigation, hardening, recovery drills, and the whole security category stay. mcp.json の env で DEV_SKILLS_DENY_OFFENSIVE=1 にすると、攻撃の実行・攻略・攻撃シミュレーションの cybersecurity スキルを配らない。検出、調査、防御の実装、復旧の確認と、security カテゴリーは残る。
"""

DENIED_NOTE = """
DEV_SKILLS_DENY_OFFENSIVE is set for this process. Offensive cybersecurity skills are not served. Use the security category for defensive development work.
このプロセスは DEV_SKILLS_DENY_OFFENSIVE が有効です。攻撃的な cybersecurity スキルは配りません。開発中の防御は security を使います。
"""


def build_server(catalog: Catalog | None = None, *, deny_offensive: bool | None = None) -> MCPServer:
    full = catalog if catalog is not None else Catalog.load()
    if deny_offensive is None:
        deny_offensive = deny_offensive_enabled()
    served = full.excluding_offensive() if deny_offensive else full
    server = MCPServer(
        name="dev-skills",
        title="Development skills",
        description=(
            "Worldwide development workflows as Agent Skills over MCP, grouped by category. "
            "Add this one server instead of installing each skill."
        ),
        instructions=INSTRUCTIONS + (DENIED_NOTE if deny_offensive else ""),
        version="0.3.0",
        extensions=[SkillsOverMcp(served, full)],
    )

    @server.tool(
        name="list_categories",
        description=(
            "List skill categories and subcategories (for example security/appsec or web/http) "
            "with labels in English and Japanese and the skill names in each. "
            "Use to see what the catalog covers before picking a skill."
        ),
    )
    def list_categories() -> dict[str, object]:
        return categories_for_tool(served)

    @server.tool(
        name="list_skills",
        description=(
            "List development skills with the reason each one is in the catalog and the skills it relates to. "
            "Use before development work, and whenever a task might match a specialized workflow. "
            "query matches the name, description, reason, practice, or category label. "
            "category narrows to a category such as 'security' or a subcategory such as 'web/http'."
        ),
    )
    def list_skills(query: str | None = None, category: str | None = None) -> dict[str, object]:
        return list_for_tool(served, query, category)

    @server.tool(
        name="read_skill",
        description=(
            "Read one skill by name or skill:// URI and return the SKILL.md instructions to follow. "
            "Use after list_skills selects a skill. Do not install the skill as a local skill file."
        ),
    )
    def read_skill(name: str) -> dict[str, object]:
        return read_for_tool(served, name, full)

    @server.tool(
        name="read_skill_file",
        description=(
            "Read a supporting file from a loaded skill by its skill:// URI. "
            "Use only when the skill names that relative path."
        ),
    )
    def read_skill_file(uri: str) -> dict[str, object]:
        return read_file_for_tool(served, uri, full)

    return server
