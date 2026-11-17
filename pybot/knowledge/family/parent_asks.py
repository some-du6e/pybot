"""Parent and kin asks that used to get the general family reply: teen curfews, a parent who yells and
wants to stop, showing a child or partner you are really listening, a grandparent who minds the kids but
skips your rules, and kin verdicts (which twin is older, an aunt's or uncle's new spouse, the baby a parent
has with a stepparent). Picky eaters stay in parenting.py, teen anger in parenting_more.py."""

import re

from .words import KIDS, PARTNER, FAMILY, STEP

_HE = re.compile(r"\b(?:son|son's|boy|boys|he|he's|he'll|him|his|stepson|grandson|nephew)\b")
_SHE = re.compile(r"\b(?:daughter|daughter's|girl|girls|she|she's|she'll|her|stepdaughter|granddaughter|niece)\b")
_MANY = re.compile(r"\b(?:kids|children|sons|daughters|teens|teenagers|twins|boys|girls)\b")


def _pron(text):
    """(subject, object) pronouns for the child or person the message is about."""
    if _MANY.search(text):
        return "they", "them"
    he, she = _HE.search(text), _SHE.search(text)
    if he and not she:
        return "he", "him"
    if she and not he:
        return "she", "her"
    if he and she:
        return ("he", "him") if he.start() < she.start() else ("she", "her")
    return "they", "them"


def _child(text):
    for rx, name in ((r"\bmy (?:teenage |teen |little |young |oldest |youngest |eldest )?sons?\b", "your son"),
                     (r"\bmy (?:teenage |teen |little |young |oldest |youngest |eldest )?daughters?\b",
                      "your daughter"),
                     (r"\b(?:my|our) (?:kids|children|boys|girls|twins)\b", "your kids"),
                     (r"\bmy toddler\b", "your toddler")):
        if re.search(rx, text):
            return name
    return "your child"


_TIME_ASK = re.compile(r"\b(?:what time|how late|reasonable|normal|typical|fair|average|good) (?:curfew|time)|"
                       r"\bwhat (?:time|age)\b|\bhow late\b|\bcurfew (?:for|at) (?:a |an )?\d+")


def _curfew(turn, ctx):
    s, o = _pron(turn.text)
    if _TIME_ASK.search(turn.text):
        return ("Common weekend curfews are around 9 to 10 p.m. for 13 to 15-year-olds and 11 p.m. to midnight for "
                "16 and 17-year-olds, with school nights earlier, and some cities have legal curfews for minors too. "
                "Adjust for where %s's going and how %s's getting home, and ask for a text if plans "
                "change." % (s, s)).replace("they's", "they're")
    return ("Curfews work best as a deal rather than a decree: settle the time and the penalty for missing it "
            "together, before the weekend. Ask for a text the moment plans change, and let every late night cost the "
            "same amount off next weekend's curfew, calmly and without a lecture. A run of on-time nights can earn a "
            "later curfew, which gives %s a reason to keep it." % o)


def _yelling(turn, ctx):
    return ("Start by spotting your own build-up, like a clenched jaw or a rising voice, and treat it as the cue to "
            "stop talking, breathe out slowly and step back for a moment. Getting down to eye level and speaking "
            "quietly gets more cooperation than volume, and planning for flashpoints like school mornings takes off "
            "a lot of pressure. When you do blow up, circle back and make it right with %s; that repair is what "
            "teaches a different pattern than the one you grew up with." % _child(turn.text))


def _feel_heard(turn, ctx):
    s, o = _pron(turn.text)
    text = ("Show it with your body first: phone face down, eyes on %s, and no interrupting, even to help. Then sum "
            "up what you heard in a sentence, like 'Sounds like that really stung,' and check you got it right "
            "before adding anything of your own." % o)
    if re.search(r"\bteen", turn.text):
        return text + " Teens often talk more side by side, in the car or on a walk, than face to face."
    return text + " Asking 'Do you want ideas, or should I just listen?' shows the conversation is about %s." % o


def _minding_rules(turn, ctx):
    return ("Pick a calm moment away from the drop-off and start with how grateful you are for the help, which makes "
            "the rest easier to hear. Choose the two or three rules that matter most, like nap times and screen "
            "limits, and give the reason behind each, maybe on a note on the fridge. Let the small stuff go: a few "
            "extra treats at the grandparents' is part of the fun, and the big rules are what count.")


def _by_marriage(turn, ctx):
    t = turn.text
    if re.search(r"\b(?:husband|boyfriend|fiance)\b", t):
        male = True
    elif re.search(r"\b(?:wife|girlfriend|fiancee)\b", t):
        male = False
    else:
        male = bool(re.search(r"\baunt", t))
    s, title = ("he", "uncle") if male else ("she", "aunt")
    return ("Yes, %s's your %s by marriage, just as any spouse of a parent's sibling is. The title is optional, "
            "though: adults often use a new %s's first name, and kids usually follow the family's lead, so it's fine "
            "to ask what %s'd like." % (s, title, title, s))


def _parent_baby(turn, ctx):
    t = turn.text
    sib = ("sister" if re.search(r"\b(?:half sister|stepsister|step sister|sister|daughter|girl|she)\b", t) and not
           re.search(r"\b(?:half brother|stepbrother|step brother|brother|son|boy|he)\b", t) else
           "brother" if re.search(r"\b(?:half brother|stepbrother|step brother|brother|son|boy|he)\b", t) and not
           re.search(r"\b(?:sister|daughter|girl|she)\b", t) else "sibling")
    parent = ("mom" if re.search(r"\bmy (?:mom|mum|mother|mama)\b", t) else
              "dad" if re.search(r"\bmy (?:dad|father|papa)\b", t) else "parent")
    return ("That baby is your half-%s: the two of you have one parent in common, your %s. A step-sibling would be "
            "a child your stepparent had from an earlier relationship, related to you only through the marriage. "
            "Half-siblings are blood relatives, and most families drop the 'half' and just say sister or "
            "brother." % (sib, parent))


_TEEN_KIDS = KIDS + ["teenage", "teenaged", "16 year old", "17 year old", "15 year old", "14 year old"]
_HOME_NOT = ["coworker*", "co worker*", "colleague*", "boss", "manager", "employee*", "client*", "customer*",
             "teacher*", "student*", "classmate*", "dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten*"]

ENTRIES = [
    {"id": "family.parenting.curfew",
     "any": ["curfew", "curfews", "home on time", "comes home late", "coming home late", "came home late",
             "stays out late", "staying out late", "stay out late", "stays out too late", "how late should my",
             "how late can my", "what time should my", "home by midnight", "home by 10", "home by 11"],
     "also": [_TEEN_KIDS],
     "not": _HOME_NOT + ["lockdown", "venue", "concert", "hotel", "city curfew", "dorm", "college"],
     "answers": [_curfew],
     "ask": ""},
    {"id": "family.parenting.stop_yelling",
     "any": ["stop yelling", "stop shouting", "stop screaming", "yell at my", "yelling at my", "shout at my",
             "shouting at my", "scream at my", "screaming at my", "yell at them", "yelling at them", "yell at him",
             "yell at her", "yelling at him", "yelling at her", "lose my temper", "losing my temper",
             "lost my temper", "snap at my", "snapping at my", "snapped at my", "i yell", "i yelled", "i shout",
             "i keep yelling", "catch myself yelling", "catch myself doing", "repeat the pattern",
             "repeating the pattern", "repeating that pattern", "repeating the same", "same pattern",
             "break the cycle", "breaking the cycle", "like my dad did", "like my mom did", "like my parents did",
             "turning into my mom", "turning into my dad", "becoming my mom", "becoming my dad", "calm parent",
             "calmer parent", "more patient with my", "less angry with my", "angry with my kids"],
     "also": [KIDS + ["parent", "parenting", "my kids", "as a mom", "as a dad", "as a parent"]],
     "not": _HOME_NOT + PARTNER + ["yells at me", "yell at me", "keeps yelling at me", "screams at me",
                                   "shouts at me", "yelling at me", "screaming at me", "shouting at me",
                                   "my teen yells", "my son yells", "my daughter yells", "my kids yell"],
     "answers": [_yelling],
     "ask": ""},
    {"id": "family.communication.feel_heard",
     "any": ["never listen", "do not listen to him", "do not listen to her", "do not listen to them",
             "not listening to him", "not listening to her", "not listening to them", "listen to him",
             "listen to her", "listen to them", "hearing what", "hear what he", "hear what she", "hear what they",
             "really hear", "really hearing", "feel heard", "felt heard", "feels heard", "feel listened to",
             "show him i", "show her i", "show them i", "i am listening", "i am really listening",
             "actually listening", "really listening"],
     "also": [KIDS + PARTNER + FAMILY],
     "not": _HOME_NOT + ["music", "song*", "podcast*", "audiobook*", "hearing aid*", "hearing loss", "hearing test",
                         "deaf", "ear", "ears", "doctor"],
     "answers": [_feel_heard],
     "ask": ""},
    {"id": "family.grandparents.minding_rules",
     "any": ["rules", "routine", "routines", "nap", "naps", "nap time", "naptime", "screen time", "bedtime",
             "ignores our", "ignores my", "ignoring our", "ignoring my", "does not follow", "do not follow",
             "will not follow", "spoil*", "undermin*", "too much candy", "too much sugar", "junk food",
             "too many treats", "too many sweets"],
     "also": [["my mom", "my mother", "my mum", "my dad", "my father", "my parents", "my mother in law",
               "my father in law", "my in laws", "mother in law", "father in law", "in laws", "my stepmom",
               "my stepdad"],
              ["watches my", "watches the kids", "watches our", "watch my", "watch our", "watch the kids",
               "babysit*", "looks after my", "looks after our", "look after my", "takes care of my",
               "takes care of our", "minds my", "minds the kids", "childcare", "child care", "helps with the kids",
               "has the kids", "has my son", "has my daughter", "has my kids"]],
     "not": ["dog", "dogs", "puppy", "puppies", "cat", "cats", "nanny", "daycare", "my brother", "my sister"],
     "answers": [_minding_rules],
     "ask": ""},
    {"id": "family.kin.twins_older",
     "any": ["older", "oldest", "younger", "youngest", "born first", "same age", "big sister", "big brother",
             "little sister", "little brother", "elder", "eldest", "minutes before", "minutes after",
             "minutes older", "minutes younger", "who is older"],
     "also": [["twin", "twins", "twin sister", "twin brother", "twin's", "triplet", "triplets"]],
     "focus": [["older", "oldest", "younger", "youngest", "born first", "same age", "elder", "eldest",
                "big sister", "big brother", "little sister", "little brother", "minutes"]],
     "not": ["pregnan*", "expecting", "having twins", "raising twins", "twin bed", "twin beds", "twin size",
             "twin peaks", "twin towers", "twin cities", "identical", "fraternal", "my twins", "our twins"],
     "answers": ["Yes, the first-born twin is usually counted as the older one, even when the gap is only a few "
                 "minutes, and twins born either side of midnight even get different birthdays. In years you're the "
                 "same age, so it mostly comes down to bragging rights. Yoruba tradition flips it: the second-born "
                 "twin, Kehinde, is seen as the elder."],
     "ask": ""},
    {"id": "family.kin.by_marriage",
     "any": ["my uncle", "an uncle", "my aunt", "an aunt", "uncle now", "aunt now", "call him", "call her",
             "what to call", "what do i call", "what should i call", "considered my", "technically my",
             "count as my", "counts as my", "is he my", "is she my", "related to me"],
     "also": [["new husband", "new wife", "remarried", "got married", "married", "marries", "marrying",
               "new partner", "new boyfriend", "new girlfriend", "fiance", "fiancee", "husband", "wife"],
              ["aunt", "aunt's", "auntie", "aunty", "uncle", "uncle's"]],
     "focus": [["uncle", "aunt", "auntie", "call", "related", "relation", "relationship", "considered", "count",
                "counts"]],
     "not": ["great aunt", "great uncle", "my mom", "my mother", "my dad", "my father", "stepdad", "stepmom",
             "gift", "gifts", "present", "wedding gift"],
     "answers": [_by_marriage],
     "ask": ""},
    {"id": "family.kin.parent_new_baby",
     "any": ["half sister", "half brother", "half sibling", "half siblings", "stepsister", "stepbrother",
             "step sister", "step brother", "step sibling", "step siblings", "stepsibling", "related to me",
             "relation to me", "what relation"],
     "also": [["baby", "babies", "had a son", "had a daughter", "new son", "new daughter", "a child together",
               "a kid together", "pregnant", "newborn"],
              STEP + ["remarried", "new husband", "new wife", "new boyfriend", "new girlfriend", "new partner"]],
     "focus": [["is the baby", "is he my", "is she my", "is it my", "is that my", "would the baby", "would he be",
                "would she be", "will the baby", "will he be", "will she be", "what is the baby", "what relation",
                "how are we related", "related to me", "or my", "or a half", "or half", "or step", "considered"]],
     "answers": [_parent_baby],
     "ask": ""},
]
