"""Family asks from the task #148 sweep that reached the fallback or another perspective's answer.

- A teen asking how their parents can help with school got the family-rituals default; the parent-side ask
  ("help my kids with homework") is family.parenting.homework.
- "I'm planning a family gathering for the holidays. Any celebration ideas?" got the plan-a-party fallback, and
  a Christmas get-together got the holiday dinner menu.
"""

import re

from .words import PARENTS

_THANKS = re.compile(r"\bthanksgiving\b")
_NEW_YEAR = re.compile(r"\bnew year")


def _holiday_ideas(turn, ctx):
    if _THANKS.search(turn.text):
        return ("Popular Thanksgiving gathering ideas are a potluck where everyone brings a dish, a gratitude round "
                "at the table or a thankful jar, football on TV or in the yard, board and card games, and a family "
                "walk after the meal. A group photo before dinner and a kids' craft table keep every generation "
                "busy.")
    if _NEW_YEAR.search(turn.text):
        return ("Popular New Year's gathering ideas are a potluck or snack buffet, board games and a family trivia "
                "quiz about the past year, a jar where everyone writes a hope for the new year, and an early "
                "countdown for the kids with noisemakers. Finish with a toast at midnight or a family walk on New "
                "Year's Day.")
    return ("Popular ideas are a potluck dinner where everyone brings a dish, a white-elephant or Secret Santa gift "
            "exchange, board games or a holiday movie marathon, and decorating cookies or a gingerbread house "
            "together. A family photo, a walk to see the lights or a quick trivia game about the family gets every "
            "generation talking.")


ENTRIES = [
    {"id": "family.parents.help_studies",
     "any": ["help me with my studies", "help me with my homework", "help me study", "help me with school",
             "help me with my schoolwork", "help me with my exams", "help me with my grades", "help me do better in",
             "help me in school", "help me with studying", "support me with my studies", "support my studies",
             "help with my studies", "help with my homework", "help with my schoolwork", "help me prepare for"],
     "also": [PARENTS],
     "not": ["my kids", "my child", "my son", "my daughter", "tutor me", "pay for", "afford", "loan*", "tuition"],
     "answers": ["Your parents can help you set up a regular study time and a quiet spot, quiz you with flashcards "
                 "before tests, look over your homework or essays, and help you break big projects into steps. If "
                 "a subject is beyond them, they can find you a tutor or talk with your teacher, and just checking "
                 "in on how school is going helps you stay on track."]},
    {"id": "family.celebrate.holiday_gathering_ideas",
     "any": ["celebration ideas", "party ideas", "gathering ideas", "ideas", "activities", "activity",
             "things to do", "what to do", "what can we do", "fun", "games"],
     "also": [["holiday*", "christmas", "xmas", "thanksgiving", "new year*", "festive"],
              ["gathering*", "get together*", "family party", "family parties", "family celebration*",
               "with the family", "with my family", "the whole family", "relatives", "extended family",
               "family reunion*", "family over", "gets together", "get togethers", "come together",
               "comes together", "gather", "gathers"]],
     "not": ["recipe*", "menu", "food*", "dish*", "cook*", "dessert*", "side dish*", "meal*", "dinner ideas",
             "gift ideas", "gift*", "present*", "decorat*", "outfit*", "wear", "travel*", "trip*", "vacation*",
             "flight*", "destination*", "budget", "stress*", "argu*", "fight*", "conflict*", "politic*",
             "divorce*", "custody", "work", "office"],
     "answers": [_holiday_ideas]},
]
