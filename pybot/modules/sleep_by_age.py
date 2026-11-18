"""Sleep hours by age from the user's own words: "How many hours should a 2-year-old sleep?", "How much
sleep does a 6-month-old need?", "My daughter is 4. How many hours of sleep should she get?", and, after
"My son just turned 3.", a later "How much sleep does he need?".

The ranges are the American Academy of Sleep Medicine's, endorsed by the AAP: 4 to 12 months 12 to 16
hours a day with naps, 1 to 2 years 11 to 14, 3 to 5 years 10 to 13, 6 to 12 years 9 to 12 and 13 to 18
years 8 to 10; newborns sleep about 14 to 17. The general answer (most adults need 7 to 9 hours) used to
answer every age. Adults, "teens" without an age (knowledge/sleep) and pets are left alone.
"""

import re

from ..core.types import Candidate

SCORE = 0.86
HISTORY_SCORE = 0.8

_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
          "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16,
          "seventeen": 17, "eighteen": 18}
_N = r"(\d{1,2}|" + "|".join(sorted(_WORDS, key=len, reverse=True)) + r")"

# How much sleep, on the normalized ask: "how many hours should a 2 year old sleep", "how much sleep does
# she need", "hours of sleep", "enough sleep".
_ASK = re.compile(r"\bhow (?:much|many hours(?: of)?) (?:\w+ ){0,6}?(?:sleep|sleeping|rest)\b"
                  r"|\bhow many hours (?:\w+ ){0,6}?(?:sleep|sleeping|rest|in bed|a night|at night|each night"
                  r"|per night|a day)\b"
                  r"|\bhow much sleep\b|\bhours of sleep\b|\benough sleep\b"
                  r"|\bhow long should (?:\w+ ){1,5}?sleep(?: (?:at night|a night|each night|per night|in total"
                  r"|a day))? \?")
_YEARS = re.compile(r"\b" + _N + r" (?:year|yr)s? old\b")
_MONTHS = re.compile(r"\b" + _N + r" (?:month|mo)s? old\b")
# "my son is 3", "she just turned 4", "my daughter will be 2 next month"
_IS = re.compile(r"\b(?:son|daughter|kid|child|boy|girl|baby|toddler|grandson|granddaughter|nephew|niece|he|she)"
                 r" (?:\w+ ){0,2}?(?:is|turned|turns|will be|is turning) " + _N + r"\b"
                 r"(?! (?:feet|foot|ft|inches|in|cm|pounds|lbs|kg|kilos|minutes|hours|days|weeks|percent|times))")
_GROUPS = (
    (re.compile(r"\bnewborns?\b"), "newborn"),
    (re.compile(r"\b(?:infants?|bab(?:y|ies))\b"), "infant"),
    (re.compile(r"\btoddlers?\b"), "toddler"),
    (re.compile(r"\b(?:preschoolers?|preschool age|kindergartn?ers?|kindergarten)\b"), "preschool"),
    (re.compile(r"\b(?:school age|grade school(?:ers?)?|elementary school(?:ers?)?|tweens?|preteens?)\b"), "school"),
)
# Someone the user named earlier: "how much sleep does he need", "should my son get".
_POINTS_BACK = re.compile(r"\b(?:he|she|him|her|they|my son|my daughter|my kid|my child|my baby|my toddler"
                          r"|my kids|my children|the baby|the kids)\b")
_NOT = re.compile(r"\b(?:dogs?|puppy|puppies|cats?|kittens?|hamsters?|rabbits?|bunny|guinea pigs?|birds?|parrots?"
                  r"|fish|horses?|pets?|adults?|grown ups?|myself|i need|do i need|should i (?:get|sleep)"
                  r"|my (?:husband|wife|partner|boyfriend|girlfriend|mom|dad|mother|father)|elderly|seniors?"
                  r"|nap|naps|napping)\b")

_TEXTS = {
    "newborn": "{who} sleeps about 14 to 17 hours a day, in stretches of 2 to 4 hours around the clock, because "
               "newborns need to feed every few hours. Longer night stretches usually start around 3 to 4 months; "
               "until then, always lay them down on their back in their own crib.",
    "infant": "{who} needs 12 to 16 hours of sleep in 24 hours, naps included: usually 10 to 12 hours at night "
              "plus two or three daytime naps, dropping to two naps by about 9 months. Newborns sleep even more, "
              "14 to 17 hours, in short stretches.",
    "toddler": "{who} needs 11 to 14 hours of sleep in 24 hours, naps included: usually 10 to 12 hours at night "
               "plus an afternoon nap of 1 to 3 hours. Most toddlers go from two naps to one between 15 and 18 "
               "months.",
    "preschool": "{who} needs 10 to 13 hours of sleep in 24 hours, including any nap: usually 10 to 12 hours at "
                 "night, and many kids drop the afternoon nap between 3 and 5. A bedtime around 7 to 8 p.m. works "
                 "for most.",
    "school": "{who} needs 9 to 12 hours of sleep a night, so for a 7 a.m. wake-up that means asleep by about 8 to "
              "10 p.m., earlier for younger kids. Screens off an hour before bed and the same bedtime on weekends "
              "help most.",
    "teen": "{who} needs 8 to 10 hours of sleep a night, more than most adults. Puberty shifts the body clock "
            "later, so a fixed wake time, morning light and screens off an hour before bed make early school "
            "mornings easier.",
}
_WHO = {"newborn": "A newborn", "infant": "A baby", "toddler": "A toddler", "preschool": "A preschooler",
        "school": "A school-age child"}


def _num(word):
    return _WORDS.get(word) if word in _WORDS else int(word)


def _article(n, unit):
    return ("An " if str(n).startswith("8") or n in (11, 18) else "A ") + "%d-%s-old" % (n, unit)


def age_group(text):
    """(group, who) for the child a text names ("a 2 year old" -> ("toddler", "A 2-year-old")), else None."""
    m = _MONTHS.search(text)
    if m:
        months = _num(m.group(1))
        group = "newborn" if months < 4 else "infant" if months < 12 else "toddler" if months < 36 else None
        if group:
            return group, _article(months, "month")
    m = _YEARS.search(text) or _IS.search(text)
    if m:
        years = _num(m.group(1))
        group = ("toddler" if 1 <= years <= 2 else "preschool" if years <= 5 else "school" if years <= 12
                 else "teen" if years <= 18 else None)
        if group and years >= 1:
            return group, _article(years, "year")
        return None
    for rx, group in _GROUPS:
        if rx.search(text):
            return group, _WHO[group]
    return None


class SleepByAge(object):
    name = "sleep_by_age"
    keywords = frozenset(("sleep", "sleeping", "rest", "hours", "bed"))
    priority = 0

    def propose(self, turn, ctx):
        text = turn.text
        if not _ASK.search(turn.focus or text) or _NOT.search(text):
            return []
        found = age_group(text)
        score = SCORE
        if found is None:
            history = ctx.history or []
            if not history or not _POINTS_BACK.search(text):
                return []
            for said, _reply in reversed(history):
                found = age_group(" " + (said or "").lower().replace("-", " ") + " ")
                if found:
                    break
            if found is None:
                return []
            score = HISTORY_SCORE
        group, who = found
        return [Candidate(_TEXTS[group].format(who=who), score, self.name, "sleep_by_age." + group)]


MODULE = SleepByAge()
