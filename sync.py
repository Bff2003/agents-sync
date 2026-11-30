#!/usr/bin/env python3
import argparse
from pathlib import Path

from sync_agents import sync_agents
from sync_mcp import sync_mcp
from sync_prompts import sync_prompts
from sync_skills import sync_skills

AGENTS_DIR = Path.home() / ".agents"
TOOLS = ["antigravity", "claude", "vscode", "cursor", "windsurf", "opencode"]


def pick_tools() -> set[str]:
    print("Para quais ferramentas? (ex: 1,3 ou Enter para todas)")
    for i, tool in enumerate(TOOLS, 1):
        print(f"  {i}) {tool}")
    raw = input("> ").strip()
    if not raw:
        return set(TOOLS)
    return {TOOLS[int(x) - 1] for x in raw.split(",") if x.strip().isdigit() and 1 <= int(x.strip()) <= len(TOOLS)}


def _unlink(target: Path) -> None:
    if target.is_symlink():
        target.unlink()
        print(f"Removed: {target}")


def unsync_all(project: Path | None = None, tools: set[str] | None = None) -> None:
    selected = tools if tools is not None else set(TOOLS)
    if project is None:
        targets = {
            "antigravity": [Path.home() / ".gemini" / "config" / "mcp_config.json", Path.home() / ".gemini" / "config" / "skills"],
            "claude": [Path.home() / ".claude" / "skills", Path.home() / ".claude" / "agents", Path.home() / ".claude" / "commands"],
            "cursor": [Path.home() / ".cursor" / "mcp.json", Path.home() / ".cursor" / "skills", Path.home() / ".cursor" / "commands"],
            "windsurf": [Path.home() / ".codeium" / "windsurf" / "mcp_config.json", Path.home() / ".codeium" / "windsurf" / "skills", Path.home() / ".codeium" / "windsurf" / "global_workflows"],
            "opencode": [Path.home() / ".config" / "opencode" / "skills", Path.home() / ".config" / "opencode" / "agents", Path.home() / ".config" / "opencode" / "commands"],
        }
    else:
        targets = {
            "antigravity": [project / ".gemini" / "skills"],
            "claude": [project / ".mcp.json", project / ".claude" / "skills", project / ".claude" / "agents", project / ".claude" / "commands"],
            "cursor": [project / ".cursor" / "mcp.json", project / ".cursor" / "skills", project / ".cursor" / "commands"],
            "windsurf": [project / ".windsurf" / "skills", project / ".windsurf" / "workflows"],
            "opencode": [project / ".opencode" / "skills", project / ".opencode" / "agents", project / ".opencode" / "commands"],
        }

    for tool, paths in targets.items():
        if tool in selected:
            for p in paths:
                _unlink(p)


def sync_all(src_dir: Path = AGENTS_DIR, project: Path | None = None, tools: set[str] | None = None) -> None:
    sync_mcp(src_dir / "mcp_config.json", project, tools)
    sync_skills(src_dir / "skills", project, tools)
    sync_agents(src_dir / "agents", project, tools)
    sync_prompts(src_dir / "prompts", project, tools)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sync or unsync global config or a local project preset.")
    parser.add_argument("--local", action="store_true", help="Sync ~/.agents/ into the local project.")
    parser.add_argument("--preset", help="Preset name inside ~/.agents/presets/ to sync locally.")
    parser.add_argument("--project", type=Path, default=Path.cwd(), help="Target project dir (default: cwd).")
    parser.add_argument("--all", action="store_true", help="Apply to all tools without asking.")
    parser.add_argument("--unsync", action="store_true", help="Remove symlinks created by sync.")
    args = parser.parse_args()

    tools = set(TOOLS) if args.all else pick_tools()
    project = args.project.resolve() if (args.local or args.preset) else None

    if args.unsync:
        unsync_all(project, tools)
    elif args.preset:
        sync_all(AGENTS_DIR / "presets" / args.preset, project, tools)
    else:
        sync_all(AGENTS_DIR, project, tools)
