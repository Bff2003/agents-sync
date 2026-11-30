#!/usr/bin/env python3
import json
from pathlib import Path

from utils import AGENTS_DIR, link, parse_sync_args, resolve_source

ALL_TOOLS = {"antigravity", "claude", "vscode", "cursor", "windsurf", "opencode"}


def sync_mcp(
    src: Path = AGENTS_DIR / "mcp_config.json",
    project: Path | None = None,
    tools: set[str] | None = None,
) -> None:
    if not src.exists():
        return
    selected = tools if tools is not None else ALL_TOOLS
    servers = json.loads(src.read_text(encoding="utf-8"))["mcpServers"]

    if project is None:
        if "antigravity" in selected:
            link(src, Path.home() / ".gemini" / "config" / "mcp_config.json")
        if "cursor" in selected:
            link(src, Path.home() / ".cursor" / "mcp.json")
        if "windsurf" in selected:
            link(src, Path.home() / ".codeium" / "windsurf" / "mcp_config.json")
        if "claude" in selected:
            claude_path = Path.home() / ".claude.json"
            claude_data = json.loads(claude_path.read_text(encoding="utf-8")) if claude_path.exists() else {}
            claude_data["mcpServers"] = servers
            claude_path.write_text(json.dumps(claude_data, indent=2) + "\n", encoding="utf-8")
            print(f"Updated: {claude_path}")
        vscode_path = Path.home() / ".config" / "Code" / "User" / "mcp.json"
        opencode_path = Path.home() / ".config" / "opencode" / "opencode.json"
    else:
        if "claude" in selected:
            link(src, project / ".mcp.json")
        if "cursor" in selected:
            link(src, project / ".cursor" / "mcp.json")
        vscode_path = project / ".vscode" / "mcp.json"
        opencode_path = project / "opencode.json"

    if "vscode" in selected:
        vscode_path.parent.mkdir(parents=True, exist_ok=True)
        vscode_path.write_text(json.dumps({"servers": servers}, indent=2) + "\n", encoding="utf-8")
        print(f"Updated: {vscode_path}")

    if "opencode" in selected:
        opencode_path.parent.mkdir(parents=True, exist_ok=True)
        oc_data = json.loads(opencode_path.read_text(encoding="utf-8")) if opencode_path.exists() else {}
        oc_data["mcp"] = {
            name: {
                "type": "local",
                "command": [cfg["command"], *cfg.get("args", [])],
                **({"environment": cfg["env"]} if "env" in cfg else {}),
            }
            for name, cfg in servers.items()
        }
        opencode_path.write_text(json.dumps(oc_data, indent=2) + "\n", encoding="utf-8")
        print(f"Updated: {opencode_path}")


if __name__ == "__main__":
    args = parse_sync_args("Sync mcp_config.json globally or to a local project.")
    src, project = resolve_source(args, "mcp_config.json")
    sync_mcp(src, project)
