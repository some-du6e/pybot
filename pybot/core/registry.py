"""Find every module and knowledge file without a central list, so agents never conflict
on a registry file. Any .py file under pybot/modules/ that defines MODULE (one instance) or
MODULES (a list) is a module. Any .py file under pybot/knowledge/ that defines ENTRIES is data
for the knowledge module. Subdirectories are found with or without an __init__.py."""

import gc
import importlib
import os

_cache = {}
_pause = {"depth": 0, "resume": False}


class _Loading(object):
    """Pause the cyclic garbage collector while modules and tables load. Loading builds a
    great many long-lived objects and almost no garbage, so the collector's passes over them
    are wasted work (about 1.1 s of a 4.7 s warm-up, see docs/speed.md). Nested uses share
    one pause. The outermost exit freezes what is loaded, so later collections skip it, and
    turns the collector back on only if it was on when the pause began."""

    def __enter__(self):
        if _pause["depth"] == 0:
            _pause["resume"] = gc.isenabled()
            gc.disable()
        _pause["depth"] += 1
        return self

    def __exit__(self, *exc):
        _pause["depth"] -= 1
        if _pause["depth"] == 0 and _pause["resume"]:
            gc.freeze()
            gc.enable()
        return False


def loading():
    """`with registry.loading():` around code that builds long-lived data (see _Loading)."""
    return _Loading()


def _names(package_name):
    pkg = importlib.import_module(package_name)
    base = os.path.dirname(pkg.__file__)
    names = []
    for root, dirs, files in os.walk(base):
        dirs[:] = sorted(d for d in dirs if not d.startswith((".", "__")))
        rel = os.path.relpath(root, base)
        prefix = package_name if rel == "." else package_name + "." + rel.replace(os.sep, ".")
        for f in sorted(files):
            if f.endswith(".py") and f != "__init__.py":
                names.append(prefix + "." + f[:-3])
    return sorted(names)


def _walk(package_name):
    with loading():
        return [importlib.import_module(name) for name in _names(package_name)]


def data_modules(package_name):
    """Every .py file under a data package (subfolders too), imported, in name order. For
    modules that keep their tables in their own folder, like pybot/glossary/ (TERMS)."""
    return list(_walk(package_name))


def modules():
    if "modules" not in _cache:
        with loading():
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
        with loading():
            entries = []
            for mod in _walk("pybot.knowledge"):
                for e in getattr(mod, "ENTRIES", ()):
                    e = dict(e)
                    e.setdefault("source", mod.__name__)
                    entries.append(e)
            _cache["entries"] = entries
    return _cache["entries"]
