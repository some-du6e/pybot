"""Trigger words shared by the home knowledge files (this file has no ENTRIES)."""

# Where the ask happens. Whole words of the normalized message: "living room", not "living-room".
PLACE = ["house", "home", "apartment", "flat", "condo", "place", "room", "rooms", "bedroom", "bedrooms",
         "living room", "kitchen", "bathroom", "basement", "attic", "garage", "hallway", "studio", "dorm"]
TOILET = ["toilet", "toilets", "loo", "commode"]
FAUCET = ["faucet", "faucets", "tap", "taps", "spigot", "spigots", "mixer tap"]
SINK = ["sink", "sinks", "drain", "drains", "shower", "showers", "tub", "bathtub", "bath tub", "basin", "plughole"]
AC = ["air conditioner", "air conditioners", "air conditioning", "ac", "a c", "ac unit", "central air", "aircon",
      "air con", "heat pump", "mini split", "window unit"]
HVAC = AC + ["furnace", "furnaces", "hvac", "heating", "heating system", "air handler", "boiler", "heater"]
# Fix-it and broken-thing words.
BROKEN = ["not working", "stopped working", "is not working", "does not work", "will not work", "quit working",
          "broken", "broke", "dead", "not turning on", "will not turn on", "does not turn on", "fix", "fixing",
          "repair", "repairing", "problem", "problems", "issue", "issues", "wrong"]
SMELL = ["smell", "smells", "smelly", "smelling", "stink", "stinks", "stinky", "stinking", "odor", "odors",
         "odour", "odours", "stench", "funky smell", "musty"]
CLEAN = ["clean", "cleans", "cleaning", "cleaned", "wash", "washing", "scrub", "scrubbing", "wipe", "wiping",
         "remove", "removing", "get rid", "get off", "get out", "dirty", "grimy", "grime", "gunk", "buildup",
         "build up"]
# Organizing words. Not "store" or "storage" (food and phone storage), "neat" (cool) or "where do I start".
ORGANIZE = ["organize", "organise", "organizing", "organising", "organized", "organised", "organization",
            "organisation", "declutter", "decluttering", "tidy", "tidier", "sort out", "sort through", "clear out",
            "clean out", "mess", "messy", "cluttered", "clutter", "chaos", "chaotic", "overflowing", "arrange",
            "more space"]
