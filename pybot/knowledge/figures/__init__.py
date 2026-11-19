"""Figures about named things, for pybot/modules/thing_figures.py: "How tall is it?" after the Eiffel
Tower, "How deep is it?" after the Pacific, "How old is it?" after Rome. Data only, no ENTRIES, so the
knowledge module does not load these files.

Each file defines FIGURES, a list of rows:

    {"name": "the Eiffel Tower",          # how the thing is named
     "names": ["eiffel tower"],           # how people type it, normalized; "the " is optional
     "nouns": ["tower"],                  # what "the tower" / "that tower" means in a follow-up
     "plural": True,                      # optional: "they" can point to it (Niagara Falls)
     "weak": True,                        # optional: the name is also a common word (sun, moon):
                                          # it counts only in a short message or a space chat
     "tall": "The Eiffel Tower is ..."}   # one cell per dimension: the whole reply, figure first

Dimensions: tall (height or elevation), long, deep, low, wide, big (area or size), old (when it was
built or formed, and its age), took (how long building it took), climb (how long the climb, hike or
walk takes), far, heavy, hot, cold, salty, visitors (a year), pop (people living there), cost
(what building it cost, or a climb's price), first (first ascent), capacity (people it holds),
and n:<thing> for counts ("n:step" answers "How many steps does it have?"; the module maps stairs,
floors, rooms, islands and other count nouns to these keys).

Rivers are answered by pybot/modules/geo_followups.py, and populations of countries, states and big
cities by pybot/knowledge/geography/populations.py, so those are not repeated here. Keep each cell
under about 330 characters and true for every way it can be asked; leave out figures you are not
sure of, since no answer beats a wrong number.
"""
