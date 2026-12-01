#!/usr/bin/env python3
import argparse
import json
from pathlib import Path

from sync_agents import sync_agents
from sync_mcp import sync_mcp
from sync_prompts import sync_prompts
from sync_skills import sync_skills
from utils import AGENTS_DIR, link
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


def sync_presets(preset_names: list[str], project: Path, tools: set[str]) -> None:
    if len(preset_names) == 1:
        sync_all(AGENTS_DIR / "presets" / preset_names[0], project, tools)
        return

    merged_servers: dict = {}
    for name in preset_names:
        p_dir = AGENTS_DIR / "presets" / name
        mcp = p_dir / "mcp_config.json"
        if mcp.exists():
            merged_servers.update(json.loads(mcp.read_text(encoding="utf-8"))["mcpServers"])

        for sub, dsts in [
            ("skills", {"antigravity": ".gemini/skills", "claude": ".claude/skills", "cursor": ".cursor/skills", "windsurf": ".windsurf/skills", "opencode": ".opencode/skills"}),
            ("agents", {"claude": ".claude/agents", "opencode": ".opencode/agents"}),
            ("prompts", {"claude": ".claude/commands", "cursor": ".cursor/commands", "opencode": ".opencode/commands", "windsurf": ".windsurf/workflows"}),
        ]:
            src_sub = p_dir / sub
            if not src_sub.is_dir():
                continue
            for tool, rel in dsts.items():
                if tool not in tools:
                    continue
                for item in src_sub.iterdir():
                    link(item, project / rel / item.name, skip_existing_dir=True)

    if merged_servers:
        merged_file = project / ".mcp.json"
        merged_file.write_text(json.dumps({"mcpServers": merged_servers}, indent=2) + "\n", encoding="utf-8")
        sync_mcp(merged_file, project, tools)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sync or unsync global config or a local project preset.")
    parser.add_argument("--local", action="store_true", help="Sync ~/.agents/ into the local project.")
    parser.add_argument("--preset", nargs="+", help="One or more preset names inside ~/.agents/presets/ to sync locally.")
    parser.add_argument("--project", type=Path, default=Path.cwd(), help="Target project dir (default: cwd).")
    parser.add_argument("--all", action="store_true", help="Apply to all tools without asking.")
    parser.add_argument("--unsync", action="store_true", help="Remove symlinks created by sync.")
    args = parser.parse_args()

    tools = set(TOOLS) if args.all else pick_tools()
    project = args.project.resolve() if (args.local or args.preset) else None

    if args.unsync:
        unsync_all(project, tools)
    elif args.preset:
        sync_presets(args.preset, project, tools)
    else:
        sync_all(AGENTS_DIR, project, tools)
