"""Bedtime from the user's own wake-up time: "I have to be up at 6 a.m. for work. What time should I go to
bed?", "My alarm goes off at 5:30. When should I be asleep?", "I start my shift at 7. What's a good bedtime?"

The window is computed: 7.5 to 9 hours before the wake time (five or six 90-minute cycles, inside the 7 to 9
hours most adults need), plus about 15 minutes to fall asleep. Only bedtime asks with a morning wake time the
module can read are answered, at 0.75: a time worked out from the user's own alarm beats the general bedtime
answers (sleep_aspects 0.72). Children's, teens' and pets' sleep is left to their own modules.
"""

import re

from ..compose.text import pick
from ..core.types import Candidate
from . import enough
from .sleep_aspects import NOT

SCORE = 0.75

# The ask clause asks for a bedtime: "what time should I go to bed", "when should I be asleep", "a good bedtime"
_ASK = re.compile(r"\b(?:what time|when|how early|how late|what hour)\b(?: \w+){0,5} (?:go(?:ing)? to (?:bed|sleep)"
                  r"|get(?:ting)? (?:in)?to (?:bed|sleep)|be (?:in bed|asleep|sleeping)|fall(?:ing)? asleep|sleep"
                  r"|turn in|hit the (?:hay|sack)|lights out)\b"
                  r"|\b(?:good|best|ideal|right|optimal|healthy|latest|proper|recommended|perfect) bedtime\b"
                  r"|\bwhat bedtime\b|\bbedtime (?:should|would|do you)\b")
# The wake time, on the raw message: "wake up at 6 AM", "my alarm goes off at 5:30", "need to be up by 7"
_WAKE = re.compile(r"\b(?:wake|waking|get up|getting up|be up|up|alarm\w*|start(?:s|ing)? (?:work|school|my shift))\b"
                   r"(?: (?:up|goes off|go off|is set|rings|set|for|every day|every morning|on weekdays|on workdays))*"
                   r" (?:at |by |around |about |before )?(?:" + enough._TIME + r")\b", re.I)

_TEXTS = [
    "For a {wake} wake-up, aim to be asleep between {window}: that gives you 7.5 to 9 hours, enough for most "
    "adults. Get into bed about 15 minutes earlier so you have time to drift off, and keep the same times on "
    "weekends.",
    "Aim for lights-out between {window}, which gives you 7.5 to 9 hours before your {wake} alarm and leaves about "
    "15 minutes to fall asleep. Keeping the same bedtime on weekends makes the early mornings easier.",
]


def _fmt(mins, suffix=True):
    h, m = divmod(int(mins) % 1440, 60)
    if h == 0 and m == 0:
        return "midnight"
    out = "%d%s" % (h % 12 or 12, ":%02d" % m if m else "")
    return out + (" a.m." if h < 12 else " p.m.") if suffix else out


def _window(start, end):
    """"between 9 and 10:30 p.m.", "between 11:30 p.m. and 1 a.m."."""
    a, b = _fmt(start), _fmt(end)
    if "midnight" not in (a, b) and a[-4:] == b[-4:]:
        return "%s and %s" % (_fmt(start, False), b)
    return "%s and %s" % (a, b)


def wake_minutes(raw):
    """The morning wake time in minutes after midnight, or None."""
    m = _WAKE.search(raw)
    if not m or m.group(4):  # "up at midnight" or "up at noon" is no morning alarm
        return None
    h, mins = int(m.group(1)), int(m.group(2) or 0)
    ap = (m.group(3) or "").replace(".", "").replace(" ", "").lower()
    if ap == "pm" or not 3 <= h <= 11 or mins > 59:
        return None
    return h * 60 + mins


class BedtimeCalc(object):
    name = "bedtime_calc"
    keywords = frozenset(("bed", "bedtime", "sleep", "asleep", "sleeping", "hay", "sack"))
    priority = 0

    def propose(self, turn, ctx):
        focus = turn.focus or turn.text
        if not _ASK.search(focus) or NOT.search(turn.text):
            return []
        wake = wake_minutes(turn.raw)
        if wake is None:
            return []
        text = pick(ctx.rng, _TEXTS).format(wake=_fmt(wake), window=_window(wake - 540, wake - 450))
        return [Candidate(text, SCORE, self.name, "bedtime_from_wake")]


MODULE = BedtimeCalc()
