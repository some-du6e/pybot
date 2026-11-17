"""Is my screen time normal? Adult asks about hours on social media, the phone, screens, TV or online:

    "Is it normal to spend 3 hours a day on social media?"    "My screen time says 7h a day, bad?"
    "I watch about 5 hours of TV every day, is that too much?" "How much time on Instagram is too much?"
    "How much time does the average person spend on social media?"

With a number, the reply compares it with the average for that activity (social media about 2 h
20 min a day, phones about 4 h, all screens close to 7 h, TV about 3 h, online about 6.5 h) and
says what matters more than the clock. Without one, it gives the average and where the
trouble starts. Children's and teens' screen time belongs to Family, and gaming to the hobbies
entry, so both are left alone.
"""

import re

from ..core.types import Candidate

SCORE_AMOUNT = 0.7     # a verdict computed from the user's own number
SCORE_GENERAL = 0.6    # "how much is too much?": beats the scrolling tips (0.49), not a specific entry

_KIDS = re.compile(r"\b(?:kids?|child|children|son|daughter|toddlers?|teens?|teenagers?|tweens?|boy|girl"
                   r"|grandkids?|grandson|granddaughter|baby|babies|grader|preschooler|high school|middle school"
                   r"|(?:[1-9]|1[0-7]|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen"
                   r"|fourteen|fifteen|sixteen|seventeen) (?:years? old|year olds?|yr olds?|yo))\b")
_GAMING = re.compile(r"\b(?:gaming|video games?|games|gamer|fortnite|minecraft|xbox|playstation|ps5|nintendo)\b")

_SOCIAL = re.compile(r"\b(?:social media|social networks?|socials|instagram|insta|tiktok|tik tok|facebook|snapchat"
                     r"|twitter|reddit|youtube|scrolling|doomscrolling)\b")
_TV = re.compile(r"\b(?:tv|television|netflix|streaming shows|binge watching|watching shows|watch shows)\b")
_PHONE_TIME = re.compile(r"\b(?:my (?:daily |weekly )?screen time|screen time (?:says|shows|report|reports|app"
                         r"|on my phone|is at|is around|is about|is like|is \d))")
_PHONE = re.compile(r"\b(?:phone|phones|smartphone|iphone|cell|cellphone|mobile)\b")
_SCREEN = re.compile(r"\b(?:screen time|screens|a screen|the screen|in front of screens?)\b")
_COMPUTER = re.compile(r"\b(?:computer|laptop|pc|desk|monitor)\b")
_WORK = re.compile(r"\b(?:work|working|job|office|desk job)\b")
_ONLINE = re.compile(r"\b(?:online|on the internet|the internet|internet)\b")

# The ask must be about the amount.
_ASK = re.compile(r"\b(?:normal|too much|too long|too many|a lot|excessive|bad|ok|okay|fine|healthy|unhealthy"
                  r"|harmful|addict\w*|a problem|problematic|average|typical|reasonable|acceptable|worrying"
                  r"|concerning|alarming|crazy|insane|overdoing|should i worry|should i be worried|enough)\b")
_HOW_MUCH = re.compile(r"\bhow (?:much|many hours|long)\b")
_LIMIT = re.compile(r"\b(?:healthy|recommended|ideal|normal|reasonable|safe|good) (?:amount|limit|daily limit"
                    r"|number of hours)\b")
_SHOULD = re.compile(r"\bshould (?:i|you|we|adults?|people|a person)\b|\brecommended\b|\bideal\b|\bhealthy amount\b")
# The number must be time spent ("3 hours a day", "spend 5 hours", "screen time says 7h"), not how
# long a battery lasts or a download takes.
_SPEND = re.compile(r"\b(?:spend|spends|spending|spent|screen time|watch|watches|watching|watched|scroll|scrolls"
                    r"|scrolling|scrolled|binge\w*|glued)\b")
_NOT = re.compile(r"\b(?:battery|batteries|charge|charging|charger|lasts?|lasted|hot|warm|overheat\w*|download\w*"
                  r"|update\w*|install\w*|buffer\w*|delivery|shipping|flight|drive|driving|repair\w*|fix\w*)\b")
_AVERAGE = re.compile(r"\b(?:average|typical|normal|usual) (?:person|adult|american|people|user|amount|daily"
                      r"|time|screen time|hours)\b|\bdo (?:most )?people (?:spend|use|watch)\b|\bmost people\b")
_LOTS = re.compile(r"\b(?:so|too|this|that) much time\b|\ba lot of time\b|\bso (?:many|long)\b|\ball day\b")
_WORRY = re.compile(r"\b(?:worried|worry|concerned|anxious|scared|addicted|addiction)\b")

_NUMWORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
             "ten": 10, "eleven": 11, "twelve": 12, "fifteen": 15, "twenty": 20, "a couple of": 2, "a couple": 2,
             "a few": 3, "an": 1, "a": 1, "half an": 0.5}
_N = r"(\d+(?:\.\d+)?|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|twenty|a couple of|a few|an|a|half an)"
_AMOUNT = re.compile(r"(?:\b|^)" + _N + r"(?:\s*(?:to|-|or)\s*(\d+(?:\.\d+)?|two|three|four|five|six|seven|eight"
                     r"|nine|ten|eleven|twelve))?(\s*and a half|\s*and half|\.5)?\s*(hours?|hrs?|h|minutes?|mins?)\b"
                     r"(?:\s*(?:a|per|each|every)\s*(day|night|week)|\s*(daily|weekly|nightly))?")

_WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]

_ACTS = {
    "social": {
        "avg": 2.3,
        "avg_text": "the average person spends about two hours and twenty minutes a day on social media",
        "matter": "What matters more than the number is whether it crowds out sleep, work or time with people, or "
                  "leaves you feeling low.",
        "tip": "A daily limit in Screen Time (iPhone) or Digital Wellbeing (Android) and turning off most "
               "notifications make it easy to cut back.",
        "general": "There's no official limit for adults, but the average is about two hours and twenty minutes a "
                   "day, and heavy use of three hours or more is linked with worse sleep, anxiety and low mood. In "
                   "a University of Pennsylvania study, cutting back to 30 minutes a day reduced loneliness and "
                   "depression within three weeks.",
        "average": "Globally, the average person spends about two hours and twenty minutes a day on social media, "
                   "most of it on a phone, and people in their teens and twenties often spend three hours or more."},
    "phone": {
        "avg": 4.0,
        "avg_text": "the average adult spends around four hours a day on their phone",
        "matter": "The clock matters less than what it crowds out: sleep, work, exercise and time with people.",
        "tip": "Screen Time (iPhone) or Digital Wellbeing (Android) shows which apps eat the hours, and app "
               "limits plus charging the phone outside the bedroom cut it down fast.",
        "general": "There's no official limit for adults, and the average is around four hours a day on the phone. "
                   "A better test than the clock is what it crowds out: if it cuts into sleep, work, exercise or "
                   "time with people, set app limits in Screen Time or Digital Wellbeing and keep the phone out of "
                   "the bedroom.",
        "average": "The average adult spends around four hours a day on their phone, checking it dozens of times a "
                   "day, and younger adults often pass five hours. Screen Time (iPhone) or Digital Wellbeing "
                   "(Android) shows your own number."},
    "screen": {
        "avg": 7.0,
        "avg_text": "the average adult spends close to seven hours a day on screens, much of it for work",
        "matter": "Work hours are hard to avoid; for leisure, many experts suggest keeping it to about two hours a "
                  "day.",
        "tip": "Breaks matter most: every 20 minutes look 20 feet away for 20 seconds, get up every half hour, and "
               "stop screens an hour before bed.",
        "general": "There's no official limit for adults, and work screens are hard to avoid, but many experts "
                   "suggest keeping leisure screen time to about two hours a day; the average adult spends close to "
                   "seven hours a day on screens in total. Breaks matter most: use the 20-20-20 rule for your eyes, "
                   "get up every half hour and stop screens an hour before bed.",
        "average": "The average adult spends close to seven hours a day looking at screens, counting phones, "
                   "computers and TV, and much of that is for work. Leisure screen time alone is usually three to "
                   "four hours."},
    "tv": {
        "avg": 3.0,
        "avg_text": "the average American watches about three hours of TV a day",
        "matter": "The main health worry is the sitting: studies link every extra two hours of daily TV with a "
                  "higher risk of type 2 diabetes and heart disease.",
        "tip": "Getting up to move between episodes and keeping the last hour before bed screen-free helps a lot.",
        "general": "Health risks start to show past about two to three hours a day, mostly from sitting still: a "
                   "Harvard review found each extra two hours of daily TV raised the risk of type 2 diabetes by "
                   "about 20% and heart disease by 15%. The average American watches about three hours a day.",
        "average": "The average American watches about three hours of TV a day, the biggest share of leisure time, "
                   "with people over 65 watching the most, often four hours or more."},
    "online": {
        "avg": 6.5,
        "avg_text": "the average internet user is online about six and a half hours a day, counting work",
        "matter": "Time for work or study doesn't count against you; what matters is whether the rest crowds out "
                  "sleep, exercise and time with people.",
        "tip": "Screen Time or Digital Wellbeing shows where the hours go, and app limits rein in the worst ones.",
        "general": "There's no official limit for adults; the average internet user is online about six and a half "
                   "hours a day, counting work. The useful test is what it crowds out: if sleep, exercise or time "
                   "with people suffer, cut the leisure part first.",
        "average": "The average internet user is online about six and a half hours a day across phones and "
                   "computers, counting work, with social media and video taking the biggest share."},
}

_COMPUTER_WORK = ("For a desk job, eight or more hours a day at a computer is normal and not harmful in itself; the "
                  "problems come from sitting still and staring. Get up and move every 30 to 60 minutes, use the "
                  "20-20-20 rule for your eyes (every 20 minutes, look 20 feet away for 20 seconds), and set the "
                  "screen at arm's length with the top at eye level.")


def _num(s):
    s = s.strip()
    try:
        return float(s)
    except ValueError:
        return float(_NUMWORDS.get(s, 0))


def amount(raw):
    """Hours a day from "3 hours a day", "5 hrs daily", "2.5 hours", "30 minutes a day", "20 hours a week"
    (None without one)."""
    m = _AMOUNT.search(raw)
    if not m or not (m.group(5) or m.group(6) or _SPEND.search(raw)):
        return None
    n = _num(m.group(1))
    if m.group(2):
        n = (n + _num(m.group(2))) / 2.0
    if m.group(3) and "." not in m.group(1):
        n += 0.5
    if m.group(4).startswith("m"):
        n /= 60.0
    weekly = (m.group(5) or m.group(6) or "").startswith("week")
    if weekly:
        n /= 7.0
    return (n, weekly) if 0 < n <= 24 else None


def activity(text):
    if _GAMING.search(text) and not _SOCIAL.search(text):
        return ""
    if _SOCIAL.search(text):
        return "social"
    if _TV.search(text):
        return "tv"
    if _PHONE_TIME.search(text) or _PHONE.search(text):
        return "phone"
    if _COMPUTER.search(text) and _WORK.search(text):
        return "computer"
    if _SCREEN.search(text):
        return "screen"
    if _ONLINE.search(text):
        return "online"
    return ""


def _say(n):
    whole = int(n)
    if abs(n - whole) < 0.01 and 1 <= whole <= 12:
        return _WORDS[whole]
    if abs(n - whole - 0.5) < 0.01 and 1 <= whole <= 12:
        return _WORDS[whole] + " and a half"
    if n < 1:
        return "%d minutes" % round(n * 60)
    return ("%.1f" % n).rstrip("0").rstrip(".")


def _hours_phrase(n):
    said = _say(n)
    if said.endswith("minutes"):
        return said
    return said + (" hour" if said == "one" else " hours")


def verdict(act, n, focus, worried, weekly=False):
    """The reply for n hours a day of act ("20 hours a week" is said as such, with the daily figure)."""
    data = _ACTS[act]
    if weekly:
        hours = "%s a week, about %s a day," % (_hours_phrase(round(n * 7)), _hours_phrase(round(n * 2) / 2.0))
    else:
        hours = _hours_phrase(n) + " a day"
    hours = hours[0].upper() + hours[1:]
    ratio = n / data["avg"]
    normal_ask = bool(re.search(r"\b(?:normal|typical|average|usual|common)\b", focus))
    if ratio < 0.8:
        opener = ("Yes, that's normal, even a bit below average: " if normal_ask
                  else "No, %s is less than average: " % hours.lower())
        parts = [opener + data["avg_text"] + ".",
                 "As long as it isn't crowding out sleep, work or time with people, that's a healthy amount."]
    elif ratio <= 1.25:
        opener = "Yes, %s is about average: " % hours.lower() if normal_ask else "%s is about average: " % hours
        parts = [opener + data["avg_text"] + ".", data["matter"]]
    elif ratio < 2:
        parts = ["%s is more than average: %s." % (hours, data["avg_text"]), data["matter"], data["tip"]]
    else:
        parts = ["%s is well above average: %s." % (hours, data["avg_text"]), data["matter"], data["tip"]]
    if worried and ratio > 1.25:
        parts.append("It's good that you're keeping an eye on it.")
    return " ".join(parts)


class ScreenHours(object):
    name = "screen_hours"
    keywords = frozenset(("social", "media", "instagram", "insta", "tiktok", "facebook", "snapchat", "twitter",
                          "reddit", "youtube", "scrolling", "tv", "television", "netflix", "phone", "phones",
                          "smartphone", "iphone", "cell", "mobile", "screen", "screens", "computer", "laptop",
                          "online", "internet"))
    priority = 0

    def propose(self, turn, ctx):
        text = turn.text
        if _KIDS.search(text) or _NOT.search(text):
            return []
        act = activity(text)
        if not act:
            return []
        focus = turn.focus or text
        raw = (turn.raw or "").lower()
        found = amount(raw)
        n, weekly = found if found else (None, False)
        if act == "computer":
            if (n is not None and n >= 6 or _LOTS.search(text)) and _ASK.search(focus):
                return [Candidate(_COMPUTER_WORK, SCORE_GENERAL, note="screen_hours.computer_work")]
            return []
        if n is not None and _ASK.search(focus) and turn.qtype in ("yesno", "opinion", "statement", "quantity"):
            if n < 0.25:
                return []
            text_out = verdict(act, n, focus, bool(_WORRY.search(text)), weekly)
            return [Candidate(text_out, SCORE_AMOUNT, note="screen_hours.%s.amount" % act)]
        if n is None and _AVERAGE.search(focus) and (_HOW_MUCH.search(focus) or "average" in focus):
            return [Candidate(_ACTS[act]["average"], SCORE_GENERAL, note="screen_hours.%s.average" % act)]
        if n is None and ((_ASK.search(focus) or _SHOULD.search(focus)) and _HOW_MUCH.search(focus)
                          or _ASK.search(focus) and _LOTS.search(text) or _LIMIT.search(focus)):
            return [Candidate(_ACTS[act]["general"], SCORE_GENERAL, note="screen_hours.%s.general" % act)]
        return []


MODULE = ScreenHours()
