"""Health: journaling for stress and mental health. How to start, what to write about, and
whether it helps. Writing as a hobby (stories, a novel) belongs to the hobbies tables, academic
and trade journals to education, and food, sleep or training logs to their own areas. "What is
a gratitude journal?" is a definition for the glossary."""

from ._shared import is_yesno


def _journal(turn, ctx):
    if is_yesno(turn) and turn.wordset & {"help", "helps", "work", "works", "really", "good", "worth", "effective"}:
        return ("Yes, studies find regular expressive writing eases stress and anxiety: putting worries on paper gets "
                "them out of your head and helps you sort what you can act on. Ten minutes a few times a week is "
                "enough; write about what's bothering you, or three things that went well today.")
    return ("Keep it simple: write for 5 to 10 minutes, ideally at the same time each day, about whatever is on your "
            "mind, without worrying about spelling or neatness. If you're stuck, try prompts like \"What's stressing "
            "me right now, and what part can I control?\", \"What went well today?\" or three things you're "
            "grateful for.")


ENTRIES = [
    {"id": "health.journaling",
     "any": ["journal", "journals", "journaling", "journalling", "a diary", "keep a diary", "keeping a diary",
             "write in a diary", "writing in a diary", "diary writing", "expressive writing", "journal prompt*",
             "journaling prompt*", "writing prompts for stress"],
     "not": ["academic", "scientific", "medical journal", "peer review*", "publish*", "submit*", "article*",
             "research", "journalism", "journalist*", "travel journal", "food journal", "food diary", "sleep diary",
             "sleep journal", "workout journal", "training diary", "training journal", "fitness journal",
             "dream journal", "reading journal", "what is a gratitude journal", "what is journaling", "wall street",
             "novel", "story", "stories", "poem*", "poetry", "fiction", "blog*", "kids", "my son", "my daughter",
             "students", "class", "teacher", "book review*", "bullet journal*", "planner*", "planning", "to do list*",
             "habit tracker*"],
     "answers": [_journal],
     "weight": 0.05,
     "ask": ""},
]
