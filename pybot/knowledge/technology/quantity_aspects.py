"""How long and how often for everyday tech chores (task #942): backing up a phone and cleaning the
dust out of a laptop or PC. Each entry needs the quantity ask, the chore and the device, so it
answers the question asked on its own and the follow-up to the how-to ("How do I back up my
iPhone?" then "How long does that take?"), which the contextual layer reads with the earlier
message in front."""

HOW_LONG = ["how long", "how much time", "how many minutes", "how many hours", "how quickly", "how fast", "take long",
            "takes long"]
HOW_OFTEN = ["how often", "how frequently", "how regularly", "how many times", "how many months", "how many weeks",
             "when should i", "when do i", "every day", "every week", "every month", "daily", "weekly", "monthly"]
BACKUP = ["back up", "backup", "backups", "backing up", "backed up", "back it up", "back them up"]
PHONE = ["iphone", "iphones", "phone", "phones", "android", "androids", "samsung", "pixel", "galaxy", "icloud", "ipad",
         "ipads", "cell phone", "cellphone", "smartphone", "smartphones", "mobile", "google one", "google drive"]
NOT_BACKUP = ["car", "cars", "reverse", "reversing", "drain", "drains", "sewer", "toilet", "sink", "traffic",
              "backup camera", "backup generator", "generator", "battery backup", "power bank", "charge", "charging"]
CLEAN = ["clean", "cleaning", "cleaned", "dust", "dusting", "dust out", "blow out", "blowing out", "compressed air",
         "canned air", "repaste", "thermal paste"]
FANS = ["fan", "fans", "vent", "vents", "heatsink", "heat sink", "dust", "inside", "insides", "compressed air"]
COMPUTER = ["laptop", "laptops", "computer", "computers", "pc", "pcs", "macbook", "macbooks", "notebook", "desktop",
            "gaming pc", "tower", "console", "ps4", "ps5", "playstation", "xbox"]
NOT_FANS = ["ceiling fan*", "bathroom fan*", "exhaust fan*", "range hood", "hood", "air conditioner*", "furnace",
            "dryer", "dryer vent*", "car", "screen", "keyboard", "monitor", "keys", "cache", "virus", "viruses",
            "malware", "files", "storage", "hard drive", "browser"]

ENTRIES = [
    {"id": "technology.backup.phone_backup_time",
     "any": BACKUP,
     "also": [HOW_LONG, PHONE],
     "not": NOT_BACKUP,
     "weight": 0.15,
     "ask": "",
     "answers": ["The first iCloud or Google backup of a phone can take an hour or more over Wi-Fi, depending on how "
                 "many photos and apps it holds; after that each backup only sends what changed and takes a few "
                 "minutes overnight. A wired backup to a computer usually takes 10 to 30 minutes."]},

    {"id": "technology.backup.phone_backup_frequency",
     "any": BACKUP,
     "also": [HOW_OFTEN, PHONE],
     "not": NOT_BACKUP,
     "weight": 0.15,
     "ask": "",
     "answers": ["Back up your phone every day, which iCloud and Google One do for you automatically each night while "
                 "the phone is locked, charging and on Wi-Fi. If you back up to a computer instead, do it at least "
                 "once a week and always before a software update, a repair or a trip."]},

    {"id": "technology.cleaning.computer_fan_frequency",
     "any": FANS,
     "also": [HOW_OFTEN, CLEAN, COMPUTER],
     "not": NOT_FANS,
     "weight": 0.15,
     "ask": "",
     "answers": ["Clean the fans and vents of a laptop or PC every 6 to 12 months, or every 3 to 6 months if you have "
                 "pets, smoke indoors or game a lot. Do it sooner if the fan gets loud, the bottom runs hot or games "
                 "start stuttering, since a clogged fan makes the processor slow itself down."]},

    {"id": "technology.cleaning.computer_fan_time",
     "any": FANS,
     "also": [HOW_LONG, CLEAN, COMPUTER],
     "not": NOT_FANS + ["last", "lasts"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Blowing the dust out through the vents with compressed air takes about 5 to 10 minutes. Opening the "
                 "bottom panel to clean the fan blades and heatsink properly takes 20 to 40 minutes the first time, "
                 "most of it spent on the screws; hold the fan still so it doesn't overspin."]},
]
