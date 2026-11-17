"""Tables for modules/live.py: what a live or local ask needs, where to check it, one tip.

Every .py file here may define NEEDS = [...]. An entry:

    {"id": "transit.next",                         # unique, area.need
     "any": [r"next (?:bus|train)", r"bus times"], # regexes on whole words of the ask clause
     "also": [[r"sail\\w*", r"boat\\w*"]],          # optional; each group must match the message
     "not": [r"popular ones"],                     # optional; none may match the message
     "score": 0.85,                                # optional, default modules.live.SCORE
     "answers": ["Your transit agency's app ...", "..."]}

Patterns run on normalized text (lowercase, contractions expanded: "what is", "do not").
The most specific entry wins: an id ending in ".general" is an area default that loses to
any other match; then more `also` groups win, then the longest `any` match, then file order.

Answers say where to look the fact up and give one concrete tip. Never put in a time, a
price, a date or a local name that only the user's city could know.
"""
