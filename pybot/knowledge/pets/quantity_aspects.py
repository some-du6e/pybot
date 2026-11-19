"""How long for dog how-tos (task #942): how long a puppy's chewing phase lasts, and how long and how
often to run training sessions. Each entry needs the quantity ask and the dog, so it answers the
question asked on its own and the follow-up to the how-to ("How do I stop my puppy chewing
everything?" then "How long does that take?"), which the contextual layer reads with the earlier
message in front."""

from .words import DOG, NOT_DOG

ENTRIES = [
    {"id": "pets.dogs.chewing_phase_length",
     "any": ["chew", "chews", "chewing", "chewed", "chewer", "teething", "teethe", "mouthing", "nipping", "biting"],
     "also": [["how long", "how many months", "how many weeks", "how much time", "what age", "how old", "grow out of",
               "outgrow", "out of it", "phase last", "phase end", "until he stops", "until she stops",
               "until they stop", "until it stops", "when will he stop", "when will she stop", "when will they stop",
               "when will it stop", "when does it stop", "when do puppies stop", "when do dogs stop"], DOG],
     "not": NOT_DOG + ["bone", "bones", "rawhide", "bully stick*", "antler*", "treat", "treats", "food", "kibble",
                       "gum", "chocolate", "grape*", "toxic", "swallow*", "ate a", "vet", "senior", "old dog",
                       "older dog"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Puppy chewing peaks while the adult teeth come in, from about 3 to 6 months, and eases once they're "
                 "all through at around 7 months, though many dogs chew hard until they're 1 to 2 years old. With "
                 "steady swaps to a chew toy every time, you'll usually see fewer chewed shoes within two to four "
                 "weeks."]},

    {"id": "pets.dogs.training_session_length",
     "any": ["train", "training", "session", "sessions", "practice", "practise", "practicing", "practising", "lesson",
             "lessons", "teach", "teaching", "commands", "tricks"],
     "also": [["how long should", "how long do i", "how many minutes", "how much time", "how often",
               "how many times", "how many sessions", "each session", "per session", "per day", "a day", "each day",
               "every day"], DOG],
     "not": NOT_DOG + ["potty", "toilet", "house train*", "housetrain*", "housebreak*", "crate", "pee", "poop",
                       "how long does it take", "how long will it take", "how long until", "how long before",
                       "how many weeks", "how many months", "home alone", "feed", "feeding", "meals", "exercise",
                       "play session*", "playtime", "nap", "naps"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Keep dog training sessions to 5 to 10 minutes, two or three times a day, and stop while your dog is "
                 "still keen; puppies lose focus after a few minutes. Work on one command at a time, use small soft "
                 "treats, and end each session on an easy win."]},
]
