"""Run the development-skills MCP server over stdio."""

from __future__ import annotations

import sys

from dev_skills_mcp.catalog import Catalog, CatalogError, render_catalog
from dev_skills_mcp.server import build_server


def main(argv: list[str] | None = None) -> None:
    args = argv if argv is not None else sys.argv[1:]
    try:
        if "--catalog" in args:
            sys.stdout.write(render_catalog(Catalog.load()))
            return
        build_server().run()
    except CatalogError as exc:
        print(f"dev-skills: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
