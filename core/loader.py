"""Plugin loader for payload templates.

Walks the `payloads` package, imports every module under it, and
collects every concrete subclass of `payloads.base.Payload`. This is
the single seam for adding new payloads:

    1. Drop a `.py` file under `payloads/<os>/`.
    2. Define a class that subclasses `payloads.base.Payload` and sets
       at minimum `name`, `os`, `category`, `description`, `template`.
    3. Re-run getshell.py - the loader picks it up automatically.

A broken plugin must NEVER break the tool. Import errors are reported
to stderr but the loader continues with the rest of the catalogue.
"""

import importlib
import inspect
import pkgutil

import payloads
from payloads.base import Payload


def discover_payloads():
    """Return a dict mapping `payload.name` -> Payload subclass instance.

    Each module under `payloads/` is imported once. Any class that
    subclasses `Payload` (other than `Payload` itself) is instantiated
    and indexed by its `.name` attribute. Duplicate names log a warning
    and the first registration wins.
    """
    found = {}

    # `payloads.__path__` is provided by Python because payloads/ has
    # an __init__.py. walk_packages yields every module recursively.
    for module_info in pkgutil.walk_packages(payloads.__path__, prefix="payloads."):
        if module_info.ispkg:
            # Skip subpackages themselves; their modules will be visited.
            continue
        if module_info.name == "payloads.base":
            # The base class lives in this module; nothing to register.
            continue

        try:
            module = importlib.import_module(module_info.name)
        except Exception as exc:  # noqa: BLE001 - keep loading on plugin error
            # A broken plugin must not break the rest of the tool.
            print(f"[loader] Failed to import {module_info.name}: {exc}")
            continue

        for _, cls in inspect.getmembers(module, inspect.isclass):
            if cls is Payload:
                continue
            if not issubclass(cls, Payload):
                continue
            # Only register classes DEFINED in this module. Classes
            # imported from elsewhere (e.g. `from payloads.base import
            # Payload`) would otherwise be re-registered everywhere.
            if cls.__module__ != module.__name__:
                continue
            if not getattr(cls, "name", ""):
                print(f"[loader] {module_info.name}.{cls.__name__} has no `name`; skipped.")
                continue

            instance = cls()
            if instance.name in found:
                print(
                    f"[loader] Duplicate payload name '{instance.name}' "
                    f"in {module_info.name}; keeping first."
                )
                continue
            found[instance.name] = instance

    return found
