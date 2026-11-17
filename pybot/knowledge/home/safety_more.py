"""Home safety asks the older entries leave out: worry and prevention asks about carbon monoxide (alarm
placement is home.safety.co_alarm, symptoms home.hazard.co_poisoning), a warm or buzzing outlet, a GFCI
that keeps tripping, and keeping kids out of the cleaning supplies."""

ENTRIES = [
    {"id": "home.safety.co_prevent",
     "any": ["carbon monoxide", "co poisoning", "co leak*"],
     "also": [["worried", "worry", "worries", "concerned", "scared", "afraid", "safe", "safety", "protect*",
               "prevent*", "avoid", "what should i do", "what can i do", "risk", "risks", "dangers"]],
     "not": ["car", "cars", "symptom*", "signs", "alarm is going off", "alarm went off", "alarm keeps", "beeping",
             "chirp*", "sounding", "where", "how many", "school", "science", "atom*", "molecule*", "photosynthesis"],
     "answers": ["Put a carbon monoxide alarm on every level and outside each bedroom, test it monthly and replace it "
                 "every 5 to 7 years. Have the furnace, water heater, chimney and any gas appliances checked once a "
                 "year, and never run a generator, grill or car in the garage or indoors, even with the door open. "
                 "If the alarm sounds or anyone feels headachy, dizzy or sick, get outside and call 911."]},
    {"id": "home.hazard.warm_outlet",
     "any": ["outlet", "outlets", "socket", "sockets", "wall plug", "light switch", "switch plate", "power point"],
     "also": [["warm", "hot", "heat up", "heats up", "buzz*", "humming", "hums", "crackl*", "spark*", "burning smell",
               "smells like burning", "smell like burning", "scorch*", "melted", "melting", "discolored", "brown marks",
               "black marks"]],
     "not": ["car", "phone", "charger*", "laptop", "news outlet*", "media outlet*", "creative outlet*", "outlet mall*",
             "outlet store*", "outlet shop*", "gfci", "gfi", "trip*", "dead", "not working", "stopped working",
             "air outlet", "vent", "hot tub", "hot water", "pressure washer"],
     "answers": ["Yes, take it seriously: a warm, buzzing or crackling outlet usually means a loose wire or worn "
                 "contacts, which can start a fire. Stop using it, unplug everything and switch off its breaker, then "
                 "have an electrician check it soon. If you see sparks or scorch marks or smell burning plastic, keep "
                 "the breaker off until it's fixed."],
     "weight": 0.1,
     "ask": ""},
    {"id": "home.hazard.gfci_tripping",
     "any": ["gfci", "gfcis", "gfi", "gfci outlet*", "gfi outlet*", "ground fault", "rcd", "safety switch"],
     "also": [["trip", "trips", "tripping", "tripped", "keeps tripping", "shuts off", "cuts out", "cuts off",
               "goes off", "keeps going off", "turns off", "pops", "popping", "keeps clicking", "reset", "resetting",
               "normal", "worried", "worry"]],
     "answers": ["A GFCI that trips now and then is doing its job, but one that trips every time usually means a "
                 "worn-out GFCI, moisture in the box, or a high-draw appliance like a hair dryer overloading the "
                 "circuit. Try the appliance on another outlet: if it trips there too, the appliance is faulty; if "
                 "not, have an electrician replace the GFCI. Never bypass or tape it, since it protects you from shocks."],
     "ask": ""},
    {"id": "home.safety.cleaners_kids",
     "any": ["cleaning supplies", "cleaning stuff", "cleaning products", "cleaning things", "cleaners", "chemicals",
             "bleach", "laundry pods", "detergent pods", "dishwasher pods", "under the sink", "under the kitchen sink",
             "under my sink", "under our sink"],
     "also": [["kids", "kid", "toddler", "toddlers", "baby", "babies", "children", "child", "little ones", "grandkids",
               "grandchildren"],
              ["keep", "stop", "prevent", "safe", "safer", "away", "out of", "getting into", "get into", "reach",
               "lock*", "latch*", "store", "storing", "where", "childproof*", "baby proof*", "babyproof*"]],
     "not": ["recipe*", "eat*", "food", "cook*", "pool chemicals", "garden", "lawn", "clean up after", "chores",
             "help clean", "helping clean", "teach"],
     "answers": ["Move bleach, drain cleaner, dishwasher and laundry pods and other harsh products to a high shelf or a "
                 "locked cabinet, and put a childproof latch on the under-sink door for anything that stays there; "
                 "magnetic locks are the hardest for kids to open. Keep products in their original labeled bottles, "
                 "and save the Poison Control number (1-800-222-1222 in the US) in your phone."],
     "ask": ""},
]
