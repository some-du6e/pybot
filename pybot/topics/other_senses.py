"""Fallback topics for the other senses of common trigger words: a running toilet, running
late, running a fever, a fall at home, dealing with a picky eater, a breakup, a pet's death or
a neighbor. understanding/senses.py keeps these messages away from the sport, autumn and
shopping topics; these give them a useful answer instead of the ask-for-details reply.
Format in pybot/topics/__init__.py."""

OLDER = ["grandma", "grandpa", "grandmother", "grandfather", "grandparent", "grandparents", "nana",
         "granny", "elderly", "older", "senior", "seniors", "aging", "ageing", "mom", "mum", "dad",
         "mother", "father", "parent", "parents", "aunt", "uncle"]
KIDS = ["kid", "kids", "child", "children", "son", "daughter", "toddler", "toddlers", "baby", "boy", "girl",
        "preschooler", "picky", "fussy", "year old", "years old", "teen", "teenager", "grandson",
        "granddaughter"]
PETS = ["dog", "dogs", "cat", "cats", "puppy", "kitten", "pet", "pets", "rabbit", "bunny", "hamster",
        "guinea pig", "bird", "parrot", "horse"]
PARTNER = ["boyfriend", "girlfriend", "partner", "fiance", "fiancee", "ex", "relationship", "dating",
           "heartbroken", "heartbreak", "breakup", "spouse", "crush"]
TROUBLE = ["rude", "loud", "noise", "noisy", "complain*", "problem*", "issue*", "dispute*", "conflict*",
           "annoying", "parking", "parks", "fence", "barking", "deal with", "dealing with", "trouble",
           "difficult", "argument*", "music", "smoke", "smoking", "trash", "garbage",
           "property line", "tree", "trees", "nosy", "keeps", "always", "boundar*"]

TOPICS = [
    {"id": "home.running_toilet",
     "any": ["toilet keeps running", "toilet run*", "toilet is running", "toilet will not stop running",
             "toilet keeps filling", "toilet keeps refilling", "toilet will not stop filling", "running toilet",
             "toilet keeps flushing", "phantom flush*", "toilet constantly running",
             "toilet that runs", "toilet that keeps running", "toilet is always running"],
     "tip": "A toilet that keeps running is almost always the flapper or the fill valve. Lift the tank lid: if water "
            "leaks into the bowl, replace the flapper (a $5 part); if it spills into the overflow tube, lower the "
            "float. Shut the water valve first; each fix takes about 15 minutes."},
    {"id": "health.falls",
     "any": ["had a fall", "a bad fall", "took a fall", "after a fall", "from a fall", "fall prevention", "prevent falls",
             "preventing falls", "prevent a fall", "risk of falling", "fall risk", "fall at home", "falls at home",
             "fall down", "falls down", "fell down", "keeps falling down", "keeps falling over", "might fall", "fall again", "falling down",
             "fear of falling", "afraid of falling", "scared of falling", "slip and fall", "slipped and fell",
             "tripped and fell", "fell at home", "has fallen", "had fallen", "falls a lot", "fallen twice"],
     "also": [OLDER],
     "tip": "Most falls happen in bathrooms and on stairs: add grab bars and non-slip mats, clear loose rugs "
            "and clutter, put night lights in hallways and rails on both sides of stairs. Ask their doctor to check "
            "medicines that cause dizziness, and about balance exercise like tai chi.",
     "ask": "Have they fallen already?"},
    {"id": "work.running_late",
     "any": ["running late", "running late for", "running late to", "always late", "always running late", "late for work", "late to work",
             "late for school", "late to school", "late for class", "be on time", "being on time", "get there on time",
             "punctual*", "chronically late", "never on time", "late every", "late all the time", "keep being late"],
     "also": [["late", "on time", "punctual*", "lateness", "tardy", "tardiness"]],
     "tip": "If you're already late, send a short, honest heads-up before you're due with when you'll arrive. To stop "
            "it happening, plan backwards from your arrival time with a 15-minute buffer, lay out clothes and keys "
            "the night before, and set a leave-by alarm.",
     "ask": "Is it mostly mornings that slip?"},
    {"id": "health.fever",
     "any": ["fever*", "feverish", "running a temperature", "running a high temperature"],
     "not": ["hay fever", "cabin fever", "spring fever", "fever dream*", "saturday night fever", "football fever",
             "dengue", "yellow fever", "fever tree"],
     "tip": "Rest, drink plenty of fluids and dress in light layers; acetaminophen or ibuprofen bring a fever down if "
            "it's uncomfortable (no aspirin for children). Call a doctor for any fever in a baby under 3 months, one "
            "over 103F (39.4C), or one lasting more than 3 days."},
    {"id": "family.picky_eaters",
     "any": ["picky eater*", "fussy eater*", "picky eating", "fussy eating", "will not eat vegetables",
             "does not eat vegetables", "refuses to eat", "will only eat", "only eats", "eat more vegetables",
             "eat their vegetables", "eat his vegetables", "eat her vegetables", "eat their veggies",
             "try new foods", "trying new foods", "eat anything but", "will not eat anything"],
     "also": [KIDS],
     "tip": "Keep offering small tastes of new foods next to ones they already like, with no pressure or separate "
            "meals; many kids need 10 to 15 tries before they accept a food. Eat together, let them help shop and "
            "cook, and keep snacks small so they come to meals hungry.",
     "ask": "How old is your child?"},
    {"id": "family.breakup",
     "any": ["breakup", "break up", "broke up", "breaking up", "broken up", "get over my ex", "getting over my ex",
             "over a breakup", "heartbroken", "heartbreak", "dumped me", "got dumped", "split up"],
     "also": [PARTNER],
     "tip": "If you're deciding, ask whether the problems are about respect and trust, which rarely change, or about "
            "circumstances, which can. If it's over, give yourself time to grieve: lean on friends, keep your sleep "
            "and exercise routine, and mute your ex online for a while."},
    {"id": "pets.loss",
     "any": ["loss of my dog", "loss of my cat", "loss of a pet", "loss of my pet", "loss of our dog", "loss of our cat",
             "pet loss", "dog died", "cat died", "pet died", "dog passed away", "cat passed away", "pet passed away",
             "passed away", "put to sleep", "put him down", "put her down", "putting him down", "putting her down",
             "had to put down", "have to put down", "rainbow bridge", "grieving", "grief",
             "mourning", "euthanasia", "euthaniz*", "euthanis*", "losing my dog", "losing my cat", "losing a pet"],
     "also": [PETS],
     "tip": "I'm so sorry. Losing a pet is losing a family member, so give yourself time to grieve: keep a photo, "
            "collar or paw print close, talk with people who knew them, and wait until you feel ready before "
            "thinking about another pet. Pet-loss support lines can help too."},
    {"id": "home.neighbors",
     "any": ["neighbor*", "neighbour*"],
     "also": [TROUBLE],
     "tip": "Start with a friendly face-to-face chat at a calm moment: name the specific problem (music after 11, "
            "a car across your drive) and suggest a fix, assuming good intent. If it continues, keep a short log, "
            "then try a polite note, your landlord or HOA, or community mediation.",
     "ask": "What's going on with them?"},
]
