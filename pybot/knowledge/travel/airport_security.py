"""How long airport security takes: "How long does security usually take?", "Are the TSA lines
bad on Monday mornings?". Bare "security" in these asks is the airport checkpoint, not computer
security (understanding/senses.py keeps tech.security off them)."""

_TECH = ["password*", "account*", "computer*", "laptop*", "phone*", "app", "apps", "software", "update*",
         "scan", "scans", "scanning", "antivirus", "virus*", "malware", "network*", "wifi", "wi fi", "router*",
         "cyber*", "online", "website*", "camera*", "alarm*", "system", "systems", "clearance*", "deposit*",
         "social security", "job security", "guard", "guards", "company", "companies", "certificate*"]

ENTRIES = [
    {"id": "travel.airport_security.wait_time",
     "any": ["security", "tsa", "security line*", "security check*", "security queue*", "airport security"],
     "also": [["how long", "how much time", "wait", "waits", "waiting", "wait time*", "line", "lines", "queue",
               "queues", "minutes", "take", "takes", "busy", "crowded", "slow", "fast", "quick", "long"]],
     "not": _TECH + ["liquid*", "shoes", "belt", "carry on", "bring", "allowed", "pack", "packing", "medication*",
                     "food", "snack*", "formula", "breast milk", "knife", "knives", "lighter*", "pat down"],
     "answers": ["Usually 10 to 30 minutes, but big airports at peak times (early mornings, Sunday evenings "
                 "and holidays) can take 45 minutes to an hour. PreCheck or CLEAR lanes are often under 10 "
                 "minutes, and many airports post live wait times on their websites, which is why airlines say "
                 "to arrive 2 hours before a domestic flight and 3 before an international one."],
     "ask": ""},
]
