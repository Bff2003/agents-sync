# Providers

Each file in `providers/` defines a provider (AI tool) that inherits from `Provider` (`providers/base.py`).

`providers/__init__.py` automatically discovers all subclasses in this folder — no manual registration required.

## How to add a new provider

1. Create a file `providers/<name>.py` (e.g. `providers/codex.py`).
2. Subclass `Provider`, set `name = "<name>"`, and implement only the methods the tool supports:

```python
from pathlib import Path
from providers.base import Provider


class CodexProvider(Provider):
    name = "codex"

    def sync_mcp(self, src: Path, project: Path | None = None) -> None:
        # Sync mcp_config.json (global when project is None, or local to project)
        pass

    def sync_skills(self, src: Path, project: Path | None = None) -> None:
        if src.is_dir():
            target = (project / ".codex" / "skills") if project else (Path.home() / ".codex" / "skills")
            self.link(src, target, skip_existing_dir=True)

    def unsync(self, project: Path | None = None) -> None:
        target = (project / ".codex" / "skills") if project else (Path.home() / ".codex" / "skills")
        self.unlink(target)
```

3. When running `python3 ~/.agents/sync.py`, the new provider automatically appears in the interactive menu and supports `--all`, `--local`, `--preset`, and `--unsync`.

## Base class methods (`Provider`)

- `sync_mcp(src, project=None)`
- `sync_skills(src, project=None)`
- `sync_agents(src, project=None)`
- `sync_prompts(src, project=None)`
- `unsync(project=None)`

Included helpers: `self.load_servers(src)`, `self.link(src, target, skip_existing_dir=False)`, `self.unlink(target)`.
