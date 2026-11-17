"""Everyday family friction told from the user's side: parents who keep arguing, parents who disapprove
of a partner or a career choice, a relative who keeps criticizing, a busy parent, a sibling who takes
your things, telling your parents you're moving out, hosting the in-laws, writing to a grandparent, a
parent giving each of several kids enough attention, and whether siblings help with loneliness. Before these entries the asks fell to the generic
"small rituals keep families close" tip.

Fights between the user's own kids are `family.siblings.fighting` (relationships.py); in-law conflict is
`family.inlaws.conflict`.
"""

import re

from .words import FAMILY, GRAND, INLAW, KIDS, PARENTS, PARTNER, SIB

_MY_PARENTS = ["my parents", "my mom and dad", "my mum and dad", "my dad and mom", "my mother and father",
               "my mom and stepdad", "my dad and stepmom", "my folks", "parents are", "parents keep", "parents always",
               "parents fight", "parents argue", "parents yell", "parents scream"]
_FIGHT = ["argu*", "fight", "fights", "fighting", "yell", "yells", "yelling", "scream*", "shout*", "bicker*"]

_HER = re.compile(r"\b(?:mom|mum|mother|mommy|mama|stepmom|stepmother|grandma|grandmother|granny|nana|aunt|"
                  r"sister|sis)(?:'s)?\b")
_HIM = re.compile(r"\b(?:dad|father|daddy|papa|stepdad|stepfather|grandpa|grandfather|grandad|granddad|uncle|"
                  r"brother)(?:'s)?\b")


def _pronouns(t):
    """(object, subject, possessive) for the one relative the user names, else "them"."""
    her, him = _HER.search(t), _HIM.search(t)
    if her and not him and not re.search(r"\b(?:parents|folks)\b", t):
        return "her", "she", "her"
    if him and not her and not re.search(r"\b(?:parents|folks)\b", t):
        return "him", "he", "his"
    return "them", "they", "their"


_IS = {"she": "she's", "he": "he's", "they": "they're"}


def _busy_parent(turn, ctx):
    obj, sub, pos = _pronouns(turn.text)
    return ("Join in what %s already doing: cook dinner together, run errands with %s, walk the dog or keep %s "
            "company while %s busy around the house. Then ask for one small regular thing, like Sunday breakfast or "
            "a weekly walk, and tell %s you miss the time together; most busy parents are glad to make room once "
            "they know." % (_IS[sub], obj, obj, _IS[sub], obj))


def _sibling_things(turn, ctx):
    obj, sub, pos = _pronouns(turn.text)
    return ("Talk to %s when you're both calm, not in the middle of a fight, and agree on a simple rule: ask first, "
            "and give things back clean and on time. Keep anything you don't want to share somewhere %s can't get "
            "to, like a box or a drawer that locks, and if it keeps happening, ask a parent to back up the rule."
            % (obj, sub))


def _letter(turn, ctx):
    obj, sub, pos = _pronouns(turn.text)
    was, has = ("were", "have") if sub == "they" else ("was", "has")
    return ("Start with a warm hello and some news from your life: school or work, a funny story, something you've "
            "been enjoying lately. Ask %s a question or two, like what %s %s like at your age, so %s %s something "
            "to write back about, and end by saying you love and miss %s. A photo or a drawing makes it extra "
            "special." % (obj, sub, was, sub, has, obj))


_ONLY_CHILD = re.compile(r"\bonly (?:child|children|kids?)\b")


def _sibling_lonely(turn, ctx):
    if _ONLY_CHILD.search(turn.text):
        return ("Not really: research finds only children are, on average, just as social, happy and well adjusted "
                "as kids with siblings, and no lonelier as adults. Friends, cousins, playdates and activities give "
                "them plenty of company, and many enjoy the extra one-on-one time with their parents.")
    return ("Often, yes: a sibling can be a built-in friend and confidant who shares your history and sticks around "
            "through big changes, and close sibling ties are linked to less loneliness at every age. It's the "
            "closeness that counts, though, so a regular call or outing with a brother or sister, or with close "
            "friends and cousins, helps most.")


ENTRIES = [
    {"id": "family.parents_arguing",
     "any": _FIGHT,
     "also": [_MY_PARENTS],
     "not": KIDS + ["divorc*", "separat*", "at me", "with me", "me and my", "and i", "my siblings", "my brother",
                    "my sister", "about me"],
     "answers": ["That's really hard to live with. Their arguments aren't your fault, and it isn't your job to fix "
                 "them. When it starts, take a break somewhere calm, like your room with headphones or a walk "
                 "outside, and at a quiet moment tell one of them how it makes you feel. If it ever turns physical "
                 "or you feel unsafe, talk to a trusted adult or a school counselor right away."],
     "ask": ""},
    {"id": "family.parents_disapprove_partner",
     "any": ["approve*", "disapprov*", "do not like my", "does not like my", "hate my", "hates my", "against my",
             "will not accept", "do not accept", "does not accept", "not accepting", "forbid*",
             "do not want me to date", "does not want me to date", "do not let me date", "will not let me date"],
     "also": [PARTNER + ["dating", "date", "relationship"],
              ["my parents", "my mom", "my mum", "my dad", "my mother", "my father", "my family", "my folks",
               "parents"]],
     "answers": ["Ask them calmly what exactly worries them, and really listen: sometimes they see something you "
                 "don't, and sometimes it's just that they don't know your partner yet. Give them easy chances to "
                 "get to know each other, like a relaxed dinner, and keep showing them you're happy and treated "
                 "well. In the end it's your choice, but staying respectful keeps the door open."]},
    {"id": "family.critical_relative",
     "any": ["critici*", "critical of me", "puts me down", "put me down", "putting me down", "judges me",
             "judging me", "judgmental", "picks on me", "picking on me", "insults me", "belittl*", "nags me",
             "nagging me", "makes fun of me", "mean comments", "rude comments", "negative comments",
             "comments about my", "makes me feel bad", "makes me feel small", "never good enough"],
     "also": [FAMILY],
     "not": INLAW + KIDS + ["coworker*", "boss", "teacher", "friend", "friends", "my parenting", "how i parent",
                            "how i raise"],
     "answers": ["Pick a calm moment and set a clear, polite boundary: 'I know you mean well, but those comments hurt, "
                 "and I'd like you to stop.' If it carries on, change the subject or step away, and spend less time "
                 "in the situations where it happens. Their criticism says more about them than about you, so lean "
                 "on the people who lift you up."]},
    {"id": "family.parent_too_busy",
     "any": ["always busy", "so busy", "too busy", "very busy", "really busy", "is busy", "are busy", "works a lot",
             "works all the time", "always working", "works late", "never home", "no time for me",
             "never has time", "does not have time", "do not have time for me", "never have time for me"],
     "also": [PARENTS],
     "not": KIDS + ["my kids", "i am busy", "i am too busy", "i work", "i am always busy"],
     "answers": [_busy_parent]},
    {"id": "family.sibling_takes_things",
     "any": ["borrow*", "takes my", "taking my", "took my", "steals my", "stealing my", "stole my", "goes in my room",
             "comes in my room", "comes into my room", "going through my", "goes through my", "went through my",
             "reads my", "uses my", "using my", "touches my", "without asking", "without permission",
             "breaks my", "broke my", "ruins my", "ruined my"],
     "also": [SIB],
     "not": KIDS + ["money", "cash", "loan", "my kids", "pay me back", "owes me"],
     "answers": [_sibling_things]},
    {"id": "family.moving_out_tell_parents",
     "any": ["moving out", "move out", "leaving home", "leave home", "my own place", "my own apartment",
             "moving in with my", "move in with my"],
     "also": [["tell my parents", "tell my mom", "tell my mum", "tell my dad", "tell my family", "tell them",
               "telling my parents", "telling my mom", "telling my dad", "break the news", "talk to my parents",
               "talk to my mom", "talk to my dad", "bring it up", "how do i tell", "how should i tell"]],
     "answers": ["Tell them in person and early, with your plan ready: where you'll live, how you'll cover rent and "
                 "bills, and when you'll move. Thank them for everything, make it clear you're not leaving them, just "
                 "growing up, and suggest a regular dinner or call so you stay close. If they worry, listen and "
                 "answer the practical questions calmly."]},
    {"id": "family.career_disapproval",
     "any": ["career choice", "career choices", "career path", "my career", "my major", "my job choice", "my dream",
             "my dreams", "my passion", "art school", "music school", "drop out", "dropping out", "gap year",
             "become an artist", "be an artist", "become a musician", "be a musician", "change careers",
             "changing careers", "career change", "but i want to", "i want to study", "i would rather",
             "want me to study", "wants me to study", "want me to major", "wants me to major", "major in"],
     "also": [["do not understand", "does not understand", "do not support", "does not support", "do not approve",
               "does not approve", "disapprov*", "do not agree", "does not agree", "disagree*", "against it",
               "against my", "upset about", "unhappy with", "want me to be", "wants me to be", "want me to become",
               "wants me to become", "pressur*", "pushing me", "do not accept", "does not accept", "not happy",
               "do not like", "does not like", "but i want", "but i really want", "but i would rather",
               "i would rather", "but i love", "but i do not want", "i do not want to", "comments", "making comments",
               "remarks", "digs", "outdated", "old fashioned", "criticiz*", "critical of", "judg*", "nag*",
               "looks down on", "not a real job"],
              FAMILY],
     "answers": ["Share your plan, not just your passion: explain why it matters to you and how you'll make it work, "
                 "with concrete steps like training, income and a backup. Ask what worries them, since it's usually "
                 "your security, and keep them posted as you make progress. You don't need their permission, but "
                 "showing results over time often wins them over."]},
    {"id": "family.inlaws.hosting",
     "any": ["hosting", "host", "staying with us", "stay with us", "coming to stay", "come to stay", "visiting us",
             "visit us", "coming over", "coming to visit", "staying for", "here for"],
     "also": [INLAW],
     "answers": ["Plan the basics ahead so you're not scrambling: a clean guest room with fresh towels, a few easy "
                 "meals and one or two outings they'd enjoy. Agree with your partner beforehand on how long they'll "
                 "stay and who handles what, let them help when they offer, and build in a little downtime for "
                 "yourself, like a walk or an errand. It doesn't have to be perfect, just welcoming."]},
    {"id": "family.letter_to_grandparent",
     "any": ["letter", "letters", "card", "note", "email"],
     "also": [GRAND,
              ["what should i say", "what to say", "what do i say", "what should i write", "what to write",
               "what do i write", "what can i write", "what can i say", "ideas", "tips", "write about",
               "how do i start", "how should i start"]],
     "not": ["sympathy", "condolence*", "died", "passed away", "funeral", "thank you"],
     "answers": [_letter]},
    {"id": "family.attention_each_child",
     "any": ["enough attention", "equal attention", "attention to each", "attention to all", "individual attention",
             "one on one time", "time with each", "time for each", "enough time for each", "enough time with each",
             "spread thin", "stretched thin", "feels left out", "feel left out", "feeling left out"],
     "also": [KIDS],
     "not": ["new baby", "baby", "newborn", "dog", "dogs", "puppy", "cat", "cats", "pet", "pets", "husband", "wife",
             "partner"],
     "answers": ["Short one-on-one time beats big outings: 10 to 15 minutes a day with each child doing something "
                 "they pick, plus a monthly 'date' with each one, like breakfast out or a walk. Bedtime chats, car "
                 "rides and letting one help you cook count too, and kids care more about your full attention than "
                 "about equal minutes."]},
    {"id": "family.siblings.lonely",
     "any": ["lonely", "loneliness", "lonelier", "less alone", "companionship", "happier"],
     "also": [["sibling", "siblings", "brother", "brothers", "sister", "sisters", "only child", "only children"],
              ["do you think", "does having", "do siblings", "does a sibling", "would having", "would a",
               "are only children", "is an only child", "are kids with", "is it true", "make you", "make me",
               "make kids", "make people"]],
     "not": ["my sister and i", "my brother and i", "spend more time with"],
     "answers": [_sibling_lonely],
     "ask": ""},
]
