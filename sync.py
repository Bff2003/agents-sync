#!/usr/bin/env python3
import argparse
import json
from pathlib import Path

from providers import PROVIDERS
from utils import AGENTS_DIR


def pick_tools() -> list[str]:
    names = list(PROVIDERS.keys())
    print("Para quais ferramentas? (ex: 1,3 ou Enter para todas)")
    for i, name in enumerate(names, 1):
        print(f"  {i}) {name}")
    raw = input("> ").strip()
    if not raw:
        return names
    return [names[int(x) - 1] for x in raw.split(",") if x.strip().isdigit() and 1 <= int(x.strip()) <= len(names)]


def sync_all(src_dir: Path, project: Path | None, selected: list[str]) -> None:
    for name in selected:
        p = PROVIDERS[name]
        p.sync_mcp(src_dir / "mcp_config.json", project)
        p.sync_skills(src_dir / "skills", project)
        p.sync_agents(src_dir / "agents", project)
        p.sync_prompts(src_dir / "prompts", project)


def sync_presets(preset_names: list[str], project: Path, selected: list[str]) -> None:
    if len(preset_names) == 1:
        sync_all(AGENTS_DIR / "presets" / preset_names[0], project, selected)
        return

    merged_servers: dict = {}
    for preset in preset_names:
        p_dir = AGENTS_DIR / "presets" / preset
        mcp = p_dir / "mcp_config.json"
        if mcp.exists():
            merged_servers.update(json.loads(mcp.read_text(encoding="utf-8"))["mcpServers"])
        for name in selected:
            p = PROVIDERS[name]
            p.sync_skills(p_dir / "skills", project)
            p.sync_agents(p_dir / "agents", project)
            p.sync_prompts(p_dir / "prompts", project)

    if merged_servers:
        merged_file = project / ".mcp.json"
        merged_file.write_text(json.dumps({"mcpServers": merged_servers}, indent=2) + "\n", encoding="utf-8")
        for name in selected:
            PROVIDERS[name].sync_mcp(merged_file, project)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sync or unsync global config or local project presets.")
    parser.add_argument("--local", action="store_true", help="Sync ~/.agents/ into the local project.")
    parser.add_argument("--preset", nargs="+", help="One or more preset names inside ~/.agents/presets/.")
    parser.add_argument("--project", type=Path, default=Path.cwd(), help="Target project dir (default: cwd).")
    parser.add_argument("--all", action="store_true", help="Apply to all providers without asking.")
    parser.add_argument("--unsync", action="store_true", help="Remove symlinks created by sync.")
    args = parser.parse_args()

    selected = list(PROVIDERS.keys()) if args.all else pick_tools()
    project = args.project.resolve() if (args.local or args.preset) else None

    if args.unsync:
        for name in selected:
            PROVIDERS[name].unsync(project)
    elif args.preset:
        sync_presets(args.preset, project, selected)
    else:
        sync_all(AGENTS_DIR, project, selected)
