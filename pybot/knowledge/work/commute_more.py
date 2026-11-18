"""Commute asks the mode rows skip: walking to work in winter without arriving sweaty, and train delays that
keep making you late."""

WALK = ["walk to work", "walking to work", "walk to the office", "walking to the office", "walk to my job",
        "walk to my office", "walk in to work", "my walk to work", "my walking commute", "walk commute"]
COLD = ["winter", "cold", "freezing", "snow", "snowy", "icy", "below zero", "chilly", "frigid"]
TRAIN = ["train", "trains", "subway", "metro", "tube", "rail", "commuter rail", "underground", "tram"]

ENTRIES = [
    {"id": "work.commute.walk_winter",
     "any": COLD + ["stay warm", "staying warm", "keep warm", "keeping warm", "overheat*", "bundle up", "layer up",
                    "what should i wear", "what to wear", "how should i dress", "how to dress", "how do i dress"],
     "also": [WALK, COLD + ["stay warm", "staying warm", "keep warm", "keeping warm"]],
     "not": ["rain", "rainy", "summer", "heat", "hot weather"],
     "weight": 0.1,   # above the walking mode's rain-first weather cell (0.68)
     "ask": "How long is your walk?",
     "answers": ["Layer so you can open up as you warm: a thin wicking base layer, a light fleece and a windproof "
                 "shell, plus a hat, gloves and a neck gaiter you can pull down. Start out feeling slightly cold, "
                 "since you'll heat up within ten minutes, and wear boots with good grip, changing into your work "
                 "shoes at the office."]},
    {"id": "work.commute.train_delays",
     "any": ["delay", "delays", "delayed", "always late", "running late", "late every", "late to work",
             "cancellations", "cancelled trains", "canceled trains"],
     "also": [TRAIN, ["work", "job", "office", "my boss", "my manager", "commute", "commuting"]],
     "not": ["flight", "flights", "airport", "plane", "connection in", "refund for a flight", "train my",
             "train the", "training", "why are", "what causes"],
     "ask": "How long is your train ride?",
     "answers": ["Take the train before the one you need, so a delay costs you waiting time rather than lateness, and "
                 "turn on alerts in your transit app to spot trouble before you leave. Know a backup route, like a "
                 "bus line or another station, and if delays are regular, tell your manager and ask about shifting "
                 "your hours. Many operators also give refunds or credits for long delays."]},
]
