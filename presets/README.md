# Presets

Each subfolder in `presets/` represents a project-specific preset (e.g., `presets/backend/`):

```text
presets/
  <preset-name>/
    mcp_config.json   (optional)
    skills/           (optional)
    agents/           (optional)
    prompts/          (optional)
```

To apply a preset locally in a project folder:

```bash
cd /path/to/project
python3 ~/.agents/sync.py --preset <preset-name>
```
