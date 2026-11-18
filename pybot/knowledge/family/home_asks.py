"""Everyday family asks that got the general family reply or a nearby wrong entry: indoor days with the
kids when the ask is not list-shaped, teaching kids to apologize and mean it, teen chores without nagging,
setting up regular grandparent childcare, a parent who just retired and feels lost, and opening up in a
family that never talks about feelings. House rules a grandparent ignores are
family.grandparents.minding_rules (parent_asks.py); paying or thanking grandparents for childcare, offline
grandparents, surprise secrets, dividing heirlooms and kids' homemade gifts are in aspects.py and
aspects_more.py."""

import re

from .lists import LISTS
from .words import GRAND, INLAW, KIDS, PARENTS, SIB

# The indoor list row's answer, for asks the examples module does not read as list asks
# ("It's pouring all weekend and the kids are home. What can we do indoors?").
_INDOOR = next(row["answers"] for row in LISTS if row["id"] == "family.indoor_activities")

_HE = re.compile(r"\b(?:dad|father|grandpa|grandfather|he|him|his|stepdad)\b")
_SHE = re.compile(r"\b(?:mom|mum|mother|grandma|grandmother|she|her|stepmom)\b")
_TEEN = ["teen", "teens", "teenager", "teenagers", "teenage", "teenaged", "teen's", "teenager's", "13 year old",
         "14 year old", "15 year old", "16 year old", "17 year old"]


def _parent_pron(text):
    """(subject, object) for the parent the message is about, from the first one named."""
    if re.search(r"\bmy (?:parents|folks|grandparents)\b", text):
        return "they", "them"
    he, she = _HE.search(text), _SHE.search(text)
    if he and (not she or he.start() < she.start()):
        return "he", "him"
    if she:
        return "she", "her"
    return "they", "them"


def _retired(turn, ctx):
    s, o = _parent_pron(turn.text)
    return ("That's a really common adjustment, since work gave %s routine, purpose and people every day. Set up "
            "something regular together, like a weekly breakfast, a walk or a class you both take, and nudge %s "
            "toward things with built-in company: volunteering, a walking or golf group, a community college course, "
            "or part-time work in a field %s loved. A project with a goal, like a garden, a family-history book or "
            "teaching the grandkids a skill, fills the space work left." % (o, o, s))


def _childcare(turn, ctx):
    kid = "the baby" if re.search(r"\b(?:baby|babies|newborn|infant)\b", turn.text) else "the kids"
    return ("Agree on the basics before the first day: which days and hours, what happens when %s or they are sick, "
            "and the handful of rules that matter most, like naps, food, car seats and screens. Leave a one-page "
            "sheet with the routine, allergies, the doctor's number and emergency contacts, and stock their place "
            "with the gear they'll need. Offer something back, whether that's money, groceries or a standing "
            "dinner, and check in after a few weeks so nobody quietly burns out." % kid)


ENTRIES = [
    {"id": "family.kids.indoor_day",
     "any": ["do indoors", "do inside", "rainy weekend", "rainy day", "rainy days", "rain all weekend",
             "raining all weekend", "rain all day", "raining all day", "pouring all weekend", "cooped up",
             "cabin fever", "stuck inside", "stuck indoors", "stuck at home", "stuck in the house", "snow day",
             "snowed in", "too cold to go out", "too hot to go out", "keep them busy inside", "keep them entertained",
             "indoor activit*", "indoor fun", "indoor games", "inside activit*", "when it rains", "when it is raining",
             "while it is raining", "rainy afternoon", "rainy saturday", "rainy sunday"],
     "also": [KIDS + ["my kids", "the kids", "boys", "girls", "my boys", "my girls", "the boys", "the girls",
                      "family", "families", "grandkids", "grandchildren", "nephew*", "niece*"]],
     "not": ["dog", "dogs", "puppy", "cat", "sick", "flu", "a fever", "high fever", "has fever", "quarantine", "covid",
             "school work", "wear",
             "clothes", "jacket", "boots", "umbrella", "raincoat", "drive", "driving", "walk to school"],
     "answers": _INDOOR,
     "ask": ""},
    {"id": "family.parenting.sincere_apology",
     "any": ["apologize", "apologise", "apologizing", "apologising", "apology", "apologies", "say sorry",
             "saying sorry", "says sorry", "say they are sorry", "say he is sorry", "say she is sorry",
             "mean it when", "actually mean it", "really mean it"],
     "also": [KIDS + ["my kids", "the kids"]],
     "not": ["apologize to my", "apologise to my", "apologize to them", "apologise to them", "apologizing to my",
             "apologize to him", "apologize to her", "my teacher", "my boss", "coworker*", "dog", "puppy",
             # the parent apologizing is family.parenting.saying_sorry
             "should i apologize", "should i apologise", "should i say sorry", "lost my temper", "lose my temper",
             "yelled at my", "snapped at my", "shouted at my", "screamed at my", "admit mistakes",
             "admit my mistakes", "parents apologize", "parents apologise", "parents say sorry"],
     "answers": ["Skip the forced 'Say sorry!', which mostly teaches kids to say the word fast. Once everyone's calm, "
                 "ask what happened and how the other child felt, then let them choose a way to make it right, like "
                 "rebuilding the tower, drawing a card or fetching an ice pack. Teach the three parts of a real "
                 "apology, 'I'm sorry I..., that wasn't okay because..., next time I'll...', and model it by "
                 "apologizing to them when you get it wrong."],
     "ask": ""},
    {"id": "family.parenting.teen_chores",
     "any": ["help around the house", "help more around", "around the house", "chore", "chores", "pitch in", "nag", "nagging", "nags", "clean their room", "clean his room", "clean her room",
             "do their laundry", "do his laundry", "do her laundry", "do the dishes", "housework"],
     "also": [_TEEN],
     "not": ["pay", "paid", "allowance", "money", "job", "jobs outside"],
     "answers": ["Agree on a few jobs that are theirs every week, like their own laundry, the dishwasher or the bins, "
                 "with a clear deadline such as 'by Saturday noon' instead of 'right now'. Then stop reminding: one "
                 "text is enough, and let natural consequences or the things they care about, like the car or late "
                 "nights out, do the work. Thanking them when it's done keeps it from feeling like a battle."],
     "ask": ""},
    {"id": "family.grandparents.childcare_setup",
     "any": ["what should we discuss", "what should we talk about", "talk about before", "discuss before",
             "things to discuss", "set expectations", "expectations", "ground rules", "how do we start", "before they start", "before she starts", "before he starts", "make it work",
             "arrangement", "set it up"],
     "also": [GRAND + PARENTS + INLAW,
              ["watch our", "watch my", "watches our", "watches my", "watch the kids", "watch the baby", "babysit*",
               "childcare", "child care", "look after", "looks after", "care for our", "care for my",
               "help with the kids", "help with the baby", "help with my toddler", "watching our", "watching my"]],
     "not": ["nanny", "daycare", "day care", "babysitter", "dog", "puppy", "cat", "ignores", "ignoring", "spoil*"],
     "answers": [_childcare],
     "ask": ""},
    {"id": "family.parents.retired",
     "any": ["lonely", "bored", "isolated", "lost", "depressed", "down", "purpose", "struggling", "adjust*",
             "do together", "spend time", "keep busy", "keep him busy", "keep her busy", "keep them busy",
             "does not know what to do", "nothing to do", "restless", "misses work", "misses working"],
     "also": [["retired", "retire", "retirement", "retiring", "retiree"], PARENTS + GRAND],
     "not": ["party", "parties", "gift*", "present*", "card", "speech", "toast", "plan for retirement",
             "save for retirement", "saving for retirement", "retirement account*", "401k", "ira", "pension"],
     "answers": [_retired],
     "ask": ""},
    {"id": "family.feelings.open_up",
     "any": ["talk about feelings", "talks about feelings", "talk about our feelings", "talk about their feelings",
             "talk about my feelings", "talk about emotions", "talks about emotions", "share feelings",
             "share my feelings", "share how i feel", "say how i feel", "open up", "opening up", "express feelings",
             "express emotions", "express my feelings", "show emotion*", "show affection", "say i love you",
             "says i love you", "emotionally distant", "not emotional", "bottle up", "bottled up"],
     "also": [PARENTS + SIB + ["family", "my family", "families", "household", "relatives"]],
     "not": ["my kids", "my son", "my daughter", "my teen", "teenager", "my child", "toddler", "therapist",
             "boyfriend", "girlfriend", "husband", "wife", "partner", "coworker*", "boss", "business", "shop",
             "store", "restaurant", "bakery", "cafe", "account", "bank", "window", "app", "pores", "hips"],
     "answers": ["Start small, with the person you feel safest with and a low-stakes moment, like a drive or a walk "
                 "where you're side by side. Share one real thing, such as 'Work has been stressing me out lately,' "
                 "and see how it lands before going deeper. In families that don't talk about feelings, love often "
                 "shows up as actions, so noticing theirs out loud helps, and a letter or text can be easier for the "
                 "big things."],
     "ask": ""},
]
