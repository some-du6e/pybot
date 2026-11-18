"""Keeping notes on recipe experiments: tracking what changed between versions of a dish so the favorite
version can be repeated. Organizing a recipe collection is cooking.plan.organize_recipes."""

ENTRIES = [
    {"id": "hobbies.cooking.recipe_log",
     "any": ["keep track", "track", "tracking", "log", "logging", "note down", "write down", "jot down", "remember what",
             "forget what", "forgetting what", "what i changed", "what i did differently", "changes i made", "notes",
             "journal", "notebook", "document"],
     "also": [["recipe", "recipes", "cooking", "baking", "bake", "dish", "dishes", "soup", "sauce", "bread", "cake",
               "cookies", "batch", "batches", "brew", "brews", "sourdough", "chili", "curry"],
              ["experiment*", "tweak*", "changed", "changes", "change", "version*", "adjust*", "variation*",
               "testing", "trial*", "iterat*", "modif*", "developing", "perfect*", "differently", "attempts"]],
     "not": ["calorie*", "macros", "nutrition", "diet", "weight", "grocery", "groceries", "pantry", "inventory",
             "meal plan*", "budget", "spending", "expir*", "fridge", "freezer", "allerg*"],
     "answers": ["Give each try its own dated entry, in a paper journal or a notes app like Google Keep or Notion: "
                 "the exact amounts, the one thing you changed, and a score out of 10 with a line on how it tasted. "
                 "Change only one thing at a time so you know what made the difference, and star the winner so you "
                 "can repeat it."],
     "ask": ""},
]
