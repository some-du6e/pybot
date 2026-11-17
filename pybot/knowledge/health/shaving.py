"""Health: shaving skin problems. Preventing and treating ingrown hairs and razor bumps, soothing
razor burn, how often to change a razor blade and how to shave legs without irritation.

Beard styling and trimmers belong to fashion; waxing and laser removal have no entries yet.
"""

from ._shared import PETS

INGROWN = ["ingrown hair", "ingrown hairs", "ingrowns", "ingrown", "razor bump", "razor bumps", "shaving bump*",
           "bumps after shaving", "bumps from shaving", "bumps after i shave", "red bumps after", "pseudofolliculitis"]

ENTRIES = [
    {"id": "health.shaving.ingrown_prevent",
     "any": INGROWN,
     "not": PETS + ["toenail*", "nail", "nails", "get rid of", "treat", "treating", "remove", "removing", "pull it",
                    "pull out", "tweez*", "infected", "infection", "pus", "already have", "dig", "pop it", "popping"],
     "weight": 0.05,
     "answers": ["Exfoliate gently a couple of times a week, shave after a warm shower with a sharp blade and plenty of "
                 "shaving cream, go in the direction the hair grows without pulling the skin tight, and moisturize "
                 "afterward. Fewer passes over the same spot help too, and a lotion with salicylic or glycolic acid "
                 "keeps pores clear if you're prone to them."],
     "ask": ""},
    {"id": "health.shaving.ingrown_treat",
     "any": INGROWN,
     "also": [["get rid of", "treat", "treating", "remove", "removing", "pull it", "pull out", "tweez*", "infected",
               "infection", "pus", "already have", "dig", "pop it", "popping", "painful", "swollen", "what do i do",
               "how do i fix"]],
     "not": PETS + ["toenail*", "nail", "nails"],
     "weight": 0.05,
     "answers": ["Hold a warm, damp cloth on it for a few minutes a couple of times a day to soften the skin, then "
                 "exfoliate gently; once the hair loops above the surface you can lift the end out with clean "
                 "tweezers. Don't dig or squeeze, skip shaving there for a few days, and see a doctor if it turns "
                 "very red, painful or fills with pus."],
     "ask": ""},
    {"id": "health.shaving.razor_burn",
     "any": ["razor burn", "razor rash", "shaving rash", "rash after shaving", "rash from shaving", "irritation after shaving",
             "irritated after shaving", "itchy after shaving", "stings after shaving", "burns after shaving",
             "red after shaving"],
     "not": PETS,
     "answers": ["Rinse with cool water, smooth on aloe vera gel or a fragrance-free moisturizer and skip shaving that "
                 "spot for a few days; 1% hydrocortisone cream calms itching. Next time use a fresh blade on wet, "
                 "warm skin with shaving gel, light strokes with the grain, and avoid going over the same spot."],
     "ask": ""},
    {"id": "health.shaving.change_razor",
     "any": ["razor", "razors", "razor blade*", "blade", "blades", "cartridge", "cartridges"],
     "also": [["change", "replace", "swap", "new one", "throw out", "throw away"],
              ["how often", "when", "how long", "how many shaves", "how many times", "last", "lasts"]],
     "not": PETS + ["lawn", "mower", "saw", "knife", "knives", "blender", "skate*", "printer", "wiper*", "fan",
                    "scooter", "electric razor"],
     "answers": ["Swap the blade or cartridge every 5 to 10 shaves, or as soon as it tugs, feels dull or shows rust. A "
                 "dull blade causes most nicks, razor burn and ingrown hairs; rinsing it well and letting it dry "
                 "upright between shaves makes it last longer."],
     "ask": ""},
    {"id": "health.shaving.legs",
     "any": ["shave my legs", "shaving my legs", "shave legs", "shaving legs", "shave your legs", "shaving your legs",
             "shave her legs"],
     "not": PETS + INGROWN + ["razor burn", "rash", "irritat*", "itch*", "how often should i change",
                              "how often to change", "replace"],
     "answers": ["Shave near the end of a warm shower when the hair is soft, use shaving cream or gel rather than soap, "
                 "and glide up the leg with light strokes, rinsing the blade often and taking care around knees and "
                 "ankles. Moisturize afterward and exfoliate a couple of times a week to keep it smooth."],
     "ask": ""},
]
