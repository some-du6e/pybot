"""Phrasing helpers shared by modules."""


def pick(rng, options):
    """Choose one wording with the conversation's seeded rng (never the global random)."""
    if isinstance(options, str):
        return options
    return options[rng.randrange(len(options))]


def cap(s):
    """Capitalize the first letter, leave the rest alone."""
    return s[:1].upper() + s[1:] if s else s


def join(*parts):
    """Join sentence fragments with single spaces, skipping empty ones."""
    return " ".join(p.strip() for p in parts if p and p.strip())


def trim(s, limit):
    """Cut at the last sentence end before `limit` characters."""
    if len(s) <= limit:
        return s
    cut = s[:limit]
    for mark in (". ", "! ", "? "):
        i = cut.rfind(mark)
        if i > limit // 2:
            return cut[:i + 1]
    return cut.rstrip() + "..."

# trivial refactor marker
