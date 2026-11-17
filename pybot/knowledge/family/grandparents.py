"""Grandparents: visitation rights, house rules and spoiling, living alone safely, raising grandchildren.

Staying in touch, childcare, gifts, involvement and the grandparent role are in relationships.py;
"What are grandparents' rights?" alone is a glossary definition.
"""

import re

from .words import GRAND, GRANDKIDS

_HER = re.compile(r"\b(?:grandma|grandmother|granny|grannie|nana|gran|grammy|nonna|abuela|oma|great grandma"
                  r"|mom|mum|mother|aunt)(?:'s)?\b")
_HIM = re.compile(r"\b(?:grandpa|grandfather|grandad|granddad|grandaddy|granddaddy|gramps|nonno|abuelo|opa"
                  r"|great grandpa|dad|father|uncle)(?:'s)?\b")


def _alone(turn, ctx):
    t = turn.text
    her, him = _HER.search(t), _HIM.search(t)
    pos = "her" if her and not him else "his" if him and not her else "their"
    return ("A daily check-in call or text, a medical alert button with fall detection, and a quick safety sweep of "
            "%s home cover the big risks: grab bars and a non-slip mat in the bathroom, night lights, no loose rugs "
            "or cords, and working smoke and carbon monoxide alarms. Give a trusted neighbor a spare key, and keep "
            "%s medication list and doctors' numbers handy." % (pos, pos))


ENTRIES = [
    {"id": "family.grandparents.rights",
     "any": ["rights", "right to see", "visitation", "custody", "legal right*", "legally"],
     "also": [GRAND + GRANDKIDS + ["grandparenting"]],
     "not": ["dementia", "alzheimer*", "gift*", "present*", "raising my grandchild*", "raising my grandkid*",
             "raising our grandchild*", "raising our grandkid*", "raising grandchild*", "raising grandkid*",
             "inherit*", "estate", "power of attorney"],
     "answers": ["Grandparents' rights are laws that let grandparents ask a court for visitation, or sometimes "
                 "custody, of their grandchildren. Every US state has one, but since the Supreme Court's Troxel v. "
                 "Granville ruling in 2000, courts give parents' wishes heavy weight, so grandparents usually must "
                 "show visits are in the child's best interest, often after a divorce or a parent's death. Rules "
                 "vary by state and country."],
     "ask": ""},
    {"id": "family.grandparents.kept_away",
     "any": ["let me see", "let us see", "will not let", "keep me from", "keeping me from", "keeps me from",
             "keep us from", "keeping us from", "kept from", "cut me off", "cut us off", "cutting me off",
             "cutting us off", "cut off contact", "estranged", "not allowed to see", "stopped me from seeing",
             "stopped us from seeing", "refuses to let", "refused to let", "banned me", "banned us"],
     "also": [["my grandkids", "my grandchildren", "my grandchild", "my grandkid", "my grandson", "my granddaughter",
               "my grandsons", "my granddaughters", "my grandbaby", "our grandkids", "our grandchildren",
               "our grandchild", "our grandson", "our granddaughter", "our grandbaby"]],
     "answers": ["I'm sorry, that's painful. Start by reaching out calmly in a short letter or message: ask what went "
                 "wrong, apologize for your part if there is one, and promise to respect their rules as parents; a "
                 "family mediator can help you talk. Legally, US states let grandparents ask a court for visitation "
                 "in some cases, often after a divorce or a parent's death, but courts favor parents' wishes, so "
                 "it's a last resort."],
     "ask": ""},
    {"id": "family.grandparents.boundaries",
     "any": ["spoil*", "boundar*", "our rules", "my rules", "house rules", "overstep*", "undermin*",
             "interfer*", "too much candy", "too much sugar", "junk food", "too many sweets", "too many treats",
             "too many gifts", "too many toys", "too many presents", "unsolicited advice", "criticiz*",
             "question my parenting", "disagree with my parenting", "ignore my", "ignores my", "ignoring my",
             "respect my", "respect our", "on the same page"],
     "also": [GRAND],
     "not": ["gift for", "gift ideas", "present for", "what to get", "dementia", "alzheimer*"],
     "answers": ["Talk to them privately and kindly, starting with thanks for all the love and help they give. Pick "
                 "the few rules that truly matter, like bedtimes, car seats, allergies or screen limits, explain why, "
                 "and let small treats slide, since a little spoiling at Grandma's is part of the fun. If a big line "
                 "keeps getting crossed, it's best coming from their own son or daughter."],
     "weight": 0.03,  # ties the general family.boundaries entry, which is not about grandparents
     "ask": "Which rule matters most to you?"},
    {"id": "family.grandparents.living_alone",
     "any": ["lives alone", "living alone", "live alone", "lives by herself", "lives by himself", "on her own",
             "on his own", "on their own", "safe at home", "stay safe", "keep her safe", "keep him safe",
             "keep them safe", "is safe", "be safe", "safety", "falls down", "falling down", "fall down", "fell down",
             "had a fall", "has fallen", "might fall", "afraid of falling", "a bad fall", "fall risk",
             "fall detection", "check on her", "check on him", "check on them"],
     # not "old" or "older": "my 5 year old" and "my older sister" are no elderly relatives
     "also": [GRAND + ["elderly", "aging", "ageing", "senior", "seniors", "older parent", "older parents",
                       "older relative", "older relatives", "older adult", "older adults", "older people"]],
     "not": ["dementia", "alzheimer*", "gift*", "present*", "visit us", "visiting us", "trip", "travel*", "flight*",
             "baby", "babies", "toddler*", "kid", "kids", "grandkid*", "grandchild*"],
     "answers": [_alone],
     "ask": ""},
    {"id": "family.grandparents.raising",
     "any": ["raising my grandchild*", "raising my grandkid*", "raising my grandson", "raising my granddaughter",
             "raising our grandchild*", "raising our grandkid*", "raising our grandson", "raising our granddaughter",
             "raising grandchild*", "raising grandkid*", "custody of my grandchild*", "custody of my grandkid*",
             "custody of my grandson", "custody of my granddaughter", "kinship care", "grandfamil*"],
     "answers": ["You're far from alone: more than two million grandparents in the US are raising grandchildren. "
                 "Look for a 'grandparents raising grandchildren' or kinship care support group through the child's "
                 "school, a family services agency or a place of worship, and ask about kinship navigator programs "
                 "and benefits like child-only assistance and tax credits. Protect your own rest and health too."],
     "ask": "How old are your grandchildren?"},
]
