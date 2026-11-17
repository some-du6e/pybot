"""Plumbing a renter or homeowner can handle: running and clogged toilets, slow drains, drips and leaks,
water pressure, water heaters, the main shut-off and frozen pipes. One fix per entry, the usual cause
first. Bigger jobs end with when to call a plumber."""

from .words import FAUCET, SINK, TOILET

SLOW_DRAIN = ("Start by pulling out the stopper or drain cover and clearing the hair and gunk, then feed in a cheap "
              "plastic drain snake to hook out what's deeper. After that, pour in half a cup of baking soda and a cup "
              "of vinegar, wait 15 minutes and flush with very hot water. A cup plunger helps too, and skip harsh "
              "chemical drain cleaners, which can damage pipes.")
HOT_WATER = ("Check the thermostat on the tank first: about 120 F (49 C) is the usual setting. On a gas heater, "
             "make sure the pilot light is lit; on an electric one, check the breaker and press the reset button "
             "behind the top panel. If the water heats but runs out fast, sediment is probably filling the tank, so "
             "drain a few gallons from the valve at the bottom, and a heater over 10 to 12 years old may need "
             "replacing.")

ENTRIES = [
    {"id": "home.plumbing.running_toilet",
     "any": ["run", "runs", "running", "keeps refilling", "keeps filling", "refills", "refilling", "hissing",
             "hisses", "phantom flush*", "ghost flush*", "will not stop filling", "keeps flushing",
             "water keeps running", "constantly fills", "keeps making noise"],
     "also": [TOILET + ["toilet tank", "cistern"]],
     "not": ["toilet paper", "run out", "running out", "ran out", "runs out", "potty", "toilet train*",
             "public toilet*", "run to the toilet", "running to the toilet", "run to the bathroom", "diarrhea"],
     "answers": ["A running toilet is almost always the flapper, the rubber seal at the bottom of the tank. Take the "
                 "lid off and check that the chain isn't too tight or tangled; if the flapper is warped or slimy, "
                 "shut off the water, flush and swap in a new one for a few dollars. If water is spilling into the "
                 "overflow tube instead, lower the float so the fill valve shuts off sooner."]},
    {"id": "home.plumbing.clogged_toilet",
     "any": ["clog*", "unclog*", "blocked", "blockage", "backed up", "backing up", "will not flush", "not flushing",
             "does not flush", "plunger", "plunge", "plunging", "flush properly", "weak flush"],
     "also": [TOILET],
     "not": ["overflow*", "flooding"],
     "answers": ["Use a flange plunger, the kind with a rubber sleeve on the bottom: seal it over the hole and give "
                 "10 to 15 firm, steady pumps. No plunger? Squirt in a good amount of dish soap, pour in a bucket of "
                 "hot (not boiling) water from waist height and wait 10 minutes. A toilet auger, about $20, clears "
                 "anything deeper, and never mix drain chemicals in a toilet."]},
    {"id": "home.plumbing.overflowing_toilet",
     "any": ["overflow*", "flooding", "about to overflow", "water everywhere", "rising"],
     "also": [TOILET],
     "answers": ["Stop the water first: turn the shut-off valve on the wall behind the toilet clockwise, or take the "
                 "tank lid off and lift the float so it stops filling. Don't flush again. Once the water level drops, "
                 "clear the clog with a flange plunger or a toilet auger, and mop up with old towels."]},
    {"id": "home.plumbing.slow_drain",
     "any": ["slow drain*", "draining slowly", "drains slowly", "drain slowly", "draining slow", "drains slow",
             "slow to drain", "clogged", "clog", "clogs", "unclog*", "blocked", "blockage", "not draining",
             "will not drain", "does not drain", "backing up", "backed up", "standing water", "drain cleaner*"],
     "also": [SINK],
     "not": TOILET + ["dishwasher", "washing machine", "washer", "pool", "sinus*", "nose", "battery", "phone",
                      "laptop", "gutter*", "ears", "ear", "tear duct*"],
     "answers": [SLOW_DRAIN]},
    {"id": "home.plumbing.slow_drain_slowly",
     "any": ["slow", "slowly", "slower", "sluggish", "takes forever", "takes ages", "takes a long time"],
     "also": [["drain", "drains", "draining", "drained", "drainage", "go down", "goes down", "going down"],
              SINK + ["kitchen sink", "bathroom sink", "water"]],
     "not": TOILET + ["dishwasher", "washing machine", "washer", "pool", "battery", "phone", "laptop", "gutter*",
                      "internet", "wifi", "computer", "car", "traffic", "tub of", "hot water"],
     "answers": [SLOW_DRAIN]},
    {"id": "home.plumbing.dripping_faucet",
     "any": ["drip*", "leak*", "will not turn off", "will not shut off", "keeps running", "will not stop"],
     "also": [FAUCET],
     "not": ["water heater", "outdoor", "sink cabinet", "under the sink", "under my sink", "dance", "shoes"],
     "answers": ["A dripping faucet is usually an easy fix you can do yourself. Turn off the valves under the sink, "
                 "take off the handle and replace the worn washer, O-ring or cartridge inside; bring the old part "
                 "to a hardware store to match it. The parts cost a few dollars, and a drip a second wastes about "
                 "3,000 gallons (11,000 liters) of water a year."]},
    {"id": "home.plumbing.low_pressure",
     "any": ["water pressure", "low pressure", "weak pressure", "pressure is low", "pressure is weak",
             "pressure dropped", "weak stream", "trickle", "trickles", "barely any water", "barely comes out"],
     "also": [["water", "shower", "showers", "showerhead", "shower head", "faucet", "faucets", "tap", "taps",
               "sink", "kitchen", "bathroom", "house", "hose"]],
     "not": ["blood pressure", "tire*", "tyre*", "peer pressure", "pressure cooker", "air pressure", "cabin",
             "pressure washer*", "under pressure"],
     "answers": ["If it's just one fixture, unscrew the showerhead or faucet aerator and soak it overnight in white "
                 "vinegar to dissolve the mineral buildup; that fixes most cases. If the whole house is weak, make "
                 "sure the main shut-off valve is fully open, look for leaks, and ask your water company whether "
                 "pressure is low in your area. A failing pressure regulator is a job for a plumber."]},
    {"id": "home.plumbing.leak_under_sink",
     "any": ["leak*", "drip*", "puddle*", "water under", "wet", "damp"],
     "also": [["under the sink", "under my sink", "under the kitchen sink", "under my kitchen sink",
               "under the bathroom sink", "under my bathroom sink", "sink cabinet", "below the sink",
               "beneath the sink", "pipe", "pipes", "p trap", "drain pipe", "supply line"]],
     "not": ["frozen", "freez*", "burst*", "gas", "roof"],
     "answers": ["Put a bucket under it, dry everything off and run the water to see exactly where it drips. A leak at "
                 "a slip nut on the curved drain trap often stops if you hand-tighten it or replace its washer, and a "
                 "leaking supply line can be tightened or swapped for a new braided hose for a few dollars. If water "
                 "is coming from the pipe itself, close the shut-off valve and call a plumber."]},
    {"id": "home.plumbing.garbage_disposal",
     "any": ["garbage disposal*", "disposal", "disposals", "disposer", "insinkerator", "waste disposal unit"],
     "also": [["hum*", "jam*", "stuck", "not spinning", "will not spin", "does not spin", "will not turn",
               "nothing happens", "buzz*", "grinding", "fix", "not working", "stopped working", "does not work",
               "will not work", "broken", "dead", "reset"]],
     "answers": ["A humming disposal is jammed. Turn it off and cut the power, then fit an Allen wrench (usually 1/4 "
                 "inch) into the hole in the bottom center of the unit and work it back and forth to free the blades. "
                 "Pull out anything stuck with tongs, never your hand, press the red reset button on the bottom, and "
                 "run cold water as you switch it back on."]},
    {"id": "home.plumbing.drain_smell",
     "any": ["smell*", "stink*", "odor*", "odour*", "sewer gas", "rotten egg*"],
     "also": [["drain", "drains", "sink", "sinks", "garbage disposal", "disposal", "plughole", "shower drain",
               "floor drain", "pipes"]],
     "not": ["gas leak", "smell gas", "smells like gas", "washing machine", "washer", "dishwasher", "fridge",
             "refrigerator", "trash can", "garbage can"],
     "answers": ["A smelly drain is usually food, grease or hair rotting in the pipe. Pour half a cup of baking soda "
                 "down it, then a cup of white vinegar, wait 15 minutes and flush with a kettle of hot water; for a "
                 "garbage disposal, also grind a few ice cubes and lemon peels. A sewer smell from a sink, shower or "
                 "floor drain that's rarely used means its trap has dried out, so just run water for a minute."]},
    {"id": "home.plumbing.water_heater",
     "any": ["water heater*", "hot water heater*", "hot water tank", "hot water cylinder", "boiler", "geyser"],
     "also": [["not hot", "not getting hot", "not hot enough", "lukewarm", "no hot water", "runs out", "running out",
               "run out", "ran out", "cold", "warm", "not heating", "not working", "stopped working", "pilot",
               "fix", "problem", "problems", "issue", "issues", "wrong", "enough hot water"]],
     "not": ["leak*", "noise*", "noisy", "popping", "rumbling", "banging", "buy", "replace my", "tankless or",
             "or tankless", "solar"],
     "answers": [HOT_WATER]},
    {"id": "home.plumbing.no_hot_water",
     "any": ["no hot water", "not enough hot water", "run out of hot water", "running out of hot water",
             "runs out of hot water", "ran out of hot water", "hot water runs out", "hot water keeps running out",
             "water is lukewarm", "lukewarm water", "water is not getting hot", "water will not get hot",
             "water does not get hot", "water never gets hot", "water is not hot", "hot water is not hot",
             "hot water is not working", "hot water stopped working", "hot water is cold", "hot water goes cold",
             "hot water turns cold", "water is only warm"],
     "not": ["dishwasher", "washing machine", "hotel", "camping", "rv", "car"],
     "answers": [HOT_WATER]},
    {"id": "home.plumbing.shut_off_valve",
     "any": ["shut off valve*", "shutoff valve*", "main valve", "water main", "main water valve", "stop valve",
             "stopcock", "stop tap", "turn off the water", "turn off my water", "turn the water off",
             "shut off the water", "shut the water off", "main shut off", "main shutoff", "water shut off",
             "water shutoff", "turn off water to"],
     "not": ["water heater", "ice maker", "toilet", "sink"],
     "answers": ["The main shut-off is usually where the water line enters the house: on the front wall of the "
                 "basement or crawl space, in a utility room or garage near the water heater, or under the kitchen "
                 "sink. In warm climates it's often outside near the meter. Find it before an emergency and check "
                 "that it turns; each sink and toilet also has its own small valve."]},
    {"id": "home.plumbing.prevent_frozen_pipes",
     "any": ["freez*", "frozen", "burst*", "froze"],
     "also": [["pipe", "pipes", "plumbing", "water line*", "water lines", "outdoor faucet*", "spigot*",
               "outside tap*", "hose bib*"]],
     "not": ["thaw*", "unfreeze", "already frozen", "pipes are frozen", "pipe is frozen", "pipes froze",
             "pipe froze", "pipes have frozen", "pipe has frozen", "burst pipe", "pipe burst", "pipes burst",
             "freezer"],
     "answers": ["Keep the heat at 55 F (13 C) or higher, even when you're away, and let a faucet on an outside wall "
                 "drip on the coldest nights. Open the cabinet doors under sinks so warm air reaches the pipes, wrap "
                 "pipes in the garage, attic or crawl space with foam sleeves, and disconnect garden hoses and shut "
                 "off the outdoor faucets before the first freeze."]},
    {"id": "home.plumbing.thaw_frozen_pipes",
     "any": ["thaw*", "unfreeze", "already frozen", "pipes are frozen", "pipe is frozen", "pipes froze",
             "pipe froze", "pipes have frozen", "pipe has frozen", "frozen pipe*"],
     "also": [["pipe", "pipes", "plumbing", "water line*", "faucet*", "tap", "taps", "frozen pipe*"]],
     "not": ["burst", "pipe burst", "pipes burst", "freezer", "chicken", "meat", "turkey"],
     "answers": ["Open the faucet so water can flow as the ice melts, then warm the frozen section with a hair dryer, "
                 "a heating pad or towels soaked in hot water, starting nearest the faucet. Never use an open flame. "
                 "If you can't find or reach the frozen spot, or a pipe has split, shut off the main water valve and "
                 "call a plumber."]},
    {"id": "home.plumbing.burst_pipe",
     "any": ["burst pipe*", "pipe burst", "pipes burst", "pipe has burst", "pipe broke", "broken pipe*",
             "pipe split", "water pouring", "pipe is spraying"],
     "answers": ["Turn off the main water shut-off right away, then open the cold taps to drain the pipes and switch "
                 "off the electricity in the wet area if it's safe to reach the breaker. Call an emergency plumber, "
                 "mop up and move belongings out of the water, and take photos for your insurance."]},

    {"id": "home.plumbing.replace_faucet",
     "any": ["replace", "replacing", "install", "installing", "new", "swap", "swapping", "change", "changing",
             "put in"],
     "also": [FAUCET + ["kitchen faucet", "bathroom faucet"]],
     "not": ["drip*", "leak*", "water heater", "filter*", "washer", "cartridge", "aerator", "water pressure", "pressure"],
     "answers": ["Turn off the hot and cold valves under the sink and open the faucet to drain it. Disconnect the supply "
                 "lines, unscrew the mounting nuts from underneath (a basin wrench makes this much easier), lift the "
                 "old faucet out and clean the sink. Set the new one in with its gasket, tighten the nuts, connect new "
                 "braided supply lines hand-tight plus a quarter turn, and run the water to check for leaks."]},
]
