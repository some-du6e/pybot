"""What happens around a flight that passengers ask about (task #564): why air traffic control
holds a plane, why planes circle before landing or abort a landing, how pilots talk to the tower,
and what air traffic controllers earn and how people become one.

The glossary answers "what is air traffic control"; modes_air_water.py answers flying safety,
weather and turbulence."""

_ATC = ["air traffic control", "air traffic controller", "air traffic controllers", "atc", "air traffic",
        "control tower"]
# The radio ask names the other end of the call more loosely ("How do pilots talk to the tower?").
_ATC_RADIO = _ATC + ["the tower", "controllers", "controller"]
_PLANE = ["plane", "planes", "flight", "flights", "airplane", "airplanes", "aircraft", "jet", "jets", "pilot",
          "pilots", "airliner", "airliners", "airport"]
_HOLD = ["delay", "delays", "delayed", "hold", "holds", "holding", "held", "hold up", "held up", "late", "stuck",
         "tarmac", "ground stop", "ground stops", "waiting", "wait", "sat", "sitting", "slow", "backed up"]


def _career(turn, ctx):
    if turn.has_any(("salary", "salaries", "make", "makes", "earn", "earns", "pay", "paid", "money", "income")):
        return ("In the US, air traffic controllers earn a median of about $137,000 a year, and senior controllers at "
                "the busiest facilities can make over $200,000. Pay starts lower during training at the FAA Academy "
                "and rises with each certification.")
    return ("In the US you apply to the FAA before your 31st birthday, pass a medical, a background check and the "
            "ATSA aptitude test, then train for several months at the FAA Academy in Oklahoma City and for one to "
            "three years on the job. Controllers retire by 56, and the pay, a median of about $137,000, reflects the "
            "stress of the job.")


ENTRIES = [
    {"id": "transport.air.atc_delays",
     "any": _ATC + _HOLD,
     "also": [_ATC, _HOLD],
     "not": ["what is air traffic control", "what does air traffic control do", "salary", "become", "career",
             "train set", "game"],
     "answers": ["Controllers can only safely land and launch so many planes an hour at each airport and through "
                 "each sector of sky. When storms close routes, strong winds cut the runways in use, or more flights "
                 "are scheduled than the airport can take, they hold planes at the gate or on the ground, which is "
                 "safer and cheaper than circling in the air; staff shortages at control centers add to it."],
     "ask": ""},
    {"id": "transport.air.holding_pattern",
     "any": ["circle", "circles", "circled", "circling", "holding pattern", "holding patterns", "in a hold",
             "go around", "go arounds", "go-around", "aborted landing", "abort the landing", "aborted the landing",
             "missed approach", "pulled up", "climbed again", "took off again", "flew around"],
     "also": [_PLANE + ["landing", "land", "runway"]],
     "not": ["bird", "birds", "vulture", "vultures", "hawk", "helicopter", "drone", "kite", "model plane"],
     "answers": ["Planes circle in a holding pattern when the airport can't take them yet: a rush of arrivals, a "
                 "storm over the field, a runway change or a problem on the ground. Controllers stack them in "
                 "racetrack loops at different heights and call them in one by one, and every flight carries extra "
                 "fuel for this. If a plane climbs away just before touching down, that's a go-around, a routine "
                 "safety move when the runway or the approach isn't right."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.air.pilot_radio",
     "any": ["talk", "talks", "talking", "communicate", "communicates", "communicating", "communication",
             "speak", "speaks", "radio", "radios", "language", "frequency", "frequencies"],
     "also": [_ATC_RADIO, ["pilot", "pilots", "cockpit", "plane", "planes", "aircraft", "airplane"]],
     "not": ["salary", "become", "passenger", "passengers", "flight attendant"],
     "answers": ["By VHF radio, on a different frequency for each stage: clearance delivery and ground control at "
                 "the gate, the tower for takeoff and landing, then departure, regional center and approach "
                 "controllers along the way. Pilots read every instruction back to confirm it, in English, the "
                 "international language of aviation, and over oceans they switch to satellite text messages or "
                 "long-range HF radio."],
     "ask": ""},
    {"id": "transport.air.controller_career",
     "any": ["salary", "salaries", "make", "earn", "earns", "pay", "paid", "become", "becoming", "career",
             "requirements", "qualifications", "age limit", "how old", "school", "training", "job"],
     "also": [["air traffic controller", "air traffic controllers", "air traffic control"]],
     "not": ["delay", "delays", "delayed"],
     "answers": [_career],
     "ask": ""},
]
