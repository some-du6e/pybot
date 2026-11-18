"""Bike seat height: "How high should my bike seat be?", "My knees hurt when I cycle, is my saddle too
low?". The fever answer used to take these through its bare "how high" trigger (health/colds_flu.py)."""

ENTRIES = [
    {"id": "fitness.bike_fit.seat_height",
     "any": ["seat", "seats", "saddle", "saddles"],
     "also": [["bike", "bikes", "bicycle", "bicycles", "cycling", "cycle", "cycles", "biking", "spin bike",
               "exercise bike", "stationary bike", "peloton", "road bike", "mountain bike", "spin class"],
              ["how high", "height", "too low", "too high", "adjust*", "raise", "lower", "right height", "set up",
               "setting", "knee", "knees", "where should"]],
     "not": ["car seat", "toilet seat", "seat belt", "seatbelt", "booster", "child seat", "kid seat", "baby seat",
             "child bike seat", "airplane", "plane", "train", "bus", "theater", "theatre", "stadium", "comfortable",
             "comfort", "sore", "numb*", "padded", "gel", "cover", "covers"],
     "answers": ["Set it so your leg is almost straight at the bottom of the pedal stroke, with a slight bend of "
                 "about 25 to 35 degrees at the knee: sit on the saddle, put your heel on the pedal at its lowest "
                 "point, and your leg should be just straight. A seat that's too low strains the front of the knee, "
                 "while one that's too high makes your hips rock and pulls at the back of it."],
     "ask": ""},
]
