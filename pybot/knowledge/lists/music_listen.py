""""I'm into rock. Who should I listen to?" and "I really like classical. What should I listen to
next?": the rock and classical rows in music.py name the genre in `any` (so a bare "What should
I listen to?" can't reach them through "listen to"), so these rows take that ask and give the
same answers. The other genre rows take "listen to" in their own `any` lists."""

from .music import LISTS as _MUSIC

_ANSWERS = {row["id"]: row["answers"] for row in _MUSIC}

LISTS = [
    {"id": "music.rock_listen",
     "any": ["listen to", "listen to next", "check out"],
     "also": [["rock", "rock music", "classic rock", "rock and roll", "rock bands", "hard rock"]],
     "not": ["climbing", "rock types", "types of rock*", "igneous", "geolog*", "rock salt", "rock collection*",
             "punk", "indie", "alternative", "metal", "k pop", "kpop"],
     "answers": _ANSWERS["music.rock"]},
    {"id": "music.classical_listen",
     "any": ["listen to", "listen to next", "check out"],
     "also": [["classical", "classical music", "orchestral music", "symphonies", "composers"]],
     "not": ["classical guitar*", "classical conditioning", "classical period art", "classical architecture"],
     "answers": _ANSWERS["music.classical_composers"]},
]
