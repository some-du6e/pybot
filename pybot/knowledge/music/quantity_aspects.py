"""How long and how often for guitar strings (task #942): how long restringing takes and how often
to change the strings. Each entry needs the quantity ask, the strings and the instrument, so it
answers the question asked on its own and the follow-up to a restringing how-to ("How do I
restring my guitar?" then "How long does that take?"), which the contextual layer reads with the
earlier message in front."""

GUITAR = ["guitar", "guitars", "acoustic", "acoustics", "electric guitar", "electric guitars", "bass guitar", "bass",
          "ukulele", "ukuleles", "uke", "classical guitar"]
NOT_OTHER = ["violin", "violins", "cello", "cellos", "harp", "piano", "racket", "racquet", "rackets", "racquets",
             "tennis", "badminton", "squash", "bow", "kite", "puppet"]

ENTRIES = [
    {"id": "music.guitar.restring_time",
     "any": ["restring*", "re string*", "strings", "string"],
     "also": [["restring*", "re string*", "change", "changing", "replace", "replacing", "swap", "swapping", "new",
               "fit", "fitting", "put on", "put new"],
              ["how long", "how much time", "how many minutes", "how quickly", "how fast", "take long", "takes long"],
              GUITAR + ["strings"]],
     "not": ["last", "lasts", "lifespan", "how long have"] + NOT_OTHER,
     "weight": 0.15,
     "ask": "",
     "answers": ["Restringing a guitar takes about 20 to 30 minutes the first time and 10 to 15 once you've done it "
                 "a few times. New strings stretch and slip flat for a day or two, so pull each one gently along its "
                 "length after fitting it and retune a few times before you play for real."]},

    {"id": "music.guitar.string_change_frequency",
     "any": ["strings", "string", "restring*", "re string*"],
     "also": [["how often", "how frequently", "how regularly", "how many months", "last", "lasts", "lifespan",
               "when should i", "when do i", "when to", "when is it time", "time to change", "time to replace",
               "need changing", "need replacing", "need new", "wear out", "go dead", "go bad", "old strings",
               "dead strings"],
              GUITAR],
     "not": NOT_OTHER,
     "weight": 0.15,
     "ask": "",
     "answers": ["If you play a few times a week, change guitar strings every two to three months, or after roughly "
                 "100 hours of playing; daily players often restring every month. Swap them early once they sound "
                 "flat and lifeless, won't hold their tuning, or feel gritty or look dark, and wipe them after each "
                 "session so a set lasts longer."]},
]
