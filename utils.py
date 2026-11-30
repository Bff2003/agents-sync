import argparse
from pathlib import Path

AGENTS_DIR = Path.home() / ".agents"


def link(src: Path, target: Path, skip_existing_dir: bool = False) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_symlink() or target.is_file():
        target.unlink()
    elif skip_existing_dir and target.is_dir():
        print(f"Skipped (existing dir): {target}")
        return
    target.symlink_to(src)
    print(f"Linked: {target} -> {src}")


def link_targets(src: Path, mapping: dict[str, Path], selected: set[str]) -> None:
    for tool, target in mapping.items():
        if tool in selected:
            link(src, target, skip_existing_dir=True)


def parse_sync_args(description: str) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--local", action="store_true")
    parser.add_argument("--preset")
    parser.add_argument("--project", type=Path, default=Path.cwd())
    return parser.parse_args()


def resolve_source(args: argparse.Namespace, subpath: str) -> tuple[Path, Path | None]:
    if args.preset:
        return AGENTS_DIR / "presets" / args.preset / subpath, args.project.resolve()
    if args.local:
        return AGENTS_DIR / subpath, args.project.resolve()
    return AGENTS_DIR / subpath, None
