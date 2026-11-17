"""Artists like the one the user names, the commonest way people ask for new music:

    "I love Taylor Swift. Can you recommend similar artists?"
    "I'm looking for bands like Coldplay."
    "Who sounds like Adele?"
    "I've been listening to a lot of Kendrick Lamar. Who else should I check out?"
    "I'm looking for some new music to listen to. I like Billie Eilish and Lana Del Rey."

The reply names five acts fans of that artist usually like, what they share and one concrete
next listen (table: pybot/knowledge/music/artists.py). It needs a similarity cue ("similar",
"bands like X", "who else") or a taste statement plus a request for something new; asks about
the artist's own songs, tickets, tours or life ("her best songs", "Is Drake touring?") are not
this. Names that are also ordinary words (Queen, Drake, Eagles) need a music word as well.
Genre tastes ("I like reggae") are the examples module's lists.
"""

import re

from ..compose.text import pick
from ..core.types import Candidate
from ..knowledge.music.artists import ARTISTS
from ..understanding.normalize import normalize
from . import follow_up

SCORE = 0.78  # a named artist and a similarity ask: over the generic artist lists (0.52 to 0.62) and the
             # trends module's popular-now answer (0.76), which "any more bands like that?" also reaches

_STOP = frozenset("the and of a n".split())
_MUSIC_WORDS = frozenset("""music band bands song songs album albums listen listening artist artists singer singers
    rapper rappers playlist musician musicians group groups track tracks record records genre sound sounds""".split())
_NOUNS = frozenset("""band bands artist artists music singer singers song songs someone somebody something anyone
    anything stuff group groups rapper rappers musician musicians act acts album albums people""".split())

_SIMILAR = re.compile(
    r"(?:^| )(?:similar|sounds? like|sound alike|in the (?:style|vein) of|in the same vein|along the lines of|"
    r"reminds? me of|same (?:vibe|vibes|style|sound|kind of music)|alternatives? to|who else|what else|"
    r"anyone else|anybody else|others like|other (?:artists|bands|singers|rappers|musicians|groups|acts)|"
    r"more (?:artists|bands|singers|rappers|music|songs|stuff) like|more like|fans? of [a-z0-9 ]+ (?:like|love|enjoy)|"
    r"if (?:i|you) (?:like|love|enjoy)|such as|(?:that|this|a similar|the same) (?:sound|style|vibe|feel))(?= |$|\?)")
_TASTE = re.compile(
    r"(?:^| )(?:like|likes|love|loves|enjoy|enjoys|adore|into|fan|fans|obsessed|listening|listen|favorite|favourite|"
    r"dig|loving|grew up)(?= |$)")
_REC = re.compile(
    r"(?:^| )(?:recommend\w*|suggest\w*|new (?:music|artists?|bands?|songs?|singers?|stuff)|something (?:new|different)|"
    r"check out|listen to next|(?:should|could|can|would|might) i (?:listen|try|like|enjoy)|discover\w*|"
    r"more music|playlist|explore|branch out|expand my|broaden|ideas|(?:newer|modern|other|similar) "
    r"(?:bands|artists|singers|rappers|music|acts))(?= |$|\?)")
_SKIP = re.compile(
    r"(?:^| )(?:tickets?|tour|tours|touring|concerts?|live show|lyrics|chords|tabs?|how old|married|net worth|"
    r"birthday|died|death|dead|born|wife|husband|girlfriend|boyfriend|costume|outfit|merch|biography|documentary|"
    r"movie|film|book)(?= |$|\?)")
# Asks about the named artist's own catalogue: "Which of their albums should I start with?"
_THEIR = re.compile(
    r"(?:^| )(?:his|her|their|its) (?:\w+ )?(?:songs?|albums?|music|hits|records?|tracks?|discography|stuff)(?= |$|\?)")
_POSSESSIVE = re.compile(r"'s(?= |$)")

_ASKS = ("Which of their songs do you like most?", "Do you want more in that style, or something a bit different?")

# Per-row words that mean another person or thing of the same name ("Queen Elizabeth").
_NOT = {
    "Queen": {"elizabeth", "latifah", "victoria", "mary", "bee", "bed", "size", "dancing", "king", "royal"},
    "Drake": {"duck", "ducks", "francis", "bell"},
    "Prince": {"william", "harry", "charles", "george", "edward", "andrew", "philip", "royce", "persia", "royal"},
    "the Eagles": {"philadelphia", "football", "nfl", "bird", "birds", "bald", "game"},
    "Oasis": {"desert", "water", "spa"},
    "Nirvana": {"buddhism", "buddhist", "reach", "achieve", "reached"},
    "Madonna": {"painting", "art", "virgin", "child", "statue"},
    "Elvis Presley": {"costello"},
}


def _join(names):
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


class _Artist(object):
    __slots__ = ("name", "similar", "share", "start", "gate", "not_")

    def __init__(self, row):
        self.name = row["name"]
        self.similar = [(s, normalize(s)) for s in row["similar"]]
        self.share = row["for"]
        self.start = row.get("start", "")
        self.gate = bool(row.get("gate"))
        self.not_ = _NOT.get(self.name, frozenset())


_BY_NAME = {}
for _row in ARTISTS:
    _a = _Artist(_row)
    for _n in _row["names"]:
        _BY_NAME[normalize(_n)] = _a
_FIND = re.compile(r"(?:^| )(" + "|".join(sorted(map(re.escape, _BY_NAME), key=len, reverse=True)) + r")(?= |$|\?)")


def _liked_after(text, start):
    """True when the words before the name read "<bands|music|...> like NAME" or "such as NAME"."""
    before = text[:start].split()
    if before[-2:] == ["such", "as"]:
        return True
    return bool(before) and before[-1] == "like" and any(w in _NOUNS for w in before[-5:-1])


class MusicSimilar(object):
    name = "music_similar"
    priority = 3
    keywords = frozenset(w for n in _BY_NAME for w in n.split() if w not in _STOP)

    def find(self, turn):
        """(artist, every name the message mentions) for an ask for more music like an artist, else None."""
        text = _POSSESSIVE.sub("", turn.text)
        found = [(m.start(1), _BY_NAME[m.group(1)]) for m in _FIND.finditer(text)]
        if not found or _SKIP.search(text) or _THEIR.search(text):
            return None
        words = turn.wordset
        for start, artist in found:
            if artist.not_ & words or (artist.gate and not _MUSIC_WORDS & words):
                continue
            if _liked_after(text, start) or _SIMILAR.search(text) or (_TASTE.search(text) and _REC.search(text)):
                return artist, text
            return None
        return None

    def propose(self, turn, ctx):
        hit = self.find(turn)
        if hit is None:
            return []
        artist, text = hit
        padded = " " + text + " "
        named = [s for s, key in artist.similar if " " + key + " " in padded]
        names = [s for s, _ in artist.similar if s not in named][:5]
        if len(names) < 3:
            return []
        lead = pick(ctx.rng, ("If you like %s, try %s %s.", "Since you like %s, check out %s %s."))
        reply = lead % (artist.name, _join(names), artist.share)
        if artist.start and not any(s in artist.start for s in named):  # "Lorde's Melodrama" when they named Lorde
            reply += " " + artist.start
        reply = follow_up.close(turn, ctx, reply, _ASKS)
        return [Candidate(reply, SCORE, self.name, "music_similar." + normalize(artist.name).replace(" ", "_"))]


MODULE = MusicSimilar()
