"""Health: first aid for everyday accidents. Burns, kitchen and serious cuts, nosebleeds, bee and
wasp stings, bug bites, ticks, sunburn, ice or heat on an injury, choking, CPR, heart attack and
stroke signs, a swallowed button battery or household product, splinters, fainting, the basics of
first aid and where to take a course.

Small cuts and scrapes belong to school.health.small_cut, blisters to fitness.injury.blisters, a
first aid kit to home.hazard.first_aid_kit, named sports injuries (a sprained ankle, a concussion) to
the sports_injuries module, and pets to the pets entries. Definitions ("what is CPR?") are the
glossary's.
"""

from ._shared import CHILDREN, PETS, has

# Someone else is the patient ("my sister is allergic to shrimp and had one"), so the answer says "they".
OTHER_PERSON = CHILDREN + ["friend", "friend's", "husband", "wife", "partner", "boyfriend", "girlfriend", "mom", "mum",
                           "mother", "dad", "father", "brother", "sister", "grandma", "grandpa", "coworker",
                           "colleague", "roommate", "guest", "student", "someone", "somebody", "he", "she", "him",
                           "her", "his"]

# A known allergy met its trigger: something was eaten, touched or stung, or a reaction has started.
ALLERGY_EXPOSED = ["ate", "eaten", "accidentally", "by accident", "swallowed", "ingested", "had some", "just had",
                   "bit into", "took a bite", "exposed", "touched", "stung", "reaction", "reacting", "swelling",
                   "swollen", "swell*", "hives", "breaking out", "broke out", "trouble breathing",
                   "difficulty breathing", "hard to breathe", "can not breathe", "wheez*", "throat is", "throat feels"]

ALLERGY_ASK = ["what should i do", "what do i do", "what can i do", "what to do", "what should we do", "what do we do",
               "how do i help", "how can i help", "how should i help", "should i call", "call 911", "emergency",
               "go to the er", "go to the hospital", "is it serious", "is this serious", "is that serious",
               "what now", "help"]


def _allergic_reaction(turn, ctx):
    if has(turn, *OTHER_PERSON):
        return ("Act fast: if they have an epinephrine auto-injector (EpiPen), help them use it in the outer thigh "
                "and call 911, especially at any sign of trouble breathing, throat tightness, swelling of the lips "
                "or tongue, vomiting or dizziness. Stay with them until help arrives, even if they start to feel "
                "better, since symptoms can come back hours later.")
    return ("Act fast: if you have an epinephrine auto-injector (EpiPen), use it in your outer thigh and call 911, "
            "especially at any sign of trouble breathing, throat tightness, swelling of your lips or tongue, vomiting "
            "or dizziness. Don't drive yourself, and keep someone with you, since symptoms can come back hours "
            "later.")

NOT_BURN = PETS + ["sunburn*", "sun burn*", "calorie*", "fat", "burn out", "burned out", "burnt out", "burnout",
                   "cd", "cds", "dvd", "rice", "toast", "food", "dinner", "cookies", "cake", "bread", "pizza",
                   "popcorn", "garlic", "the bottom", "heartburn", "candle*", "wood", "fuel", "fireplace",
                   "fire pit", "leaves", "trash", "bridges", "money", "razor burn", "carpet burn", "rug burn",
                   "eyes burn", "eyes are burning", "burning sensation", "pee", "urinat*", "chest", "throat",
                   "stomach", "cpu", "laptop", "phone", "motor", "engine", "clutch", "rubber", "song*", "playlist",
                   "mix", "calories", "incense", "sage", "coal", "charcoal", "smell*", "pan is", "the pan", "pot is",
                   "the pot", "nonstick"]

CUT_THINGS = ["knife", "knives", "chopping", "chop", "cutting", "slicing", "cooking", "kitchen", "onion*",
              "vegetable*", "veggies", "peeler", "mandoline", "grater", "tin can", "can lid", "opening a can", "glass",
              "broken", "razor", "scissors", "box cutter", "blade", "bleed*", "bandage*", "band aid*", "plaster*",
              "treat*", "clean it", "first aid"]

NOT_CUT = PETS + ["hair", "haircut", "bangs", "fringe", "cut back", "cut down", "cut out", "cut costs", "cut my losses",
                  "cut the grass", "cut my lawn", "cut ties", "cut off from", "cut corners", "cut carbs", "cut sugar",
                  "calories", "budget", "cable", "cord", "price", "tax", "cut in line", "cut class", "cut school",
                  "nails", "toenail*", "fingernail*", "nail clipper*"]


def _burn(turn, ctx):
    first = ("Hold the burn under cool, not icy, running water for 20 minutes, then take off rings or tight clothing "
             "nearby and cover it loosely with cling film or a clean, non-fluffy dressing. Skip ice, butter and "
             "toothpaste, and ")
    if turn.has_any(CHILDREN):
        return (first + "give children's paracetamol or ibuprofen for the pain. Get any burn on a baby or young "
                "child checked by a doctor, and go straight to the ER if it's larger than their palm, blistered or "
                "looks white or charred.")
    return (first + "take paracetamol or ibuprofen for the pain. Get medical help if it's bigger than your palm, "
            "looks white, leathery or charred, or blisters on the face, hands, feet or genitals.")


def _serious_cut(turn, ctx):
    if turn.has_any(("stitch", "stitches", "need stitches", "needs stitches")) or has(turn, "stitched"):
        return ("It probably needs stitches if it's deeper than about 6 mm (a quarter inch), gapes open or shows fat "
                "or muscle, is longer than about 2 cm (an inch), keeps bleeding after 10 minutes of firm pressure, "
                "or is on the face, a joint or the hand. Get it seen within 6 to 8 hours, and get a tetanus shot if "
                "yours is more than 5 years old and the cut was dirty.")
    return ("Press firmly on it with a clean cloth or gauze and don't lift it to check for a full 10 minutes, with "
            "the cut raised above the heart if you can; if blood soaks through, add another layer on top. Once it "
            "stops, rinse it under running water and cover it. Go to urgent care if it won't stop, gapes open or "
            "came from something dirty or rusty, and call 911 if blood is spurting.")


NOSE_WHY = ("why", "often", "keep getting", "keeps getting", "always", "all the time", "so many", "frequent",
            "frequently", "cause", "causes", "caused", "prevent", "stop getting", "winter", "dry air", "normal")


def _nosebleed(turn, ctx):
    if turn.has_any(NOSE_WHY):
        return ("Most nosebleeds come from dry air, which cracks the tiny blood vessels inside the nose, especially "
                "with winter heating, plus nose picking, colds, allergies and blowing hard. A humidifier at night and "
                "a dab of petroleum jelly or saline gel inside the nostrils prevent most of them. See a doctor if "
                "they happen several times a week, last over 20 minutes or you take blood thinners.")
    return ("Sit up and lean slightly forward, not back, so the blood doesn't run down the throat, then pinch the "
            "soft part of the nose just below the bony bridge for 10 to 15 minutes without letting go, breathing "
            "through the mouth. A cold pack on the bridge helps. Get medical help if it hasn't stopped after 20 "
            "minutes, follows a blow to the head or the bleeding is very heavy.")


SELF_FAINT = ("i fainted", "i passed out", "i feel faint", "i felt faint", "i am feeling faint", "i keep fainting",
              "i blacked out", "i might faint", "i am going to faint", "i was going to faint", "i almost fainted",
              "i nearly fainted", "i almost passed out", "i nearly passed out", "make me faint", "i get faint",
              "i feel like i am going to faint", "i feel like i am going to pass out", "about to faint",
              "about to pass out", "if i faint", "when i faint", "i pass out")


def _faint(turn, ctx):
    if turn.has_any(SELF_FAINT):
        return ("Lie down with your legs raised, or sit with your head between your knees, until it passes, then get "
                "up slowly, drink some water and eat something if you've skipped a meal. Common triggers are "
                "standing up fast, heat, dehydration, low blood sugar and the sight of blood. See a doctor after any "
                "faint you can't explain, and get emergency help if it came with chest pain or a racing heart.")
    return ("Lay them flat on their back and raise their legs about 30 cm (a foot) to get blood back to the brain, "
            "loosen anything tight and check they're breathing. Most people come round within a minute; keep them "
            "lying down for 10 to 15 minutes afterwards. Call 911 if they don't wake within a minute, aren't "
            "breathing normally, got hurt in the fall, or it happened with chest pain or during exercise.")


def _broken_bone(turn, ctx):
    """The taped-toe tip only when the message is about a toe; any other bone gets the ER signs alone."""
    toe = not {"toe", "toes", "toe's"}.isdisjoint(turn.words)
    tail = ("A broken toe is often just taped to the next one, but a crooked or open break, numbness or a cold, pale "
            "limb needs the ER right away.") if toe else (
            "Go straight to the ER if it looks bent or crooked, the skin is broken, or the hand or foot below it is "
            "numb, cold or pale.")
    return ("Signs of a break are sharp pain over one spot, swelling and bruising, a bend or bump that looks wrong, "
            "and not being able to use it or bear weight. Keep it still and supported, ice it wrapped in a cloth, "
            "raise it, and take ibuprofen or paracetamol, then get an X-ray at urgent care. " + tail)


ENTRIES = [
    {"id": "health.first_aid.burn",
     "any": ["burn", "burns", "burned", "burnt", "scald", "scalded", "scalding"],
     "also": [["hand", "hands", "finger*", "thumb", "arm", "arms", "wrist", "leg", "foot", "skin", "myself", "himself",
               "herself", "stove", "oven", "iron", "pan", "pot", "kettle", "hot water", "boiling", "hot coffee",
               "hot tea", "steam", "curling iron", "straightener", "grill", "minor", "treat*", "first aid", "soothe",
               "heal*", "blister*", "cream", "ointment", "aloe", "toaster", "hot oil", "oil", "tongue", "lip"]],
     "not": NOT_BURN,
     "answers": [_burn],
     "ask": ""},
    {"id": "health.first_aid.kitchen_cut",
     "any": ["cut my finger", "cut my thumb", "cut my hand", "cut myself", "sliced my finger", "sliced my thumb",
             "sliced my hand", "nicked my finger", "nicked my thumb", "nicked myself", "cut the tip of my finger",
             "cut his finger", "cut her finger", "cut his hand", "cut her hand", "cut their finger"],
     "also": [CUT_THINGS],
     "not": NOT_CUT + ["deep", "stitch*", "will not stop bleeding", "would not stop bleeding", "keeps bleeding"],
     "answers": ["Rinse it under cool running water, then press firmly with a clean cloth or paper towel for 5 to 10 "
                 "minutes, holding your hand above your heart, until the bleeding stops. Dry it, add a thin layer of "
                 "petroleum jelly or antibiotic ointment and wrap it with a bandage, keeping it dry while you cook. "
                 "Get it checked if it gapes open, won't stop bleeding after 10 minutes or you can't move the finger "
                 "normally."],
     "ask": ""},
    {"id": "health.first_aid.serious_cut",
     "any": ["deep cut", "deep cuts", "cut is deep", "stitch", "stitches", "need stitches", "needs stitches",
             "stitched", "will not stop bleeding", "would not stop bleeding", "keeps bleeding", "still bleeding",
             "bleeding a lot", "bleeding heavily", "lot of blood", "gash", "gashed", "sliced open", "cut open",
             "rusty"],
     "also": [["cut", "cuts", "cutting", "sliced", "finger*", "thumb", "hand", "knee", "leg", "foot", "arm", "palm", "lip",
               "chin", "forehead", "knife", "glass", "wound", "gash*", "nail", "bleed*", "stepped on"]],
     "not": NOT_CUT + ["knit*", "sew*", "crochet*", "embroider*", "quilt*", "stitch fix", "cross stitch",
                       "blanket stitch", "baseball", "nose", "nosebleed*", "gum", "gums", "period", "menstrua*",
                       "side stitch", "stitch in my side", "stitch when", "running", "jog*", "brush*", "floss*",
                       "tooth", "teeth", "car", "bike", "tool*", "rust"],
     "answers": [_serious_cut],
     "ask": ""},
    {"id": "health.first_aid.nosebleed",
     "any": ["nosebleed*", "nose bleed*", "bloody nose", "bloody noses", "nose is bleeding", "nose was bleeding",
             "nose started bleeding", "nose keeps bleeding", "nose will not stop bleeding", "bleeding nose",
             "bleeding from the nose", "bleeding from his nose", "bleeding from her nose", "bleeding from my nose",
             "nose bled"],
     "not": PETS + ["stain*", "blood out", "get it out", "shirt", "sheet*", "carpet", "pillow*", "laundry",
                    "wash out", "clothes", "fabric", "mattress", "couch"],
     "answers": [_nosebleed],
     "ask": ""},
    {"id": "health.first_aid.sting",
     "any": ["stung", "bee sting*", "wasp sting*", "hornet sting*", "sting", "stings", "stinger"],
     "also": [["bee", "bees", "wasp", "wasps", "hornet*", "yellow jacket*", "yellowjacket*", "stung", "stinger",
               "insect*", "bug"]],
     "not": PETS + ["jellyfish", "stingray*", "scorpion*", "nettle*", "sting operation", "police", "band", "singer",
                    "song*", "album", "eyes sting", "my eyes", "shampoo", "soap", "smoke", "nest*", "beekeep*",
                    "honey", "pollinat*", "get rid of", "keep wasps", "keep bees", "repel*", "attract*",
                    "hive", "beehive", "why do bees", "why do wasps", "why does a bee", "why bees", "why wasps",
                    "die after", "bees die"],
     "answers": ["If a bee left its stinger, scrape it out sideways with a fingernail or a card as soon as you can, "
                 "then wash the spot with soap and water and hold a cold pack on it for 10 minutes. An antihistamine "
                 "or hydrocortisone cream eases the itching, and ibuprofen the pain. Call 911 for swelling of the "
                 "face or throat, trouble breathing, dizziness or hives spreading over the body, and use an EpiPen if "
                 "one was prescribed."],
     "ask": ""},
    # A known allergy met its trigger ("I am allergic to cashews and just had one by mistake, what now?").
    # Hay fever and pets keep their own entries.
    {"id": "health.first_aid.allergic_reaction",
     "any": ["allerg*", "anaphyla*", "epipen*", "epi pen*", "epinephrine"],
     "also": [ALLERGY_EXPOSED, ALLERGY_ASK],
     "not": PETS + ["pollen", "hay fever", "seasonal", "dust", "dander", "mold", "pet allerg*", "prevent*",
                    "avoid*", "safe to eat", "can i eat", "what can i eat", "what to eat", "recipe*", "snack*",
                    "menu", "test*", "allergist",
                    # Contact rashes from things on the skin are not an emergency.
                    "detergent*", "soap*", "lotion*", "makeup", "cosmetic*", "shampoo*", "skincare", "skin care",
                    "moisturizer*", "sunscreen*", "perfume*", "fragrance*", "deodorant*", "jewelry", "nickel",
                    "earring*", "fabric*", "wool", "hair dye", "tattoo*", "laundry", "nail polish"],
     "answers": [_allergic_reaction],
     "ask": ""},
    {"id": "health.first_aid.bug_bites",
     "any": ["mosquito bite*", "bug bite*", "insect bite*", "bitten by mosquito*", "bitten by a mosquito",
             "bitten by bugs", "bitten by insects", "itchy bite*", "bites itch", "bites are itchy", "bite itches",
             "bite is itchy", "eaten alive by mosquito*", "mosquitoes bit", "mosquitos bit", "chigger bite*",
             "gnat bite*", "midge bite*", "no see um bite*"],
     "not": PETS + ["dog bite*", "cat bite*", "snake*", "tick*", "bed bug*", "bedbug*", "spider*", "flea*",
                    "prevent*", "avoid*", "repel*", "keep mosquitoes away", "keep bugs away", "why do mosquitoes",
                    "why mosquitoes", "attract*"],
     "answers": ["Wash the bite with soap and water, hold a cold pack on it for 10 minutes, then use hydrocortisone "
                 "cream or calamine lotion, or take an antihistamine like cetirizine if you have lots of bites. Try "
                 "not to scratch, which can break the skin and let it get infected. See a doctor if a bite turns hot, "
                 "red and spreading or you feel unwell, and use a DEET or picaridin repellent next time."],
     "ask": ""},
    {"id": "health.first_aid.tick",
     "any": ["tick bite*", "bitten by a tick", "tick on my", "tick on his", "tick on her", "remove a tick",
             "removing a tick", "take a tick off", "get a tick off", "tick removal", "found a tick", "got a tick",
             "tick in my", "tick embedded", "embedded tick", "tick stuck"],
     "not": PETS,
     "answers": ["Grip the tick as close to the skin as you can with fine-tipped tweezers and pull straight up with "
                 "steady pressure, without twisting or squeezing its body. Clean the bite and your hands with "
                 "rubbing alcohol or soap and water, and skip matches, petroleum jelly and nail polish. Watch the "
                 "spot for 30 days, and see a doctor if a spreading or bullseye rash, fever or aches appear, since "
                 "that can be Lyme disease."],
     "ask": ""},
    {"id": "health.first_aid.sunburn",
     "any": ["sunburn*", "sun burn*", "sunburnt", "burned in the sun", "burnt in the sun", "burned at the beach",
             "burnt at the beach", "sun burned", "got burned by the sun"],
     "not": PETS + ["prevent*", "avoid*", "protect*", "what causes", "why do", "why does", "how does",
                    "cloudy", "clouds", "uv index", "how long does it take to get", "car", "plant*", "lawn", "grass"],
     "answers": ["Cool it with a cool shower or damp cloths, then smooth on aloe vera gel or a fragrance-free "
                 "moisturizer, and take ibuprofen for the pain and swelling. Drink extra water, leave any blisters "
                 "alone and keep the skin covered and out of the sun while it heals, usually within a week. See a "
                 "doctor if there's widespread blistering, fever, chills or you feel faint."],
     "ask": ""},
    {"id": "health.first_aid.ice_or_heat",
     "any": ["ice or heat", "heat or ice", "ice it", "icing it", "ice pack*", "heating pad*", "heat pack*",
             "hot pack*", "put ice", "use ice", "use heat", "apply heat", "apply ice", "warm compress",
             "cold compress", "hot water bottle"],
     "also": [["sprain*", "twist*", "injur*", "swollen", "swelling", "knee", "ankle", "wrist", "back", "neck",
               "shoulder", "elbow", "muscle*", "strain*", "pulled", "hurt*", "sore", "pain", "bruise*", "bump"]],
     "not": PETS + ["head", "headache*", "migraine*", "fever", "toothache*", "tooth", "period", "menstrua*", "cramps",
                    "eye*", "nose", "bee", "sting*", "bite*", "burn*", "stomach", "belly", "tummy", "breast*",
                    "cooler", "lunch", "lunchbox", "food", "picnic"],
     "answers": ["Ice first: for the first 48 to 72 hours after an injury, use ice wrapped in a cloth for 15 to 20 "
                 "minutes every 2 to 3 hours to limit swelling, along with rest, a compression wrap and keeping it "
                 "raised. After that, or for stiff, tight muscles and old aches, switch to heat to loosen things up. "
                 "Never put either straight on the skin, and see a doctor if you can't bear weight or it isn't "
                 "improving after a few days."],
     "ask": ""},
    {"id": "health.first_aid.choking",
     "any": ["choking", "chokes", "choked", "choke"],
     "also": [["someone", "somebody", "person", "child", "baby", "toddler", "kid", "adult", "help", "what do",
               "what should", "how do", "first aid", "heimlich", "food", "man", "woman", "friend", "husband", "wife",
               "dad", "mom", "son", "daughter", "grandma", "grandpa", "he is", "she is", "they are"]],
     "not": PETS + ["choke chain*", "choke collar*", "choked up", "chokehold*", "choke hold*", "choking hazard*",
                    "choke under pressure", "choking under pressure", "choked under pressure", "artichoke*",
                    "choke point*", "game*", "exam*", "test*", "interview*", "golf", "match", "nervous", "pressure",
                    "engine", "car", "valve", "smoke", "carburetor", "lawn mower", "mower", "emotional", "cry*",
                    "tears", "speech", "presentation", "plant*", "weed*", "vine*"],
     "answers": ["If they can cough or speak, let them keep coughing. If they can't breathe, cough or talk, give up to "
                 "5 firm back blows between the shoulder blades with the heel of your hand, then up to 5 abdominal "
                 "thrusts (the Heimlich maneuver): stand behind them, put a fist just above the belly button and "
                 "pull sharply in and up. Keep alternating and call 911 if it doesn't clear. For babies under 1, use "
                 "back blows and chest thrusts instead."],
     "ask": ""},
    {"id": "health.first_aid.cpr",
     "any": ["cpr", "chest compression*", "resuscitat*", "not breathing", "stopped breathing", "cardiac arrest"],
     "not": PETS + ["what is cpr", "stand for", "what does cpr", "certif*", "class", "classes", "course*",
                    "training", "baby monitor", "sleep apnea", "apnea", "snor*", "at night", "in my sleep",
                    "in his sleep", "in her sleep", "while sleeping"],
     "answers": ["Call 911 (or your local emergency number) and send someone for an AED if there's one nearby. Then "
                 "push hard and fast in the center of the chest with both hands, about 5 cm (2 inches) deep at 100 "
                 "to 120 compressions a minute, roughly the beat of 'Stayin' Alive', letting the chest come back up "
                 "each time. Hands-only CPR is fine if you're not trained; keep going until help arrives or the AED "
                 "tells you to stop."],
     "ask": ""},
    {"id": "health.first_aid.heart_attack",
     "any": ["heart attack*"],
     "not": PETS + ["movie", "film", "song", "almost gave me", "nearly gave me", "gave me a heart attack",
                    "almost had a heart attack", "nearly had a heart attack",
                    "give me a heart attack", "risk*", "prevent*", "avoid*", "after a heart attack", "recover*",
                    "diet", "exercise"],
     "answers": ["Call 911 right away for chest pain or pressure that lasts more than a few minutes or comes and "
                 "goes, especially with pain spreading to the arm, jaw, neck or back, shortness of breath, a cold "
                 "sweat, nausea or lightheadedness; women more often get the subtler signs. While you wait, have the "
                 "person sit and rest, and chew one regular 325 mg aspirin unless they're allergic to it."],
     "ask": ""},
    {"id": "health.first_aid.stroke",
     "any": ["stroke", "strokes"],
     "also": [["sign", "signs", "symptom*", "tell if", "know if", "recognize", "recognise", "spot", "fast",
               "having a stroke", "had a stroke", "what to do", "what do i do", "what should i do", "first aid"]],
     "not": PETS + ["swim*", "stroke count", "backstroke", "breaststroke", "freestyle", "butterfly stroke", "paddle",
                    "rowing", "row*", "golf", "tennis", "brush*", "paint*", "pen", "keystroke*", "heat stroke",
                    "heatstroke", "sun stroke", "stroke of luck", "stroke of genius", "strokes band", "pet",
                    "stroking", "recover*", "rehab*", "risk*", "prevent*"],
     "answers": ["Think FAST: Face drooping on one side, Arm weakness (one arm drifts down when both are raised), "
                 "Speech that's slurred or strange, and Time to call 911 straight away. Sudden confusion, trouble "
                 "seeing, a severe headache or loss of balance are warning signs too. Note the time the symptoms "
                 "started, since treatment works best within the first few hours, and don't give food, drink or "
                 "medicine."],
     "ask": ""},
    {"id": "health.first_aid.swallowed_battery",
     "any": ["battery", "batteries", "button battery", "coin battery", "magnet", "magnets"],
     "also": [["swallow*", "ate", "eaten", "ingest*", "in his mouth", "in her mouth", "in their mouth", "in my mouth"]],
     "not": PETS,
     "answers": ["Go to the emergency room right away, even if they seem fine: a swallowed button battery can burn "
                 "through the throat within two hours, and two or more magnets can pinch the intestines together. "
                 "Don't make them vomit, and don't give food or drink. You can call Poison Control at 1-800-222-1222 "
                 "on the way for advice."],
     "weight": 0.1,
     "ask": ""},
    {"id": "health.first_aid.swallowed_product",
     "any": ["swallowed", "swallow", "ingested", "drank some", "drank a", "drank the", "ate some", "ate a", "ate the",
             "got into the", "got into my", "got into some", "chewed on", "licked", "poisoned", "poisoning",
             "bit into", "bit a", "bit open", "chewed", "chewing on", "in his mouth", "in her mouth", "in their mouth",
             "tasted", "mouthful", "sucked on", "drinking some", "eating some"],
     "also": [["soap", "bleach", "detergent", "cleaner", "cleaning product*", "cleaning spray", "laundry pod*",
               "dishwasher pod*", "detergent pod*", "tide pod*", "shampoo", "body wash", "lotion", "chemical*",
               "household product*", "antifreeze", "perfume", "mouthwash", "hand sanitizer", "toothpaste",
               "nail polish*", "medicine*", "medication*", "pills", "tablets", "my vitamins", "his vitamins",
               "her vitamins", "gummy vitamins", "lighter fluid", "gasoline", "paint", "glue", "makeup",
               "cigarette*", "nicotine", "vape", "e liquid", "essential oil*", "dishwasher detergent"]],
     "not": PETS + ["food poisoning", "poison ivy", "poison oak", "how to swallow", "trouble swallowing",
                    "hard to swallow", "difficulty swallowing", "pain when i swallow", "hurts to swallow",
                    "swallow pills", "swallowing pills", "swallow a pill", "swallow my pills", "lead poisoning",
                    "carbon monoxide", "alcohol poisoning", "recipe*"],
     "answers": ["Call Poison Control right away at 1-800-222-1222 in the US (or your local emergency number) with "
                 "the product's container in hand, and follow their advice; don't try to make them vomit. Wipe out "
                 "the mouth and give a small sip of water, and call 911 straight away if they have trouble "
                 "breathing, collapse, become very drowsy or have a seizure."],
     "ask": "How are they doing right now?"},
    {"id": "health.first_aid.swallowed_object",
     "any": ["swallowed", "swallow", "swallowing"],
     "also": [["coin", "coins", "penny", "quarter", "dime", "nickel", "marble", "marbles", "bead", "beads", "lego*",
               "small toy", "a toy", "piece of a toy", "button", "earring*", "pin", "safety pin", "tack", "screw",
               "nail", "paper clip", "bottle cap", "rock", "pebble", "jewelry", "ring"]],
     "not": PETS + ["battery", "batteries", "magnet*", "hard to swallow", "trouble swallowing", "pill*",
                    "tablet*", "medicine*"],
     "answers": ["Most small, smooth objects like coins pass on their own within a few days, but call your doctor "
                 "today, since they may want an X-ray to see where it is. Go to the ER right away if they're "
                 "choking, drooling, can't swallow, are vomiting, or have chest or belly pain, or if it could be a "
                 "button battery, magnets or something sharp."],
     "ask": "How are they doing right now?"},
    {"id": "health.first_aid.swallowed_gum",
     "any": ["swallowed", "swallow", "swallowing"],
     "also": [["gum", "chewing gum", "bubble gum", "seed", "seeds", "watermelon seed*", "apple seed*", "cherry pit*",
               "pit", "pits", "grape seed*", "fruit seed*"]],
     "not": PETS + ["battery", "batteries", "magnet*", "trouble swallowing", "hard to swallow", "gums", "my gums"],
     "answers": ["Don't worry: swallowed gum, fruit seeds and small pits pass through your digestive system and come "
                 "out within a few days; gum doesn't stay in your stomach for years. Only swallowing a lot of gum at "
                 "once, especially for a small child, can cause a blockage."],
     "ask": ""},
    {"id": "health.first_aid.broken_bone",
     "any": ["broke my", "broke his", "broke her", "broken toe", "broken finger", "broken bone*", "broken arm",
             "broken wrist", "broken foot", "broken nose", "broken rib*", "fractur*", "is it broken", "it is broken",
             "might be broken", "think it is broken", "could be broken", "if it is broken", "is broken",
             "did i break", "did he break", "did she break", "break it", "broke it", "broken or sprained",
             "sprained or broken", "is it fractured"],
     "also": [["toe", "toes", "finger", "fingers", "thumb", "wrist", "arm", "leg", "ankle", "foot", "hand", "bone",
               "bones", "nose", "rib", "ribs", "collarbone", "elbow", "knee", "pinky"]],
     "not": PETS + ["phone", "screen", "glass", "heart", "promise", "car", "bike", "laptop", "nail", "nails",
                    "fingernail*", "toenail*", "watch", "chair", "table", "door", "window", "toy", "record",
                    "news", "string", "guitar", "skin", "blister*", "stress fracture*", "glasses", "lamp", "zipper",
                    "heel of my shoe", "shoe", "boots", "bed", "frame"],
     "answers": [_broken_bone],
     "ask": ""},
    {"id": "health.first_aid.splinter",
     "any": ["splinter", "splinters", "sliver"],
     "not": PETS + ["splinter cell", "game", "deck", "sand*", "furniture", "chair", "table", "board", "plank*",
                    "lumber", "pallet", "floor*", "railing", "fence", "group*", "party", "paw"],
     "answers": ["Wash the area and wipe a pair of tweezers with rubbing alcohol, then grip the end of the splinter "
                 "and pull it out at the same angle it went in. If it's under the skin, soak the spot in warm water "
                 "for 10 minutes and gently lift the tip with a sterilized needle first. Clean it again and cover it "
                 "with a bandage, and see a doctor if it's deep, under a nail or the area turns red, swollen or sore."],
     "ask": ""},
    {"id": "health.first_aid.fainting",
     "any": ["fainted", "fainting", "faints", "passed out", "pass out", "passing out", "blacked out", "feel faint",
             "feeling faint", "felt faint", "about to faint", "going to faint", "fainting spell*", "faint spell*"],
     "not": PETS + ["drunk", "alcohol", "drinking", "beer", "wine", "tired", "exhausted", "bed", "couch",
                    "sofa", "fell asleep", "nap", "naps", "laptop", "phone", "screen", "goat*", "lol", "funny",
                    "flyer*", "flyers", "leaflet*", "hand out", "handing out", "pass out papers", "pass out candy",
                    "pass out the", "passed out the", "game", "movie", "blood donation", "donate blood", "giving blood"],
     "answers": [_faint],
     "ask": ""},
    {"id": "health.first_aid.basics",
     "any": ["first aid"],
     "also": [["basics", "basic", "first thing", "emergency", "emergencies", "steps", "know", "important", "skills",
               "start", "begin", "learning", "learn", "should everyone"]],
     "not": PETS + ["kit", "kits", "box", "supplies", "course*", "class*", "certif*", "training", "where can i",
                    "near me", "burn*", "cut", "cuts", "sting*", "bite*", "nosebleed*", "chok*", "cpr", "sprain*",
                    "blister*", "splinter*", "faint*", "bleed*", "tick*", "sunburn*", "stroke", "heart attack*",
                    "swallow*", "poison*", "seizure*", "fracture*", "broken bone*", "allerg*"],
     "answers": ["Start by checking the scene is safe, then the person: are they responsive and breathing normally? "
                 "Call 911 or your local emergency number, or have someone else call, then act: CPR if they aren't "
                 "breathing, firm pressure on heavy bleeding, and the recovery position, on their side with the head "
                 "tilted back, if they're breathing but unresponsive. A half-day Red Cross or St John Ambulance "
                 "course teaches all of it hands-on."],
     "ask": ""},
    {"id": "health.first_aid.course",
     "any": ["course", "courses", "class", "classes", "certified", "certification", "certificate", "training",
             "learn first aid", "learn cpr", "take a first aid", "where can i learn"],
     "also": [["first aid", "cpr"]],
     "not": PETS + ["kit", "kits", "near me", "nearby", "in my area"],
     "answers": ["The American Red Cross and the American Heart Association in the US, and St John Ambulance or the "
                 "British Red Cross in the UK, run first aid and CPR courses, usually 3 to 6 hours long, in person "
                 "or blended with online lessons, for roughly $70 to $130. Certification lasts two years, and many "
                 "workplaces and community centers host free or cheaper sessions."],
     "ask": ""},
]
