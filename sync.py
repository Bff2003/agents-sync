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
    print("Sincronizar para quais ferramentas? (ex: 1,3 ou Enter para todas)")
    for i, tool in enumerate(TOOLS, 1):
        print(f"  {i}) {tool}")
    raw = input("> ").strip()
    if not raw:
        return set(TOOLS)
    return {TOOLS[int(x) - 1] for x in raw.split(",") if x.strip().isdigit() and 1 <= int(x.strip()) <= len(TOOLS)}


def sync_all(src_dir: Path = AGENTS_DIR, project: Path | None = None, tools: set[str] | None = None) -> None:
    sync_mcp(src_dir / "mcp_config.json", project, tools)
    sync_skills(src_dir / "skills", project, tools)
    sync_agents(src_dir / "agents", project, tools)
    sync_prompts(src_dir / "prompts", project, tools)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sync global config or a local project preset.")
    parser.add_argument("--local", action="store_true", help="Sync ~/.agents/ into the local project.")
    parser.add_argument("--preset", help="Preset name inside ~/.agents/presets/ to sync locally.")
    parser.add_argument("--project", type=Path, default=Path.cwd(), help="Target project dir (default: cwd).")
    parser.add_argument("--all", action="store_true", help="Sync all tools without asking.")
    args = parser.parse_args()

    tools = set(TOOLS) if args.all else pick_tools()

    if args.preset:
        sync_all(AGENTS_DIR / "presets" / args.preset, args.project.resolve(), tools)
    elif args.local:
        sync_all(AGENTS_DIR, args.project.resolve(), tools)
    else:
        sync_all(AGENTS_DIR, None, tools)
