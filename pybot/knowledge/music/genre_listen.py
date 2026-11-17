""""I really like jazz. What should I listen to next?": the examples module does not take "what
should I listen to" as a list ask (its pick shape wants a word between "what" and "should"), so
these entries give each genre row's picks to that ask. They are built from the genre rows in
knowledge/lists/ (the row's genre `also` group, `not` list and answers), so a new genre row
answers this shape too. "Something new" or "besides jazz" asks want a change, not more of it."""

from ..lists.music import LISTS as _MUSIC
from ..lists.music_genres import LISTS as _GENRES

_LISTEN = ["what should i listen to", "what to listen to", "what can i listen to", "what could i listen to",
           "listen to next", "something to listen to", "anything to listen to", "what should i put on",
           "something new to listen to", "new to listen to", "good to listen to", "worth listening to",
           "should i listen to", "i should listen to"]
_CHANGE = ["something different", "other than", "besides", "instead of", "branch out", "beyond", "get away from",
           "tired of", "sick of", "bored of", "except"]
# Rows whose genre words sit in `any` rather than an `also` group get their genre group here.
_GROUPS = {"music.rock": ["rock", "rock music", "classic rock", "rock and roll", "rock bands", "hard rock"],
           "music.classical_composers": ["classical", "classical music", "orchestral music", "symphonies"]}
_NOT = {"music.rock": ["climbing", "geolog*", "rock salt", "punk", "indie", "alternative", "metal", "k pop", "kpop"],
        "music.classical_composers": ["classical guitar*", "classical conditioning"]}


# The genre rows of music.py; every row of music_genres.py is a genre row.
_MUSIC_GENRES = frozenset("""music.pop music.hip_hop music.country music.jazz music.electronic music.rnb music.kpop
    music.latin music.indie music.metal music.rock music.classical_composers""".split())


def _entries():
    out = []
    for row in [r for r in _MUSIC if r["id"] in _MUSIC_GENRES] + list(_GENRES):
        rid = row["id"]
        group = _GROUPS.get(rid) or row["also"][0]
        nots = list(row.get("not", [])) + _CHANGE + _NOT.get(rid, [])
        out.append({"id": "music.genre_listen." + rid.split(".", 1)[1], "any": _LISTEN, "also": [group],
                    "not": nots, "ask": "", "answers": list(row["answers"])})
    return out


ENTRIES = _entries()
