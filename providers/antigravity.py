from pathlib import Path

from providers.base import Provider


class AntigravityProvider(Provider):
    name = "antigravity"

    def sync_mcp(self, src: Path, project: Path | None = None) -> None:
        if project is None and src.exists():
            self.link(src, Path.home() / ".gemini" / "config" / "mcp_config.json")

    def sync_skills(self, src: Path, project: Path | None = None) -> None:
        if not src.is_dir():
            return
        target = (project / ".gemini" / "skills") if project else (Path.home() / ".gemini" / "config" / "skills")
        self.link(src, target, skip_existing_dir=True)

    def unsync(self, project: Path | None = None) -> None:
        if project is None:
            self.unlink(Path.home() / ".gemini" / "config" / "mcp_config.json")
            self.unlink(Path.home() / ".gemini" / "config" / "skills")
        else:
            self.unlink(project / ".gemini" / "skills")
