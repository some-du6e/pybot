"""Order of the days of the week, the months and the seasons: "What day comes after Tuesday?",
"What month is before March?", "Which day follows Friday?", "What's three days after Monday?",
"If today is Thursday, what day is tomorrow?", "What is the last month of the year?", "What's the
first day of the week?", "What is the fifth month?", "What number month is October?", "Is December
31 the last day of the year?", "Is Saturday a weekday?", "What are the days of the week?" (task
#751: grade-school asks, often a second question after a sum or a count, that fell back).

A leading acknowledgment ("That's great, thanks.") is skipped. Otherwise the ask must be the whole
message: a word outside the ask's FILLER ("What should I do the day after Christmas?", "What is
the first day of the week like at a new job?") means it asks something else, and it gets nothing."""

import re

from ..core.types import Candidate
from ..understanding.lead_in import strip_acks

SCORE = 0.93

DAYS = ("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")
MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September",
          "October", "November", "December")
SEASONS = ("winter", "spring", "summer", "fall")
_MONTH_DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
_ORDINALS = ("first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth",
             "eleventh", "twelfth")
_COUNTS = {"a": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8,
           "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "fourteen": 14, "twenty": 20, "thirty": 30,
           "hundred": 100, "a hundred": 100}

_DAY = {d.lower(): i for i, d in enumerate(DAYS)}
_MONTH = {m.lower(): i for i, m in enumerate(MONTHS)}
_SEASON = {"winter": 0, "spring": 1, "summer": 2, "fall": 3, "autumn": 3}

_DAY_RX = "|".join(_DAY)
_MONTH_RX = "|".join(_MONTH)
_NAME_RX = "|".join(list(_DAY) + list(_MONTH) + list(_SEASON))
_COUNT_RX = r"\d{1,3}|" + "|".join(sorted(_COUNTS, key=len, reverse=True))
_ORD_RX = "|".join(_ORDINALS) + r"|\d{1,2}(?:st|nd|rd|th)?"

# Words an order ask may have around its core: "Do you know what day of the week comes right after X?"
FILLER = frozenset("""
    what which is it are was will would be comes come coming falls goes go follows the a an of
    day days month months season seasons week year calendar in on and so then now ok okay right just
    directly immediately straight next exactly always called do does you know can could please tell
    me us um hmm hey quick question again when
""".split())
_TODAY_FILLER = FILLER | frozenset("if when today tomorrow yesterday from now ago later after before".split())

_NEIGHBOR = re.compile(r"\b(?:(?P<n>%s) (?P<unit>days?|months?|seasons?) )?(?P<rel>after|before|follows|follow|"
                       r"following|precedes|precede|preceding|from) (?P<name>%s)\b" % (_COUNT_RX, _NAME_RX))
_TODAY = re.compile(r"\b(?:today is|it is|its|today being|today s|today it is) (?P<name>%s)(?: today)?\b" % _DAY_RX)
_SHIFT = re.compile(r"\b(?:(?P<a2>the day after tomorrow)|(?P<b2>the day before yesterday)|(?P<a1>tomorrow)|"
                    r"(?P<b1>yesterday)|in (?P<n>%s) days?|(?P<m>%s) days? (?P<dir>from now|from today|later|ago))\b"
                    % (_COUNT_RX, _COUNT_RX))
_FIRST_LAST = re.compile(r"\b(?:the )?(?P<pos>first|last|final|1st) (?P<unit>day|month) (?:of|in) (?:the |a )?"
                         r"(?P<span>week|year)\b")
_NTH_MONTH = re.compile(r"\b(?:the )?(?P<ord>%s) month(?: of the year| of a year| in the year)?\b" % _ORD_RX)
_MONTH_NUMBER = re.compile(r"\b(?:what|which) (?:number month|month number|number) is (?P<name>%s)\b|"
                           r"\b(?P<name2>%s) is (?:what|which) (?:number )?month\b" % (_MONTH_RX, _MONTH_RX))
_DATE = (r"(?:(?P<m>%s) (?P<d>\d{1,2})(?:st|nd|rd|th)?|(?:the )?(?P<d2>\d{1,2})(?:st|nd|rd|th)? (?:of )?(?P<m2>%s)|"
         r"(?P<eve>new years? s? ?eve|new years? s? ?day))" % (_MONTH_RX, _MONTH_RX))
_IS_DATE_END = re.compile(r"^is (?:the )?%s (?:really |actually |always )?the (?P<pos>first|last|final) day of the year$"
                          % _DATE)
_IS_MONTH_END = re.compile(r"^is (?P<name>%s) (?:really |actually |always )?the (?P<pos>first|last|final) month"
                           r"(?: of the year)?$" % _MONTH_RX)
_IS_DAY_END = re.compile(r"^is (?P<name>%s) (?:really |actually |always )?the (?P<pos>first|last|final) day"
                         r"(?: of the week)?$" % _DAY_RX)
_IS_WEEKDAY = re.compile(r"^is (?P<name>%s) (?:a |an )?(?P<kind>weekday|week day|work day|workday|weekend day|"
                         r"weekend|part of the weekend|on the weekend|school day)$" % _DAY_RX)
_DOES_FOLLOW = re.compile(r"^(?:does|is|do) (?P<a>%s) (?:come |fall )?(?:right |just |directly )?(?P<rel>after|before) "
                          r"(?P<b>%s)$" % (_NAME_RX, _NAME_RX))
_LIST = re.compile(r"^(?:(?:what|which) are|can you (?:list|name|tell me|say)|could you (?:list|name|tell me)|"
                   r"please (?:list|name)|list|name|tell me|what is the order of) (?:all )?(?:of )?the "
                   r"(?:(?P<n>seven|7|twelve|12) )?(?P<what>days of the week|days in a week|weekdays|months of the "
                   r"year|months in a year|months)(?: in order)?(?: please)?$")
_WEEKEND = re.compile(r"^(?:what|which) days? (?:are|is) (?:the |on the |in the |part of the )?weekend$")


def _clean(text):
    s = (text or "").lower().replace("’", "'")
    s = re.sub(r"\b(what|which|that|it|there|today)'s\b", r"\1 is", s)
    s = re.sub(r"'s\b", " s", s)
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return " ".join(s.split())


def _only(words, allowed):
    return all(w in allowed for w in words)


def _outside(s, m):
    return (s[:m.start()] + " " + s[m.end():]).split()


def _count(word):
    word = word or "a"
    return int(word) if word.isdigit() else _COUNTS.get(word, 1)


def _days_in_order():
    return "Monday, Tuesday, Wednesday, Thursday, Friday, Saturday and Sunday"


def _month_note(i):
    if i == 1:
        return "It's the second month of the year and has 28 days, or 29 in a leap year."
    return "It's the %s month of the year and has %d days." % (_ORDINALS[i], _MONTH_DAYS[i])


def _season_name(i):
    return "fall (autumn)" if i == 3 else SEASONS[i]


def _neighbor(s):
    m = _NEIGHBOR.search(s)
    if not m or not _only(_outside(s, m), FILLER):
        return ""
    name, rel = m.group("name"), m.group("rel")
    if rel == "from" and not m.group("n"):
        return ""
    step = _count(m.group("n")) if m.group("n") else 1
    unit = (m.group("unit") or "").rstrip("s")
    sign = -1 if rel.startswith("befor") or rel.startswith("preced") else 1
    if name in _DAY:
        if unit and unit != "day":
            return ""
        i = _DAY[name]
        j = (i + sign * step) % 7
        if step == 1:
            word = "after" if sign > 0 else "just before"
            return "%s comes %s %s. In order, the days of the week are %s." % (DAYS[j], word, DAYS[i], _days_in_order())
        if step > 31:
            return ""
        walk = ", ".join(DAYS[(i + sign * k) % 7] for k in range(1, step + 1)) if step <= 7 else ""
        lead = "%s %s %s %s is %s" % (str(step) if step > 12 else _number_word(step).capitalize(),
                                      "days" if step > 1 else "day", "after" if sign > 0 else "before", DAYS[i], DAYS[j])
        if walk:
            return lead + ": count %s %s." % ("on" if sign > 0 else "back", walk)
        return lead + ", since every 7 days the week starts over."
    if name in _MONTH:
        if unit and unit != "month":
            return ""
        i = _MONTH[name]
        if step > 24:
            return ""
        j = (i + sign * step) % 12
        if step == 1:
            word = "after" if sign > 0 else "just before"
            return "%s comes %s %s. %s" % (MONTHS[j], word, MONTHS[i], _month_note(j))
        return "%s %s %s %s is %s." % (_number_word(step).capitalize() if step <= 12 else str(step),
                                       "months" if step > 1 else "month", "after" if sign > 0 else "before",
                                       MONTHS[i], MONTHS[j])
    i = _SEASON[name]
    if unit and unit != "season" or step != 1:
        return ""
    j = (i + sign) % 4
    order = [_season_name((j + k) % 4) for k in range(1, 4)]
    if sign > 0:
        return "%s comes after %s, and then the cycle goes on to %s and %s." % (
            _season_name(j).capitalize(), name, order[0], order[1])
    return "%s comes just before %s. The seasons go spring, summer, fall (autumn) and winter, then repeat." % (
        _season_name(j).capitalize(), name)


def _number_word(n):
    for word, k in _COUNTS.items():
        if k == n and word not in ("a", "a hundred"):
            return word
    return str(n)


def _today(s):
    m = _TODAY.search(s)
    if not m:
        return ""
    rest = s[:m.start()] + " " + s[m.end():]
    k = _SHIFT.search(rest)
    if not k:
        return ""
    if not _only(_outside(rest, k), _TODAY_FILLER):
        return ""
    i = _DAY[m.group("name")]
    today = DAYS[i]
    if k.group("a2"):
        return "If today is %s, the day after tomorrow is %s." % (today, DAYS[(i + 2) % 7])
    if k.group("b2"):
        return "If today is %s, the day before yesterday was %s." % (today, DAYS[(i - 2) % 7])
    if k.group("a1"):
        return "If today is %s, tomorrow is %s." % (today, DAYS[(i + 1) % 7])
    if k.group("b1"):
        return "If today is %s, yesterday was %s." % (today, DAYS[(i - 1) % 7])
    if k.group("n"):
        n = _count(k.group("n"))
        return "If today is %s, in %d days it will be %s." % (today, n, DAYS[(i + n) % 7]) if n > 1 else ""
    n = _count(k.group("m"))
    if n < 2:
        return ""
    if k.group("dir") == "ago":
        return "If today is %s, %d days ago it was %s." % (today, n, DAYS[(i - n) % 7])
    return "If today is %s, %d days from now it will be %s." % (today, n, DAYS[(i + n) % 7])


_WEEK_START = ("It depends on the calendar: in the US, Canada and Japan the week starts on Sunday, while most "
               "of Europe and the international ISO standard start it on Monday.")
_WEEK_END = ("Saturday, on calendars that start the week on Sunday, as in the US, or Sunday where the week "
             "starts on Monday, as in most of Europe.")


_FIRST_DAY_CHECK = {
    "sunday": ("Yes, in the US, Canada and Japan calendars start the week on Sunday. Most of Europe and the "
               "ISO standard start it on Monday instead."),
    "monday": ("In most of Europe and under the ISO standard, yes: the week runs Monday to Sunday. Calendars in "
               "the US, Canada and Japan start it on Sunday."),
    "": ("No, the week starts on Sunday in the US, Canada and Japan, and on Monday in most of Europe and under "
         "the ISO standard."),
}
_LAST_DAY_CHECK = {
    "saturday": ("Yes, on calendars that start the week on Sunday, as in the US, Saturday is the last day. Where "
                 "the week starts on Monday, as in most of Europe, Sunday is."),
    "sunday": ("In most of Europe and under the ISO standard, yes: the week runs Monday to Sunday. US calendars "
               "end the week on Saturday."),
    "": ("No, the last day of the week is Saturday on US calendars, which start on Sunday, or Sunday where the "
         "week starts on Monday, as in most of Europe."),
}


def _first_last(s):
    m = _FIRST_LAST.search(s)
    if not m or not _only(_outside(s, m), FILLER):
        return ""
    first = m.group("pos") in ("first", "1st")
    unit, span = m.group("unit"), m.group("span")
    if span == "week":
        if unit != "day":
            return ""
        return _WEEK_START if first else _WEEK_END
    if unit == "month":
        if first:
            return "January is the first month of the year. It has 31 days, and the year starts on January 1, New Year's Day."
        return "December is the last month of the year. It has 31 days, and the year ends on December 31, New Year's Eve."
    if first:
        return "January 1, New Year's Day, is the first day of the year."
    return "December 31, New Year's Eve, is the last day of the year; at midnight the new year begins on January 1."


def _nth_month(s):
    m = _NTH_MONTH.search(s)
    if not m or not _only(_outside(s, m), FILLER):
        return ""
    word = m.group("ord")
    if word in _ORDINALS:
        i = _ORDINALS.index(word)
    else:
        i = int(re.match(r"\d+", word).group(0)) - 1
    if not 0 <= i < 12:
        return ""
    days = "28 days, or 29 in a leap year" if i == 1 else "%d days" % _MONTH_DAYS[i]
    return "%s is the %s month of the year. It has %s." % (MONTHS[i], _ORDINALS[i], days)


def _month_number(s):
    m = _MONTH_NUMBER.search(s)
    if not m or not _only(_outside(s, m), FILLER | {"number"}):
        return ""
    i = _MONTH[m.group("name") or m.group("name2")]
    return "%s is the %s month of the year, so its number is %d." % (MONTHS[i], _ORDINALS[i], i + 1)


def _checks(s):
    m = _IS_DATE_END.match(s)
    if m:
        first = m.group("pos") in ("first",)
        eve = m.group("eve")
        if eve:
            is_first = "day" in eve
        else:
            month = _MONTH[m.group("m") or m.group("m2")]
            day = int(m.group("d") or m.group("d2"))
            if (month, day) == (11, 31):
                is_first = False
            elif (month, day) == (0, 1):
                is_first = True
            else:
                is_first = None
        if first and is_first:
            return "Yes, January 1 is the first day of the year. It's New Year's Day."
        if not first and is_first is False:
            return ("Yes, the year ends on December 31, New Year's Eve, and at midnight the new year begins on "
                    "January 1.")
        if first:
            return "No, the first day of the year is January 1, New Year's Day."
        return "No, the last day of the year is December 31, New Year's Eve."
    m = _IS_MONTH_END.match(s)
    if m:
        i = _MONTH[m.group("name")]
        first = m.group("pos") == "first"
        want = 0 if first else 11
        if i == want:
            return "Yes, %s is the %s month of the year." % (MONTHS[i], "first" if first else "last")
        return "No, %s is the %s month. The %s month of the year is %s." % (
            MONTHS[i], _ORDINALS[i], "first" if first else "last", MONTHS[want])
    m = _IS_DAY_END.match(s)
    if m:
        day = m.group("name")
        if m.group("pos") == "first":
            return _FIRST_DAY_CHECK.get(day, _FIRST_DAY_CHECK[""])
        return _LAST_DAY_CHECK.get(day, _LAST_DAY_CHECK[""])
    m = _IS_WEEKDAY.match(s)
    if m:
        day = DAYS[_DAY[m.group("name")]]
        weekend = day in ("Saturday", "Sunday")
        asks_weekend = "weekend" in m.group("kind")
        if weekend:
            lead = "Yes" if asks_weekend else "No"
            return "%s, %s is part of the weekend, with %s. The weekdays are Monday to Friday." % (
                lead, day, "Sunday" if day == "Saturday" else "Saturday")
        lead = "No" if asks_weekend else "Yes"
        return "%s, %s is a weekday. The weekdays run Monday to Friday, and Saturday and Sunday make up the weekend." % (
            lead, day)
    m = _DOES_FOLLOW.match(s)
    if m:
        a, b, rel = m.group("a"), m.group("b"), m.group("rel")
        if a in _DAY and b in _DAY:
            table, names, unit = _DAY, DAYS, "day"
        elif a in _MONTH and b in _MONTH:
            table, names, unit = _MONTH, MONTHS, "month"
        else:
            return ""
        size = len(names)
        gap = (table[a] - table[b]) % size if rel == "after" else (table[b] - table[a]) % size
        if not gap:
            return ""
        if gap == 1:
            return "Yes, %s comes right %s %s." % (names[table[a]], rel, names[table[b]])
        step = 1 if rel == "after" else -1
        return "%s comes %s %ss %s %s; the %s right %s %s is %s." % (
            names[table[a]], _number_word(gap), unit, rel, names[table[b]], unit, rel, names[table[b]],
            names[(table[b] + step) % size])
    return ""


def _lists(s):
    if _WEEKEND.match(s):
        return "Saturday and Sunday make up the weekend, and Monday to Friday are the weekdays."
    m = _LIST.match(s)
    if not m:
        return ""
    what = m.group("what")
    if what == "weekdays":
        return ("The weekdays are Monday, Tuesday, Wednesday, Thursday and Friday. Saturday and Sunday make up "
                "the weekend.")
    if what.startswith("days"):
        return ("The seven days of the week are Monday, Tuesday, Wednesday, Thursday, Friday, Saturday and Sunday. "
                "Monday to Friday are weekdays, and Saturday and Sunday make up the weekend.")
    return ("The 12 months of the year, in order, are January, February, March, April, May, June, July, August, "
            "September, October, November and December.")


# A lead-in before the ask: "I'm learning about seasons in school. Which season comes after winter?" or
# "... in school and I was wondering, what month comes after May?". The ask is read on its own when the
# lead-in names no day, month or season of its own.
_WONDER = re.compile(r"^.*?\b(?:i was wondering|i am wondering|i wonder|i was curious|wondering)\b ?")
_NAMES = frozenset(list(_DAY) + list(_MONTH) + list(_SEASON))


def _named(text):
    return not _NAMES.isdisjoint(text.split())


def _readings(turn, s):
    """The message, then its last sentence, then the clause after "I was wondering"."""
    yield s
    sents = [_clean(x) for x in (turn.sentences or ()) if x.strip(" ?")]
    if len(sents) > 1 and not _named(" ".join(sents[:-1])):
        yield sents[-1]
    last = sents[-1] if sents else s
    m = _WONDER.match(last)
    if m and m.end() < len(last) and not _named(last[:m.end()]):
        yield last[m.end():]


class CalendarOrder(object):
    name = "calendar_order"
    keywords = frozenset(list(_DAY) + list(_MONTH) + list(_SEASON) + [
        "month", "months", "week", "weekday", "weekdays", "weekend", "year", "tomorrow", "yesterday"])
    priority = 5

    def propose(self, turn, ctx):
        raw = turn.raw or ""
        if len(raw) > 300:
            return []
        s = _clean(strip_acks(raw))
        if not s:
            return []
        for r in _readings(turn, s):
            if not r or len(r.split()) > 22:
                continue
            for kind, fn in (("neighbor", _neighbor), ("today", _today), ("first_last", _first_last),
                             ("nth_month", _nth_month), ("month_number", _month_number), ("check", _checks),
                             ("list", _lists)):
                text = fn(r)
                if text:
                    return [Candidate(text, SCORE, self.name, "calendar." + kind)]
        return []


MODULE = CalendarOrder()
