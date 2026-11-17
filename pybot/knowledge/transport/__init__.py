"""Travel mode x aspect tables for pybot/modules/transport_modes.py, and the cities and interstate
corridors in routes.py for pybot/modules/routes.py.

Every .py file here may define MODES = [...], one row per travel mode:

    {"id": "subway",
     "keywords": ["subway", "metro"],         # single normalized words that route the module
     "names": [r"subways?", r"metros?"],      # regex fragments, whole words of normalized text
     "not": [r"subway sandwich\\w*"],          # optional: any match drops this mode
     "need": [r"cars?|driv\\w*"],              # optional: one must match the message
     "unless": [r"exercise"], "unless_ok": [r"to work"],   # optional: drop unless ok matches
     "carried": True,                          # optional: a bike or scooter carried onboard
     "safety": "...", "first_time": "...",     # cells: aspect name -> reply (or tuple of wordings)
     "records": {"oldest": "...", "busiest": "..."}}   # superlative -> reply

Aspect names are those in ASPECTS in the module. A cell answers the aspect for any way it is
asked ("Is the subway safe?", "Subway safety tips?"), so open with the verdict and follow with
the one or two tips that matter, 150 to 400 characters. Cost cells give evergreen ranges, never
today's fares. Leave a cell out rather than write a vague one: a missing cell lets the topic
fallback or a more specific module answer. Names are matched on normalized text: lowercase,
hyphens become spaces ("e scooter"), contractions are expanded ("do not").
"""
