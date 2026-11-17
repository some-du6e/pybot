"""Everyday sums told as a story: tips, discounts, sales tax, splitting a bill, items at a price
each, savings over time, hourly pay to yearly and back, and trips (time from distance and speed,
distance, average speed, fuel and fuel cost, running pace).

story_reply(raw) returns a reply or "". Each detector needs its own quantities, exactly one of
each (one amount and one percent for a discount; a distance and a speed for a trip time), plus an
explicit ask for the number ("how much", "how long", "how far", "what's the total"), so a message
that only mentions numbers ("I drive 300 miles tomorrow, any tips for staying awake?") stays
silent."""

import re

from .calc import expand_contractions
from .numbers import Q, fmt, words_to_digits

_N = r"(\d+(?:\.\d+)?)"


def _prep(raw):
    s = raw.lower().replace("’", "'")
    s = " ".join(expand_contractions(s).split())
    s = re.sub(r"(?<![\d.])(\d{1,3})((?:,\d{3})+)(?![\d])", lambda m: m.group(0).replace(",", ""), s)
    s = words_to_digits(s)
    s = re.sub(r"\bper ?cent\b", "%", s)
    return re.sub(r"(\d) %", r"\1%", s)


def _q(text):
    return Q.parse(text)


def _num_text(v, places=2):
    text, exact = fmt(v)
    if not exact and isinstance(v, Q):
        text = "{:,.{p}f}".format(float(v), p=places).rstrip("0").rstrip(".")
    return text


def round_money(v):
    """Whole dollars for estimates of $100 or more."""
    return Q(int(round(float(v)))) if float(v) >= 100 else v


def money(v, sym="$"):
    """$12, $10.80, $41,600; amounts of 1,000 or more get commas."""
    x = float(v)
    if abs(x - round(x)) < 0.005:
        return sym + "{:,}".format(int(round(x)))
    return sym + "{:,.2f}".format(x)


# ---------------------------------------------------------------- quantities

_MONEY = re.compile(r"(?:([$£€]) ?(\d+(?:\.\d+)?)(k\b)?|(?<![\w.])(\d+(?:\.\d+)?)(k)? ?(dollars|bucks|euros)\b)")
_PCT = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?)%")
_PERIOD = (r"(?:an?|per|each|every|/) ?(hour|hr|day|week|month|year|yr)\b|"
           r"\b(hourly|daily|weekly|monthly|yearly|annually|annual)\b")


def _amounts(s):
    out = []
    for m in _MONEY.finditer(s):
        if m.group(2):
            sym, val, k = m.group(1), m.group(2), m.group(3)
        else:
            sym, val, k = {"euros": "€"}.get(m.group(6), "$"), m.group(4), m.group(5)
        v = _q(val) * (Q(1000) if k else Q(1))
        out.append((v, sym, m.start(), m.end()))
    return out


_PERIOD_WORDS = {"hr": "hour", "yr": "year", "hourly": "hour", "daily": "day", "weekly": "week",
                 "monthly": "month", "yearly": "year", "annually": "year", "annual": "year"}


def _period_after(s, end):
    """(period, end) for 'an hour', 'per month', '/week', 'annually' right after an amount."""
    m = re.match(r"\s*(?:" + _PERIOD + r")", s[end:end + 16])
    if not m:
        return "", end
    word = m.group(1) or m.group(2)
    return _PERIOD_WORDS.get(word, word), end + m.end()


_ASK_MONEY = re.compile(r"\b(?:how much|what is the (?:total|final|sale|new|discounted|price|cost)|what is my|"
                        r"what would|what will|what do i|what does|what is it|how many dollars|calculate|"
                        r"what is that|total|price after|cost after)\b")


# ---------------------------------------------------------------- money stories

def _tip(s, amts, pcts):
    if not re.search(r"\btip(?:s|ping|ped)?\b", s) or len(amts) != 1:
        return ""
    base, sym = amts[0][0], amts[0][1]
    if len(pcts) == 1:
        if not _ASK_MONEY.search(s) and not re.search(r"\bwhat is (?:an? )?\d", s):
            return ""
        p = pcts[0]
        tip = base * p / Q(100)
        return "%s %s%% tip on %s is %s, so the total comes to %s." % (
            "An" if _num_text(p).startswith("8") or _num_text(p) in ("11", "18") else "A",
            _num_text(p), money(base, sym), money(tip, sym), money(base + tip, sym))
    if pcts or not re.search(r"\bhow much (?:should|do|would|to|is|for)\b.*\btip", s + " "):
        return ""
    lo, hi = base * Q(15, 100), base * Q(20, 100)
    return ("In the US, 15 to 20%% is the usual tip for good service, so on %s that's %s to %s. A 20%% tip "
            "brings the total to %s." % (money(base, sym), money(lo, sym), money(hi, sym), money(base + hi, sym)))


def _discount(s, amts, pcts):
    if len(pcts) != 1 or len(amts) != 1:
        return ""
    if not re.search(r"%\s*(?:off|discount)\b|\bdiscount of\b|\bmarked down\b|\bon sale\b|\b(?:sale|clearance)\b", s):
        return ""
    if re.search(r"\btip\b|\btax\b", s):
        return ""
    if not (_ASK_MONEY.search(s) or re.search(r"\bhow much (?:will|would|do|does|is|am)\b", s)):
        return ""
    base, sym = amts[0][0], amts[0][1]
    p = pcts[0]
    if p >= Q(100):
        return ""
    off = base * p / Q(100)
    after = base - off
    if re.search(r"\bhow much (?:will|would|do|did|can) (?:i|we|you) save\b|\bhow much is the discount\b|"
                 r"\bhow much (?:money )?(?:is|am i) sav", s):
        return "You save %s: %s%% of %s is %s, so you pay %s." % (
            money(off, sym), _num_text(p), money(base, sym), money(off, sym), money(after, sym))
    return "At %s%% off, %s comes down to %s. The discount is %s%% of %s = %s, and %s - %s = %s." % (
        _num_text(p), money(base, sym), money(after, sym), _num_text(p), money(base, sym), money(off, sym),
        money(base, sym), money(off, sym), money(after, sym))


def _tax(s, amts, pcts):
    if len(pcts) != 1 or len(amts) != 1 or not re.search(r"\b(?:sales )?tax\b|\bvat\b|\bgst\b", s):
        return ""
    if re.search(r"\btip\b|\bincome\b|\bbracket\b|\brefund\b|\bsalary\b", s):
        return ""
    if not (_ASK_MONEY.search(s) or re.search(r"\bwhat is\b|\b(?:plus|with|including|after|\+) (?:\d+(?:\.\d+)?% )?"
                                               r"(?:sales )?tax\b", s)):
        return ""
    base, sym = amts[0][0], amts[0][1]
    p = pcts[0]
    tax = base * p / Q(100)
    return "With %s%% tax, %s comes to %s: the tax is %s%% of %s = %s." % (
        _num_text(p), money(base, sym), money(base + tax, sym), _num_text(p), money(base, sym), money(tax, sym))


_PEOPLE = re.compile(r"\b(?:between|among|amongst|by|for|with)? ?(?:the )?(\d+) (?:ways|people|persons|friends|of us|"
                     r"guys|roommates|housemates|flatmates|kids|children|players|students|families|couples|coworkers|"
                     r"colleagues|adults|person)\b|\b(?:between|among|amongst) (\d+)\b")


def _split(s, amts, pcts):
    if not re.search(r"\b(?:split|splitting|share|sharing|shared|divide|divided|dividing)\b", s) or len(amts) != 1:
        return ""
    m = _PEOPLE.search(s)
    if not m:
        return ""
    n = int(m.group(1) or m.group(2))
    if n < 2 or n > 100:
        return ""
    if not re.search(r"\bhow much\b|\beach\b|\bper person\b|\bwhat (?:does|do|will|would|is)\b|"
                     r"^(?:can you |could you |please |help me )?(?:split|divide)\b", s):
        return ""
    base, sym = amts[0][0], amts[0][1]
    if pcts:
        if len(pcts) != 1 or not re.search(r"\btip\b", s):
            return ""
        p = pcts[0]
        tip = base * p / Q(100)
        total = base + tip
        return "With a %s%% tip (%s), the total is %s, so split %d ways that's %s each." % (
            _num_text(p), money(tip, sym), money(total, sym), n, money(total / Q(n), sym))
    return "Split %d ways, %s is %s each: %s ÷ %d = %s." % (
        n, money(base, sym), money(base / Q(n), sym), money(base, sym), n, money(base / Q(n), sym))


def _each(s, amts, pcts):
    m = re.search(r"(?<![\w.$])(\d+) ((?:[a-z]+ ){0,2})(?:at|for|costing|that cost|which cost) ([$£€]) ?(\d+(?:\.\d+)?) "
                  r"(?:each|apiece|a piece|per (?:item|piece|ticket|person|one))\b", s)
    if not m or pcts or len(amts) != 1:
        return ""
    if not re.search(r"\bhow much\b|\btotal\b|\bwhat (?:is|will|would|does)\b|\bcost\b", s):
        return ""
    n, noun, sym, price = int(m.group(1)), m.group(2).strip(), m.group(3), _q(m.group(4))
    if n < 2:
        return ""
    what = "%d %s" % (n, noun.split()[-1]) if noun and noun.split()[-1] not in ("of", "the", "a", "items") else \
        "%d items" % n
    return "%s at %s each come to %s: %d × %s = %s." % (what, money(price, sym), money(price * Q(n), sym), n,
                                                         money(price, sym), money(price * Q(n), sym))


# Per year: working time for pay, calendar time for spending and saving.
_PAY_YEAR = {"hour": Q(2080), "day": Q(260), "week": Q(52), "month": Q(12), "year": Q(1)}
_CAL_YEAR = {"day": Q(365), "week": Q(52), "month": Q(12), "year": Q(1)}
_PAY_WORDS = re.compile(r"\b(?:earn|earns|earning|make|makes|making|paid|salary|wage|wages|income|job|offer|"
                        r"hourly|raise|gross|take home)\b")
_RATE_ASK = re.compile(r"\bhow much\b|\bwhat (?:is|does|would|will) (?:that|this|it|my)\b|\bwhat would\b|"
                       r"\bhow many dollars\b|\bconvert\b|\bworks? out\b|\bcome to\b|\bwhat will i have\b")


def _target(s):
    """('a', unit) for 'how much is that a year', ('in', k, unit) for 'in 6 months', or None."""
    m = re.search(r"\b(?:in|after|over|within|by the end of) (?:a |an |one |(\d+) )?(day|week|month|year)s?\b", s)
    if m:
        return ("in", Q(int(m.group(1))) if m.group(1) else Q(1), m.group(2))
    for m in re.finditer(r"\b(?:a|an|per|each|every|for a|for an|/) ?(hour|day|week|month|year)\b|"
                         r"\b(hourly|daily|weekly|monthly|yearly|annually|annual)\b", s):
        word = m.group(1) or m.group(2)
        return ("a", Q(1), _PERIOD_WORDS.get(word, word))
    return None


def _rate(s, amts, pcts):
    """'$20 an hour is how much a year?', '$15 a day on lunch, how much a year?', 'save $50 a week,
    how much in 6 months?', 'how long to save $1,000 at $50 a week?'."""
    if pcts or not amts or len(amts) > 2:
        return ""
    rated = []
    for v, sym, start, end in amts:
        period, pend = _period_after(s, end)
        rated.append((v, sym, start, pend, period))
    with_period = [r for r in rated if r[4]]
    if len(with_period) != 1:
        return ""
    v, sym, start, pend, period = with_period[0]
    if len(amts) == 2:
        goal = [r for r in rated if not r[4]][0][0]
        if not re.search(r"\bhow long\b|\bhow many (?:days|weeks|months|years)\b", s) or period == "hour":
            return ""
        if not re.search(r"\bsav(?:e|es|ing)\b|\bput (?:away|aside)\b|\bset aside\b|\bpay (?:off|back)\b", s):
            return ""
        if v == Q(0) or goal <= v:
            return ""
        count = goal / v
        n = count.n // count.d + (1 if count.d > 1 else 0)
        months = Q(n) * Q(12) / _CAL_YEAR[period] if period != "month" else None
        about = ""
        if months is not None and period in ("day", "week") and months >= Q(2):
            about = ", or about %s months" % _num_text(Q(int(round(float(months) * 2)), 2))
        return "At %s a %s, reaching %s takes %d %ss%s: %s ÷ %s = %s." % (
            money(v, sym), period, money(goal, sym), n, period, about, money(goal, sym), money(v, sym),
            _num_text(count, 1))
    if not _RATE_ASK.search(s):
        return ""
    target = _target(s[:start] + " " + s[pend:])
    if target is None:
        return ""
    how, k, unit = target
    pay = bool(_PAY_WORDS.search(s)) or period == "hour" or unit == "hour"
    if (period == "hour" or unit == "hour") and not _PAY_WORDS.search(s) and "rate" not in s:
        return ""
    table = _PAY_YEAR if pay else _CAL_YEAR
    if period not in table or unit not in table or unit == period and how == "a":
        return ""
    per_year = v * table[period]
    out = per_year * k / table[unit]
    if how == "in":
        if out < v:
            return ""
        times = out / v
        span = "a %s" % unit if k == Q(1) else "%s %ss" % (_num_text(k), unit)
        verb = "Saving" if re.search(r"\bsav", s) else "At"
        if verb == "Saving":
            return "Saving %s a %s adds up to %s in %s: %s × %s = %s." % (
                money(v, sym), period, money(out, sym), span, _num_text(times, 1), money(v, sym), money(out, sym))
        return "At %s a %s, that's %s in %s: %s × %s = %s." % (
            money(v, sym), period, money(out, sym), span, _num_text(times, 1), money(v, sym), money(out, sym))
    if pay:
        basis = "40 hours a week for 52 weeks, or 2,080 hours a year"
        if period == "hour":
            lead = "%s an hour is %s a %s at full time" % (money(v, sym), money(out, sym), unit)
            if unit == "year":
                return lead + " (%s), or about %s a month, before taxes." % (basis, money(round_money(out / Q(12)), sym))
            return lead + ", based on %s." % basis
        exact = (out * Q(100)).d == 1
        return "%s a %s works out to %s%s a%s %s, based on %s, before taxes." % (
            money(v, sym), period, "" if exact else "about ", money(out if exact or out < Q(100) else round_money(out), sym),
            "n" if unit == "hour" else "", unit, basis)
    ratio = table[period] / table[unit]
    return "%s a %s comes to %s a %s: %s × %s = %s." % (
        money(v, sym), period, money(out, sym), unit, _num_text(ratio, 2), money(v, sym), money(out, sym))


# ---------------------------------------------------------------- trips

_SPEED = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?) ?(mph|miles per hour|miles an hour|mi/h|km/h|kph|kmh|"
                    r"kilometers per hour|kilometres per hour|km per hour|kilometers an hour|kilometres an hour|"
                    r"km an hour)\b")
_MPG = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?) ?(?:mpg|miles per gallon|miles to the gallon|miles a gallon)\b")
_DIST = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?)[ -]?(miles?|mi|kilometers?|kilometres?|km|kms)\b")
_TIME = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?) ?(hours?|hrs?|minutes?|mins?)\b")
_GALLON_PRICE = re.compile(r"([$£€]) ?(\d+(?:\.\d+)?) (?:a|per|/) ?gallon\b")


def _metric(unit):
    return unit.startswith("k")


def duration(hours):
    """Q hours -> '5 hours', '2 hours 30 minutes', '45 minutes' (nearest minute)."""
    minutes = int(round(float(hours) * 60))
    h, m = divmod(minutes, 60)
    parts = []
    if h:
        parts.append("%d hour%s" % (h, "" if h == 1 else "s"))
    if m:
        parts.append("%d minute%s" % (m, "" if m == 1 else "s"))
    return " ".join(parts) if parts else "under a minute"


def _trip(s, amts, pcts):
    speeds = _SPEED.findall(s)
    mpgs = _MPG.findall(s)
    rest = _MPG.sub(" ", _SPEED.sub(" ", s))
    dists = _DIST.findall(rest)
    times = _TIME.findall(rest)
    if len(dists) > 1 or len(speeds) > 1 or len(times) > 1:
        return ""
    if mpgs and dists and len(mpgs) == 1:
        if not re.search(r"\bhow (?:many|much) (?:gallons|gas|fuel|petrol)\b|\bhow much (?:will|would|does) "
                         r"(?:the |it |that )?(?:gas|fuel|petrol)|\bgas (?:cost|money|budget)\b|\bfuel cost\b", s):
            return ""
        d, du = _q(dists[0][0]), dists[0][1]
        if _metric(du):
            return ""
        gallons = d / _q(mpgs[0])
        text = "You'd need about %s gallons: %s miles ÷ %s mpg = %s." % (
            _num_text(gallons, 1), _num_text(d), _num_text(_q(mpgs[0])), _num_text(gallons, 1))
        price = _GALLON_PRICE.search(s)
        if price:
            cost = gallons * _q(price.group(2))
            text += " At %s a gallon, that's about %s." % (money(_q(price.group(2)), price.group(1)),
                                                           money(cost, price.group(1)))
        return text
    if re.search(r"\bpace\b|\bper (?:mile|km|kilometer|kilometre)\b", s) and dists and times and not speeds:
        if not re.search(r"\bwhat is my pace\b|\bwhat pace\b|\bmy pace\b|\bwhat is (?:the|that) pace\b|"
                         r"\bminutes? per (?:mile|km)\b|\bpace (?:is|would) (?:that|this)\b", s):
            return ""
        d, du = _q(dists[0][0]), dists[0][1]
        t, tu = _q(times[0][0]), times[0][1]
        minutes = t * (Q(60) if tu.startswith("h") else Q(1))
        if d == Q(0):
            return ""
        pace = minutes / d
        total_sec = int(round(float(pace) * 60))
        mm, ss = divmod(total_sec, 60)
        unit = "kilometer" if _metric(du) else "mile"
        return "That's a pace of %d:%02d per %s: %s minutes ÷ %s %ss = %s minutes per %s." % (
            mm, ss, unit, _num_text(minutes), _num_text(d), unit, _num_text(pace, 2), unit)
    if speeds and dists and not times:
        if not re.search(r"\bhow long\b|\bhow many (?:hours|minutes)\b|\bhow much time\b|\bwhat time\b", s):
            return ""
        d, du = _q(dists[0][0]), dists[0][1]
        v, vu = _q(speeds[0][0]), speeds[0][1]
        if _metric(du) != _metric(vu) or v == Q(0):
            return ""
        hours = d / v
        unit = "km" if _metric(du) else "miles"
        sp = "km/h" if _metric(vu) else "mph"
        drive = re.search(r"\b(?:driv\w*|car|road|highway|freeway|motorway|bus|truck|motorcycle)\b", s) or v >= Q(25)
        return "At %s %s, %s %s takes %s: %s ÷ %s = %s hours. %s" % (
            _num_text(v), sp, _num_text(d), unit, duration(hours), _num_text(d), _num_text(v), _num_text(hours, 2),
            "Allow extra time for traffic and stops." if drive else "Allow a little extra for breaks.")
    if speeds and times and not dists:
        if not re.search(r"\bhow far\b|\bhow many (?:miles|km|kilometers|kilometres)\b|\bwhat distance\b", s):
            return ""
        v, vu = _q(speeds[0][0]), speeds[0][1]
        t, tu = _q(times[0][0]), times[0][1]
        hours = t / (Q(60) if tu.startswith("m") else Q(1))
        dist = v * hours
        unit = "km" if _metric(vu) else "miles"
        sp = "km/h" if _metric(vu) else "mph"
        return "At %s %s for %s, you'd cover %s %s: %s × %s = %s." % (
            _num_text(v), sp, duration(hours), _num_text(dist, 1), unit, _num_text(v), _num_text(hours, 2),
            _num_text(dist, 1))
    if dists and times and not speeds:
        if not re.search(r"\bhow fast\b|\bwhat (?:is|was) (?:my|the|our) (?:average )?speed\b|\baverage speed\b|"
                         r"\bwhat speed\b|\bhow many (?:mph|miles per hour|km/h)\b", s):
            return ""
        d, du = _q(dists[0][0]), dists[0][1]
        t, tu = _q(times[0][0]), times[0][1]
        hours = t / (Q(60) if tu.startswith("m") else Q(1))
        if hours == Q(0):
            return ""
        speed = d / hours
        sp = "km/h" if _metric(du) else "mph"
        unit = "km" if _metric(du) else "miles"
        return "That's an average speed of %s %s: %s %s ÷ %s hours = %s." % (
            _num_text(speed, 1), sp, _num_text(d), unit, _num_text(hours, 2), _num_text(speed, 1))
    return ""


def _change(s, amts, pcts):
    """'My rent went from $1,200 to $1,300, what percent increase is that?'"""
    if len(amts) != 2 or pcts:
        return ""
    if not re.search(r"\b(?:what|which|how much of an?|by how many) (?:%|percent|percentage)(?!\w)|"
                     r"\bwhat is (?:that|this|it) (?:as an? |in )(?:%|percent|percentage)", s):
        return ""
    if not re.search(r"\b(?:increase|decrease|raise|rise|drop|change|went up|gone up|go up|went down|gone down|"
                     r"jump|cut|more|less|higher|lower|grew|fell)\b", s):
        return ""
    if re.search(r"\bfrom\b", s) and not re.search(r"\bfrom ([$£€]) ?\d", s):
        return ""
    (old, sym, _, _), (new, _, _, _) = amts
    if old == Q(0) or old == new:
        return ""
    change = new - old
    rate = abs(change) / old * Q(100)
    text, exact = fmt(rate)
    return "Going from %s to %s is a %s%s%% %s: the change is %s, and %s ÷ %s = %s." % (
        money(old, sym), money(new, sym), "" if exact else "about ", text if exact else _num_text(rate, 1),
        "increase" if change > Q(0) else "decrease", money(abs(change), sym), money(abs(change), sym),
        money(old, sym), _num_text(abs(change) / old, 3))


_DETECTORS = (_tip, _split, _discount, _tax, _each, _change, _rate, _trip)


def story_reply(raw):
    s = _prep(raw)
    if not re.search(r"\d", s):
        return ""
    amts = _amounts(s)
    pcts = [_q(m.group(1)) for m in _PCT.finditer(s)]
    for det in _DETECTORS:
        text = det(s, amts, pcts)
        if text:
            return text
    return ""
