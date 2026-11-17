"""First aid for a hurt dog or cat, one injury at a time: a cut or bleeding paw, a nail cut into the
quick, and bee or wasp stings. pets.vet.emergency (pet_vet.py) says when to rush to the vet; these
say what to do right now. Before them a cut paw got the exercise answer (it matched "walk"), a
bleeding nail got the heat-cycle answer and a sting got the generic pet fallback."""

from .words import CAT_MORE, NOT_DOG, PET

PETS = PET + CAT_MORE

# Where a cut can be: a pet's body part, or what cut it.
_BODY = ["paw", "paws", "pad", "pads", "paw pad*", "foot", "feet", "leg", "legs", "toe", "toes", "ear", "ears",
         "ear flap*", "tail", "skin", "lip", "lips", "chest", "belly", "shoulder", "neck", "back", "side",
         "glass", "thorn*", "sharp", "barbed wire", "fence", "metal", "can lid", "rock", "rocks", "stick", "sticks"]

ENTRIES = [
    {"id": "pets.first_aid.cut_bleeding",
     "any": ["cut", "cuts", "gash", "gashes", "bleed*", "wound*", "laceration*", "sliced", "torn pad", "split pad",
             "ripped pad", "puncture*"],
     "also": [PETS, _BODY],
     # A nail in the quick has its own entry; gums, stool or a heat cycle are not wounds, and a
     # haircut or a food cut is not a cut.
     "not": NOT_DOG + ["nail", "nails", "claw", "claws", "dewclaw*", "dew claw*", "quick", "gum", "gums", "stool*",
                       "poop*", "urine", "pee*", "vomit*", "diarrhea", "in heat", "season", "hair", "fur", "coat",
                       "haircut*", "food", "kibble", "treat*", "calorie*", "cut back", "cut down", "cut out",
                       "eye", "eyes", "nose bleed*", "nosebleed*", "cost*", "price*", "fight*", "bit him", "bit her",
                       "bitten", "bite", "keeps licking", "stop licking", "cone"],
     "answers": ["Hold firm, steady pressure on the wound with gauze or a clean towel and do not lift it for five "
                 "minutes; most small cuts clot in that time. Once it stops, flush the area with lukewarm water or "
                 "saline, pick out any grit or glass you can see, and cover it with a non-stick pad and self-adhesive "
                 "wrap. If the cut is deep or gaping, or still oozing after ten minutes, see a vet the same day, "
                 "since paw pads often need stitches."],
     "ask": ""},
    {"id": "pets.first_aid.nail_quick",
     "any": ["quick", "nail", "nails", "toenail*", "toe nail*", "claw", "claws", "dewclaw*", "dew claw*"],
     "also": [PETS, ["bleed*", "blood", "bloody"]],
     "not": NOT_DOG,
     "answers": ["A nail cut into the quick bleeds a lot but is rarely serious. Press styptic powder, or cornstarch "
                 "or flour if you have none, into the nail tip and hold gentle pressure for two or three minutes "
                 "until it stops, then keep your pet calm and off walks for an hour so the clot holds. Call the vet "
                 "if it still bleeds after 15 to 20 minutes or the nail is torn or split."],
     "ask": ""},
    {"id": "pets.first_aid.sting",
     "any": ["stung", "sting", "stings", "stinger*", "bee", "bees", "wasp*", "hornet*", "yellow jacket*"],
     "also": [PETS],
     "not": NOT_DOG + ["jellyfish", "scorpion*", "honey", "spelling bee*", "bee pollen", "beeswax"],
     "answers": ["Scrape any stinger out sideways with a credit card rather than squeezing it, then hold a cold pack "
                 "wrapped in a cloth on the spot for 10 minutes; mild swelling and licking for a day are normal. Get "
                 "to a vet right away if the face or throat swells, your pet has trouble breathing, vomits, "
                 "collapses or was stung many times, and ask your vet before giving an antihistamine like plain "
                 "Benadryl."],
     "ask": "",
     "weight": 0.1},
]
