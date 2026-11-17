"""Aunts, uncles and cousins: what they do in a family, getting closer to cousins, thanking a relative;
adoptees looking for birth relatives.

Becoming a good aunt or uncle is `family.aunt_uncle` (relationships.py); "What is the role of an
uncle?" is the glossary's `use` text for the term; who counts as a second cousin is the glossary
and modules/family_relations.py.
"""

import re

_COUSIN = ["cousin", "cousins", "cousin's", "my cousin", "first cousin", "first cousins", "second cousin",
           "second cousins"]
_AUNT_UNCLE = ["aunt", "aunts", "auntie", "aunties", "aunty", "uncle", "uncles", "aunt's", "uncle's", "auntie's",
               "great aunt", "great uncle", "godmother", "godfather", "godparent", "godparents", "godmother's",
               "godfather's"]
_HER = re.compile(r"\b(?:aunt|aunts|auntie|aunty|godmother|great aunt|female cousin)(?:'s)?\b")
_HIM = re.compile(r"\b(?:uncle|uncles|godfather|great uncle)(?:'s)?\b")


def _role(turn, ctx):
    t = turn.text
    if _HIM.search(t) and not _HER.search(t):
        who, pro = "An uncle", "he"
    elif _HER.search(t) and not _HIM.search(t):
        who, pro = "An aunt", "she"
    else:
        return ("Aunts and uncles are often a child's first close grown-up friends outside the parents: they share "
                "family stories, plan fun outings, listen without the pressure of a parent, and step in with "
                "babysitting, advice or support when times are hard. Close ones often become lifelong mentors to "
                "their nieces and nephews.")
    return ("%s is often a child's first close grown-up friend outside the parents: %s shares family stories, plans "
            "fun outings, listens without the pressure of a parent, and steps in with babysitting, advice or support "
            "when times are hard. Close ones often become lifelong mentors to their nieces and nephews."
            % (who, pro))


def _pronouns(t):
    """(object, possessive, subject) for the relative the user names: an aunt is "her", an uncle "him"."""
    him, her = _HIM.search(t), _HER.search(t)
    if him and not her:
        return "him", "his", "he"
    if her and not him:
        return "her", "her", "she"
    return "them", "their", "they"


def _thanks(turn, ctx):
    obj, pos, sub = _pronouns(turn.text)
    return ("Tell %s in a handwritten note about a specific time %s support mattered to you; people keep letters "
            "like that for years. Then make time for %s: a regular call, a lunch, or an outing %s'd love, and "
            "remember %s birthday and the little things that matter to %s." % (obj, pos, obj, sub, pos, obj))


_MEET = re.compile(r"\b(?:meet|meeting|reunite|reunion|first contact)\b")


def _birth_family(turn, ctx):
    t = turn.text
    if _MEET.search(t):
        return ("Go slowly: make first contact by letter or email, or through an intermediary, keep the first meeting "
                "short and somewhere neutral like a cafe, and bring someone supportive. Feelings can run high on both "
                "sides, so let the relationship build at its own pace; an adoption-aware counselor can help.")
    if "adopt" not in t:
        return ("A DNA test like AncestryDNA or 23andMe is the most common way people find a biological parent today, "
                "since it matches you with relatives who have tested. Your birth certificate and older relatives may "
                "hold clues too. Go gently, since contact can stir up big feelings on both sides.")
    return ("Start with the adoption agency or the court that handled your adoption, and check whether your state or "
            "country lets adult adoptees request their original birth certificate. Mutual-consent registries and DNA "
            "tests like AncestryDNA or 23andMe often connect people with birth relatives. Many adoptees find a "
            "support group or counselor helpful for the emotional side.")


ENTRIES = [
    {"id": "family.relatives.role",
     "any": ["aunt do", "uncle do", "aunts do", "uncles do", "aunts and uncles do", "auntie do", "aunt usually do",
             "uncle usually do", "aunts usually do", "uncles usually do", "role of an aunt", "role of an uncle",
             "role of aunts", "role of uncles", "role of aunts and uncles", "aunt's role", "uncle's role",
             "aunts role", "uncles role", "importance of aunts", "importance of uncles", "aunts important",
             "uncles important", "aunts matter", "uncles matter", "why are aunts", "why are uncles",
             "job of an aunt", "job of an uncle", "purpose of an aunt", "purpose of an uncle"],
     "not": ["good aunt", "good uncle", "better aunt", "better uncle", "new aunt", "new uncle", "first time aunt",
             "first time uncle", "become an aunt", "become an uncle"],
     "answers": [_role],
     "weight": 0.05,
     "ask": "Are you close with yours?"},
    {"id": "family.cousins.close",
     # "things to do with my cousins" is a list ask: family.cousin_activities (lists.py) answers it
     "any": ["get to know", "closer", "close to", "bond*", "connect*", "stay close", "keep close", "keep in touch",
             "stay in touch", "keeping in touch", "staying in touch", "staying close", "hang out", "spend time",
             "spend more time", "get together", "see each other more", "see them more", "relationship with"],
     "also": [_COUSIN],
     "not": ["marry", "marrying", "married", "dating", "date my", "crush", "related to", "what is a", "second cousin is",
             "once removed", "family tree", "fell out", "falling out", "fight*", "argu*", "estranged", "reconnect*",
             "wedding", "birthday", "gift*", "present*"],
     "answers": ["Start a cousins group chat for photos, memes and news, follow up on what's going on in their lives, "
                 "and suggest one easy plan, like a game night, a hike, a cousins' dinner or a weekend away, maybe "
                 "tied to the next family gathering. Remembering birthdays and asking about their work, kids or "
                 "hobbies builds closeness fast, and a yearly cousins' trip keeps it going."],
     "weight": 0.05,
     "ask": "Do your cousins live nearby, or are you spread out?"},
    {"id": "family.relatives.appreciation",
     "any": ["appreciat*", "thank her", "thank him", "thank them", "thank my", "grateful", "gratitude",
             "show her i care", "show him i care", "show her i love", "show him i love", "show her how much",
             "show him how much", "something nice for", "do something nice"],
     "also": [_AUNT_UNCLE],
     "not": ["gift*", "present*", "birthday", "christmas", "wedding"],
     "answers": [_thanks],
     "weight": 0.03,  # ties family.parents.appreciation, whose text is about parents
     "ask": ""},
    {"id": "family.adoption.birth_family",
     "any": ["birth parent*", "birth mother*", "birth father*", "birth mom", "birth dad", "biological parent*",
             "biological mother*", "biological father*", "biological mom", "biological dad", "bio mom", "bio dad",
             "birth family", "birth relatives", "biological family", "real parents"],
     "also": [["find", "finding", "search*", "look for", "looking for", "locate", "contact*", "reach out", "meet",
               "meeting", "reunite", "reunion", "track down", "get in touch", "learn about", "know about",
               "know more about", "information about"]],
     "not": ["dog", "dogs", "puppy", "cat", "cats", "kitten", "pet", "pets"],
     "answers": [_birth_family],
     "ask": ""},
    {"id": "family.babysitting_relative",
     "any": ["babysit*", "baby sit*", "watching my", "looking after my", "taking care of my", "watch my",
             "look after my", "take care of my"],
     "also": [["niece", "nieces", "nephew", "nephews", "niece and nephew", "grandkid", "grandkids", "grandson",
               "granddaughter", "grandchildren", "little brother", "little sister", "little cousin", "cousins",
               "godson", "goddaughter"],
              ["what can we do", "what should we do", "what could we do", "activities", "activity", "things to do",
               "ideas", "fun", "keep them busy", "keep him busy", "keep her busy", "entertain*", "plans"]],
     "answers": ["Plan a mix of active and calm: a trip to the park or playground, a simple baking project like "
                 "cookies or homemade pizza, building a blanket fort, crafts or a board game, and a movie with "
                 "popcorn to wind down. Check with the parents about bedtime, food rules and allergies first, and "
                 "keep their number handy."]},
]
