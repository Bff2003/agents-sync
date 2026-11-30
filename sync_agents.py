#!/usr/bin/env python3
from pathlib import Path

from utils import AGENTS_DIR, link_targets, parse_sync_args, resolve_source

ALL_TOOLS = {"claude", "opencode"}


def sync_agents(
    src: Path = AGENTS_DIR / "agents",
    project: Path | None = None,
    tools: set[str] | None = None,
) -> None:
    if not src.is_dir():
        return
    selected = tools if tools is not None else ALL_TOOLS

    if project is None:
        mapping = {
            "claude": Path.home() / ".claude" / "agents",
            "opencode": Path.home() / ".config" / "opencode" / "agents",
        }
    else:
        mapping = {
            "claude": project / ".claude" / "agents",
            "opencode": project / ".opencode" / "agents",
        }

    link_targets(src, mapping, selected)


if __name__ == "__main__":
    args = parse_sync_args("Sync agents globally or to a local project.")
    src, project = resolve_source(args, "agents")
    sync_agents(src, project)
