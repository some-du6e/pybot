"""Decide which modules to run for a turn. A module lists `keywords` (normalized single words);
it runs when the turn contains one of them, or always when `always = True`. Keeping most
modules keyword-routed is what keeps a reply fast as the bot grows."""

from . import registry

_index = None


def _build():
    always, by_word = [], {}
    for m in registry.modules():
        if getattr(m, "always", False):
            always.append(m)
        for w in getattr(m, "keywords", ()):
            by_word.setdefault(w, []).append(m)
    return always, by_word


def modules_for(turn):
    global _index
    if _index is None:
        _index = _build()
    always, by_word = _index
    picked = {m.name: m for m in always}
    for w in turn.wordset:
        for m in by_word.get(w, ()):
            picked[m.name] = m
    return [picked[k] for k in sorted(picked)]
