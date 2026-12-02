import json
from pathlib import Path

from providers.base import Provider


class OpenCodeProvider(Provider):
    name = "opencode"

    def sync_mcp(self, src: Path, project: Path | None = None) -> None:
        if not src.exists():
            return
        target = (project / "opencode.json") if project else (Path.home() / ".config" / "opencode" / "opencode.json")
        target.parent.mkdir(parents=True, exist_ok=True)
        data = json.loads(target.read_text(encoding="utf-8")) if target.exists() else {}
        data["mcp"] = {
            name: {
                "type": "local",
                "command": [cfg["command"], *cfg.get("args", [])],
                **({"environment": cfg["env"]} if "env" in cfg else {}),
            }
            for name, cfg in self.load_servers(src).items()
        }
        target.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print(f"Updated: {target}")

    def sync_skills(self, src: Path, project: Path | None = None) -> None:
        if src.is_dir():
            target = (project / ".opencode" / "skills") if project else (Path.home() / ".config" / "opencode" / "skills")
            self.link(src, target, skip_existing_dir=True)

    def sync_agents(self, src: Path, project: Path | None = None) -> None:
        if src.is_dir():
            target = (project / ".opencode" / "agents") if project else (Path.home() / ".config" / "opencode" / "agents")
            self.link(src, target, skip_existing_dir=True)

    def sync_prompts(self, src: Path, project: Path | None = None) -> None:
        if src.is_dir():
            target = (project / ".opencode" / "commands") if project else (Path.home() / ".config" / "opencode" / "commands")
            self.link(src, target, skip_existing_dir=True)

    def unsync(self, project: Path | None = None) -> None:
        base = (project / ".opencode") if project else (Path.home() / ".config" / "opencode")
        self.unlink(base / "skills")
        self.unlink(base / "agents")
        self.unlink(base / "commands")
