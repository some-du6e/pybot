"""Home maintenance planning: what to check each season (one entry answered from SEASONS, which
picks the season named in the ask), the tools every home needs, what to fix first in an older
house, and the jobs people forget. Single repairs are in repairs.py and plumbing.py, gutters in
repairs.py, yard work and winter prep for the yard in yard.py (#141)."""

import re

SEASONS = [
    (("spring",),
     "In spring, clean the gutters and check the roof for winter damage, have the AC serviced and rinse the outdoor "
     "unit, test the sump pump, check outdoor faucets and hoses for frost leaks, wash windows and patch screens, and "
     "look over the deck, siding and caulk for cracks."),
    (("summer",),
     "In summer, clean the dryer vent and the grill, trim trees and shrubs back from the house, check the deck, "
     "fence and outdoor paint, set ceiling fans to spin counterclockwise, and check the AC filter monthly, since it "
     "clogs faster with heavy use."),
    (("fall", "autumn"),
     "In fall, have the furnace or boiler serviced and change the filter, clean the gutters after the leaves drop, "
     "drain and shut off outdoor faucets and store the hoses, seal drafts around doors and windows, have the chimney "
     "swept, and test smoke and carbon monoxide alarms."),
    (("winter",),
     "In winter, keep the heating filter fresh, watch the roof for ice dams and big icicles, protect pipes in "
     "unheated spaces (open the sink cabinets on very cold nights), keep snow off vents and the heat pump, and test "
     "the sump pump and your alarms."),
]
ALL_SEASONS = ("Each season, test smoke and carbon monoxide alarms and check the HVAC filter. Spring: gutters, roof "
               "and an AC service. Summer: dryer vent, deck and trimming plants back from the house. Fall: furnace "
               "service, outdoor faucets off, drafts sealed and the chimney swept. Winter: pipes, ice dams and snow "
               "kept off vents.")
_SEASON_RX = [(re.compile(r"(?:^| )(?:" + "|".join(words) + r")(?= |$)"), text) for words, text in SEASONS]


def seasonal(turn, ctx):
    """The season named in the ask clause, else in the message; all four when none or several are named."""
    for text in (turn.focus, turn.text):
        found = [answer for rx, answer in _SEASON_RX if rx.search(text or "")]
        if len(found) == 1:
            return found[0]
        if found:
            return ALL_SEASONS
    return ALL_SEASONS


SEASON_WORDS = ["spring", "summer", "fall", "autumn", "winter", "seasonal*", "every season", "each season",
                "season by season", "this season", "seasons"]
UPKEEP = ["maintenance", "maintain", "upkeep", "check", "checks", "checklist", "to do list", "chores", "tasks", "jobs",
          "should i do", "should i check", "inspect*", "look at", "take care of"]
PLACE = ["home", "house", "homeowner*", "property", "apartment", "condo", "townhouse", "roof", "gutters"]

ENTRIES = [
    {"id": "home.upkeep.seasonal",
     "any": SEASON_WORDS,
     "also": [UPKEEP, PLACE],
     "not": ["clean*", "garden*", "lawn", "yard", "plant*", "flower*", "vegetable*", "clothes", "wardrobe", "car",
             "car's", "skin", "travel*", "trip", "vacation", "school", "semester", "sports", "fashion", "outfit*",
             "allerg*", "pool", "boat", "bike", "pet*", "dog*", "cat*", "decor*", "wreath*", "menu", "recipe*",
             "fall asleep", "fall apart", "fall off", "fall down", "falls down", "fall over", "fall in", "spring break",
             "box spring*", "spring water", "hot spring*", "leaf spring*"],
     "answers": [seasonal]},

    {"id": "home.upkeep.toolkit",
     "any": ["tools", "toolkit", "tool kit", "toolbox", "tool box", "tool set", "toolset"],
     "also": [["homeowner*", "every home", "every house", "first home", "first house", "new home", "new house",
               "first apartment", "own place", "basic", "essential*", "must have*", "should every", "should i have",
               "should i own", "should i keep", "need at home", "for the house", "for my house", "for my home",
               "around the house", "home repairs", "house repairs"]],
     "not": ["garden*", "gardening", "kitchen", "cooking", "baking", "car", "car's", "bike", "woodworking", "software",
             "online", "digital", "app", "apps", "ai", "study", "school", "math", "teacher*", "marketing", "business",
             "productivity", "project management", "writing", "art", "drawing", "sewing", "knitting", "craft*",
             "camping", "hiking", "makeup", "hair", "baby", "budget*", "money", "learning tool*"],
     # The examples module's toolkit list scores 0.54 and says the same; this row only fills in when it is quiet.
     "weight": -0.05,
     "answers": ["Start with a claw hammer, a multi-bit screwdriver (flat and Phillips), a tape measure, an adjustable "
                 "wrench, slip-joint and needle-nose pliers, a utility knife, a level, a stud finder, a flashlight "
                 "and a cordless drill with a bit set. Add a plunger, a putty knife, safety glasses, duct tape and a "
                 "small box of screws, nails and wall anchors, and you can handle most small repairs."]},

    {"id": "home.upkeep.older_house",
     "any": ["older house", "old house", "older home", "old home", "historic home", "historic house", "century home",
             "century old", "100 year old", "older property", "old property", "older place"],
     "also": [["maintenance", "maintain*", "prioritize", "prioritise", "priorit*", "check", "checks", "inspect*",
               "first", "upgrade*", "worry", "worried", "look out for", "watch out for", "fix first", "update*"]],
     "not": ["buy", "buying", "offer", "price", "worth", "sell", "selling", "mortgage", "decor*", "style", "charm",
             "paint color*", "parents", "grandparents"],
     "answers": ["Start with safety and water: have an electrician check the panel and wiring (knob-and-tube or "
                 "aluminum wiring and too few outlets are common), test for radon and, before 1978, lead paint, and "
                 "get the roof, gutters and foundation checked for leaks. Then service the furnace and water heater, "
                 "look for old galvanized pipes, and add insulation and weatherstripping, which pay back fastest."]},

    {"id": "home.upkeep.overlooked",
     "any": ["overlooked", "people forget", "often forget", "forgotten", "neglected", "people miss", "often missed",
             "most people never", "people never think", "easy to forget", "forget to do", "often ignored"],
     "also": [["maintenance", "home", "house", "chores", "clean*", "task*", "jobs", "upkeep", "homeowner*"]],
     "not": ["birthday", "anniversary", "password*", "car", "car's", "work", "school", "homework", "skincare",
             "teeth", "pet*", "dog*", "cat*", "plant*", "garden*"],
     "answers": ["The jobs people forget most are cleaning the dryer vent duct (a fire risk), vacuuming the fridge "
                 "coils, flushing the water heater, cleaning the dishwasher and range hood filters, testing the sump "
                 "pump and GFCI outlets, and checking the caulk around tubs and windows. Put them on a calendar: "
                 "monthly for filters and GFCI tests, yearly for the rest."]},
]
