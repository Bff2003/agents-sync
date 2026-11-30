#!/usr/bin/env python3
from pathlib import Path

from utils import AGENTS_DIR, link_targets, parse_sync_args, resolve_source

ALL_TOOLS = {"antigravity", "claude", "cursor", "windsurf", "opencode"}


def sync_skills(
    src: Path = AGENTS_DIR / "skills",
    project: Path | None = None,
    tools: set[str] | None = None,
) -> None:
    if not src.is_dir():
        return
    selected = tools if tools is not None else ALL_TOOLS

    if project is None:
        mapping = {
            "antigravity": Path.home() / ".gemini" / "config" / "skills",
            "claude": Path.home() / ".claude" / "skills",
            "cursor": Path.home() / ".cursor" / "skills",
            "windsurf": Path.home() / ".codeium" / "windsurf" / "skills",
            "opencode": Path.home() / ".config" / "opencode" / "skills",
        }
    else:
        mapping = {
            "antigravity": project / ".gemini" / "skills",
            "claude": project / ".claude" / "skills",
            "cursor": project / ".cursor" / "skills",
            "windsurf": project / ".windsurf" / "skills",
            "opencode": project / ".opencode" / "skills",
        }

    link_targets(src, mapping, selected)


if __name__ == "__main__":
    args = parse_sync_args("Sync skills globally or to a local project.")
    src, project = resolve_source(args, "skills")
    sync_skills(src, project)
