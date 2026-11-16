"""Pick the reply the user gets from the modules' candidates.

Highest score wins. Ties go to the module with the higher `priority`, then to the module
name, so the choice never depends on dict or set order."""


def choose(candidates, priorities):
    best = None
    best_key = None
    for c in candidates:
        if not c.text or not c.text.strip():
            continue
        key = (c.score, priorities.get(c.module, 0), c.module)
        if best is None or key > best_key:
            best, best_key = c, key
    return best
