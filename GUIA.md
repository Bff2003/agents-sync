# Complete Guide — `~/.agents`

Simple Python system (zero dependencies) to manage and sync **MCPs**, **Skills**, **Agents**, and **Prompts** across **Antigravity/Gemini**, **Claude Code**, **VS Code**, **Cursor**, **Windsurf**, and **OpenCode**.

---

## 1. Folder Structure

```text
~/.agents/
├── mcp_config.json    # MCP servers (mcpServers)
├── skills/            # Reusable skills (SKILL.md)
├── agents/            # Agent profiles
├── prompts/           # Reusable prompts / commands
├── presets/           # Project-type-specific presets
│   └── <name>/        # (mcp_config.json, skills/, agents/, prompts/)
├── sync.py            # Main script (runs everything + interactive menu)
├── sync_mcp.py        # MCPs only
├── sync_skills.py     # Skills only
├── sync_agents.py     # Agents only
├── sync_prompts.py    # Prompts only
└── utils.py           # Shared utilities
```

---

## 2. Global Sync

Applies the configuration from `~/.agents/` globally for your user:

```bash
python3 ~/.agents/sync.py
```

The script interactively asks which tools you want to sync to:
- Type the numbers separated by commas (e.g., `1,3,6`)
- Or press **Enter** to sync all
- To skip the prompt (e.g., in a shortcut/script), use `--all`:
  ```bash
  python3 ~/.agents/sync.py --all
  ```

---

## 3. Local Sync (in a project)

Open the terminal in the project folder (e.g., VS Code integrated terminal) and choose:

- **Use the base configuration (`~/.agents/`):**
  ```bash
  python3 ~/.agents/sync.py --local
  ```

- **Use a preset (`~/.agents/presets/<name>/`):**
  ```bash
  python3 ~/.agents/sync.py --preset <name>
  ```

*(If you are not inside the project folder, pass `--project /path/to/project`.)*

---

## 4. Unsync (remove symlinks)

Removes only the symlinks created by `sync.py` (never deletes real folders):

```bash
# Global unsync
python3 ~/.agents/sync.py --unsync

# Local unsync (in a project)
python3 ~/.agents/sync.py --local --unsync
```

---

## 5. Individual scripts

Each script can be run standalone and accepts `--local`, `--preset <name>`, and `--project <dir>`:

```bash
python3 ~/.agents/sync_mcp.py
python3 ~/.agents/sync_skills.py
python3 ~/.agents/sync_agents.py
python3 ~/.agents/sync_prompts.py
```

---

## 6. Git tip for projects

If you don't want to push the synced files to the project repository, add them to `.gitignore`:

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
