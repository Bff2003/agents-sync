import json
from pathlib import Path

from utils import link


class Provider:
    name: str = ""

    def sync_mcp(self, src: Path, project: Path | None = None) -> None:
        pass

    def sync_skills(self, src: Path, project: Path | None = None) -> None:
        pass

    def sync_agents(self, src: Path, project: Path | None = None) -> None:
        pass

    def sync_prompts(self, src: Path, project: Path | None = None) -> None:
        pass

    def unsync(self, project: Path | None = None) -> None:
        pass

    @staticmethod
    def load_servers(src: Path) -> dict:
        return json.loads(src.read_text(encoding="utf-8"))["mcpServers"]

    @staticmethod
    def link(src: Path, target: Path, skip_existing_dir: bool = False) -> None:
        link(src, target, skip_existing_dir=skip_existing_dir)

    @staticmethod
    def unlink(target: Path) -> None:
        if target.is_symlink():
            target.unlink()
            print(f"Removed: {target}")
