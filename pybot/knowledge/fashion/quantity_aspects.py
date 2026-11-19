"""How long fashion how-tos take (task #942): breaking in new boots or shoes, drying a hand-washed
sweater, getting a suit or dress altered before an event. Each entry needs the time ask and the
item, so it answers the question asked on its own ("How long does it take to break in leather
boots?") and the follow-up to the how-to ("How do I break in new boots?" then "How long does that
take?"), which the contextual layer reads with the earlier message in front."""

HOW_LONG = ["how long", "how many days", "how many weeks", "how many hours", "how much time", "how quickly",
            "how fast", "how soon", "take long", "takes long", "time does it take", "time will it take"]
SHOES = ["shoes", "shoe", "boots", "boot", "heels", "sneakers", "trainers", "loafers", "oxfords", "doc martens",
         "dr martens", "docs", "flats", "sandals", "birkenstocks", "leather", "clogs"]
KNITS = ["sweater", "sweaters", "jumper", "jumpers", "wool", "woolen", "woollen", "cashmere", "merino", "cardigan",
         "cardigans", "knit", "knits", "knitwear", "alpaca"]

ENTRIES = [
    {"id": "fashion.care.break_in_time",
     "any": ["break in", "breaking in", "broken in", "break them in", "break these in", "break it in", "wear them in",
             "wear in", "soften up", "stop hurting", "stop rubbing", "stop giving me blisters"],
     "also": [HOW_LONG, SHOES],
     "not": ["car", "engine", "horse", "glove", "gloves", "mitt", "baseball", "mattress", "brake", "brakes", "last",
             "lasts", "lifespan", "wear out", "wears out"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Expect one to four weeks for leather boots if you wear them a couple of hours a day, while "
                 "sneakers and soft leather shoes feel right within a few days. Stiff work boots and Dr. Martens sit "
                 "at the long end, so add an hour each day and cover rub spots with moleskin."]},

    {"id": "fashion.care.sweater_dry_time",
     "any": ["dry", "drying", "dries", "air dry", "to dry"],
     "also": [HOW_LONG, KNITS],
     "not": ["dry clean*", "dry cleaner*", "hair", "paint", "nail", "nails", "concrete", "glue", "dryer sheet*",
             "skin", "eyes"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Give a hand-washed wool sweater one to two days spread out on a dry towel, longer for chunky "
                 "knits or in a humid room. Roll it in a towel first to press the water out, flip it after "
                 "about 12 hours, and keep it away from radiators and direct sun so it keeps its shape."]},

    {"id": "fashion.suits.tailoring_time",
     "any": ["tailor", "tailored", "tailoring", "tailors", "alteration", "alterations", "altered", "alter it",
             "alter my", "taken in", "hemmed"],
     "also": [["how long does", "how long do", "how long will", "how long would", "how long it takes", "how much time",
               "how far ahead", "how far in advance", "how many weeks", "how many days", "how early", "how soon",
               "in advance", "ahead of time", "turnaround"],
              ["suit", "suits", "tux", "tuxedo", "tuxedos", "blazer", "jacket", "trousers", "pants", "dress",
               "gown", "wedding dress", "bridesmaid dress", "bridesmaid dresses"]],
     "not": ["length", "too long", "how long should my", "how long should the", "how long should a", "sleeve length"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Most tailors need one to two weeks for suit alterations like hemming trousers or taking in the "
                 "jacket, so bring it in three to four weeks before the event to leave room for a second fitting. "
                 "In wedding season, or for a wedding dress, allow six to eight weeks."]},
]
