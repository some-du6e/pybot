"""First-aid follow-ups that had no answer: a severe allergic reaction with no EpiPen at hand ("What
if they don't have an EpiPen?" after a peanut-allergy question, where the contextual reading gave
the allergy primer again), and a pet that gets hurt ("What should I do if my cat gets injured?",
which got general pet-care tips). Using an EpiPen is health.first_aid.allergic_reaction."""

ENTRIES = [
    {"id": "health.first_aid.no_epipen",
     "any": ["epipen", "epipens", "epi pen", "epi pens", "epinephrine", "auto injector*", "autoinjector*",
             "adrenaline pen*", "adrenaline shot*", "adrenaline injector*"],
     "also": [["do not have", "does not have", "did not bring", "do not carry", "does not carry", "no epipen",
               "no epi pen", "without", "forgot", "forgotten", "left it", "left their", "left his", "left her",
               "ran out", "out of", "lost", "there is no", "is not one", "not available", "unavailable",
               "cannot find", "can not find", "none"]],
     "not": ["how do i use", "how to use", "how do you use", "cost*", "price*", "how much", "insurance", "generic",
             "prescription", "school nurse", "travel*", "fly", "flying", "airport", "store", "storing", "heat",
             "cold", "expired", "expire*"],
     "answers": ["Call 911 right away and say it's a severe allergic reaction, since without epinephrine fast "
                 "emergency help is what matters most. Ask if anyone nearby has an EpiPen, keep them lying down "
                 "with their legs raised (or sitting up if breathing is hard), and give an antihistamine like "
                 "Benadryl if they can swallow: it eases hives and itching but won't stop anaphylaxis, so don't "
                 "wait for it to work."],
     "ask": ""},
    {"id": "pets.first_aid.injured_pet",
     "any": ["injured", "injury", "injuries", "gets hurt", "got hurt", "is hurt", "hurt itself", "hurts itself",
             "hurt herself", "hurt himself", "hurts herself", "hurts himself", "wound", "wounded", "wounds",
             "bleeding", "first aid"],
     "also": [["cat", "cats", "kitten", "kittens", "dog", "dogs", "puppy", "puppies", "pet", "pets"],
              ["what should i do", "what do i do", "what to do", "what can i do", "how do i help", "how can i help",
               "how should i", "first aid", "if my", "when my", "if she", "if he", "if it", "if they"]],
     "not": ["paw pad*", "limp*", "nail", "nails", "tick", "ticks", "sting*", "snake*", "poison*", "toxic", "ate",
             "eaten", "eating", "chocolate", "grape*", "fight*", "attack*", "bit", "bite", "bites", "insurance",
             "cost*", "how much", "first aid kit*", "kit", "car", "hit by", "eye", "eyes", "ear", "ears", "tail",
             "surgery", "spay*", "neuter*", "cone", "stitches", "hike", "hiking", "trail", "ptsd", "emotion*",
             "feelings", "hurt my feelings", "owner", "i got hurt", "i am hurt", "i was hurt", "kid", "kids",
             "child", "children", "baby"],
     "answers": ["Stay calm and handle your pet gently, since a hurt animal may bite or scratch even its owner: "
                 "wrap a cat in a towel, and loosely muzzle a dog with a soft cloth if needed. Press a clean cloth "
                 "on any bleeding wound, keep them warm and still, and move them in a carrier or box, then call "
                 "your vet or an emergency vet clinic on the way so they're ready when you arrive."],
     "ask": ""},
]
