from pathlib import Path

from providers.base import Provider


class CursorProvider(Provider):
    name = "cursor"

    def sync_mcp(self, src: Path, project: Path | None = None) -> None:
        if src.exists():
            self.link(src, (project or Path.home()) / ".cursor" / "mcp.json")

    def sync_skills(self, src: Path, project: Path | None = None) -> None:
        if src.is_dir():
            self.link(src, (project or Path.home()) / ".cursor" / "skills", skip_existing_dir=True)

    def sync_prompts(self, src: Path, project: Path | None = None) -> None:
        if src.is_dir():
            self.link(src, (project or Path.home()) / ".cursor" / "commands", skip_existing_dir=True)

    def unsync(self, project: Path | None = None) -> None:
        base = project or Path.home()
        self.unlink(base / ".cursor" / "mcp.json")
        self.unlink(base / ".cursor" / "skills")
        self.unlink(base / ".cursor" / "commands")
