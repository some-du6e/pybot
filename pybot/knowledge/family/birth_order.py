"""Birth order: what it is said to do to oldest, middle and youngest children, and what research finds.

Listing siblings to place yourself ("I have an older brother and a younger sister") belongs to
modules/family_relations.py, "What is birth order?" to the glossary, only children to
`family.siblings.only_child`. These entries answer trait asks ("What are middle children like?",
"Is middle child syndrome real?", "Are oldest kids more responsible?"), so a bare mention of "my
oldest son" in a parenting question never reaches them.
"""

import re

# Words that make a mention of a birth position an ask about its traits.
TRAITS = ["trait", "traits", "personality", "personalities", "characteristic*", "known for", "stereotype*", "myth",
          "theory", "research", "science", "studies", "are like", "children like", "kids like", "child like",
          "usually like", "typically like", "generally like", "normally like", "often like",
          "siblings like", "be like", "is like", "affect*", "effect*", "influence*", "shape*", "say about",
          "tend to", "more likely", "smarter", "more successful", "responsible", "bossy", "spoiled", "spoilt",
          "leader*", "pressure", "syndrome", "overlooked", "forgotten", "left out", "ignored", "invisible",
          "peacemaker*", "rebel*", "funny", "charming", "perfectionis*", "high achiev*", "achiever*", "independent",
          "competitive", "get away with", "babied", "attention", "responsibility", "responsibilities",
          "more chores", "second parent", "like a parent", "parentif*"]

_YESNO_WORDS = re.compile(r"\b(?:really|true|real|myth|exist|exists|a thing|actually)\b")
_YESNO_START = re.compile(r"(?:are|is|do|does|did|can|could|will) ")
# "Does birth order affect personality?" wants the verdict first; "I'm curious about birth order" an overview.
_EFFECT = re.compile(r"\b(?:affect|effect|influence|shape|matter|determine|impact|predict|make a difference)\w*\b"
                     r"|\b(?:really|true|real|myth|science|scientific|research|proven)\b")


def _yesno(turn):
    return bool(_YESNO_START.match(turn.focus or turn.text) or _YESNO_WORDS.search(turn.text))


_PARENT_SIDE = re.compile(r"\b(?:my|our) (?:middle|oldest|eldest|youngest|firstborn|first born) "
                          r"(?:child|kid|son|daughter|one|boy|girl)\b")


def _effects(turn, ctx):
    if _EFFECT.search(turn.focus or turn.text):
        return ("Much less than its reputation suggests. The popular idea, from psychologist Alfred Adler, is that "
                "firstborns are responsible leaders, middle children peacemakers and youngest kids charming rebels, "
                "but large studies of tens of thousands of people find almost no link with personality. The one "
                "steady finding is a small IQ edge for firstborns, a point or two.")
    return ("Birth order is your place among your siblings, and the popular theory, from psychologist Alfred Adler, "
            "says it shapes you: firstborns responsible and driven, middle children easygoing peacemakers, youngest "
            "kids outgoing and charming. Large studies find those effects on personality are tiny, though; how "
            "you're raised matters far more.")


def _middle(turn, ctx):
    t = turn.text
    if _PARENT_SIDE.search(t):
        return ("Middle kids can feel squeezed between the oldest's firsts and the baby's attention, so a little "
                "regular one-on-one time, a hobby or job that's theirs alone, and celebrating their own milestones go "
                "a long way. Try not to compare them with their siblings; many middle children grow into flexible, "
                "diplomatic adults.")
    if _yesno(turn):
        return ("Not as a real condition: 'middle child syndrome' is a popular idea, not a diagnosis, and large "
                "studies find birth order has almost no effect on personality. Some middle kids do feel overlooked "
                "between the oldest's firsts and the baby's attention, and the stereotype says they grow into "
                "easygoing, diplomatic peacemakers.")
    return ("Middle children are often described as easygoing, flexible peacemakers who are good at negotiating and "
            "close to their friends, since they grow up between an older sibling's privileges and the baby's "
            "attention. 'Middle child syndrome', feeling overlooked, is a popular idea rather than a diagnosis, and "
            "big studies find birth order barely shapes personality.")


_LOAD = re.compile(r"\b(?:responsibilit(?:y|ies)|more chores|second parent|like a parent|parentif\w*)\b")


def _oldest(turn, ctx):
    t = turn.text
    if re.search(r"\b(?:eldest|oldest) daughters? syndrome\b", t):
        return ("Eldest daughter syndrome is a popular, not medical, name for the load some oldest girls carry: "
                "helping raise younger siblings, being the family's reliable one, and feeling they must be perfect, "
                "which can lead to burnout and trouble saying no. Setting limits and letting others share the "
                "work helps.")
    if _LOAD.search(t) and not _PARENT_SIDE.search(t):
        return ("Often, yes: oldest children are usually handed more responsibility, like watching younger siblings, "
                "helping with chores and setting an example, which is why many grow up reliable and organized. If "
                "the load feels unfair, it's okay to tell your parents and ask for it to be shared more evenly.")
    if _PARENT_SIDE.search(t):
        return ("Oldest kids often carry extra expectations, like setting an example and helping with younger "
                "siblings, so give them some privileges that come with being older, time alone with you, and room to "
                "make mistakes. Ask for help with siblings sometimes rather than making it their job.")
    if _yesno(turn):
        return ("Only slightly, if at all: oldest kids often get more responsibility, like minding younger siblings, "
                "so they're seen as more mature and driven, but big studies of thousands of people find birth order "
                "barely changes personality. The one steady difference is a small IQ edge for firstborns, about a "
                "point or two.")
    return ("Firstborns are often described as responsible, conscientious and driven, natural leaders who like rules "
            "and doing things right, since they have their parents' full attention at first and often help with "
            "younger siblings. Large studies find the personality differences are tiny, though; the steady one is a "
            "slight IQ edge of a point or two.")


def _youngest(turn, ctx):
    t = turn.text
    if _PARENT_SIDE.search(t):
        return ("It's natural to relax a little with the last child, but youngest kids still need age-right chores "
                "and the same rules their siblings had, so they don't get stuck as 'the baby'. Celebrate their own "
                "firsts, even when you've seen them before, and give them a little one-on-one time.")
    if _yesno(turn):
        return ("Not in any lasting way: parents are often more relaxed with the last child, so the baby of the "
                "family may get more freedom, but large studies find birth order has almost no effect on "
                "personality. Youngest kids are often described as outgoing, funny and charming, which is a "
                "stereotype more than a rule.")
    return ("Youngest children are often described as outgoing, funny and charming, a bit more carefree and "
            "rebellious, since parents tend to be more relaxed by the last child and the baby of the family learns "
            "to win attention. Research finds birth order barely shapes personality, though, so these are "
            "stereotypes more than rules.")


ENTRIES = [
    {"id": "family.birth_order.effects",
     "any": ["birth order", "birth orders", "order of birth", "birth position", "sibling order", "birth order theory"],
     "not": ["only child", "only children"],
     "answers": [_effects],
     "ask": ""},
    {"id": "family.birth_order.middle",
     "any": ["middle child", "middle children", "middle kid", "middle kids", "middle sibling", "middle siblings",
             "middle child syndrome", "middle children syndrome", "middle born", "middle borns", "middle daughter",
             "middle son", "middle daughters", "middle sons"],
     "also": [TRAITS],
     "answers": [_middle],
     "ask": ""},
    {"id": "family.birth_order.oldest",
     "any": ["firstborn", "firstborns", "first born", "first borns", "oldest child", "oldest children", "oldest kid",
             "oldest kids", "oldest sibling", "oldest siblings", "eldest child", "eldest children", "eldest kid",
             "eldest kids", "eldest sibling", "eldest siblings", "eldest daughter", "eldest daughters",
             "oldest daughter", "oldest daughters", "eldest son", "oldest son", "eldest daughter syndrome",
             "the oldest of", "the eldest of", "oldest in my family", "eldest in my family", "oldest in the family",
             "eldest in the family"],
     "also": [TRAITS],
     "not": ["baby", "babies", "newborn", "pregnan*", "expecting"],
     "answers": [_oldest],
     "ask": ""},
    {"id": "family.birth_order.youngest",
     "any": ["youngest child", "youngest children", "youngest kid", "youngest kids", "youngest sibling",
             "youngest siblings", "baby of the family", "youngest in my family", "youngest in the family",
             "youngest of", "last born", "lastborn", "lastborns", "last borns", "youngest daughter", "youngest son"],
     "also": [TRAITS],
     "answers": [_youngest],
     "ask": ""},
]
