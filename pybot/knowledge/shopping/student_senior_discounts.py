"""Discounts for students and seniors on tickets, fares and admission: "Are there any discounts for
students or seniors?", "Do museums give senior and student discounts?". People ask it right after
a price ("How much is the bus fare?", "What's the admission price?"), where the plain reading had
nothing and the contextual one gave the live module's current-sales answer. Student discounts
in shops and on software are shopping.deal.student_discount, senior bus fares
transport.bus.senior_fares and theme park senior tickets ent.asks.park_senior_discount; this one
answers the combined ask that names no place."""

_BOTH = ["students or seniors", "seniors or students", "students and seniors", "seniors and students",
         "student or senior", "senior or student", "student and senior", "senior and student",
         "students or senior citizens", "students and senior citizens", "senior citizens or students",
         "senior citizens and students", "kids and seniors", "kids or seniors", "children and seniors",
         "children or seniors", "seniors and kids", "seniors or kids", "seniors and children", "seniors or children",
         "students, seniors", "seniors, students", "concession ticket*", "concession fare*", "concessions",
         "reduced fare*", "reduced price ticket*", "discounted ticket*", "discounted fare*", "discounted admission"]

ENTRIES = [
    {"id": "shopping.deal.students_seniors",
     "any": _BOTH,
     "also": [["discount*", "discounted", "cheaper", "reduced", "deal", "deals", "concession*", "rate", "rates",
               "price", "prices", "fare", "fares", "ticket*", "admission", "off", "less", "free"]],
     "not": ["laptop*", "computer*", "software", "apple", "spotify", "amazon", "clothes", "clothing", "fashion",
             "shoes", "phone plan*", "insurance", "tuition", "loan*", "bank*", "credit card*", "account*",
             "grocer*", "restaurant*", "menu", "gym membership*", "how do i get", "how to get", "apply",
             "application", "qualify", "eligible", "eligibility", "age", "how old", "what age"],
     "answers": ["Usually, yes: buses and trains, museums, zoos, theme parks and movie theaters often charge "
                 "students and seniors less, commonly 10 to 50% off, and seniors (usually 62 or 65 and up) can "
                 "often ride transit at half fare. Bring a valid student ID or proof of age, and check the tickets "
                 "or fares page first, since some places only offer the discount online or want you to get a "
                 "reduced-fare card."],
     "ask": "",
     "weight": 0.1},
]
