"""Sports news shared without a question: react first, add one useful point, ask a follow-up.

"My team just won the championship!", "We lost our soccer game today and I feel terrible.", "I
finally ran my first 5K!", "I just signed up for my first triathlon.", "My son made the varsity
team!", "I got cut from the team.", "I scored my first goal!". The person is echoed from the
user's words ("your son ... he"). Messages that ask something or state a need (how, what, should,
any tips) are left to the sports module and the knowledge entries.
"""

import re

from ..core.types import Candidate
from . import sports

SCORE = 0.87   # above the live module's "I can't see live scores" for a game that is over

_OPENER = re.compile(r"^(?:(?:so|well|guess what|omg|wow|yay|yes|finally|today|tonight|yesterday|last night|this weekend)\s+)+")
_WHO = re.compile(r"^(i|we|my team|our team|my (?:son|daughter|kid|boy|girl|husband|wife|brother|sister|friend|partner)"
                  r"(?:'s team)?|our (?:son|daughter|kid)(?:'s team)?)\b")
_HE = {"son", "boy", "husband", "brother"}
_SHE = {"daughter", "girl", "wife", "sister"}
_NEED = re.compile(r"\b(?:how|what|which|where|should|could you|can you|any (?:tips|advice|ideas)|tips|advice|help|"
                   r"need to|want to know|wondering|not sure|recommend\w*)\b")

_GAME_WORDS = (r"game|games|match|matches|final|finals|championship|championships|title|tournament|playoffs?|semis|"
               r"semifinals?|league|cup|meet|race|state|regionals|sectionals|division|conference|series|bowl")
_GAME = "(?:" + _GAME_WORDS + ")"
# Wins and losses that are not sport.
_NOT_SPORT = re.compile(r"\b(?:lottery|raffle|bet|bets|election|case|lawsuit|bid|auction|argument|contract|award|prize|"
                        r"scholarship|grant|custody|job|deal|client|account|weight|pounds|money|keys|phone|wallet|"
                        r"spelling bee|debate|video game|board game|card game|chess)\b")
# Joining a league, team or club counts only when a sport is named ("a soccer league", "a run club").
_SPORTY = re.compile(r"\b(?:sport|sports|rec league|run club|running club|running group|rec team|intramural)\b")
_KINDS = [
    ("cut", re.compile(r"\b(?:got|was|were|been|get) cut from (?:the|my|his|her|our) (?:\w+ ){0,2}(?:team|squad|roster)\b|"
                       r"\bdid not make (?:the|varsity|my|his|her) (?:\w+ ){0,2}(?:team|squad|cut|roster)\b")),
    ("made_team", re.compile(r"\bmade (?:the|his|her|my|our) (?:\w+ ){0,2}(?:team|squad|varsity|roster|cut|travel team|"
                             r"all stars)\b|\bmade (?:varsity|jv|all stars)\b")),
    ("first_race", re.compile(r"\b(?:ran|finished|completed|did|crossed the finish line of|survived) (?:my|our|his|her|a|an|the) "
                              r"(?:very )?first (5k|10k|half marathon|marathon|triathlon|ironman|ultramarathon|ultra|race|"
                              r"sprint triathlon|obstacle race|spartan race|century ride|5 k|10 k)\b|\b(?:ran|finished|completed) "
                              r"(?:a|my|the) (5k|10k|half marathon|marathon|triathlon|ironman|ultramarathon)\b")),
    ("signed_up", re.compile(r"\b(?:signed up for|registered for|entered|signed up to run|am signed up for|got a spot in|"
                             r"joined) (?:my|our|a|an|the) (?:very )?(?:first )?(?:\w+ ){0,2}(5k|10k|half marathon|"
                             r"marathon|triathlon|ironman|race|tournament|league|team|meet|club)\b")),
    ("scored", re.compile(r"\bscored (?:my|his|her|a|an|the|our) (?:very )?(?:first )?(?:\w+ )?(goal|touchdown|basket|try|"
                          r"hat trick|three pointer|field goal|century|run)\b|"
                          r"\b(?:hit|got|made|bowled|shot) (?:my|his|her|a|an|the|our) (?:very )?(?:first )?(home run|homer|"
                          r"hole in one|three pointer|grand slam|birdie|eagle|perfect game|300 game|hat trick|touchdown)\b|"
                          r"\b(?:set|got|hit|ran) (?:a |my |his |her )?(?:new )?(personal best|personal record|pr|pb)\b")),
    ("lost", re.compile(r"\b(?:lost|got beat|got beaten|got crushed|were beaten|got knocked out|got eliminated|were eliminated|"
                        r"blew) (?:the|our|my|his|her|their|in the|a|today'?s?|again|badly|big)?\s?(?:\w+ ){0,3}" + _GAME + r"\b|"
                        r"\b(?:lost|got beat|got beaten|got crushed) (?:again|badly|today|tonight)\b")),
    ("won", re.compile(r"\b(?:won|clinched|took home|captured|claimed|swept) (?:the|our|my|his|her|their|a|an|first|today'?s?|"
                       r"back to back|another|gold in the|gold at the)?\s?(?:\w+ ){0,3}(?:" + _GAME_WORDS +
                       r"|medal|gold|silver|bronze|trophy|ribbon)\b")),
]


def _subject(text):
    """("you"/"your team"/"your son", pronoun, possessive) for who the news is about."""
    m = _WHO.search(text)
    if not m:
        return None
    who = m.group(1)
    if who in ("i",):
        return ("you", "you", "your")
    if who in ("we", "my team", "our team"):
        return ("your team", "you", "your")
    noun = who.split()[1].replace("'s", "")
    team = who.endswith("'s team")
    he = "he" if noun in _HE else "she" if noun in _SHE else "they"
    his = {"he": "his", "she": "her", "they": "their"}[he]
    return ("your " + noun + ("'s team" if team else ""), "they" if team else he, "their" if team else his)


def _race_next(dist):
    return {"5k": "a 10K", "5 k": "a 10K", "10k": "a half marathon", "10 k": "a half marathon",
            "half marathon": "a full marathon one day", "sprint triathlon": "an Olympic-distance triathlon",
            "triathlon": "a longer triathlon"}.get(dist, "")


def _reply(kind, m, who):
    name, pron, poss = who
    you = name == "you"
    if kind == "won":
        return ("Congratulations%s! A win like that takes a lot of practice and teamwork, so enjoy every bit of the "
                "celebration. What was the moment that turned it?" % ("" if you else " to " + name))
    if kind == "lost":
        lead = "I'm sorry, that stings" if you or name == "your team" else "That's a tough one for %s" % name
        return ("%s, especially after all the effort. Give it a day, then pick one thing to work on and one thing that "
                "went well; every team loses, and the good ones learn from it. When's the next game?" % lead)
    if kind == "first_race":
        dist = next((g for g in m.groups() if g), "race")
        label = {"5k": "5K", "5 k": "5K", "10k": "10K", "10 k": "10K"}.get(dist, dist)
        nxt = _race_next(dist)
        return ("Congratulations on finishing %s first %s! Crossing that first finish line is a big deal. Take a few "
                "easy days to recover%s. How did it feel?"
                % ("your" if you else poss, label, ", and if the bug bit, %s is a great next goal" % nxt if nxt else ""))
    if kind == "signed_up":
        thing = next((g for g in m.groups() if g), "race")
        if thing in ("league", "team", "club"):
            return ("That's great! A %s is the best way to improve, stay motivated and meet people who love the same "
                    "sport. Go in ready to learn and enjoy the first few weeks. What sport is it?" % thing)
        tip = {"triathlon": "practice the swim and a few bike-to-run sessions, since the switches surprise most beginners",
               "marathon": "follow a 16 to 20 week plan and build your long run slowly",
               "half marathon": "follow a 10 to 12 week plan and build your long run slowly"}.get(
            thing, "build up gradually and do a test run in your race-day kit")
        return "Exciting! Having a %s on the calendar is great motivation: %s. When is it?" % (thing, tip)
    if kind == "made_team":
        return ("Congratulations%s, making the team is a big achievement! Now the fun starts: show up early, keep working "
                "on the basics and enjoy being part of it. What position %s?"
                % ("" if you else " to " + name, "are you playing" if you else "will %s play" % pron))
    if kind == "cut":
        if you:
            return ("I'm sorry, that really hurts after working so hard for it. Ask the coach what to work on, keep playing "
                    "in a club or rec league, and try again next season; Michael Jordan was famously left off his high "
                    "school varsity team as a sophomore.")
        return ("I'm sorry, that's hard on %s. Let %s be disappointed for a bit, then help %s ask the coach what to work "
                "on and find a club or rec team to keep playing; lots of great players were cut early on."
                % (name, "them" if pron == "they" else ("him" if pron == "he" else "her"),
                   "them" if pron == "they" else ("him" if pron == "he" else "her")))
    if kind == "scored":
        what = next((g for g in m.groups() if g), "goal")
        if what == "hole in one":
            return ("A hole in one! Plenty of golfers never get one in a lifetime, and tradition says the lucky player "
                    "buys a round at the clubhouse. Which hole was it?")
        if what in ("personal best", "personal record", "pr", "pb"):
            return ("Congratulations on the new personal best! All those training sessions are paying off. What's the "
                    "next goal?")
        return ("Way to go! A first %s is a moment you remember for a long time. How did it happen?" % what
                if "first" in m.group(0) else "Way to go, what a moment! How did it happen?")
    return ""


class SportsNews(object):
    name = "sports_news"
    keywords = frozenset("""won win clinched lost beat beaten crushed eliminated cut made scored hit finished ran completed
        signed registered entered joined championship title medal gold trophy 5k 10k marathon triathlon ironman race
        goal touchdown homer basket hole pr pb personal""".split())
    priority = 2

    def propose(self, turn, ctx):
        text = _OPENER.sub("", turn.text)
        if "?" in text or turn.question or _NEED.search(text):
            return []
        who = _subject(text)
        if not who:
            return []
        for kind, rx in _KINDS:
            m = rx.search(text)
            if m:
                if kind in ("won", "lost") and _NOT_SPORT.search(text):
                    return []
                if kind == "signed_up" and m.group(1) in ("league", "team", "club") and not (
                        sports.find_names(turn) or _SPORTY.search(text)):
                    return []
                reply = _reply(kind, m, who)
                return [Candidate(reply, SCORE, self.name, "sports_news." + kind)] if reply else []
        return []


MODULE = SportsNews()
