"""Checking a kitchen scale: known weights and the calibration mode. A cooking id, since the senses
table keeps "kitchen scale" and "digital scale" away from school entries (musical scales)."""

ENTRIES = [
    {"id": "cooking.measure.calibrate_scale",
     "any": ["calibrat*", "check if my scale", "check my scale", "test my scale", "scale is accurate",
             "scale is off", "scale accurate", "scale is wrong", "known weight*", "without weights",
             "without any weights", "without calibration weight*", "calibration weight*"],
     "also": [["scale", "scales"]],
     "not": ["bathroom scale*", "body weight", "weigh myself"], "weight": 0.1,
     "answers": ["Check it against something whose weight you know: a US nickel weighs 5 grams, a penny 2.5 grams, "
                 "and a liter of water 1 kilogram once you tare the container. Most digital scales also have a "
                 "calibration mode in the manual, often a long press on the tare or unit button, that asks for a "
                 "set weight. Fresh batteries and a hard, level counter fix a lot of drifting readings."],
     "ask": ""},
]
