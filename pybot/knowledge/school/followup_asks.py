"""School facts people ask after a first answer, as a second question on the topic: the oldest or
shortest eon, where breathed-in oxygen goes, what color is, what a ceramic is, how many muscles a
smile takes, which countries the Nile runs through, why seasons happen on Earth's orbit, examples
of elements. Each also answers the same ask as a first message (task #751)."""

import re


# A yes/no ask ("Does the Nile flow through Sudan too?") starts its clause with the verb; normalized text has
# no sentence breaks, so this reads the raw message.
_YES_NO = re.compile(r"(?:^|[.!?]\s+)(?:does|do|is|did)\b", re.I)


def _has(turn, *words):
    return any(w in turn.wordset for w in words)


def _eons(turn, ctx):
    if _has(turn, "shortest", "short", "shorter", "longest", "longer", "long", "lasted", "last"):
        return ("The Phanerozoic, the eon we live in now, is the shortest so far at about 539 million years, just "
                "ahead of the Hadean at about 600 million. The longest is the Proterozoic, nearly 2 billion years, "
                "from 2.5 billion to 539 million years ago.")
    if _has(turn, "now", "current", "currently", "today", "live", "living", "present"):
        return ("We live in the Phanerozoic Eon, which began about 539 million years ago when animal life spread in "
                "the Cambrian explosion. Within it we're in the Cenozoic Era, the Quaternary Period and the Holocene "
                "Epoch.")
    if _has(turn, "oldest", "first", "earliest", "old", "began", "begin", "start", "started"):
        return ("The Hadean is the oldest eon, from Earth's formation about 4.6 billion years ago to about 4 billion "
                "years ago. It's named after Hades, the Greek underworld, because the young planet was molten and "
                "pounded by asteroids. The Archean, the Proterozoic and the Phanerozoic came after it.")
    return ("Earth's 4.6-billion-year history is split into four eons: the Hadean (4.6 to 4 billion years ago), the "
            "Archean (4 to 2.5 billion), the Proterozoic (2.5 billion to 539 million) and the Phanerozoic (539 "
            "million years ago to today). The first three together are often called the Precambrian.")


def _nile(turn, ctx):
    text = ("The Nile basin spans 11 countries: Tanzania, Uganda, Rwanda, Burundi, the Democratic Republic of the "
            "Congo, Kenya, Ethiopia, Eritrea, South Sudan, Sudan and Egypt. The White Nile flows out of Lake Victoria, "
            "the Blue Nile comes down from Ethiopia's Lake Tana, and the two meet at Khartoum in Sudan before the "
            "river runs north through Egypt to the Mediterranean.")
    return ("Yes. " + text) if _YES_NO.search(turn.raw or "") else text


ENTRIES = [
    {"id": "school.geology.eons",
     "any": ["eon", "eons", "hadean", "archean", "archaean", "proterozoic", "phanerozoic"],
     "not": ["took", "taking", "forever", "waiting", "waited", "seems like", "felt like", "feels like"],
     "answers": [_eons]},

    {"id": "school.body.oxygen_journey",
     "any": ["oxygen"],
     "also": [["breathe*", "breathing", "inhale*", "lung", "lungs", "air we"],
              ["what happens", "happen to", "happens to", "where does", "where do", "go", "goes", "travel*",
               "get to", "gets to", "after", "carried", "carry"]],
     "not": ["plant", "plants", "fish", "aquarium", "mask", "tank*", "cylinder*", "concentrator"],
     "answers": ["It goes down your windpipe into the lungs, where millions of tiny air sacs called alveoli pass it "
                 "into the blood. Red blood cells carry it, bound to hemoglobin, to every cell in your body, and the "
                 "cells use it to release energy from food, making carbon dioxide that the blood brings back to the "
                 "lungs for you to breathe out."]},

    {"id": "school.light.what_color_is",
     "any": ["what is color", "what is colour", "what are colors", "what are colours", "what exactly is color",
             "what exactly is colour", "why do things have color*", "why do objects have color*",
             "what gives things their color*", "what gives objects their color*", "what makes color*",
             "how does color work", "how do colors work", "where does color come from", "where do colors come from"],
     "answers": ["Color is how your eyes and brain read different wavelengths of light. White light from the sun "
                 "holds every color, and an object looks red because it absorbs the other wavelengths and reflects "
                 "the red ones back. Cone cells in your eyes, tuned to red, green and blue, combine their signals "
                 "into every shade you see."]},

    {"id": "school.matter.ceramic",
     "any": ["ceramic", "ceramics"],
     "also": [["what is", "what are", "made of", "made from", "made out of", "mean", "means", "material",
               "materials", "define", "definition", "how are", "how is"]],
     "not": ["pan", "pans", "pot", "pots", "cookware", "skillet", "nonstick", "non stick", "coating", "car", "cars",
             "class", "classes", "course", "hobby", "studio", "heater", "brake*", "tile cleaner", "knife", "knives",
             "hair", "straightener", "iron", "filling*", "crown*", "veneer*", "braces"],
     "answers": ["A ceramic is a hard material made by shaping a nonmetal mineral substance, usually clay, and "
                 "hardening it with intense heat in a kiln. Pottery, porcelain, bricks, floor tiles and toilets are "
                 "all ceramics: they resist heat, water and wear, but can crack or shatter if dropped."]},

    {"id": "school.body.smile_muscles",
     "any": ["muscles", "muscle"],
     "also": [["smile", "smiling", "smiles", "frown", "frowning", "frowns"]],
     "answers": ["A simple smile uses about a dozen facial muscles, led by the zygomaticus major, which pulls the "
                 "corners of your mouth up, and a big genuine smile also squeezes the orbicularis oculi around your "
                 "eyes. The popular claim that smiling takes 17 muscles and frowning 43 isn't backed by research; "
                 "both use about the same number."]},

    {"id": "school.geography.nile_countries",
     "any": ["nile"],
     "also": [["countries", "country", "nations", "flow through", "flows through", "pass through", "passes through",
               "run through", "runs through", "go through", "goes through", "besides egypt", "other than egypt",
               "only in egypt", "just egypt", "where does", "start", "starts", "begin", "begins", "source"]],
     "answers": [_nile]},

    {"id": "school.space.orbit_seasons",
     "any": ["orbit*", "around the sun", "tilt*", "axis"],
     "also": [["winter", "summer", "seasons", "season", "colder", "warmer"]],
     "not": ["moon", "satellite*", "mars", "jupiter"],
     "answers": ["Earth's axis is tilted about 23.5 degrees, and the tilt stays pointed the same way as we orbit "
                 "the sun. When your half of the planet leans away from the sun, sunlight hits it at a low angle "
                 "and days are short, so it gets less heat and has winter; half a year later it leans toward the "
                 "sun and has summer. Our distance from the sun barely matters: Earth is actually closest in "
                 "early January."]},

    {"id": "school.chemistry.element_examples",
     "any": ["example of an element", "examples of elements", "examples of an element", "example of a chemical element",
             "examples of chemical elements", "name an element", "name some elements", "some elements",
             "common elements", "list of elements", "give me an element"],
     "answers": ["Oxygen, carbon, iron, gold and helium are all elements: pure substances made of only one kind of "
                 "atom. There are 118 known elements, listed on the periodic table, and everything around you is "
                 "built from them; water, for example, is a compound of two elements, hydrogen and oxygen."]},
]
