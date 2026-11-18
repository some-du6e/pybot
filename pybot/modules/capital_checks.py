"""Capital questions that pybot/modules/capitals.py leaves alone (task #850), the way people ask them
with some context in front:

    "My son thinks Sydney is the capital of Australia. Is he right?"    -> no, Canberra (capitals' yes/no)
    "The capital of Brazil is Rio, right?" / "...the capital of Canada. Is it Toronto?" / "Is it Toronto
        or Ottawa?"                                                      -> the same check
    "Why is Canberra the capital and not Sydney?" / "How did Ottawa become the capital?" / "Why isn't
        Istanbul the capital of Turkey?"                                 -> why, from capital_reasons.py
    "Why?" / "Why not Sydney?" / "How come?" right after a capital answer -> why, for that country
    "Is the capital always the biggest city?"                            -> no, with examples

Countries come from capitals.py (names, aliases and capitals) and capital_reasons.CITIES (the rival or
old capitals people expect). A why ask about a place with no reason row (a US state's capital) gets
nothing, and so does one naming two countries, so the other modules answer it as before.
"""

import re

from ..core.types import Candidate
from ..knowledge.geography import capital_reasons as data
from ..understanding.normalize import normalize
from . import capitals

CHECK = 0.91    # just under capitals' own yes/no (0.92): when it fires, its answer stands
WHY = 0.88
GENERAL = 0.86
FOLLOW = 0.9

_CAP = r"(?:capital|capitol)(?: city)?"
_CLAIM = re.compile(r" (?:is|was) (?:really |actually |still |definitely )?(?:the )?" + _CAP + r" of ")
_OF = re.compile(r"(?:^| )" + _CAP + r" of ")
# "Is it Toronto?", "Is it Toronto or Ottawa?", "I said Toronto."
_GUESS = re.compile(r"(?:^| )(?:is it|is that|was it|would it be|could it be|it is|the answer is|i think it is|"
                    r"i said|i guessed|i put|we said|he said|she said|he thinks|she thinks|they said) "
                    r"(?P<c>[a-z' ]+?)(?: or (?P<d>[a-z' ]+?))?(?: right| correct| though)?$")
_CUE = re.compile(r"(?:^| )(?:right|correct|true|wrong|accurate|really|is not it|is that so|am i right|yes or no"
                  r"|thinks|think|thought|says|said|told|claims|claimed|believes|believed|insists|insisted"
                  r"|swears|swore|argues|argued|convinced|heard|read)(?= |$)")
_WHY = re.compile(r"(?:^| )(?:why|how come|reasons? (?:why|for)|what (?:is|was) the reason|how did .{1,40} become"
                  r"|how was .{1,40} (?:chosen|picked)|who (?:chose|picked|decided))(?= |$)")
_ALWAYS = re.compile(r"(?:^| )(?:(?:is|are) (?:the |a )?capitals? (?:city |cities )?|capitals? (?:city |cities )?"
                     r"(?:are |is )?)(?:always|usually|normally|typically|necessarily|generally|mostly) (?:the )?"
                     r"(?:biggest|largest|most populous|most populated|main)"
                     r"|(?:biggest|largest) cit(?:y|ies) (?:is |are )?(?:always|usually|normally|typically) "
                     r"(?:the )?capital")
# Bare follow-ups right after a capital answer: "Why?", "Why not Sydney?", "How come?", "Why there?"
_LEAD = r"^(?:(?:ok|okay|oh|hmm|wait|really|interesting|huh|so|and|but|cool|wow|hm)(?: |$))*"
_FOLLOW = re.compile(_LEAD + r"(?:why|how come|why is that|why so|why there|why that city|why that one"
                     r"|why not (?P<c>[a-z' ]+?)|why is not it (?P<c2>[a-z' ]+?)|why is it not (?P<c3>[a-z' ]+?)"
                     r"|why did they (?:choose|pick) (?:it|that|that city|there|that one)"
                     r"|why was (?:it|that|that city) (?:chosen|picked)|what is the reason|how did (?:that|it) happen"
                     r"|why is (?:it|that) the capital|how did (?:it|that) become the capital)(?: then| though)?$")
# Words that end the city name a claim puts before "is the capital of".
_STOP = frozenset("""
    a an and answer argued argues assume assumed always aunt because believe believed believes bet book boss
    brother but class claimed claims convinced cousin coworker dad daughter definitely everyone friend grandma
    grandpa guess guessed he heard her him his homework husband i if insisted insists is it kid kids knew know
    me mom my nobody not now online or our partner people put quiz read really said saying say says she
    since sister so somebody someone somewhere son still student students sure swears swore teacher test that
    the their them then they think thinks this thought today told tells test uncle us was we whether wife
    wrote yesterday you your actually keeps what which who whose where how when why city town country nation
    state place one
""".split())


_KNOWN = set()


def _known():
    """Normalized city names a guess may be: every capital, the cities in capital_reasons.CITIES and the
    largest cities the capitals table notes name ("Toronto is the largest city")."""
    if not _KNOWN:
        capitals._load()
        names = set(capitals._BY_CAPITAL) | set(data.CITIES)
        for rows in capitals._BY_CAPITAL.values():
            for _, _, note in rows:
                for m in re.finditer(r"([A-Z][\w.' -]+?) is (?:the |its )?(?:largest|biggest)", note or ""):
                    names.add(normalize(m.group(1)))
        _KNOWN.update(n for n in names if n)
    return _KNOWN


def _clean(text):
    return " ".join(normalize(text).replace("?", " ").replace("!", " ").replace(".", " ").split())


def _row_at(words):
    """The one capitals row named by the longest run of words at the start, and how many words it used."""
    capitals._load()
    for n in range(min(capitals._MAXN, len(words)), 0, -1):
        row = capitals._BY_NAME.get(" ".join(words[:n]))
        if row:
            return row, n
    return None, 0


def _city_before(words):
    """The city a claim names just before "is the capital of": at most three words, stopping at a word that
    is not part of a name ("my son thinks sydney" -> "sydney")."""
    out = []
    for w in reversed(words):
        if w in _STOP or not w.isalpha() and "'" not in w:
            break
        out.insert(0, w)
        if len(out) == 3:
            break
    return " ".join(out)


def _verdict(city, row, alt=None):
    """Capitals' yes/no answer for "is <city> the capital of <row>"; for an either-or guess, the capital."""
    display, capital, note = row
    if alt:
        key = normalize(capital)
        if any(k and (key == k or key.startswith(k + " ") or key.endswith(" " + k)) for k in (city, alt)):
            text = "It's %s." % capital
            return text + (" " + note if note else "")
    c = capitals.MODULE._answer("is %s the capital of %s" % (city, normalize(display)))
    return c.text if c else ""


def _check(t, question):
    """The yes/no answer when the message states or guesses a capital, else ""."""
    cued = bool(_CUE.search(t)) or question
    for m in _CLAIM.finditer(t):
        city = _city_before(t[:m.start()].split())
        row, n = _row_at(t[m.end():].split())
        # "I know Paris is the capital of France, but what's Germany's?" asks about the later one.
        later = _OF.search(t, m.end()) or "capital" in t[m.end():].split()[n:]
        if city in _known() and row and cued and not later:
            return _verdict(city, row)
    m = _OF.search(t)
    if not m:
        return ""
    rest = t[m.end():].split()
    row, n = _row_at(rest)
    if not row:
        return ""
    tail = rest[n:]
    # "the capital of Brazil is Rio, right?"
    if tail[:1] in (["is"], ["was"]) and len(tail) > 1:
        city = []
        for w in tail[1:]:
            if w in _STOP or w in ("right", "correct", "true", "or", "yes", "no", "too", "also"):
                break
            city.append(w)
        if " ".join(city) in _known() and (cued or question):
            return _verdict(" ".join(city), row)
    # "...the capital of Canada. Is it Toronto?"
    g = _GUESS.search(" ".join(tail))
    if g and g.group("c") in _known() and (not g.group("d") or g.group("d") in _known()):
        return _verdict(g.group("c"), row, g.group("d"))
    return ""


def _countries(t):
    """The countries a message names: by name, by capital and by the cities people expect to be capitals.
    None when it names a place that has no reason row (a state, a city with no story here)."""
    capitals._load()
    words = t.split()
    found, i = [], 0
    while i < len(words):
        hit = None
        for n in range(min(4, len(words) - i), 0, -1):
            key = " ".join(words[i:i + n])
            name = None
            if key in data.CITIES:
                name = data.CITIES[key]
            elif key in capitals._BY_CAPITAL:
                rows = capitals._BY_CAPITAL[key]
                name = rows[0][0] if len(rows) == 1 else None
            elif key in capitals._BY_NAME and n > 1 or key in capitals._BY_NAME and key not in _SHORT:
                name = capitals._BY_NAME[key][0]
            if name:
                hit = (n, name)
                break
        if hit:
            if hit[1] not in data.REASONS:
                return None
            if hit[1] not in found:
                found.append(hit[1])
            i += hit[0]
        else:
            i += 1
    return found


# One-word place aliases that are common words too ("us", "uk" stay: they mean the country here).
_SHORT = frozenset(("us", "uk", "chad", "georgia", "jordan", "turkey", "china", "guinea", "niger", "mali", "oman", "peru",
                    "cuba", "fiji", "iran", "iraq", "laos", "togo", "nepal", "japan"))


def _why(t):
    if "capital" not in t and "capitol" not in t:
        return ""
    if not _WHY.search(t):
        return ""
    found = _countries(t)
    if found is None:
        return ""
    if not found:
        # "turkey", "japan", "china" are skipped above as bare words; a why ask about capitals that names
        # one of them still means the country.
        found = [capitals._BY_NAME[w][0] for w in t.split() if w in _SHORT and w in capitals._BY_NAME]
        found = [f for f in found if f in data.REASONS]
    if len(set(found)) != 1:
        return ""
    return data.REASONS[found[0]]


def _last_country(history):
    """The country of the capital answer just given, from the last reply or the last user message."""
    user, reply = history[-1]
    for text in (reply or "", user or ""):
        t = _clean(text)
        for m in _OF.finditer(t):
            row, n = _row_at(t[m.end():].split())
            if row:
                return row[0]
        m = re.search(r"(?:^| )(?P<c>[a-z' ]+?) is (?:the )?" + _CAP + r"(?: |$)", t)
        if m:
            found = _countries(m.group("c"))
            if found and len(found) == 1:
                return found[0]
    return None


class CapitalChecks(object):
    name = "capital_checks"
    keywords = ("capital", "capitals", "capitol", "why", "come", "reason")
    priority = 0

    def warm(self):
        _known()

    def propose(self, turn, ctx):
        t = _clean(turn.raw)
        if not t:
            return []
        if ctx.history and _FOLLOW.search(t):
            country = _last_country(ctx.history)
            if country in data.REASONS and "capital" in _clean(" ".join(ctx.history[-1])):
                return [Candidate(data.REASONS[country], FOLLOW, self.name, "capital_checks.why_follow")]
        if "capital" not in t and "capitol" not in t:
            return []
        if _ALWAYS.search(t):
            return [Candidate(data.NOT_ALWAYS_BIGGEST, GENERAL, self.name, "capital_checks.not_always")]
        why = _why(t)
        if why:
            return [Candidate(why, WHY, self.name, "capital_checks.why")]
        text = _check(t, bool(turn.question))
        if text:
            return [Candidate(text, CHECK, self.name, "capital_checks.check")]
        return []


MODULE = CapitalChecks()
