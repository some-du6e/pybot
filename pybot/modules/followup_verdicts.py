"""Yes/no follow-ups about what the conversation is on: "Is that healthy?" after dinner ideas,
"Is it easy to install?" after a smart thermostat, "Are they expensive?" after trip ideas
(tasks #854, #938).

The ask points back ("it", "that", "they") and names only a property, so on its own it matches
no topic, and read with the earlier messages it matched the same area's list, which never says
whether the thing is healthy, easy or costly. This module answers the property:

1. the yes/no cell of the conversation's topic (pybot/topics/verdicts/), found by ranking the
   topics on the earlier user messages plus this one, when it has one for the family asked;
2. else a verdict for the family in the conversation's area (CELLS below), written to hold for
   anything in that area. "hard" goes by the verb asked: learning, setting up, upkeep, cooking,
   growing, training a pet or doing an exercise each get their own answer.

Only follow-ups: first turns return at once, so single replies never change. A message that
names its own subject ("Is it okay to nap every day?") parses with pronoun=False and is left to
the other modules, and so is a family or area with no cell here. The note is the topic id, so
the conversation layer (memory/followup.py) reads the reply as part of the conversation's area.
"""

import re

from ..core.types import Candidate
from ..memory import followup
from ..understanding import predicate
from ..understanding.live import is_live
from ..understanding.normalize import make_turn
from . import fallback, no_repeat
from .follow_up import family

SCORE_TOPIC = 0.75   # the topic's own cell: specific to the thing the chat is about
SCORE_AREA = 0.62    # an area verdict: above topical lists and fallback tips, below specific answers

_LEARN = ("It takes some practice at first, but most beginners pick up the basics within a few weeks "
          "with 15 to 30 minutes a few times a week. A beginner class, app or video series and simple "
          "first pieces make the start much easier.")
_SETUP = ("Usually not: most come with step-by-step instructions or an app that walks you through setup, "
          "and it takes well under an hour. Anything that needs new wiring, gas lines or plumbing is best "
          "left to a professional.")
_USE = ("Not really: most are made for beginners, and the app or on-screen guide walks you through the "
        "basics in a few minutes. Give it a day or two of regular use and it becomes second nature.")
_UPKEEP = ("Not really: a quick wipe or wash every week or two and a deeper clean once or twice a season "
           "keep it in good shape. Check the care label or the maker's guide for anything specific to "
           "the material.")
_MAKE = ("Not really: most home recipes need only basic ingredients and 30 to 45 minutes. Follow a "
         "well-reviewed recipe the first time, prep everything before you turn on the heat, and taste "
         "as you go.")
_GROW = ("Not really: most are forgiving if you give them the light they need, water when the top inch of "
         "soil feels dry, and use a pot with drainage holes. Overwatering kills more plants than anything "
         "else.")
_PET_CARE = ("It depends on the pet: fish, guinea pigs and cats are fairly easy once you have a routine, while "
             "puppies, rabbits and parrots need more time, training and attention. Every pet needs daily "
             "food, fresh water, cleaning and some play.")
_TRAIN = ("It takes patience, but most pets learn the basics with short daily sessions of 5 to 10 minutes, a "
          "treat or praise right after the behavior you want, and the same cue words from everyone at home.")
_EXERCISE = ("It can be tough at first, but you can scale it down: do fewer reps, slow down or try an easier "
             "version, then build up as you get stronger. Good form matters more than speed.")

# "hard to <verb>": the kind of effort asked about. The first word after "to" decides.
_VERBS = {
    "learn": _LEARN, "play": _LEARN, "master": _LEARN, "pick": _LEARN, "understand": _LEARN,
    "speak": _LEARN, "read": _LEARN, "draw": _LEARN, "paint": _LEARN, "knit": _LEARN, "sew": _LEARN,
    "sing": _LEARN, "dance": _LEARN, "ride": _LEARN, "swim": _LEARN, "skate": _LEARN, "ski": _LEARN,
    "surf": _LEARN, "code": _LEARN, "crochet": _LEARN, "juggle": _LEARN, "solve": _LEARN,
    "install": _SETUP, "set": _SETUP, "setup": _SETUP, "assemble": _SETUP, "connect": _SETUP,
    "configure": _SETUP, "mount": _SETUP, "put": _SETUP,
    "use": _USE, "operate": _USE, "navigate": _USE, "program": _USE,
    "maintain": _UPKEEP, "clean": _UPKEEP, "wash": _UPKEEP, "upkeep": _UPKEEP, "keep": _UPKEEP,
    "make": _MAKE, "cook": _MAKE, "bake": _MAKE, "prepare": _MAKE, "brew": _MAKE,
    "grow": _GROW, "plant": _GROW,
    "train": _TRAIN, "housetrain": _TRAIN, "potty": _TRAIN,
    "do": _EXERCISE, "perform": _EXERCISE, "lift": _EXERCISE, "hold": _EXERCISE,
}
# "take care of", "care for", "look after": upkeep, or pet care in a pet chat.
_CARE = re.compile(r"\b(?:take care of|care for|look after|looking after|taking care of)\b")
_HARD_TO = re.compile(r"\b(?:hard|easy|difficult|simple|tricky|tough|complicated|challenging|"
                      r"harder|easier)\s+(?:for (?:a |an )?\w+\s+)?to\s+(\w+)")
# A bare "Is it hard?": the effort the area usually means.
_HARD_AREA = {"music": _LEARN, "home": _LEARN, "edu": _LEARN, "fitness": _EXERCISE, "food": _MAKE,
              "pets": _PET_CARE, "tech": _USE}

_COST = {
    "travel": ("It depends on when and how you go: travel and places to stay cost the most in peak season "
               "and on holidays, so going off-peak, booking ahead and comparing prices keeps it affordable. "
               "Many parks, beaches and walking tours are free."),
    "tech": ("It depends on the model: budget versions cost a fraction of the flagship ones and cover the "
             "basics well. Last year's model, refurbished units and big sales like Black Friday save the "
             "most."),
    "ent": ("It can be done cheaply: many options are free or low-cost, and booking ahead, going on weekdays "
            "or looking for family deals and discount days keeps the cost down."),
    "family": ("It can be done cheaply: many options are free or low-cost, and booking ahead, going on "
               "weekdays or looking for family deals and discount days keeps the cost down."),
    "food": ("It can be pretty affordable: cooking at home with staples like rice, beans, eggs, pasta and "
             "seasonal vegetables keeps it cheap, and store brands and a weekly meal plan cut the cost "
             "further."),
    "fitness": ("It can cost very little: running, bodyweight workouts and free videos or apps cost nothing, "
                "and a basic gym membership runs about $10 to $40 a month."),
    "home": ("It depends on the size and materials: doing the simple parts yourself, shopping sales and "
             "getting at least three quotes for bigger jobs keep the cost down."),
    "pets": ("It adds up: food, supplies and routine vet care for a dog or cat usually run about $1,000 to "
             "$2,000 a year, smaller pets less, so a savings fund or pet insurance for surprise vet bills "
             "helps."),
    "fashion": ("It depends on the brand: high-street and online brands keep prices low, and thrift stores, "
                "outlets and end-of-season sales save the most on better pieces."),
    "shop": ("It depends on the brand: store brands and last season's models cost much less, and price "
             "trackers, cashback apps and big sales save the most on the rest."),
    "edu": ("It depends on the program: many online courses and library resources are free, and community "
            "colleges, scholarships and financial aid bring the cost of formal classes down."),
}

# family -> area -> cell. "hard" is chosen by verb (see _hard).
CELLS = {
    "cost": _COST,
    "healthy": {
        "food": ("It can be: build the meal around vegetables and a lean protein like chicken, fish, eggs or "
                 "beans, choose whole grains, and go easy on cheese, cream, butter and fried sides. Portion "
                 "size matters as much as the recipe."),
    },
    "safe": {
        "fitness": ("Generally, yes, if you build up gradually: warm up first, focus on good form, start "
                    "lighter or slower than you think you need, and stop if you feel sharp pain. Check with "
                    "a doctor first if you have a heart condition or an injury."),
    },
    "worth": {
        "travel": ("Usually, yes: plan two or three must-sees a day, book the popular ones ahead in busy "
                   "season, and leave time to wander, since that's often the best part of a trip."),
        "ent": ("Usually, yes, if it's something you're really into: the live atmosphere is hard to match. "
                "Book tickets and a place to stay early, since both get pricier as the date gets closer."),
    },
}


def _hard(clause, area):
    """The "hard" cell for the effort asked about, or None."""
    if _CARE.search(clause):
        return _PET_CARE if area == "pets" else _UPKEEP
    m = _HARD_TO.search(clause)
    if m:
        return _VERBS.get(m.group(1))
    return _HARD_AREA.get(area)


_DEMONSTRATIVES = frozenset(("it", "they", "them", "that", "this", "these", "those"))
_PARTICLES = frozenset(("up", "out", "together", "care", "of", "after", "for", "take", "look", "it", "them"))


def _points_back(pred):
    """Whether the ask is about the thing the chat is on: a pronoun subject ("Is that healthy?"),
    a demonstrative one ("Would that be expensive?", "Will these phones be pricey?"), or an
    infinitive with no object ("Is it easy to install?"), where "it" is the thing itself."""
    if pred.pronoun:
        return True
    words = [w for w in pred.subject.split() if w != "be"]
    if not words:
        return True
    if words[0] in _DEMONSTRATIVES:
        return len(words) <= 3
    return all(w in _VERBS or w in _PARTICLES for w in words)


def _context(history):
    return " ".join(u or "" for u, _ in history[-3:])


def _reply_areas(ctx):
    """The areas of our last reply, from the (module, entry id) no_repeat keeps for each turn:
    "that" in "Is that expensive?" is what we just suggested."""
    got = no_repeat._seen(ctx).get(len(ctx.history) - 1, {}).get(ctx.history[-1][1])
    return followup.areas(Candidate("", 0.0, got[0], got[1])) if got else frozenset()


def _cell(pred, clause, area):
    """This family's verdict for the area, or None."""
    if pred.family == "hard":
        return _hard(clause, area)
    return CELLS.get(pred.family, {}).get(area)


class FollowupVerdicts(object):
    name = "followup_verdicts"
    keywords = frozenset(("is", "are", "was", "were", "do", "does", "will", "would", "can", "could",
                          "should", "isn't", "aren't", "it", "that", "they", "these", "those", "this"))
    priority = 0

    def propose(self, turn, ctx):
        if not ctx.history or turn.qtype not in ("yesno", "opinion") or is_live(turn):
            return []
        pred = predicate.parse(turn)
        if pred is None or not _points_back(pred):
            return []
        whole = make_turn(_context(ctx.history) + " " + turn.raw)
        ranked = [t for _, t in fallback.MODULE.rank(whole)[:3]]
        for topic in ranked[:2]:
            cells = topic.slots.get("yesno")
            if topic.general or cells is None or cells.plain is not None:
                continue
            text = predicate.cell(cells, whole, ctx.rng, pred)
            if text:
                return [Candidate(text, SCORE_TOPIC, note=topic.id)]
        clause = " " + (turn.focus or turn.text) + " "
        # Our last reply's area first ("Is that expensive?" after rainy-day ideas for kids is about
        # those ideas, not the weather the message mentioned), then the conversation topic's.
        areas = sorted(_reply_areas(ctx) & followup._AREAS)
        if ranked:
            areas.append(family(ranked[0].id))
        for area in areas:
            text = _cell(pred, clause, area)
            if text:
                note = ranked[0].id if ranked and family(ranked[0].id) == area else area + ".followup_verdict"
                return [Candidate(predicate.flip(text) if pred.neg else text, SCORE_AREA, note=note)]
        return []


MODULE = FollowupVerdicts()
