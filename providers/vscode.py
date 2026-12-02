import json
from pathlib import Path

from providers.base import Provider


class VSCodeProvider(Provider):
    name = "vscode"

    def sync_mcp(self, src: Path, project: Path | None = None) -> None:
        if not src.exists():
            return
        target = (project / ".vscode" / "mcp.json") if project else (Path.home() / ".config" / "Code" / "User" / "mcp.json")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps({"servers": self.load_servers(src)}, indent=2) + "\n", encoding="utf-8")
        print(f"Updated: {target}")
