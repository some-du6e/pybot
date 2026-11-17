"""Stocking up before a storm or an emergency: how much water to store (worked out for the
household size the user gives) and what to buy before a hurricane.

The general home emergency kit is home.safety.emergency_kit, protecting windows is
weather.storms.hurricane_home, and daily drinking water is school.nutrition.water_per_day.
"""

import re

EMERGENCY = ["emergency", "emergencies", "hurricane*", "storm", "storms", "disaster*", "earthquake*", "outage*",
             "blackout*", "power cut*", "prepping", "prepper*", "preparedness", "prepared", "evacuat*", "tornado*",
             "wildfire*", "blizzard*", "typhoon*", "cyclone*", "stock up", "stocking up", "stocked up", "stockpil*",
             "survival", "go bag", "bug out bag", "shelter in place", "apocalypse", "emergency kit", "supplies",
             "boil water", "snowed in", "ice storm*", "winter storm*"]

_WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
_PEOPLE = re.compile(r"\b(?:family of|household of|group of|party of) (\d+|two|three|four|five|six|seven|eight|nine|ten)\b"
                     r"|\b(\d+|two|three|four|five|six|seven|eight|nine|ten) (?:people|persons|adults|of us)\b")


def _people(text):
    m = _PEOPLE.search(text)
    if not m:
        return 0
    raw = m.group(1) or m.group(2)
    n = int(raw) if raw.isdigit() else _WORDS[raw]
    return n if 1 <= n <= 20 else 0


def _water(turn, ctx):
    n = _people(turn.text)
    if n:
        return ("Store about a gallon (4 liters) per person for every day, roughly half to drink and half for "
                "cooking and washing. For %d people that's %d gallons for the bare-minimum three days, or %d gallons "
                "for the two weeks emergency planners suggest for a hurricane. Add extra for pets and hot weather, "
                "keep it sealed somewhere cool and dark, and fill the bathtub before the storm for flushing."
                % (n, 3 * n, 14 * n))
    return ("Plan on about a gallon (4 liters) per person per day, roughly half to drink and half for cooking and "
            "washing, and keep at least three days' worth; two weeks is safer for hurricanes or long outages. "
            "A family of four needs 12 gallons for three days. Add extra for pets and hot weather, keep it sealed "
            "somewhere cool and dark, and swap stored tap water every six months.")


ENTRIES = [
    {"id": "shopping.stock_up.water_amount",
     "any": ["how much water", "how many gallons", "how many liters", "how many litres", "how many bottles",
             "how many cases", "gallons of water", "liters of water", "litres of water", "cases of water",
             "bottled water", "bottles of water", "water should i", "water should we", "water do i", "water do we",
             "store water", "storing water", "water storage", "stockpile water", "stock up on water",
             "water supply", "emergency water", "jugs of water"],
     "also": [EMERGENCY],
     "not": ["hydrat*", "workout*", "exercis*", "plant", "plants", "garden*", "lawn", "aquarium", "fish tank",
             "water heater", "water bill", "softener", "leak*", "pipes", "pool", "per day should i drink",
             "drink a day", "drink each day", "drink every day"],
     "answers": [_water],
     "ask": ""},

    {"id": "shopping.stock_up.hurricane_supplies",
     "any": ["stock up", "stocking up", "stock up on", "supplies", "what to buy", "what should i buy",
             "what should we buy", "what do i need", "what do we need", "what should i get", "shopping list",
             "prepare", "preparing", "prep", "get ready", "essentials", "what to have", "should i have",
             "need to have", "never stocked up", "buy before", "get before", "what to get"],
     "also": [["hurricane*", "tropical storm*", "typhoon*", "cyclone*"]],
     "not": ["window*", "shutter*", "plywood", "board up", "evacuat*", "categor*", "names", "named", "insurance",
             "car", "cars", "boat", "how much water", "how many gallons", "season start*", "when does hurricane season",
             "when is hurricane season", "dog", "dogs", "cat", "cats", "pet", "pets"],
     "answers": ["Shop a few days before the forecast turns serious, while shelves are full: a gallon of water per "
                 "person per day for at least three days, canned and dry food that needs no cooking plus a manual can "
                 "opener, flashlights, spare batteries, power banks, a battery radio, a first-aid kit, two weeks of "
                 "prescriptions and some cash. Fill the car's gas tank, and freeze jugs of water to keep the fridge "
                 "cold if the power goes out."],
     "ask": ""},
]
