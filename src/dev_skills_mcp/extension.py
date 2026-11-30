"""SEP-2640 Skills extension over the development catalog."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from mcp.server.context import ServerRequestContext
from mcp.server.extension import Extension, MethodBinding, ResourceBinding
from mcp.server.mcpserver.exceptions import ToolError
from mcp.server.mcpserver.resources.types import TextResource
from mcp.shared.exceptions import MCPError
from mcp_types import INVALID_PARAMS, PaginatedRequestParams, RequestParams
from mcp_types.version import MODERN_PROTOCOL_VERSIONS
from pydantic import Field

from dev_skills_mcp.catalog import PAGE_SIZE, Catalog, Skill, mime_type, paginate, skill_file_uri
from dev_skills_mcp.policy import REFUSAL_MESSAGE, is_offensive_skill

TTL_MS = 300_000


class GetSkillParams(RequestParams):
    uri: str


class DirectoryReadParams(PaginatedRequestParams):
    uri: str = Field(min_length=1)


class SkillsOverMcp(Extension):
    """Serve the catalog with skills/list, skills/get, and directory reads."""

    identifier = "io.modelcontextprotocol/skills"

    def __init__(self, catalog: Catalog, full: Catalog | None = None) -> None:
        self.catalog = catalog
        self.full = full if full is not None else catalog

    def settings(self) -> dict[str, Any]:
        return {"directoryRead": True}

    def resources(self) -> Sequence[ResourceBinding]:
        return [ResourceBinding(resource=resource) for resource in text_resources(self.catalog)]

    def methods(self) -> Sequence[MethodBinding]:
        return [
            MethodBinding("skills/list", PaginatedRequestParams, self.list_skills),
            MethodBinding("skills/get", GetSkillParams, self.get_skill),
            MethodBinding("resources/directory/read", DirectoryReadParams, self.read_directory),
        ]

    async def list_skills(
        self,
        ctx: ServerRequestContext[Any, Any],
        params: PaginatedRequestParams,
    ) -> dict[str, Any]:
        try:
            page, cursor = paginate(self.catalog.skills, params.cursor, PAGE_SIZE)
        except ValueError as exc:
            raise MCPError(INVALID_PARAMS, str(exc)) from exc
        payload: dict[str, Any] = {"skills": [skill.entry() for skill in page]}
        if cursor is not None:
            payload["nextCursor"] = cursor
        return _envelope(ctx, payload)

    async def get_skill(self, ctx: ServerRequestContext[Any, Any], params: GetSkillParams) -> dict[str, Any]:
        try:
            skill = self.catalog.by_skill_uri(params.uri)
        except KeyError as exc:
            raise MCPError(INVALID_PARAMS, _unknown_or_refused(self.full, self.catalog, params.uri)) from exc
        return _envelope(ctx, {"skill": skill.entry()})

    async def read_directory(
        self,
        ctx: ServerRequestContext[Any, Any],
        params: DirectoryReadParams,
    ) -> dict[str, Any]:
        try:
            children = self.catalog.directory(params.uri)
        except KeyError as exc:
            raise MCPError(INVALID_PARAMS, _unknown_or_refused(self.full, self.catalog, params.uri, directory=True)) from exc
        try:
            page, cursor = paginate(children, params.cursor, PAGE_SIZE)
        except ValueError as exc:
            raise MCPError(INVALID_PARAMS, str(exc)) from exc
        payload: dict[str, Any] = {"resources": page}
        if cursor is not None:
            payload["nextCursor"] = cursor
        return _envelope(ctx, payload)


def text_resources(catalog: Catalog) -> list[TextResource]:
    resources: list[TextResource] = []
    for skill in catalog.skills:
        for item in skill.files:
            is_skill_md = item.relative == "SKILL.md"
            resources.append(
                TextResource(
                    uri=skill_file_uri(skill.path, item.relative),
                    name=skill.name if is_skill_md else item.relative.rsplit("/", 1)[-1],
                    description=skill.frontmatter["description"] if is_skill_md else None,
                    mime_type=mime_type(item.relative),
                    text=item.text,
                )
            )
    return resources


def skill_summary(catalog: Catalog, skill: Skill) -> dict[str, Any]:
    meta = skill.metadata
    category = catalog.category(skill.category)
    sub = category.subcategory(skill.subcategory)
    summary: dict[str, Any] = {
        "name": skill.name,
        "uri": skill.uri,
        "category": skill.category,
        "subcategory": f"{skill.category}/{skill.subcategory}",
        "category_label": f"{category.label_ja} / {sub.label_ja}",
        "description": skill.frontmatter["description"],
        "reason": meta["reason"],
        "reason_ja": meta["reason_ja"],
        "practices": meta["practices"],
        "relates_to": meta["relates_to"],
    }
    if skill.source:
        summary["source"] = skill.source
    if skill.manual_only:
        summary["manual_only"] = True
    return summary


def categories_for_tool(catalog: Catalog) -> dict[str, Any]:
    categories: list[dict[str, Any]] = []
    for category in catalog.categories:
        subcategories = []
        for sub in category.subcategories:
            names = [skill.name for skill in catalog.in_category(f"{category.key}/{sub.key}")]
            if not names:
                continue
            subcategories.append(
                {
                    "key": f"{category.key}/{sub.key}",
                    "label": sub.label,
                    "label_ja": sub.label_ja,
                    "description": sub.description,
                    "skills": names,
                }
            )
        if not subcategories:
            continue
        categories.append(
            {
                "key": category.key,
                "label": category.label,
                "label_ja": category.label_ja,
                "description": category.description,
                "skill_count": len(catalog.in_category(category.key)),
                "subcategories": subcategories,
            }
        )
    return {"categories": categories}


def list_for_tool(catalog: Catalog, query: str | None, category: str | None) -> dict[str, Any]:
    try:
        skills = catalog.matching(query, category)
    except KeyError as exc:
        raise ToolError(f"unknown category: {category}. Call list_categories for valid keys.") from exc
    return {"skills": [skill_summary(catalog, skill) for skill in skills]}


def read_for_tool(catalog: Catalog, name_or_uri: str, full: Catalog | None = None) -> dict[str, Any]:
    try:
        skill = _resolve_skill(catalog, name_or_uri)
    except KeyError as exc:
        raise ToolError(_unknown_or_refused(full or catalog, catalog, name_or_uri)) from exc
    document = skill.file("SKILL.md")
    summary = skill_summary(catalog, skill)
    summary["digest"] = document.digest
    summary["content"] = document.text
    return summary


def read_file_for_tool(catalog: Catalog, uri: str, full: Catalog | None = None) -> dict[str, Any]:
    try:
        skill, document = catalog.file_by_uri(uri.strip())
    except KeyError as exc:
        raise ToolError(_unknown_or_refused(full or catalog, catalog, uri)) from exc
    return {
        "uri": skill_file_uri(skill.path, document.relative),
        "name": skill.name,
        "mimeType": mime_type(document.relative),
        "digest": document.digest,
        "content": document.text,
    }


def _resolve_skill(catalog: Catalog, name_or_uri: str) -> Skill:
    text = name_or_uri.strip()
    if text.startswith("skill://"):
        return catalog.by_skill_uri(text)
    return catalog.by_name(text)


def _unknown_or_refused(full: Catalog, served: Catalog, text: str, *, directory: bool = False) -> str:
    if _is_refused(full, served, text):
        return REFUSAL_MESSAGE
    kind = "directory" if directory else "skill"
    return f"unknown {kind}: {text}"


def _is_refused(full: Catalog, served: Catalog, text: str) -> bool:
    served_names = {skill.name for skill in served.skills}
    skill = _skill_in(full, text)
    if skill is not None:
        return is_offensive_skill(skill.category, skill.subcategory, skill.name) and skill.name not in served_names
    rest = text.strip().removeprefix("skill://").strip("/")
    parts = [part for part in rest.split("/") if part]
    if len(parts) != 2:
        return False
    try:
        group = full.in_category(f"{parts[0]}/{parts[1]}")
    except KeyError:
        return False
    return bool(group) and all(item.name not in served_names for item in group)


def _skill_in(full: Catalog, text: str) -> Skill | None:
    text = text.strip()
    if not text.startswith("skill://"):
        try:
            return full.by_name(text)
        except KeyError:
            return None
    try:
        return full.by_skill_uri(text)
    except KeyError:
        pass
    try:
        skill, _document = full.file_by_uri(text)
        return skill
    except KeyError:
        pass
    parts = [part for part in text.removeprefix("skill://").strip("/").split("/") if part]
    if len(parts) >= 3:
        try:
            candidate = full.by_name(parts[2])
        except KeyError:
            return None
        if candidate.category == parts[0] and candidate.subcategory == parts[1]:
            return candidate
    return None


def _envelope(ctx: ServerRequestContext[Any, Any], payload: dict[str, Any]) -> dict[str, Any]:
    result = {"resultType": "complete", **payload}
    if ctx.protocol_version in MODERN_PROTOCOL_VERSIONS:
        result["ttlMs"] = TTL_MS
        result["cacheScope"] = "public"
    return result
