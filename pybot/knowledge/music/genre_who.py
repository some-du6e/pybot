""""Who are some good country singers?", "Who are the best jazz musicians of all time?": a people
ask about a genre. Turn.qtype calls these fact asks, and the examples module takes only "what" and
"which" fact asks as lists, so these entries give each genre row's picks to the who-shape. They are
built from the same genre rows as genre_listen.py, so a new genre row answers this shape too.
Opera's row lists operas, so opera singers get their own entry, and "Who are some famous
musicians?" with no genre gets the famous-musicians row. Chart, sales and streaming records
("Who is the best-selling country artist?") belong to the records module."""

from ..lists.music import LISTS as _MUSIC
from ..lists.music_genres import GENRE_WORDS, LISTS as _GENRES
from .genre_listen import _CHANGE, _GROUPS, _MUSIC_GENRES, _NOT

_WHO = ["who are some", "who are a few", "who are the best", "who are the greatest", "who are the top",
        "who are the most", "who are the biggest", "who are the main", "who are the famous", "who are good",
        "who are famous", "who are popular", "who are the big names", "who are the well known",
        "who are some well known", "who were some", "who were the best", "who were the biggest",
        "who were the greatest", "who were the most", "who were the main", "who is a good", "who is a great",
        "who is a famous", "who is the best", "who is the greatest", "who is the most", "who is the biggest",
        "who is considered the", "who are considered the", "who are your favorite", "who are your favourite",
        "who is your favorite", "who is your favourite"]
_PEOPLE = ["singer*", "musician*", "artist*", "band", "bands", "rapper*", "group", "groups", "player", "players",
           "composer*", "dj", "djs", "producer*", "vocalist*", "guitarist*", "pianist*", "saxophonist*",
           "trumpeter*", "drummer*", "bassist*", "star", "stars", "acts", "names", "legend*", "icons", "performer*",
           "songwriter*", "idols", "divas", "crooner*", "mcs", "fiddler*", "greats"]
# Records and charts belong to the records module. Asks about now ("right now", "lately") are left
# in: trends answers those at a higher score, and the words often sit in the context instead.
_ELSEWHERE = ["selling", "sold", "sales", "streamed", "streams", "most played", "richest", "highest paid",
              "grammy*", "award*", "number one", "no 1", "billboard", "chart*", "alive", "newest", "latest",
              "upcoming", "underrated", "local", "near me", "hire", "hiring", "to book", "booking"]
_SKIP = frozenset(["music.opera"])
# People nouns that name the genre on their own: "Who are the best DJs in the world?"
_PEOPLE_GENRE = {"music.electronic": ["dj", "djs"]}


def _entries():
    out = []
    for row in [r for r in _MUSIC if r["id"] in _MUSIC_GENRES] + list(_GENRES):
        rid = row["id"]
        if rid in _SKIP:
            continue
        group = list(_GROUPS.get(rid) or row["also"][0]) + _PEOPLE_GENRE.get(rid, [])
        nots = list(row.get("not", [])) + _CHANGE + _NOT.get(rid, []) + _ELSEWHERE
        out.append({"id": "music.genre_who." + rid.split(".", 1)[1], "any": _WHO, "also": [group, _PEOPLE],
                    "not": nots, "ask": "", "answers": list(row["answers"])})
    famous = [r for r in _MUSIC if r["id"] == "music.famous_musicians"][0]
    out.append({"id": "music.genre_who.famous_musicians", "any": _WHO,
                "also": [["musician*", "singer*", "band", "bands", "artist*", "rock stars", "pop stars",
                          "performers", "legends", "icons"], famous["also"][0]],
                "not": list(famous["not"]) + _ELSEWHERE + GENRE_WORDS + ["opera", "classical", "composer*"],
                "ask": "", "answers": list(famous["answers"])})
    return out


ENTRIES = _entries() + [
    {"id": "music.genre_who.opera_singers",
     "any": _WHO + ["famous opera singer*", "great opera singer*", "best opera singer*", "opera stars",
                    "opera singers to listen to", "opera singers i should"],
     "also": [["opera", "operas", "operatic", "soprano*", "tenor*", "baritone*", "mezzo*"],
              ["singer*", "stars", "voices", "soprano*", "tenor*", "baritone*", "mezzo*", "divas", "names",
               "legends", "greats"]],
     "not": _ELSEWHERE,
     "ask": "",
     "answers": ["The most famous opera singers include tenors Luciano Pavarotti, Placido Domingo and Enrico "
                 "Caruso, sopranos Maria Callas, Joan Sutherland and Renee Fleming, and today's stars Anna "
                 "Netrebko and Jonas Kaufmann. Pavarotti singing Nessun dorma is the classic first listen."]},
]
