"""Find every module and knowledge file without a central list, so agents never conflict
on a registry file. Anything under pybot/modules/ that defines MODULE (one instance) or
MODULES (a list) is a module. Anything under pybot/knowledge/ that defines ENTRIES is data
for the knowledge module."""

import importlib
import pkgutil

_cache = {}


def _walk(package_name):
    pkg = importlib.import_module(package_name)
    names = []
    for info in pkgutil.walk_packages(pkg.__path__, package_name + "."):
        names.append(info.name)
    for name in sorted(names):
        yield importlib.import_module(name)


def modules():
    if "modules" not in _cache:
        found = []
        for mod in _walk("pybot.modules"):
            if hasattr(mod, "MODULE"):
                found.append(mod.MODULE)
            found.extend(getattr(mod, "MODULES", ()))
        found.sort(key=lambda m: m.name)
        _cache["modules"] = found
    return _cache["modules"]


def knowledge_entries():
    if "entries" not in _cache:
        entries = []
        for mod in _walk("pybot.knowledge"):
            for e in getattr(mod, "ENTRIES", ()):
                e = dict(e)
                e.setdefault("source", mod.__name__)
                entries.append(e)
        _cache["entries"] = entries
    return _cache["entries"]
