"""Family list rows for family life: roles, rules, grandparent names, parenting (see lists.py for ranking)."""

from .parenting import SINGLE_PARENT
from .relationships import GRANDPARENTS_INVOLVED
from .words import GRAND, GRANDKIDS

LISTS = [
    {"id": "family.roles",
     "any": ["family roles", "roles in a family", "roles in the family", "family role", "roles family members",
             "roles of family members", "roles in families"],
     "answers": ["Common family roles are the caregiver who looks after everyone's needs, the provider, the organizer "
                 "who tracks schedules, the peacemaker who smooths over conflict, and the joker who lightens the "
                 "mood, plus kids' roles like the responsible oldest or the baby of the family. In healthy families "
                 "the roles are shared and change over time."]},
    {"id": "family.rules",
     "any": ["family rules", "house rules", "rules for kids", "rules for my kids", "rules at home", "household rules",
             "rules for children", "rules for the kids", "home rules"],
     "answers": ["Common family rules are be kind and keep hands gentle, tell the truth, clean up after yourself, say "
                 "please and thank you, no screens at the table or after bedtime, homework before play, ask before "
                 "leaving the house, and listen when someone else is talking. A short list of 5 to 10 on the fridge, "
                 "with clear consequences, works best."]},
    {"id": "family.grandparent_names",
     "any": ["names for grandparents", "grandparent names", "names for grandma", "names for grandpa", "grandma names",
             "grandpa names", "grandparent name*", "names for a grandmother", "names for a grandfather",
             "names for grandmothers", "names for grandfathers", "nicknames for grandparents",
             "nicknames for grandma", "nicknames for grandpa", "grandmother names", "grandfather names",
             "names for my parents as grandparents"],
     "answers": ["Popular grandparent names are Grandma and Grandpa, Nana and Papa, Granny and Gramps, Grammy, Mimi "
                 "and Pop-Pop, and Gigi, plus names from family heritage like Nonna and Nonno (Italian), Abuela and "
                 "Abuelo (Spanish), Oma and Opa (German and Dutch), and Bubbe and Zayde (Yiddish)."]},
    {"id": "family.grandparents_involved",
     "any": ["stay involved", "be involved", "more involved", "involved in", "stay part of", "be part of",
             "stay close", "stay connected"],
     "also": [GRAND, GRANDKIDS],
     "weight": 0.03,
     "answers": [GRANDPARENTS_INVOLVED]},
    {"id": "family.parenting_mistakes",
     "any": ["parenting mistakes", "mistakes parents make", "parenting errors", "mistakes as a parent",
             "bad parenting habits", "common mistakes parents", "parenting fails"],
     "answers": ["Common parenting mistakes are inconsistent rules, giving in to tantrums, yelling or harsh "
                 "punishment, comparing siblings, doing everything for kids instead of letting them try, too much "
                 "screen time, and not really listening when they talk. Every parent makes them; apologizing and "
                 "repairing teaches kids a lot."]},
    {"id": "family.single_parent",
     "any": ["single parent*", "single mom*", "single dad*", "single mother*", "single father*", "solo parent*",
             "raising kids alone", "parenting alone"],
     "answers": [SINGLE_PARENT]},
    {"id": "family.teen_parenting",
     "any": ["parenting strateg*", "parenting tips", "parenting advice", "strategies", "tips", "rules", "advice"],
     "also": [["teen", "teens", "teenager", "teenagers", "teen's", "teenager's", "adolescent*"],
              ["parent", "parents", "parenting", "my teen", "my teenager", "my son", "my daughter", "raising",
               "our teen", "our teenager"]],
     "answers": ["Good strategies for parenting teens are staying connected through low-pressure time, like car "
                 "rides and meals, listening more than lecturing, setting a few clear rules with agreed "
                 "consequences, and giving more freedom as they show responsibility. Know their friends, keep "
                 "phones out of bedrooms at night, and pick your battles over hair and clothes."]},
]
