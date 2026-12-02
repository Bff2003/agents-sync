from pathlib import Path

from providers.base import Provider


class WindsurfProvider(Provider):
    name = "windsurf"

    def sync_mcp(self, src: Path, project: Path | None = None) -> None:
        if project is None and src.exists():
            self.link(src, Path.home() / ".codeium" / "windsurf" / "mcp_config.json")

    def sync_skills(self, src: Path, project: Path | None = None) -> None:
        if not src.is_dir():
            return
        target = (project / ".windsurf" / "skills") if project else (Path.home() / ".codeium" / "windsurf" / "skills")
        self.link(src, target, skip_existing_dir=True)

    def sync_prompts(self, src: Path, project: Path | None = None) -> None:
        if not src.is_dir():
            return
        target = (project / ".windsurf" / "workflows") if project else (Path.home() / ".codeium" / "windsurf" / "global_workflows")
        self.link(src, target, skip_existing_dir=True)

    def unsync(self, project: Path | None = None) -> None:
        if project is None:
            base = Path.home() / ".codeium" / "windsurf"
            self.unlink(base / "mcp_config.json")
            self.unlink(base / "skills")
            self.unlink(base / "global_workflows")
        else:
            self.unlink(project / ".windsurf" / "skills")
            self.unlink(project / ".windsurf" / "workflows")
