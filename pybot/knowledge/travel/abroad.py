"""On the trip itself (task #201): phones and money abroad (eSIMs and local SIMs, travel notices,
paying in dollars), staying safe (blending in, theft, women traveling alone), health (getting
sick abroad, staying healthy, blood clots on long flights), what can go in a carry-on (medicines,
razors and blades), group trips (splitting costs, planning together, older parents), camping
in bear country, the US national parks pass, and what a honeymoon costs.

Place asks with a cell ("I'm in Barcelona. How do I avoid pickpockets?") go to the destinations
module, which scores higher; these answer the same asks with no place or a place it lacks."""

TRIP = ["trip", "trips", "travel*", "vacation*", "holiday*", "abroad", "overseas", "international*",
        "foreign", "another country", "tourist*", "sightseeing", "visit*", "going to", "flying to", "cruise*"]

FLY = ["plane", "planes", "flight*", "fly", "flying", "airplane*", "airline*", "carry on", "carry ons",
       "hand luggage", "airport security", "tsa", "security checkpoint*", "on board"]

_EU_PET = ("To bring a dog or cat into the EU from the US, it needs an ISO microchip put in before its rabies shot, "
           "a rabies vaccination at least 21 days before travel, and an EU health certificate from a USDA-accredited "
           "vet, endorsed by USDA APHIS, within 10 days of arrival. Dogs going to Ireland, Finland, Malta or Norway "
           "also need a tapeworm treatment 1 to 5 days before.")
_ANY_PET = ("Rules depend on the country, so start with the USDA APHIS pet travel site for your destination. Most "
            "countries want a microchip, a rabies vaccine given at least 21 to 30 days before travel and a health "
            "certificate from your vet shortly before you leave, while places like Australia, Japan and Hawaii add "
            "blood tests and quarantine, so begin months ahead.")
_EU = {"europe", "european", "eu", "france", "italy", "spain", "germany", "netherlands", "portugal", "greece",
       "belgium", "austria", "ireland", "switzerland"}


def _pet_documents(turn, ctx):
    return _EU_PET if turn.wordset & _EU else _ANY_PET


THEFT_TIP = ("Wear a zipped crossbody bag in front of you, keep your phone and wallet in front pockets and never "
             "on café tables, and split your cash and cards between two places. Leave your passport in the hotel "
             "safe with a photo of it on your phone, and stay alert in crowds, on busy trains and around "
             "distractions like petitions, spilled drinks or someone asking you to sign something.")
# After the fact ("my wallet was stolen, what do I do?") and other kinds of theft are other asks.
THEFT_NOT = ["identity theft", "car stolen", "car theft", "my car", "bike*", "package*", "porch", "my home",
             "my house", "was stolen", "got stolen", "were stolen", "been stolen", "what should i do",
             "what do i do", "report*", "insurance", "stolen passport", "passport was stolen"]

ENTRIES = [
    # ---- phones and money ----
    {"id": "travel.phone.esim_or_sim",
     "any": ["esim*", "e sim*", "local sim*", "sim card*", "prepaid sim*", "travel sim*", "international data plan*",
             "international plan*", "travel pass*", "day pass*", "data roaming", "roaming"],
     "also": [TRIP + ["europe", "japan", "mexico", "canada", "countr*"]],
     "not": ["activate", "transfer my number", "switch carrier*", "new carrier", "metro pass*", "rail pass*",
             "train pass*", "park pass*", "ski pass*", "museum pass*", "city pass*", "bus pass*", "transit pass*"],
     "answers": ["If your phone supports eSIM, a travel eSIM from Airalo, Holafly or Saily is the easiest option: "
                 "install it before you leave, keep your own SIM on for texts and calls, and pay about $10 to $30 "
                 "for a week or two of data. A local SIM from a phone shop or the airport is often cheaper for "
                 "longer stays and gives you a local number, but your phone must be unlocked."],
     "ask": ""},
    {"id": "travel.money.tell_bank",
     "any": ["tell my bank", "notify my bank", "tell the bank", "notify the bank", "let my bank know",
             "let the bank know", "inform my bank", "call my bank", "tell my credit card company",
             "notify my credit card company", "travel notice*", "travel notification*", "travel alert*"],
     "also": [TRIP + ["traveling", "travelling", "leaving the country"]],
     "answers": ["Many big US banks, including Chase, Capital One and Citi, no longer need a travel notice because "
                 "their fraud systems recognize travel, but some banks and credit unions still ask for one, so "
                 "check your bank's app; it takes a minute. Either way, turn on transaction alerts and carry two "
                 "cards from different banks in case one gets blocked."],
     "ask": ""},
    {"id": "travel.money.pay_in_dollars",
     "any": ["us dollars", "american dollars", "you s dollars", "dollars", "usd", "in dollars", "with dollars"],
     "also": [["pay", "paying", "use", "using", "accept*", "take", "taken", "spend", "bring"],
              ["mexico", "cancun", "tulum", "cabo", "puerto vallarta", "caribbean", "jamaica", "bahamas",
               "costa rica", "dominican republic", "punta cana", "aruba", "belize", "peru", "europe", "canada",
               "japan", "london", "paris", "italy", "abroad", "overseas", "trip", "vacation", "cruise*",
               "another country", "foreign countr*"]],
     "not": ["convert*", "exchange rate*", "how much is", "worth", "salary", "save", "saving", "budget",
             "how many dollars", "cost", "costs", "price*"],
     "answers": ["In tourist areas of Mexico, the Caribbean and Central America many places take US dollars, but "
                 "you'll usually get a poor exchange rate and change in local money; in Europe, Canada and most of "
                 "Asia, shops won't take them. Paying in local currency is cheaper: use a card with no foreign "
                 "transaction fees or withdraw cash at a bank ATM, and when a card machine offers to charge you in "
                 "dollars, choose the local currency."],
     "ask": ""},
    # ---- staying safe ----
    {"id": "travel.safety.blend_in",
     "any": ["look like a tourist", "looking like a tourist", "look like tourists", "stand out as a tourist",
             "stand out as tourists", "obvious tourist", "spot a tourist", "look like a local", "blend in",
             "fit in with locals", "not look like a tourist"],
     "also": [TRIP + ["city", "cities", "locals", "local", "europe", "paris", "rome", "london", "new york"]],
     "not": ["camouflage", "animal*", "school", "new job", "work", "party"],
     "answers": ["Dress like the locals do, which in most cities means simple, darker clothes and everyday shoes "
                 "instead of hiking gear, logo T-shirts, a fanny pack or flip-flops, and keep your voice down on "
                 "transit. Check your route before you set off rather than stopping mid-sidewalk with a map, keep "
                 "your camera away between shots, and learn a few polite words of the language."],
     "ask": ""},
    {"id": "travel.safety.theft",
     "any": ["robbed", "get robbed", "getting robbed", "mugged", "theft", "thieves", "thief", "stolen", "stealing",
             "steal"],
     "also": [TRIP + ["city", "cities", "metro", "subway", "train", "trains", "bus", "europe", "crowds",
                      "crowded"]],
     "not": THEFT_NOT,
     "answers": [THEFT_TIP],
     "ask": ""},
    # Pickpockets are a city and travel worry on their own: "in Paris" or "on the metro" is enough.
    {"id": "travel.safety.pickpockets",
     "any": ["pickpocket*"],
     "not": THEFT_NOT,
     "answers": [THEFT_TIP],
     "ask": ""},
    {"id": "travel.safety.women_alone",
     "any": ["woman traveling alone", "women traveling alone", "woman travelling alone", "women travelling alone",
             "traveling alone as a woman", "travelling alone as a woman", "travel alone as a woman",
             "solo female", "female solo", "solo woman", "solo women", "female traveler*", "female traveller*",
             "woman traveling solo", "woman travelling solo", "girl traveling alone", "girl travelling alone"],
     "also": [["safe", "safely", "safety", "danger*", "careful", "precaution*", "secure", "worried", "nervous",
               "scared", "afraid", "tips", "advice", "protect"]],
     "not": ["destination*", "where should", "where to go", "best places", "best countries", "cities"],
     "answers": ["Book well-reviewed places in central areas, such as hostels with female-only dorms or "
                 "guesthouses with 24-hour staff, and plan to arrive in daylight. Share your itinerary and live "
                 "location with someone at home, use official taxis or ride-hailing apps, dress the way local "
                 "women do, and trust your instincts: it's always fine to say a firm no or step into a shop or "
                 "café to get away from someone."],
     "ask": ""},
    # ---- health ----
    {"id": "travel.health.sick_abroad",
     "any": ["get sick", "got sick", "getting sick", "fall ill", "fell ill", "feel sick", "feeling sick",
             "need a doctor", "find a doctor", "see a doctor", "need medical", "medical emergency",
             "go to the hospital", "end up in the hospital", "get hurt", "get injured"],
     "also": [["abroad", "overseas", "on vacation", "on holiday", "on a trip", "on my trip", "on our trip",
               "while traveling", "while travelling", "another country", "foreign country", "in a foreign",
               "on a cruise", "during my trip", "during our trip", "during the trip"]],
     "not": ["motion sick*", "car sick*", "carsick*", "seasick*", "airsick*", "altitude", "avoid", "prevent*",
             "keep from", "stay healthy", "not get sick", "from getting sick", "jet lag"],
     "answers": ["For minor problems, start at a pharmacy: pharmacists abroad can often recommend treatment "
                 "without a prescription. For anything more serious, call your travel insurer's 24-hour assistance "
                 "line, which can point you to a reliable clinic and sort out payment, or ask your hotel; in an "
                 "emergency, go to the nearest hospital or call the local emergency number, 112 across Europe."],
     "ask": ""},
    {"id": "travel.health.stay_healthy",
     "any": ["avoid getting sick", "not get sick", "keep from getting sick", "prevent getting sick", "stay healthy",
             "staying healthy", "avoid food poisoning", "avoid stomach problems", "travelers diarrhea",
             "traveler s diarrhea", "travellers diarrhoea", "delhi belly", "montezuma s revenge", "montezuma revenge"],
     "also": [TRIP + ["on vacation", "while traveling", "while travelling"]],
     "not": ["motion sick*", "car sick*", "seasick*", "airsick*", "cold and flu season", "work", "office",
             "school", "winter"],
     "answers": ["Wash your hands or use sanitizer before eating, drink bottled or filtered water where the tap "
                 "water isn't safe, and choose food that's freshly cooked and served hot. Check recommended "
                 "vaccines on the CDC's travel pages four to six weeks before a far-flung trip, and pack a small "
                 "kit with pain relievers, rehydration salts, an anti-diarrhea medicine and your usual "
                 "prescriptions."],
     "ask": ""},
    {"id": "travel.health.blood_clots",
     "any": ["blood clot*", "dvt", "deep vein thrombosis", "swollen feet", "swollen ankles", "swollen legs",
             "feet swell*", "ankles swell*", "legs swell*", "compression socks", "compression stockings"],
     "also": [FLY + ["long haul", "long drive*", "car ride*", "road trip*", "bus ride*", "trip*", "travel*"]],
     "not": ["pregnan* symptoms", "heart failure", "kidney*"],
     "answers": ["On flights over about four hours, get up and walk every hour or two, flex your ankles and calves "
                 "while seated, drink plenty of water and go easy on alcohol, and choose an aisle seat so moving "
                 "is easy. Compression socks help too, and if you're pregnant, have had a clot before or recently "
                 "had surgery, ask your doctor before you fly."],
     "ask": ""},
    # ---- what goes in a carry-on ----
    {"id": "travel.flying.medication",
     "any": ["medication*", "medicine*", "medicines", "prescription*", "pills", "insulin", "inhaler*", "epipen*",
             "syringe*", "needles", "vitamins", "supplements", "cpap"],
     "also": [FLY + ["checked bag*", "luggage", "suitcase*"]],
     "not": ["motion sick*", "airsick*", "jet lag", "sleeping pill*", "sleep aid*", "to sleep", "anxiety",
             "fear", "nervous", "afraid", "ear*", "dog*", "cat*", "pet*"],
     "answers": ["Pills and other solid medicines can go in your carry-on in any amount, and liquid medicines over "
                 "3.4 oz (100 ml) are allowed too if you tell the officer at security. Keep them in your carry-on, "
                 "not a checked bag, ideally in labeled containers with a copy of the prescription, and check the "
                 "rules where you're going: Japan, for example, bans some common US medicines like Adderall and "
                 "Sudafed."],
     "ask": ""},
    {"id": "travel.flying.sharp_items",
     "any": ["razor*", "scissors", "knife", "knives", "pocket knife", "pocketknife", "nail clipper*",
             "tweezers", "multitool*", "multi tool*", "sharp object*", "box cutter*", "blades", "blade"],
     "also": [FLY],
     "not": ["propeller*", "turbine*", "rotor*", "wing*", "engine*"],
     "answers": ["Disposable and cartridge razors are fine in your carry-on, and so are electric razors, but loose "
                 "blades for safety razors and straight razors must go in your checked bag. Scissors with blades "
                 "under 4 inches from the pivot, nail clippers and tweezers are allowed, while knives of any size, "
                 "including pocket knives, have to be checked."],
     "ask": ""},
    # ---- pets and jet lag ----
    {"id": "travel.pets.documents",
     "any": ["paperwork", "documents", "health certificate*", "pet passport*", "dog passport*", "cat passport*",
             "microchip*", "rabies", "quarantine", "requirements", "rules"],
     "also": [["dog", "dogs", "puppy", "cat", "cats", "kitten", "pet", "pets"],
              ["abroad", "overseas", "international*", "another country", "europe", "eu", "uk", "england",
               "france", "italy", "spain", "germany", "ireland", "canada", "mexico", "japan", "australia",
               "hawaii", "move*", "moving", "relocat*", "fly", "flying", "flight*", "travel*", "trip"]],
     "not": ["adopt*", "rescue", "shelter*", "breeder*", "apartment*", "landlord*", "lease", "buy a puppy",
             "service dog*", "emotional support", "carrier size", "in cabin", "in the cabin", "car ride*"],
     "answers": [_pet_documents],
     "ask": ""},
    {"id": "travel.health.jet_lag_direction",
     "any": ["east or west", "west or east", "eastward", "westward", "flying east", "flying west", "fly east",
             "fly west", "flights east", "flights west", "traveling east", "traveling west", "travelling east",
             "travelling west", "going east", "going west", "heading east", "heading west"],
     "also": [["jet lag", "jetlag", "jet lagged", "harder", "worse", "easier", "time zone*", "adjust*",
               "body clock", "tired"]],
     "answers": ["Flying east is usually harder, because you have to fall asleep earlier than your body wants, and "
                 "it's easier to stay up late than to go to bed early. Recovery takes roughly a day per time zone: "
                 "after an eastward flight get bright morning light at your destination, and after a westward one "
                 "get light in the late afternoon and evening."],
     "ask": ""},
    # ---- group trips ----
    {"id": "travel.group.split_costs",
     "any": ["split the cost*", "split costs", "split the bill*", "split expenses", "split the expenses",
             "share the cost*", "share costs", "divide the cost*", "who pays for what", "splitting costs",
             "splitting the cost*", "splitting expenses", "pay for everything", "keep track of who paid",
             "keep track of expenses", "track expenses", "splitwise"],
     "also": [TRIP + ["group", "friends", "airbnb", "rental", "road trip"]],
     "not": ["rent with my roommate*", "roommate*", "utilities", "wedding", "divorce*", "child support",
             "restaurant*", "dinner"],
     "answers": ["Use a shared expense app like Splitwise or Tricount: everyone logs what they pay and it works "
                 "out who owes whom at the end. Agree on a budget range before you book, split shared costs like "
                 "the rental and car evenly, let people pay for their own meals and activities, and have one "
                 "person collect deposits up front."],
     "ask": ""},
    {"id": "travel.group.plan_together",
     "any": ["itinerary everyone", "everyone likes", "everyone will like", "everyone wants", "everyone happy",
             "everyone enjoys", "everyone will enjoy", "make everyone happy", "keep everyone happy",
             "plan a trip with friends", "plan a group trip", "planning a group trip", "organize a group trip",
             "organizing a group trip", "plan a trip together", "agree on"],
     "also": [TRIP + ["itinerar*", "group", "friends", "plans", "activities"]],
     "not": ["party", "wedding", "dinner", "game night", "movie*", "restaurant*"],
     "answers": ["Ask everyone for their one or two must-dos and a budget range before you book, then build each "
                 "day around one shared highlight with free time for smaller groups to split off. Keep the plan "
                 "in a shared Google Doc or an app like Wanderlog, and settle anything you can't agree on with a "
                 "quick vote."],
     "ask": ""},
    {"id": "travel.group.older_parents",
     "any": ["elderly parent*", "aging parent*", "older parent*", "senior parent*", "elderly mother",
             "elderly father", "elderly mom", "elderly dad", "elderly relative*", "grandparents", "my grandma",
             "my grandpa", "my grandmother", "my grandfather", "seniors", "elderly"],
     "also": [["trip", "trips", "travel*", "vacation*", "holiday*", "cruise*", "fly", "flying", "flight*",
               "abroad", "sightseeing"]],
     "not": ["for my kids", "with my kids", "grandkids", "grandchildren", "gift*", "present*", "discount*",
             "where should", "destination*", "places to", "best places"],
     "answers": ["Plan a slower pace with one main outing a day and rest time in the afternoon, and book direct "
                 "flights with free wheelchair or cart help at the airport, which you can request when you book. "
                 "Choose hotels with elevators and accessible or ground-floor rooms, keep their medicines in a "
                 "carry-on with copies of prescriptions, and check their travel insurance covers existing "
                 "conditions."],
     "ask": ""},
    # ---- camping and parks ----
    {"id": "travel.camping.bear_country",
     "any": ["bear country", "bear proof", "bear resistant", "bear canister*", "bear box*", "bear locker*",
             "bear hang", "bear bag", "bears", "bear", "grizzl*"],
     "also": [["camp*", "tent*", "campsite*", "campground*", "hike*", "hiking", "backpack*", "trail*", "cabin*",
               "park", "national park*", "woods", "wilderness"],
              ["food", "snack*", "cooler*", "store", "storing", "keep", "trash", "garbage", "toothpaste", "safe",
               "safely", "safety", "precaution*", "spray"]],
     "not": ["teddy", "polar", "panda*", "koala*", "what do bears eat", "bears eat", "hibernat*", "chicago bears",
             "bear market", "gummy", "build a bear", "species"],
     "answers": ["Never keep food, trash or anything scented, like toothpaste, in your tent. Use the campground's "
                 "bear locker or a bear-resistant canister, or hang your food bag 10 to 15 feet up and 4 to 6 feet "
                 "out from the trunk, and cook and eat about 200 feet from where you sleep. In grizzly country, "
                 "carry bear spray where you can reach it."],
     "ask": ""},
    {"id": "travel.parks.annual_pass",
     "any": ["national parks pass", "national park pass", "park pass", "parks pass", "america the beautiful",
             "annual pass", "interagency pass", "senior pass", "lifetime pass"],
     "also": [["national park*", "park*", "america the beautiful", "interagency", "yellowstone", "yosemite",
               "zion", "grand canyon", "glacier", "smoky", "rocky mountain", "arches", "acadia"]],
     "not": ["theme park*", "disney*", "universal", "six flags", "amusement park*", "water park*", "ski*", "gym",
             "parking pass*", "museum*", "zoo*"],
     "answers": ["For US residents, the America the Beautiful pass costs $80 a year and covers entrance fees at "
                 "every national park and federal recreation site for everyone in your car, so it pays for itself "
                 "after about three park visits, since big parks charge $30 to $35 per vehicle. US seniors 62 and "
                 "older can buy a lifetime pass for $80, and it's free for military members and fourth graders."],
     "ask": ""},
    # ---- trip costs ----
    {"id": "travel.cost.honeymoon",
     "any": ["honeymoon*"],
     "also": [["cost", "costs", "how much", "spend", "expensive", "price*", "average", "afford"]],
     "not": ["registry", "fund", "gift*"],
     "answers": ["The average US honeymoon costs about $5,000 to $6,000 for a week or so, but it ranges widely: a "
                 "road trip or a Mexico all-inclusive can be $2,000 to $4,000, while an overwater villa in the "
                 "Maldives or Bora Bora can run $10,000 or more. Flights and the hotel are the big costs, so "
                 "traveling just outside peak season saves the most."],
     "ask": ""},
]
