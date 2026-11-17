"""Entertainment knowledge (task #142): what to expect at outings and shows, what to watch, read,
listen to or play for a mood, a person or an age, and how film, TV, games and creators work.

Every entry answers one facet of one subject ("How long is a comedy show?", not "comedy"), so
triggers pair the subject with the facet through `also` groups. Lists of popular titles stay in
pybot/knowledge/lists/entertainment.py; film and show facts (who directed, when, who starred)
belong to a title table, not here."""


def _match_first(turn, table):
    """The text of the first (phrases, text) row with a phrase in the message, else the first row's text.
    Phrases are normalized words; a trailing * matches any ending of the last word."""
    padded = turn.padded
    words = turn.wordset
    for names, text in table:
        for n in names:
            if n.endswith("*"):
                stem = n[:-1]
                if " " in stem:
                    if (" " + stem) in padded:
                        return text
                elif any(w.startswith(stem) for w in words):
                    return text
            elif (" " + n + " ") in padded:
                return text
    return table[0][1]
