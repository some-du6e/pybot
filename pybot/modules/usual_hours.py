"""Usual opening days and hours: "Are banks open on Saturdays?", "Is the post office usually
open on Sundays?", "Are most museums closed on Mondays?", "Are stores open on Christmas Day?",
"Are shops open on Sundays in Germany?", "Is the Louvre open on Mondays?", "Does the mail come
on Saturdays?", "What time do banks close?".

The weekly pattern of a kind of place is stable, so the reply gives it first, for the day or
holiday asked, then where to confirm one branch (tables in pybot/usual/hours.py). This
outranks the live pointer, which still answers a here-and-now ask ("Is the bank open right
now?", "...today?", "...still open?", "this Saturday") and places the tables don't know. A
country the place has no row for ("Are banks open on Saturdays in Japan?") gets nothing here.
"""

import re

from ..core import registry
from ..core.types import Candidate
from ..understanding.live import here_and_now

SCORE = 0.88


def _rx(bodies):
    return re.compile(r"(?:^| )(?:" + "|".join(bodies) + r")(?= |$|\?)") if bodies else None


_DET = r"(?:(?:the|a|an|my|our|your|their|most|all|any|some|many|local) )?"
_MOD = r"(?:(?:usually|normally|typically|generally|ever|even|always|actually|really|regularly|often) )?"
# What may follow "open" or "close" in an hours ask: a time, a day, the end. Not "open air",
# "open a bank account", "closed captions", "open to new members".
_END = (r"(?= \?|$| (?:on|at|until|till|before|after|early|late|in|during|over|every|for business|around|by|and|or"
        r"|today|tomorrow|tonight|now|again|this|next|all|24|seven|7|to the public|anymore|yet|these days"
        r"|nowadays|throughout|between|from|daily|then|that day|the day|for (?:lunch|siesta|the day|the night"
        r"|the weekends?|weekends|the holidays?|holidays|christmas|thanksgiving|easter))(?= |$|\?))")
_WORDS = r"(?:[\w']+ ){0,6}?"
# The ask clause asks when a place is open.
_HOURS_ASK = re.compile(
    r"(?:^| )(?:"
    r"(?:is|are|was|were|will|would) " + _DET + _WORDS + _MOD + r"(?:(?:be|going to be|stay|remain) )?(?:open|closed|shut)" + _END +
    r"|(?:do|does|will|would|can) " + _DET + _WORDS + _MOD + r"(?:open|close|shut|stay open|open up|close up)" + _END +
    r"|what (?:time|times|hours?|days?) (?:do|does|is|are|will|would) " + _WORDS + _MOD
    + r"(?:open|close|opening|closing|shut|stay open|open up)" + _END +
    r"|when (?:do|does|is|are|will|would) " + _WORDS + _MOD + r"(?:open|close|opening|closing|shut|stay open)" + _END +
    r"|how late (?:is|are|do|does|will|can|could) |how early (?:do|does|is|are|will|can|could) "
    r"|(?:opening|closing|business|operating|working|trading|office|store|shop|shopping|bank|branch|library|museum"
    r"|holiday|weekend|sunday|saturday|normal|usual|regular|typical) (?:hours|times)(?= |$|\?)"
    r"|hours of (?:operation|business)|what are (?:the |their |its |his |her )?(?:usual |normal |typical |regular |opening )?hours"
    r"|(?:open|closed) (?:on|over|during|every|all|around|throughout|through) "
    r"|open (?:24 hours|24 7|late|early|all night|all day|round the clock|around the clock|seven days|7 days|every day|daily)"
    r")")
# ...or when the mail comes.
_DELIVERY_ASK = re.compile(
    r"(?:^| )(?:"
    r"(?:do|does|is|are|will|would|can) " + _WORDS + _MOD + r"(?:come|comes|run|runs|deliver|delivers|delivered|delivering"
    r"|work|works|go out|get delivered|be delivered|arrive)(?= |$|\?)"
    r"|is there (?:any |regular |a )?(?:mail|delivery|mail delivery|post)(?= |$|\?)"
    r"|(?:mail|delivery|deliveries) on |what time (?:does|do|is|will) (?:the )?(?:mail|mailman|postman|mail carrier)"
    r")")

# (aspect, pattern, display name, federal holiday?). Order matters: Christmas Eve before Christmas.
HOLIDAYS = [
    ("christmas_eve", r"christmas eve|xmas eve|(?:december|dec) 24(?:th)?|24th of december", "Christmas Eve", False),
    ("christmas", r"christmas(?: day)?|xmas(?: day)?|(?:december|dec) 25(?:th)?|25th of december", "Christmas Day", True),
    ("new_years_eve", r"new year'?s eve|new years eve|nye|(?:december|dec) 31(?:st)?|31st of december", "New Year's Eve", False),
    ("new_year", r"new year'?s(?: day)?|new years(?: day)?|(?:january|jan) 1(?:st)?|1st of january", "New Year's Day", True),
    ("black_friday", r"black friday|(?:the )?day after thanksgiving", "Black Friday", False),
    ("thanksgiving", r"thanksgiving(?: day)?", "Thanksgiving", True),
    ("easter_monday", r"easter monday", "Easter Monday", False),
    ("good_friday", r"good friday", "Good Friday", False),
    ("easter", r"easter(?: sunday)?", "Easter Sunday", False),
    ("july4", r"(?:the )?(?:4th|fourth) of july|july (?:4|4th|fourth)|independence day", "the Fourth of July", True),
    ("memorial", r"memorial day", "Memorial Day", True),
    ("labor", r"labou?r day", "Labor Day", True),
    ("columbus", r"columbus day|indigenous peoples'? day", "Columbus Day", True),
    ("veterans", r"veterans'? day|veteran'?s day", "Veterans Day", True),
    ("mlk", r"mlk(?: day)?|martin luther king(?: jr)?(?: day)?", "Martin Luther King Jr. Day", True),
    ("presidents", r"presidents'? day|president'?s day|washington'?s birthday", "Presidents' Day", True),
    ("juneteenth", r"juneteenth", "Juneteenth", True),
    ("boxing_day", r"boxing day", "Boxing Day", False),
    ("holiday", r"bank holidays?|(?:on|over|during|for) (?:the )?(?:public |federal |national |legal |state |major )?holidays"
                r"|(?:public|federal|national|legal|state|major) holidays?|holiday (?:hours|weekends?|mondays?)"
                r"|on (?:a|the) holiday", "holidays", False),
]
_HOLIDAYS = [(key, re.compile(r"(?:^| )(?:" + body + r")(?= |$|\?)"), name, fed) for key, body, name, fed in HOLIDAYS]
# Holidays a place of each kind closes on (the rest of its holidays are ordinary days).
CLOSES = {
    "federal": frozenset(("new_year", "mlk", "presidents", "memorial", "juneteenth", "july4", "labor", "columbus",
                          "veterans", "thanksgiving", "christmas")),
    "market": frozenset(("new_year", "mlk", "presidents", "good_friday", "memorial", "juneteenth", "july4", "labor",
                         "thanksgiving", "christmas")),
}
_EVES = frozenset(("christmas_eve", "new_years_eve"))

_DAYS = [("weekend", _rx([r"weekends?", r"saturdays? and sundays?", r"sat and sun"])),
         ("weekday", _rx([r"weekdays?", r"during the week", r"monday (?:to|through|thru) friday"]))]
_DAYS += [(d, _rx([d + "s?"])) for d in ("saturday", "sunday", "monday", "tuesday", "wednesday", "thursday", "friday")]
_LATE = _rx([r"how late", r"open late", r"stay open", r"close", r"closes", r"closing(?: time)?", r"shut", r"at night",
             r"in the evenings?", r"evenings?", r"24 hours", r"24 7", r"all night", r"overnight", r"midnight"])
_LUNCH = _rx([r"lunch(?:time)?", r"midday", r"siesta", r"afternoon break", r"riposo"])
_FALLBACK = {"saturday": ("weekend",), "sunday": ("weekend",), "weekend": (), "weekday": (), "late": (), "lunch": ()}
_WEEKDAYS = ("monday", "tuesday", "wednesday", "thursday", "friday")

REGIONS = [
    ("uk", [r"uk", r"u k", r"united kingdom", r"britain", r"great britain", r"england", r"scotland", r"wales",
            r"northern ireland", r"london", r"manchester", r"edinburgh", r"glasgow", r"liverpool", r"british",
            r"bank holidays?", r"boxing day"]),
    ("de", [r"germany", r"german", r"berlin", r"munich", r"hamburg", r"frankfurt", r"cologne"]),
    ("at", [r"austria", r"austrian", r"vienna", r"salzburg"]),
    ("ch", [r"switzerland", r"swiss", r"zurich", r"geneva"]),
    ("fr", [r"france", r"french", r"paris", r"lyon", r"marseille", r"bordeaux"]),
    ("it", [r"italy", r"italian", r"rome", r"florence", r"venice", r"milan", r"naples"]),
    ("es", [r"spain", r"spanish", r"madrid", r"barcelona", r"seville", r"valencia"]),
    ("nl", [r"netherlands", r"dutch", r"amsterdam", r"holland", r"rotterdam"]),
    ("jp", [r"japan", r"japanese", r"tokyo", r"kyoto", r"osaka"]),
    ("other", [r"canada", r"canadian", r"australia", r"australian", r"new zealand", r"ireland", r"irish", r"mexico",
               r"china", r"chinese", r"india", r"indian", r"brazil", r"korea", r"korean", r"greece", r"greek",
               r"portugal", r"portuguese", r"turkey", r"dubai", r"israel", r"thailand", r"vietnam", r"singapore",
               r"belgium", r"sweden", r"norway", r"denmark", r"poland", r"europe", r"european", r"asia", r"africa",
               r"south america", r"latin america", r"middle east", r"abroad", r"overseas"]),
]
_REGIONS = [(r, _rx(bodies)) for r, bodies in REGIONS]
_YES_NO = re.compile(r"^(?:Yes|No)(?:, but|,|:) ")


class _Place(object):
    __slots__ = ("id", "names", "not_", "subject", "be", "closes", "rows", "global_", "us_only", "deliveries",
                 "text", "check", "closed_on")

    def __init__(self, raw):
        self.id = raw["id"]
        self.names = _rx(raw["names"])
        self.not_ = _rx(raw.get("not", ()))
        self.subject = raw.get("subject", "")
        self.be = raw.get("be", "is" if "text" in raw else "are")
        self.closes = CLOSES.get(raw.get("closes"), frozenset())
        self.rows = dict((k, v) for k, v in raw.items() if isinstance(v, dict))
        self.global_ = raw.get("global", False)
        self.us_only = raw.get("us_only", False)
        self.deliveries = raw.get("deliveries", False)
        self.text = raw.get("text")      # a named place's whole pattern
        self.check = raw.get("check")
        # A named place's holiday closures, when known: the rest of HOLIDAYS are open days.
        self.closed_on = frozenset(raw["closed_on"]) if "closed_on" in raw else None

    def find(self, text):
        """Length of the longest name match in text, 0 when absent or excluded."""
        if self.not_ is not None and self.not_.search(text):
            return 0
        return max((len(m.group().strip()) for m in self.names.finditer(text)), default=0)


def _aspect(s):
    """(aspect, holiday name or None, federal?) for one clause, or None when it names no day."""
    for key, rx, name, fed in _HOLIDAYS:
        if rx.search(s):
            return key, name, fed
    for key, rx in _DAYS:
        if rx.search(s):
            return key, None, False
    if _LUNCH.search(s):
        return "lunch", None, False
    if _LATE.search(s):
        return "late", None, False
    return None


def _region(text):
    for region, rx in _REGIONS:
        if rx.search(text):
            return region
    return "us"


class UsualHours(object):
    name = "usual_hours"
    keywords = frozenset("""open opens opened opening closed close closes closing shut hours late early
        deliver delivers delivered delivery deliveries mail come comes""".split())
    priority = 4

    def __init__(self):
        self._places = None
        self._named = None

    def warm(self):
        if self._places is None:
            self._load()

    def _load(self):
        places, named = [], []
        for mod in registry.data_modules("pybot.usual"):
            places.extend(_Place(raw) for raw in getattr(mod, "PLACES", ()))
            named.extend(_Place(raw) for raw in getattr(mod, "NAMED", ()))
        self._places, self._named = places, named

    def _place(self, text, deliveries):
        """The most specific place named in text: named places first, then the longest kind."""
        for group in (self._named, self._places):
            best, best_len = None, 0
            for p in group:
                n = p.find(text)
                if n > best_len:
                    best, best_len = p, n
            if best is not None:
                return best
        return None

    def answer(self, turn):
        """(place id, reply) for a usual-hours ask, else None."""
        if self._places is None:
            self._load()
        focus = turn.focus or turn.text
        hours = _HOURS_ASK.search(focus) is not None
        delivery = _DELIVERY_ASK.search(focus) is not None
        if not (hours or delivery) or here_and_now(focus):
            return None
        place = self._place(focus, delivery) or self._place(turn.text, delivery)
        if place is None:
            return None
        # "Is the post office delivering on Sunday?" is about the mail; "I need to mail a
        # package. Are they open on Sundays?" is about the post office.
        if place.deliveries and not delivery:
            place = self._by_id("post_office")
        elif place.id == "post_office" and delivery and not hours:
            place = self._by_id("mail")
        elif not (hours or place.deliveries):
            return None
        if place.text:
            return place.id, self._named_text(place, _aspect(focus) or _aspect(turn.text))
        region = _region(turn.text)
        row = place.rows.get(region)
        if row is None:
            if region != "us" and not place.global_:
                return None
            row = place.rows["us"]
        elif region != "us" and place.us_only:
            return None
        found = _aspect(focus) or _aspect(turn.text) or ("hours", None, False)
        text = self._text(place, row, found)
        return place.id, text + " " + row.get("check", place.rows["us"]["check"])

    @staticmethod
    def _named_text(place, found):
        """The place's pattern, after a yes or no for a holiday it is known to close or open on."""
        if found is None or found[1] is None or place.closed_on is None or found[0] in ("holiday", "boxing_day"):
            return place.text + " " + place.check
        closed = found[0] in place.closed_on
        return "%s, %s %s %s on %s. %s" % ("No" if closed else "Yes", place.subject, place.be,
                                           "closed" if closed else "open", found[1], place.text)

    def _by_id(self, pid):
        return [p for p in self._places if p.id == pid][0]

    def _text(self, place, row, found):
        key, name, federal = found
        if key in row:
            return row[key]
        if name and key not in ("holiday", "boxing_day"):
            if key in place.closes:
                tail = ", a federal holiday" if federal else ""
                if place.deliveries:
                    return "There's no regular mail delivery on %s%s%s." % (name, tail, row.get("closed_tail", ""))
                return "%s %s closed on %s%s%s." % (place.subject, place.be, name, tail, row.get("closed_tail", ""))
            if place.closes and key == "easter":
                return "%s %s closed on Easter Sunday, as on other Sundays." % (place.subject, place.be)
            if place.closes:
                if place.deliveries:
                    return "Mail is delivered as usual on %s, which isn't a federal holiday." % name
                early = ", though some close early" if key in _EVES else ""
                return "%s %s open on %s, which isn't a federal holiday%s." % (place.subject, place.be, name, early)
            if federal and "federal" in row:
                return row["federal"].format(name=name)
        if name:
            key = "holiday"
        if key in _WEEKDAYS:
            for k in (key, "weekday"):
                if k in row:
                    return row[k]
        for k in (key,) + _FALLBACK.get(key, ()) + ("hours",):
            if k in row:
                return row[k]
        return row["hours"]

    def propose(self, turn, ctx):
        found = self.answer(turn)
        if found is None:
            return []
        text = found[1]
        # "Yes, ..." answers "Are banks open on Saturdays?", not "What time do banks open on Saturdays?".
        if turn.qtype != "yesno":
            m = _YES_NO.match(text)
            if m:
                text = text[m.end():m.end() + 1].upper() + text[m.end() + 1:]
        return [Candidate(text, SCORE, self.name, found[0])]


MODULE = UsualHours()
