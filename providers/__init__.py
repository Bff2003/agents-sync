import importlib
import pkgutil
from pathlib import Path

from providers.base import Provider


def load_providers() -> dict[str, Provider]:
    providers: dict[str, Provider] = {}
    pkg_dir = Path(__file__).parent
    for _, mod_name, _ in pkgutil.iter_modules([str(pkg_dir)]):
        if mod_name == "base":
            continue
        mod = importlib.import_module(f"providers.{mod_name}")
        for obj in vars(mod).values():
            if isinstance(obj, type) and issubclass(obj, Provider) and obj is not Provider and obj.name:
                providers[obj.name] = obj()
    return dict(sorted(providers.items()))


PROVIDERS = load_providers()
