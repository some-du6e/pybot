"""Is my amount enough? Sleep, water and exercise asks that give a number:

    "Lights out around 12:30, alarm at 7:15, enough?"     "Only 5 hrs most nights. Bad?"
    "My 9 year old gets 8 hours a night, enough?"         "3 bottles of water daily, enough?"
    "Gym twice a week, 45 minutes each. Enough?"          "Is 6k steps a day enough?"

The verdict is computed: the amount against the guideline for the person's age group (sleep:
AASM and CDC ranges; water: about 2 to 3 liters of fluid for adults; exercise: 150 minutes of
moderate or 75 of vigorous activity a week, or about 7,000 to 10,000 steps a day). It answers
the way the ask is framed: "enough?", "okay?" and "healthy?" get Yes for an amount in range,
"too little?" or "bad?" get No, and "too much?" asks about the top of the range.

Only yes/no asks with a number the module can read are answered, at 0.7: a computed verdict on
the user's own numbers beats any general answer about the topic.
"""

import re

from ..core.types import Candidate

SCORE = 0.7

_NUM = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
        "eleven": 11, "twelve": 12, "a couple of": 2, "a couple": 2, "a few": 3, "half an": 0.5, "an": 1, "a": 1}
_N = r"(\d+(?:\.\d+)?|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)"
_LONG_RUN = re.compile(r"\b(?:health|healthy|unhealthy|long ?term|long run|over time|in the future|years?|risks?"
                       r"|damag\w*|effects?|lifespan|shorten\w*|heart|brain|immun\w*|weight)\b", re.I)
_TOO_MUCH = re.compile(r"\btoo (?:much|many|long)\b|\boversleep\w*|\btoo late\b", re.I)
_TOO_LITTLE = re.compile(r"\btoo (?:little|few|short)\b|\bnot enough\b|\bbad\b|\bunhealthy\b|\bharm\w*|\bdangerous\b"
                         r"|\bhurt\w*|\bdamag\w*"
                         r"|\bworry\b|\bworried\b|\ba problem\b|\bconcern", re.I)
# The ask must be about the amount: "is that enough", "is 6 hours bad", "too much?"; "is that
# normal" is left to the normal-checks handler.
_ASK = re.compile(r"\b(?:enough|too (?:much|many|little|few|long|short)|okay|ok|fine|alright|bad|healthy|unhealthy"
                  r"|good|a problem|harmful|sufficient|adequate)\b", re.I)

# "Will 6 hours a night hurt my health?": a harm ask, judged on sleep hours only (not steps or water)
_HURT = re.compile(r"\b(?:dangerous|hurt\w*|harm\w*|damag\w*)\b", re.I)

# ---- sleep
_SLEEP = re.compile(r"\b(?:sleep\w*|slept|asleep|bed|bedtime|nap|night|nights)\b", re.I)
_HOURS = re.compile(_N + r"(?: and a half| and half|\.5)? ?(?:hours?|hrs?|h)\b", re.I)
_HALF = re.compile(r"and (?:a )?half|\.5", re.I)
_NAP = re.compile(r"\b(?:nap|naps|napping|napped|siestas?|doze|dozing)\b", re.I)
_BARE = re.compile(r"\b(?:sleep|sleeps|slept|sleeping|get|getting) (?:only |about |around |roughly |maybe |just |like )?"
                   + _N + r"( and a half)?(?: (?:a night|each night|every night|per night|on weeknights|most nights))?"
                   r"(?= ?(?:[.,;!?]|and |but |$|a night|each night|every night|per night))", re.I)
_OTHER = re.compile(r"\b(?:work\w*|study\w*|drive|driving|commut\w*|train\w*|practi[cs]\w*|exercis\w*|run\w*|walk\w*"
                    r"|screen|watch\w*|play\w*|sit|sitting|shift)\b(?: \w+)?\s*$", re.I)
_TIME = r"(\d{1,2})(?:[:.](\d\d))? ?(a\.? ?m\.?|p\.? ?m\.?)?|(midnight|noon)"
_BED = re.compile(r"\b(?:go(?:es)? to (?:bed|sleep)|going to (?:bed|sleep)|get to (?:bed|sleep)|fall asleep|falls asleep"
                  r"|in bed|bedtime is|to bed|to sleep|sleep|sleeps|asleep|lights out)\b (?:at |around |about |by |from |"
                  r"usually at |at around |at about )?(?:" + _TIME + r")", re.I)
_WAKE = re.compile(r"\b(?:wake up|wakes up|waking up|woke up|wake|wakes|get up|gets up|getting up|up|until|till|to"
                   r"|alarm(?: goes off| is set for| rings| set for)?)\b (?:at |"
                   r"around |about |by |at around |at about )?(?:" + _TIME + r")", re.I)
_AGE = [  # (pattern, group name, low, high)
    (re.compile(r"\b(?:newborn|new born|new baby|(?:\d|one|two|three) (?:week|month)s? old)\b", re.I), "newborns", 14, 17),
    (re.compile(r"\b(?:baby|infant|\d{1,2} months? old)\b", re.I), "babies", 12, 16),
    (re.compile(r"\b(?:toddler|(?:1|2|one|two)[ -]years?[ -]old)\b", re.I), "toddlers", 11, 14),
    (re.compile(r"\b(?:preschooler|(?:3|4|5|three|four|five)[ -]years?[ -]old)\b", re.I), "preschoolers", 10, 13),
    (re.compile(r"\b(?:(?:6|7|8|9|10|11|12|six|seven|eight|nine|ten|eleven|twelve)[ -]years?[ -]old"
                r"|grade schooler|in (?:first|second|third|fourth|fifth|sixth) grade)\b", re.I), "school-age children", 9, 12),
    (re.compile(r"\b(?:teen|teens|teenager|teenagers|adolescent|(?:13|14|15|16|17|thirteen|fourteen|fifteen|sixteen"
                r"|seventeen)[ -]years?[ -]old|high school\w*|i am (?:13|14|15|16|17)|i'm (?:13|14|15|16|17))\b", re.I),
     "teens", 8, 10),
    (re.compile(r"\b(?:i am|i'm|im) (?:6[5-9]|[7-9]\d)\b|\b(?:retired|senior|over 65|in my (?:70s|80s|seventies|eighties))\b",
                re.I), "adults over 65", 7, 8),
]


def _num(s):
    s = s.lower()
    return float(_NUM[s]) if s in _NUM else float(s)


def _clock(h, m, ap, word, evening):
    """Hours after noon of the day before (0..24): bedtimes are evening, wake times morning."""
    if word:
        return 12.0 if word.lower() == "midnight" else 0.0
    h, m = int(h) % 12, int(m or 0) / 60.0
    ap = (ap or "").replace(".", "").replace(" ", "").lower()
    if ap == "pm":
        t = h
    elif ap == "am":
        t = h + 12
    else:
        t = h if (evening and h >= 6) else h + 12   # "bed at 11", "up at 7"
    return t + m


def sleep_hours(raw):
    """(hours, from_times) slept per night from the message, or None."""
    bed = _BED.search(raw)
    wake = _WAKE.search(raw, bed.end()) if bed else None
    if bed and wake:
        b = _clock(bed.group(1), bed.group(2), bed.group(3), bed.group(4), True)
        w = _clock(wake.group(1), wake.group(2), wake.group(3), wake.group(4), False)
        if 2 <= w - b <= 16:
            return w - b, True
    m = _BARE.search(raw)
    if m:   # "sleep 6", "get about 7 a night"
        return _num(m.group(1)) + (0.5 if m.group(2) else 0), False
    for m in _HOURS.finditer(raw):
        # "I work 10 hours and sleep 6": the amount next to a sleep word, not after a work word
        if _OTHER.search(raw[max(0, m.start() - 16):m.start()]):
            continue
        # "I nap for two hours every afternoon": a nap's length, not the night's sleep
        if _NAP.search(raw[max(0, m.start() - 20):m.end() + 12]):
            continue
        if _SLEEP.search(raw[max(0, m.start() - 30):m.end() + 30]):
            h = _num(m.group(1)) + (0.5 if _HALF.search(m.group(0)) else 0)
            if 1 <= h <= 18:
                return h, False
    return None


def _group(raw):
    for rx, name, lo, hi in _AGE:
        if rx.search(raw):
            return name, lo, hi
    return "most adults", 7, 9


def _hours(h):
    return ("%g" % h) + (" hour" if h == 1 else " hours")


def _amount(h, from_times, rest):
    return ("that's about %s, %s" % (_hours(h), rest)) if from_times else ("%s is %s" % (_hours(h), rest))


def _sleep_reply(raw, focus):
    found = sleep_hours(raw)
    if found is None:
        return None
    h, ft = found
    name, lo, hi = _group(raw)
    span = "%d to %d hours" % (lo, hi)
    much, little = bool(_TOO_MUCH.search(focus)), bool(_TOO_LITTLE.search(focus))
    if lo <= h <= hi:
        return ("%s, %s. If you still feel tired, look at sleep quality: keep the same schedule every day, keep the "
                "room dark and cool, and cut caffeine after lunch."
                % ("No" if (much or little) else "Yes", _amount(h, ft, "right in the %s %s need" % (span, name))))
    if h < lo:
        verdict = ("Yes, it's on the short side" if little else "No, if anything it's on the short side" if much
                   else "Probably not")
        # "Is 5 hours a night bad for my health long-term?" asks what short nights do over the years
        cost = (", and years of short nights raise the odds of heart disease, type 2 diabetes and weight gain, "
                "weaken your immune system and dull memory and mood" if _LONG_RUN.search(focus)
                else ", and running short every night adds up")
        return ("%s: %s%s. Try moving bedtime 15 to 30 minutes earlier and keeping the same wake-up time, even on "
                "weekends." % (verdict, _amount(h, ft, "less than the %s %s need" % (span, name)), cost))
    return ("%s: %s. Now and then that's fine, but if you regularly sleep this long and still feel tired, mention it "
            "to a doctor." % ("Yes, a little" if much else "It's a bit more than needed",
                              _amount(h, ft, "more than the %s %s usually need" % (span, name))))


# ---- water
_WATER = re.compile(r"\b(?:water|fluids?|hydrat\w*)\b|\bdrink\w* (?:about |around |only |maybe )?\d", re.I)
_VOLUME = re.compile(_N + r" ?(glasses|glass|cups?|bottles?|liters?|litres?|l|ml|milliliters?|ounces|oz)\b", re.I)
_ML = {"glass": 250, "cup": 240, "bottle": 500, "liter": 1000, "litre": 1000, "l": 1000, "ml": 1, "milliliter": 1,
       "ounce": 30, "oz": 30}


def _water_reply(raw):
    if not _WATER.search(raw):
        return None
    m = _VOLUME.search(raw)
    if not m:
        return None
    word = m.group(2).lower()
    unit = next((u for u in ("glass", "cup", "bottle", "liter", "litre", "milliliter", "ounce", "oz", "ml")
                 if word.startswith(u)), "l" if word == "l" else "")
    ml = _num(m.group(1)) * _ML.get(unit, 0)
    if not ml or ml > 10000:
        return None
    liters = ml / 1000.0
    n = ("%.1f" % liters).rstrip("0").rstrip(".")
    amount = ("about " if unit not in ("liter", "litre", "l") else "") + n + (" liter" if n == "1" else " liters")
    if liters < 1.5:
        return ("Probably not: %s is on the low side, since most adults need about 2 to 3 liters of fluid a day (8 to "
                "12 glasses), more in hot weather or when you exercise. Keep a bottle with you and have a glass with "
                "each meal; pale yellow pee means you're getting enough." % amount)
    if liters < 2:
        return ("It's close: %s covers a lot of it, and food, tea and coffee count too, but most adults do best with "
                "about 2 to 3 liters of fluid a day, more in heat or exercise. Pale yellow pee means you're on track."
                % amount)
    if liters <= 4:
        return ("Yes, %s is a healthy amount: most adults need about 2 to 3 liters of fluid a day, a bit more in hot "
                "weather or when you exercise. Pale yellow pee means you're getting enough." % amount)
    return ("That's plenty: %s is more than most people need, about 2 to 3 liters a day. Unless you're sweating a lot, "
            "there's no benefit to more, and very large amounts in a short time can be harmful." % amount)


# ---- exercise
_EXERCISE = re.compile(r"\b(?:exercis\w*|work(?:ing)? out|workouts?|gym|run|runs|running|jog\w*|walk\w*|cardio|train\w*"
                       r"|lift\w*|yoga|swim\w*|cycl\w*|bike|biking|hiit|steps)\b", re.I)
_VIGOROUS = re.compile(r"\b(?:run|runs|running|jog\w*|hiit|spin\w*|swim\w*|crossfit|sprint\w*|boxing|soccer|basketball)\b",
                       re.I)
_TIMES = re.compile(_N + r" (?:times|days|sessions|workouts)(?: a| per| each)? ?(?:week|wk)\b|\b(every day|daily|each day"
                    r"|every morning|every evening|every night)\b|\b(once|twice) a week\b", re.I)
_MINUTES = re.compile(r"(\d+(?:\.\d+)?|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|an|a|half an)"
                      r" ?(minutes?|mins?|hours?|hrs?)\b", re.I)
_STEPS = re.compile(r"(\d{1,2}(?:[ ,]?\d{3})|\d+(?:\.\d)? ?k) steps\b", re.I)


def _exercise_reply(raw):
    if not _EXERCISE.search(raw):
        return None
    st = _STEPS.search(raw)
    if st:
        s = st.group(1).lower().replace(",", "").replace(" ", "")
        steps = int(float(s[:-1]) * 1000) if s.endswith("k") else int(s)
        if steps >= 7000:
            return ("Yes, %s steps a day is a healthy amount: studies find most of the benefit for heart health and a "
                    "longer life comes by about 7,000 to 10,000 steps. Add two short strength sessions a week to keep "
                    "muscles strong." % format(steps, ","))
        return ("It's a good start: %s steps a day helps, and the benefits keep growing up to about 7,000 to 10,000 "
                "steps. Add a 10 to 15 minute walk after a meal or two and you'll get there." % format(steps, ","))
    t = _TIMES.search(raw)
    m = _MINUTES.search(raw)
    if not t or not m:
        return None
    if t.group(2):
        per_week = 7
    elif t.group(3):
        per_week = 1 if t.group(3).lower() == "once" else 2
    else:
        per_week = _num(t.group(1))
    mins = _num(m.group(1)) * (60 if m.group(2).lower().startswith(("hour", "hr")) else 1)
    if not (1 <= per_week <= 14 and 5 <= mins <= 300):
        return None
    total = per_week * mins
    vigorous = bool(_VIGOROUS.search(raw))
    need = 75 if vigorous else 150
    kind = "vigorous" if vigorous else "moderate"
    if total >= need:
        return ("Yes, that's about %d minutes a week, which meets the guideline of %d minutes of %s activity. Add two "
                "days of strength work, like squats, push-ups or weights, if you're not doing it already."
                % (total, need, kind))
    return ("It's a good start, but a little under the guideline: that's about %d minutes a week, and adults should "
            "aim for %d minutes of %s activity, plus two days of strength work. Adding one more session or 10 "
            "minutes to each gets you there." % (total, need, kind))


class Enough(object):
    name = "enough"
    keywords = frozenset(("enough", "too", "bad", "okay", "ok", "fine", "healthy", "unhealthy", "normal", "good",
                          "problem", "worried", "worry", "dangerous", "hurt", "hurting", "harm", "harmful", "damage",
                          "damaging"))
    priority = 0

    def propose(self, turn, ctx):
        focus = turn.focus or ""
        if turn.qtype not in ("yesno", "opinion"):
            return []
        raw = turn.raw
        if _ASK.search(focus):
            text = _sleep_reply(raw, focus) or _water_reply(raw) or _exercise_reply(raw)
        elif _HURT.search(focus):
            text = _sleep_reply(raw, focus)
        else:
            return []
        return [Candidate(text, SCORE)] if text else []


MODULE = Enough()
