"""How long sports how-tos take (task #942): taping an ankle or wrist, and how long to keep the tape
on. Each entry needs the time ask and the taping, so it answers the question asked on its own and
the follow-up to the how-to ("How do I tape an ankle for basketball?" then "How long does that
take?"), which the contextual layer reads with the earlier message in front."""

TAPE = ["tape", "taping", "taped", "strapping", "kt tape", "kinesio*"]
JOINT = ["ankle", "ankles", "wrist", "wrists", "knee", "knees", "thumb", "finger", "fingers", "foot", "feet", "arch",
         "shoulder"]

ENTRIES = [
    {"id": "sports.taping.time_to_tape",
     "any": TAPE,
     "also": [["how long does", "how long do", "how long will", "how long would", "how long it takes", "how much time",
               "how many minutes", "how quickly", "how fast", "take long", "takes long"], JOINT],
     "not": ["keep it on", "keep the tape on", "keep tape on", "leave it on", "leave the tape on", "leave tape on",
             "leave kt", "wear it", "wear the tape", "last", "lasts", "stay on", "measur*", "duct", "scotch", "masking",
             "painter*", "video", "cassette", "vhs"],
     "weight": 0.15,
     "ask": "",
     "answers": ["With a little practice an ankle tape job is a 3 to 5 minute task, though the first few can take 10 "
                 "while you learn the anchors, stirrups and figure-eights. Kinesiology tape on a knee or shoulder "
                 "goes on in a couple of minutes; apply it 20 to 30 minutes before you play so the glue sets."]},

    {"id": "sports.taping.how_long_to_keep_on",
     "any": TAPE,
     "also": [["leave", "leaving", "keep", "keeping", "wear", "wearing", "stay on", "stays on", "last", "lasts",
               "take it off", "take off", "taking it off", "remove", "removing", "come off", "peel"],
              ["how long", "how many hours", "how many days", "when should i", "when do i", "when can i"], JOINT],
     "not": ["measur*", "duct", "scotch", "masking", "painter*", "video", "cassette", "vhs"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Take athletic tape off right after the game or practice; leaving rigid tape on for more than a few "
                 "hours can irritate the skin and cut circulation. Kinesiology tape is made to stay on longer, "
                 "usually 3 to 5 days, even through showers. Peel it slowly in the direction of hair growth."]},
]
