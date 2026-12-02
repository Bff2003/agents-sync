import json
from pathlib import Path

from providers.base import Provider


class ClaudeProvider(Provider):
    name = "claude"

    def sync_mcp(self, src: Path, project: Path | None = None) -> None:
        if not src.exists():
            return
        if project is not None:
            self.link(src, project / ".mcp.json")
            return
        claude_path = Path.home() / ".claude.json"
        data = json.loads(claude_path.read_text(encoding="utf-8")) if claude_path.exists() else {}
        data["mcpServers"] = self.load_servers(src)
        claude_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print(f"Updated: {claude_path}")

    def sync_skills(self, src: Path, project: Path | None = None) -> None:
        if src.is_dir():
            self.link(src, (project or Path.home()) / ".claude" / "skills", skip_existing_dir=True)

    def sync_agents(self, src: Path, project: Path | None = None) -> None:
        if src.is_dir():
            self.link(src, (project or Path.home()) / ".claude" / "agents", skip_existing_dir=True)

    def sync_prompts(self, src: Path, project: Path | None = None) -> None:
        if src.is_dir():
            self.link(src, (project or Path.home()) / ".claude" / "commands", skip_existing_dir=True)

    def unsync(self, project: Path | None = None) -> None:
        base = project or Path.home()
        if project is not None:
            self.unlink(project / ".mcp.json")
        self.unlink(base / ".claude" / "skills")
        self.unlink(base / ".claude" / "agents")
        self.unlink(base / ".claude" / "commands")
