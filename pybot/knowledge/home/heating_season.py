"""When to turn the heat on for the season. Kept out of pybot/knowledge/weather/: understanding/senses.py
blanks "heat" in "turn on the heat" for weather.* ids, since there it is home heating."""

ENTRIES = [
    {"id": "home.climate.heating_on",
     "any": ["turn on the heat", "turn the heat on", "turn on the heating", "turn the heating on", "turn on my heat",
             "turn my heat on", "switch on the heating", "switch the heating on", "turn on the furnace",
             "start using the heat", "put the heating on", "put the heat on", "turn on heat", "heating season"],
     "also": [["when", "what temperature", "too early", "should i", "is it time", "time to", "how cold"]],
     "answers": ["Most people switch the heat on once indoor temperatures drop below about 18 to 20 °C (64 to 68 "
                 "°F), which usually happens when nights fall under about 10 °C (50 °F). Before the first cold "
                 "night, test the system, change the furnace filter and bleed any radiators. Around 20 °C (68 °F) "
                 "while you're home and a few degrees lower at night keeps bills down."],
     "ask": ""},
]
