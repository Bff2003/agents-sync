#!/usr/bin/env python3
from pathlib import Path

from utils import AGENTS_DIR, link_targets, parse_sync_args, resolve_source

ALL_TOOLS = {"claude", "cursor", "windsurf", "opencode"}


def sync_prompts(
    src: Path = AGENTS_DIR / "prompts",
    project: Path | None = None,
    tools: set[str] | None = None,
) -> None:
    if not src.is_dir():
        return
    selected = tools if tools is not None else ALL_TOOLS

    if project is None:
        mapping = {
            "claude": Path.home() / ".claude" / "commands",
            "cursor": Path.home() / ".cursor" / "commands",
            "opencode": Path.home() / ".config" / "opencode" / "commands",
            "windsurf": Path.home() / ".codeium" / "windsurf" / "global_workflows",
        }
    else:
        mapping = {
            "claude": project / ".claude" / "commands",
            "cursor": project / ".cursor" / "commands",
            "opencode": project / ".opencode" / "commands",
            "windsurf": project / ".windsurf" / "workflows",
        }

    link_targets(src, mapping, selected)


if __name__ == "__main__":
    args = parse_sync_args("Sync prompts globally or to a local project.")
    src, project = resolve_source(args, "prompts")
    sync_prompts(src, project)
