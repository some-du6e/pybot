"""Clock sums: a start time plus a duration, a deadline minus one, and the time between two clock
times. The answer is computed and shows its working in one sentence:

    "Our ferry departs at 8:20 AM and the crossing is 2 hours 25 minutes. When do we get in?"
    "The show begins at 7:30 and runs 2 hrs 10 min. What time does it end?"
    "The wedding is at 4 PM and the drive is 50 minutes. When should we leave?"
    "Practice runs from 3:15 to 5:40. How long is practice?"
    "It's 4:10 PM now. What time will it be in 3 hours?"

Only messages with clock times the module can read, the quantities the sum needs (one clock time
and one duration, or two clock times and no duration) and an ask for the result are answered, at
0.92: the computed time beats any pointer or general answer about the trip, show or shift (the
live module's flight-status pointer, 0.85, used to take landing-time sums, #847). Sums that need
time zones or a zone offset, rates ("15 minutes per pound"), ranges ("2 to 3 hours") and weekly
totals are left alone.
"""

import re

from ..core.types import Candidate
from ..maths.calc import expand_contractions
from ..maths.numbers import words_to_digits

SCORE = 0.92


def _part(name):
    """A day part after a clock time: "8:10 in the morning", "at 7 tonight"."""
    return (r"(?: ?(?P<%s>in the morning|in the afternoon|in the evening|at night|tonight|this morning"
            r"|this afternoon|this evening))?" % name)


# Words after a bare number that make it a quantity, not an hour: "at 6 months", "by 5 points".
_UNITS = (r"(?:hours?|hrs?|h\b|minutes?|mins?|seconds?|secs?|%|percent|years?|yrs?|days?|weeks?|months?|miles?|mi\b"
          r"|km|kilomet\w+|meters?|metres?|feet|foot|ft|inch\w*|degrees?|people|persons?|kids|times|pounds?|lbs?|kg"
          r"|kilos?|dollars?|bucks|euros?|points?|laps?|reps?|sets?|pages?|cups?|ounces?|oz|grams?|g\b|servings?|slices?"
          r"|stores?|shops?|places?|stops?|o'?clock)")
_LEAD = r"(?<![\w:./$-])"
# A clock time: "9:45 pm", "6pm", "18:30", "8:10 in the morning", "7 o'clock", "quarter past 3", "noon",
# and a bare hour after at/by/until/from/around ("leave at 9"), or after "to" in "from 9 to 5".
_CLOCK = re.compile(
    _LEAD + r"(?P<h1>\d{1,2})(?::(?P<m1>\d\d))? ?(?P<ap1>a\.? ?m\.?|p\.? ?m\.?)(?![a-z])" + _part("p1")
    + r"|" + _LEAD + r"(?P<h2>\d{1,2}):(?P<m2>\d\d)(?![\d:])" + _part("p2")
    + r"|" + _LEAD + r"(?P<h3>\d{1,2}) ?o'?clock" + _part("p3")
    + r"|\b(?P<q4>quarter|half|\d{1,2} minutes?) (?P<r4>past|after|to) (?P<h4>\d{1,2})(?![\d:])" + _part("p4")
    + r"|\b(?P<w5>noon|midnight|midday)\b"
    + r"|\b(?P<pre6>at|by|until|till|from|around|to) (?P<h6>\d{1,2})(?![\d:]|[.,/]\d| ?" + _UNITS + r"| ?(?:-|or) ?\d"
    r"| ?[ap]\.? ?m\b)"
    + _part("p6"))

# Durations: "6 hours and 30 minutes", "2 hrs 15 mins", "2h 15m", "an hour and a half", "half an hour",
# "4 and a half hours", "1.5 hours", "90 minutes", "45 min".
_DUR = re.compile(
    r"(?<![\w.:])(?:(?P<a1>an?|1) hour and an? (?P<f1>half|quarter)"
    r"|(?:a )?(?P<f2>half|quarter|three quarters?) (?:of )?an hour|(?P<hh>a half hour|half hour)"
    r"|(?P<n3>\d+(?:\.\d+)?|an?) and an? (?P<f3>half|quarter)[ -](?:hours?|hrs?)"
    r"|(?:(?P<n4>\d+(?:\.\d+)?|an?)[ -]?(?:hours?|hrs?)|(?P<n6>\d+(?:\.\d+)?)h)(?![a-z])"
    r"(?:,? ?(?:and )?(?P<m4>\d{1,2})[ -]?(?:minutes?|mins?|m)(?![a-z]))?"
    r"|(?P<n5>\d+)[ -]?(?:minutes?|mins?)(?![a-z]))")
# A duration per item needs a multiplication the message has to spell out: "15 minutes per pound".
_RATE = re.compile(r"^ ?(?:(?:per|an?|for every|for each) (?:mile|km|kilomet\w+|lap|page|pound|lb|kilo|kg|piece|person|item"
                   r"|guest|kid|child|student|question|problem|song|episode|chapter|level|batch|load)s?\b|each\b|apiece\b|/)")
_RANGE = re.compile(r"\d ?(?:-|to|or) ?\d+(?:\.\d+)? ?(?:hours?|hrs?|minutes?|mins?)\b|\bbetween \d+ and \d+ (?:hours?|minutes?)\b"
                    r"|\b(?:a few|a couple|several|some) (?:of )?(?:hours?|minutes?)\b|\b\d+ (?:or|to) \d+ (?:hours?|minutes?)\b")
_ADD_AFTER = re.compile(r"^ ?(?:later|after|from now|from then|past)\b")
_SUB_AFTER = re.compile(r"^ ?(?:before|early|earlier|prior|in advance|ahead of time|ahead of schedule|beforehand)\b")
_IN_BEFORE = re.compile(r"\b(?:in|within|another|for another)$")
# "Tokyo is 14 hours ahead": a time zone offset, which this module does not apply.
_OFFSET = re.compile(r"^ ?(?:ahead|behind)\b")

# What the ask wants.
_WHEN = r"(?:what time|when|at what time|by what time|how late|what hour)"
_END_VERB = (r"(?:land|arrive|get (?:there|here|in|home|back|off|out|done)|get to (?:the |my |our )?\w+"
             r"|be (?:done|ready|over|finished|back|home|there|out|through|cooked|off|up|awake)"
             r"|finish|end|wrap up|come out|take (?:it|them|the \w+|\w+) out|pull (?:it|them|the \w+) out"
             r"|return|stop|reach|touch down|wear off|run out|expire|wake up|wake|get up|take (?:another|the next|my next|more)"
             r"|let out)")
_FWD_ASK = re.compile(r"\b" + _WHEN + r"\b(?: \w+){0,6}? " + _END_VERB + r"\b"
                      r"|\bwhat time (?:will|would|is|was) it(?: be)?\b|\bwhat (?:is|was|will be) the time\b"
                      r"|\bwhat time (?:is|was|will be|would be) (?:that|this)\b"
                      r"|\bwhen(?: is| will be| would be) (?:my |the |his |her |their |our )?next (?:dose|pill|feeding|feed|bottle"
                      r"|tablet|one|break)\b")
_GENERIC_ASK = re.compile(r"\b(?:what time|what is|when is|when will it be|what would it be)\b")
_BACK_VERB = (r"(?:leave|head (?:out|off|over)|set (?:off|out)|depart|get going|go|start|begin|wake up|wake|get up|be up"
              r"|put (?:it|them|her|him|the \w+|\w+) (?:in|on|down)|set (?:my|an|the) alarm|get ready|order)")
# The user's own next step, counted back from a deadline: "When should I leave?", "What time do we need
# to start cooking?". "When does the second class start?" asks about the event and stays out.
_BACK_ASK = re.compile(r"\b(?:" + _WHEN + r"|how early|latest(?: time)?)\b(?: \w+){0,2}? (?:should|do|must|need to|have to"
                       r"|got to|ought to|can|could|would) (?:i|we|you)(?: \w+){0,3}? " + _BACK_VERB + r"\b"
                       r"|\b(?:what time|when|latest time|best time) to " + _BACK_VERB + r"\b")
# Asks for the span between two clock times; "should" asks for advice ("How long should I nap?").
_SPAN_ASK = re.compile(r"\b(?:how long (?!should|can|could|ought|do you recommend)"
                       r"|how many (?:hours|minutes|hrs|mins)(?: of (?:sleep|work|school|rest))?(?! should| can| could| ought)"
                       r"|how much (?:time|sleep|rest)(?! should| can| could| ought)"
                       r"|what is the (?:total )?(?:time|duration|length)\b)")
_PER_PERIOD = re.compile(r"\b(?:a|per|each|every|in a|in one|over a) (?:week|month|year|fortnight)\b|\bweekly\b|\bmonthly\b"
                         r"|\bover \d+ (?:days|weeks)\b|\b\d+ days\b")
_ZONES = re.compile(r"\btime ?zones?\b|\blocal time\b|\btime difference\b|\bjet ?lag\b|\b(?:est|pst|cst|mst|gmt|utc|eastern"
                    r"|pacific|central|mountain) time\b|\b(?:est|pst|cst|mst|gmt|utc|bst|cet)\b")
_NO_ZONES = re.compile(r"\b(?:ignor\w*|not counting|without|forget about|same) (?:the |any )?time ?zones?\b")
_AGO = re.compile(r"\bago\b")
# The clock starts the span when a past or bedtime verb leads to it: "woke up at 7", "went to bed at 11".
_START_CUE = re.compile(r"\b(?:woke|got up|left|started|began|put|ate|took|had|arrived|landed|finished|went|fell|napped|fed"
                        r"|gave|go to (?:bed|sleep)|going to (?:bed|sleep)|fall asleep|falls asleep|sleep|in bed|asleep|nap)\b"
                        r"(?: \w+){0,4}$")
_SLEEP = re.compile(r"\b(?:sleep|slept|asleep|bed|bedtime|nap|napped)\b")
_CHILD = re.compile(r"\b(?:baby|babies|infant|toddler|kid|kids|child|children|son|daughter|teen|teenager|newborn|boy|girl)\b")
_PREFILTER = re.compile(r":\d\d|\d ?[ap]\.? ?m\b|\b(?:noon|midnight|midday|o'?clock)\b|\b(?:at|by|until|from|till|around) \d")


def _prep(raw):
    s = raw.lower().replace("’", "'")
    s = " ".join(expand_contractions(s).split())
    return words_to_digits(s)


class _Clock(object):
    __slots__ = ("mins", "ap", "h24", "start", "end", "cue")

    def __init__(self, mins, ap, h24, start, end, cue):
        self.mins, self.ap, self.h24, self.start, self.end, self.cue = mins, ap, h24, start, end, cue


def _part_ap(part):
    if not part:
        return None
    return "am" if "morning" in part else "pm"


def _clocks(s):
    """The clock times in prepared text s, in order, or None when one can not be a time ("25:00")."""
    out = []
    for m in _CLOCK.finditer(s):
        g = m.groupdict()
        h24, ap, start = False, None, m.start()
        if g["h1"] is not None:
            h, mi, ap = int(g["h1"]), int(g["m1"] or 0), ("am" if g["ap1"][0] == "a" else "pm")
        elif g["h2"] is not None:
            h, mi, ap = int(g["h2"]), int(g["m2"]), _part_ap(g["p2"])
            if h >= 13 or g["h2"].startswith("0"):
                h24, ap = True, None
        elif g["h3"] is not None:
            h, mi, ap = int(g["h3"]), 0, _part_ap(g["p3"])
        elif g["h4"] is not None:
            base, q = int(g["h4"]), g["q4"]
            n = 15 if q == "quarter" else 30 if q == "half" else int(q.split()[0])
            if not 0 < n < 60:
                return None
            h, mi = (((base - 1) or 12), 60 - n) if g["r4"] == "to" else (base, n)
            ap = _part_ap(g["p4"])
        elif g["w5"] is not None:
            h, mi, ap = 12, 0, ("am" if g["w5"] == "midnight" else "pm")
        else:
            # "to 5" is an hour only as the end of "from 9 to 5" or "9 am to 5".
            if g["pre6"] == "to" and not (out and m.start() - out[-1].end <= 1):
                continue
            h, mi, ap = int(g["h6"]), 0, _part_ap(g["p6"])
            start = m.start("h6")
        if mi > 59 or (h24 and h > 23) or (not h24 and not 1 <= h <= 12):
            return None
        mins = h * 60 + mi if h24 else (h % 12) * 60 + mi + (720 if ap == "pm" else 0)
        out.append(_Clock(mins, ap, h24, start, m.end(), s[max(0, start - 40):start].strip()))
    return out


def _durations(s, clocks):
    """[(minutes, +1 / -1 / None)] for the durations in s, or None for a rate or a time zone offset."""
    out = []
    for m in _DUR.finditer(s):
        if any(c.start < m.end() and m.start() < c.end for c in clocks):
            continue   # "15 minutes past 3" is a clock time
        g = m.groupdict()
        one = lambda v: 1.0 if v in ("a", "an") else float(v)
        if g["a1"] is not None:
            mins = 90 if g["f1"] == "half" else 75
        elif g["f2"] is not None:
            mins = {"half": 30, "quarter": 15}.get(g["f2"], 45)
        elif g["hh"] is not None:
            mins = 30
        elif g["n3"] is not None:
            mins = one(g["n3"]) * 60 + (30 if g["f3"] == "half" else 15)
        elif g["n4"] is not None or g["n6"] is not None:
            mins = one(g["n4"] or g["n6"]) * 60 + (int(g["m4"]) if g["m4"] else 0)
        else:
            mins = float(g["n5"])
        after = s[m.end():m.end() + 30]
        if mins != int(mins) or not 0 < mins <= 48 * 60 or _RATE.match(after) or _OFFSET.match(after):
            return None
        rel = None
        if _ADD_AFTER.match(after) or _IN_BEFORE.search(s[:m.start()].rstrip()):
            rel = 1
        elif _SUB_AFTER.match(after):
            rel = -1
        out.append((int(mins), rel))
    return out


def _question(s):
    """The ask: the last sentence with a question mark, or the whole message."""
    asks = [p for p in re.split(r"(?<=[.!?])\s+", s) if "?" in p]
    return asks[-1] if asks else s


# Formatting

def _fmt_time(mins, ap_known, h24):
    mins %= 1440
    h, m = divmod(mins, 60)
    if h24:
        return "%02d:%02d" % (h, m)
    if not ap_known:
        return "%d:%02d" % (h % 12 or 12, m)
    if m == 0 and h in (0, 12):
        return "noon" if h == 12 else "midnight"
    suffix = "AM" if h < 12 else "PM"
    return ("%d %s" % (h % 12 or 12, suffix)) if m == 0 else ("%d:%02d %s" % (h % 12 or 12, m, suffix))


def _fmt_dur(mins):
    h, m = divmod(int(mins), 60)
    hs = ("%d hour%s" % (h, "" if h == 1 else "s")) if h else ""
    ms = ("%d minute%s" % (m, "" if m == 1 else "s")) if m else ""
    return (hs + " and " + ms) if (hs and ms) else (hs or ms)


def _day_note(total, known):
    """' the next morning', ' the next day', ' the night before' when the sum crosses midnight."""
    if not known:
        return ""
    days, end = total // 1440, total % 1440
    if days == 1:
        return " the next morning" if end < 720 else " the next day"
    if days == -1:
        return " the night before" if end >= 1080 else " the day before"
    if days > 1:
        return " %d days later" % days
    return ""


def _working(start, dur, sign, ap_known, h24):
    """'2 hours after 8:20 AM is 10:20 AM, and 25 minutes after that is 10:45 AM'."""
    f = lambda t: _fmt_time(t, ap_known, h24)
    h, m = divmod(dur, 60)
    word = "after" if sign > 0 else "before"
    if h and m:
        mid = start + sign * h * 60
        return "%s %s %s is %s, and %s %s that is %s" % (
            _fmt_dur(h * 60), word, f(start), f(mid), _fmt_dur(m), word, f(start + sign * dur))
    return "%s %s %s is %s" % (_fmt_dur(dur), word, f(start), f(start + sign * dur))


_SUBJ = re.compile(r"\b(?:will|would|do|does|did|should|shall|am|is|are|can|could) (i|we|you|it|they|he|she"
                   r"|(?:the|my|our|his|her|their|your) \w+(?: \w+)?) (" + _END_VERB + r")\b")
_PRONOUN = {"i": "You'll", "we": "You'll", "you": "You'll", "they": "They'll", "he": "He'll", "she": "She'll"}


def _forward_text(q, start, dur, sign, ap_known, h24):
    total = start + sign * dur
    when = _fmt_time(total, ap_known, h24) + _day_note(total, ap_known or h24)
    work = _working(start, dur, sign, ap_known, h24)
    m = _SUBJ.search(q)
    if m:
        verb = m.group(2)
        if verb.startswith(("take", "pull")) and verb.endswith(" out"):
            return "Take it out at %s: %s." % (when, work)
        return "%s %s at %s: %s." % (_PRONOUN.get(m.group(1), "It'll"), verb, when, work)
    if re.search(r"\bwhat time (?:will|would|is) it\b", q):
        return "It will be %s: %s." % (when, work)
    if re.search(r"\bwhat (?:time )?(?:is|was)\b", q):
        return "That's %s: %s." % (when, work)
    return "%s %s: %s." % ("Around" if re.search(r"\bshould\b", q) else "At", when, work)


_BACK_PHRASE = (
    (re.compile(r"\bgo to (?:bed|sleep)\b"), "Go to bed by"),
    (re.compile(r"\b(?:leave|head (?:out|off|over)|set (?:off|out)|depart|get going|go)\b"), "Leave by"),
    (re.compile(r"\b(?:wake up|wake|get up|be up|set (?:my|an|the) alarm)\b"), "Get up by"),
    (re.compile(r"\b(?:start|begin|get ready)\b"), "Start by"),
    (re.compile(r"\bput\b"), "Put it in by"),
    (re.compile(r"\b(?:be at|get to|arrive at|check in)\b"), "Be there by"),
)


def _backward_text(q, deadline, dur, ap_known, h24, margin):
    total = deadline - dur
    work = _working(deadline, dur, -1, ap_known, h24)
    lead = "Aim for"
    for rx, phrase in _BACK_PHRASE:
        if rx.search(q):
            lead = phrase
            break
    # A bedtime before a morning alarm is the night before without saying so.
    when = _fmt_time(total, ap_known, h24) + ("" if lead == "Go to bed by" else _day_note(total, ap_known or h24))
    if margin and lead == "Leave by":
        return ("You'll need to be there by %s: %s. Leave early enough to cover the trip there, plus a little extra "
                "for traffic." % (when, work))
    text = "%s %s: %s." % (lead, when, work)
    if lead == "Leave by":
        text += " Add 10 to 15 minutes of buffer for traffic or parking."
    elif lead == "Go to bed by":
        text += " Getting into bed 15 minutes earlier gives you time to fall asleep."
    return text


def _span(a, b):
    """Minutes from clock a to clock b. Two exact times more than 16 hours apart are read the other way
    round ("up at 7 am, alarm at 6:30 am"); a time without AM or PM takes the reading that gives the
    shortest span ("from 9 to 5" is 8 hours)."""
    if a.h24 or b.h24 or (a.ap and b.ap):
        d = (b.mins - a.mins) % 1440
        return (1440 - d if d > 16 * 60 else d) or None
    da = [a.mins] if a.ap else [a.mins, a.mins + 720]
    db = [b.mins] if b.ap else [b.mins, b.mins + 720]
    spans = [(y - x) % 1440 for x in da for y in db]
    return min([d for d in spans if d] or [0]) or None


def _span_text(q, s, a, b, d):
    f = lambda c: _fmt_time(c.mins, bool(c.ap), c.h24)
    span = _fmt_dur(d)
    if _SLEEP.search(s) and re.search(r"\b(?:sleep|slept|bed|asleep|rest)\b", q):
        if re.search(r"\b(?:did|have|had|got|slept|was|were)\b", q):
            text = "You slept %s, from %s to %s." % (span, f(a), f(b))
        else:
            text = "That gives you %s of sleep, from %s to %s." % (span, f(a), f(b))
        if not _CHILD.search(s):
            hrs = d / 60.0
            if hrs < 7:
                text += " That's under the 7 to 9 hours most adults need, so an earlier bedtime would help."
            elif hrs <= 9:
                text += " That's within the 7 to 9 hours most adults need."
            else:
                text += " That's more than the 7 to 9 hours most adults need."
        return text
    h, m = divmod(d, 60)
    if h and m:
        known, h24 = bool(a.ap and b.ap), a.h24 or b.h24
        whole = a.mins + h * 60
        g = lambda t: _fmt_time(t, known, h24)
        return "That's %s: %s to %s is %s, and %s to %s adds %d more minute%s." % (
            span, f(a), g(whole), _fmt_dur(h * 60), g(whole), f(b), m, "" if m == 1 else "s")
    return "That's %s, from %s to %s." % (span, f(a), f(b))


def clock_reply(raw):
    """The computed answer to a clock sum in the message, or ""."""
    s = _prep(raw)
    if not _PREFILTER.search(s):
        return ""
    q = _question(s)
    if _AGO.search(s) or _RANGE.search(s) or _PER_PERIOD.search(q):
        return ""
    clocks = _clocks(s)
    if not clocks:
        return ""
    durs = _durations(s, clocks)
    if durs is None or (_ZONES.search(s) and not _NO_ZONES.search(s)):
        return ""
    if len(clocks) == 2 and not durs and _SPAN_ASK.search(q):
        d = _span(clocks[0], clocks[1])
        return _span_text(q, s, clocks[0], clocks[1], d) if d else ""
    if len(clocks) != 1 or len(durs) != 1:
        return ""
    c, (mins, rel) = clocks[0], durs[0]
    ap_known = bool(c.ap)
    back, fwd = bool(_BACK_ASK.search(q)), bool(_FWD_ASK.search(q))
    if rel is None and back:
        # "When should I leave?" counts back from the deadline, unless the clock starts the span
        # ("She woke up at 7 and can stay awake 2 hours. When should I put her down?").
        if _START_CUE.search(c.cue):
            rel = 1
        elif not fwd or not re.search(r"\b(?:will|would)\b", q):
            return _backward_text(q, c.mins, mins, ap_known, c.h24, False)
    if rel == -1 and back:
        return _backward_text(q, c.mins, mins, ap_known, c.h24, True)
    if fwd or back or (rel is not None and _GENERIC_ASK.search(q)):
        return _forward_text(q, c.mins, mins, rel or 1, ap_known, c.h24)
    return ""


class ClockMath(object):
    name = "clock_math"
    keywords = frozenset(("time", "when", "long", "many", "much", "late", "early", "latest"))
    priority = 6

    def propose(self, turn, ctx):
        text = clock_reply(turn.raw)
        if not text:
            return []
        return [Candidate(text, SCORE, self.name, "clock")]


MODULE = ClockMath()
