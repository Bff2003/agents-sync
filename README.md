# Agents-Sync

Centralized configuration for **MCPs**, **Skills**, and **Agents** with synchronization via simple Python scripts (`sync.py`).

## Structure

- `mcp_config.json` — MCP servers (`mcpServers`)
- `skills/` — Reusable skills
- `agents/` — Agent profiles/prompts
- `prompts/` — Reusable prompts/commands
- `presets/<name>/` — Project-type-specific presets (`mcp_config.json`, `skills/`, `agents/`, `prompts/`)
- `sync.py` — Syncs everything (`sync_mcp.py`, `sync_skills.py`, `sync_agents.py`, `sync_prompts.py`)

## How to use

### 1. Global Sync
Applies the configuration from `~/.agents/` globally for **Antigravity/Gemini**, **Claude Code**, **VS Code**, **Cursor**, **Windsurf**, and **OpenCode**:

```bash
python3 ~/.agents/sync.py
```

### 2. Local Sync (in a project)
Open the terminal in the project folder (e.g., VS Code integrated terminal) and run:

```bash
# Uses the base configuration from ~/.agents/
python3 ~/.agents/sync.py --local

# Or uses a specific preset from ~/.agents/presets/<name>/
python3 ~/.agents/sync.py --preset <name>
```

This creates at the project root:
- `.vscode/mcp.json`, `.mcp.json`, `.cursor/mcp.json`, `opencode.json`
- `.gemini/skills`, `.claude/skills`, `.cursor/skills`, `.windsurf/skills`, `.opencode/skills`
- `.claude/agents`, `.opencode/agents`

*(You can also pass `--project /path/to/project` instead of running `cd`.)*

### 3. Individual scripts
Each part can be synced separately (supports `--local`, `--preset <name>`, and `--project <dir>`):

```bash
python3 ~/.agents/sync_mcp.py
python3 ~/.agents/sync_skills.py
python3 ~/.agents/sync_agents.py
python3 ~/.agents/sync_prompts.py
```

## Tip for `.gitignore` (local projects)
If you don't want to track the generated files in the project's Git repository:

```gitignore
.mcp.json
.vscode/mcp.json
.claude/
.gemini/
.cursor/
.windsurf/
.opencode/
opencode.json
```
