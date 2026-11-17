"""Car insurance: what each coverage pays for, why new drivers pay more, full coverage on an older
car, rates after an accident or ticket, what sets the price, legal minimums and claims. The bare
"How can I lower my car insurance?" is the transport.insurance fallback tip, rental-car cover is
transport_modes (car_rental.insurance), and "collision vs comprehensive" pairs are in compare.
Definitions ("What is gap insurance?") are glossary terms in pybot/glossary/vehicles.py."""

INS = ["insurance", "insurer", "insurers", "coverage", "cover", "covers", "covered", "policy", "premium", "premiums",
       "insure", "insured", "rates", "quote", "quotes"]

CAR = ["car", "cars", "auto", "vehicle", "vehicles", "driver", "drivers", "driving", "drive", "motorist*", "suv",
       "truck"]

# Other kinds of insurance, where these car answers would be wrong.
NOT_CAR = ["health insurance", "life insurance", "travel insurance", "home insurance", "homeowners*", "renters*",
           "pet insurance", "dental*", "medical insurance", "business insurance", "phone insurance", "rental car*",
           "car rental*", "rent a car", "renting a car", "motorcycle*", "motorbike*", "boat*", "bike insurance"]

NEW_DRIVER = ["new driver*", "young driver*", "teen driver*", "teenage driver*", "first time driver*",
              "first car", "17 year old", "16 year old", "18 year old", "19 year old", "under 25", "my teen*",
              "student driver*", "just got my license", "just got my licence", "just passed my test",
              "newly licensed", "learner driver*", "inexperienced driver*", "as a new driver", "adding my son",
              "adding my daughter", "add my son", "add my daughter"]

ENTRIES = [
    {"id": "vehicles.insurance.comprehensive",
     "any": ["comprehensive"],
     "also": [INS],
     "not": NOT_CAR + ["collision", "liability", "full coverage", "versus", "vs", "difference"],
     "answers": ["Comprehensive covers damage to your own car from almost anything except a crash: theft, vandalism, "
                 "fire, floods, hail, falling trees or branches, and hitting a deer or other animal. You pay your "
                 "deductible first, and while it's optional by law, lenders require it on a financed or leased car."],
     "ask": ""},
    {"id": "vehicles.insurance.collision",
     "any": ["collision"],
     "also": [INS],
     "not": NOT_CAR + ["comprehensive", "liability", "full coverage", "versus", "vs", "difference", "damage waiver",
                       "cdw"],
     "answers": ["Collision covers repairs to your own car after it hits another vehicle or an object like a pole, fence "
                 "or guardrail, or rolls over, no matter who caused it; when the other driver is at fault, their "
                 "liability insurance usually pays instead. You pay your deductible first, and lenders require it on "
                 "financed or leased cars."],
     "ask": ""},
    {"id": "vehicles.insurance.liability",
     "any": ["liability"],
     "also": [INS, CAR + ["accident*", "crash*"]],
     "not": NOT_CAR + ["collision", "comprehensive", "full coverage", "versus", "vs", "difference", "general liability",
                       "professional liability", "public liability"],
     "answers": ["Liability insurance covers the other people in an accident you cause: their medical bills and repairs "
                 "to their car or property, plus your legal costs if they sue. It doesn't pay for your own car or "
                 "injuries. Nearly every US state requires it, but the minimums are low, so many advisers suggest at "
                 "least 100/300/100 in coverage."],
     "ask": ""},
    {"id": "vehicles.insurance.new_driver",
     "any": NEW_DRIVER,
     "also": [INS],
     "not": NOT_CAR,
     "answers": ["New and young drivers pay the most because they have no track record and crash far more often: per "
                 "mile, teen drivers are about three times as likely as drivers over 20 to be in a fatal crash. Rates "
                 "fall with each claim-free year and drop noticeably around 25. Until then, ask about good-student and "
                 "driver's ed discounts, try a telematics app that rewards safe driving, or join a parent's policy."],
     "ask": ""},
    {"id": "vehicles.insurance.old_car_full_coverage",
     "any": ["full coverage", "comprehensive and collision", "collision and comprehensive", "drop collision",
             "drop comprehensive", "drop full coverage", "dropping full coverage", "need collision",
             "need comprehensive", "keep full coverage", "keep collision"],
     "also": [["old car", "older car", "old vehicle", "older vehicle", "paid off", "worth", "value", "high mileage",
               "years old", "cheap car", "used car", "drop", "dropping", "need", "keep", "still", "worth it",
               "is it worth"]],
     "not": NOT_CAR + ["what is full coverage", "what does full coverage"],
     "answers": ["On an older car, full coverage (collision plus comprehensive) often stops paying off once the car is "
                 "worth only a few thousand dollars. A common rule is to drop it when a year of that cover costs more "
                 "than about 10% of the car's value, or when you could afford to replace the car yourself. Keep "
                 "liability, which the law requires, and keep full coverage while you still owe money on the car."],
     "ask": ""},
    {"id": "vehicles.insurance.after_accident",
     "any": ["go up", "goes up", "going to go up", "increase*", "rise", "rises", "raise", "raises", "higher", "affect my",
             "affect the", "hurt my", "change my"],
     "also": [["accident", "accidents", "crash", "crashes", "claim", "claims", "fender bender*", "ticket", "tickets",
               "speeding", "at fault"],
              ["insurance", "premium", "premiums", "rates", "rate", "insurer"]],
     "not": NOT_CAR + ["health", "medical"],
     "answers": ["Usually, if you were at fault: one at-fault accident raises US premiums by roughly 40 to 50% on "
                 "average, for about three to five years, while a speeding ticket typically adds 20 to 25%. Accidents "
                 "that weren't your fault often don't count, and many insurers offer accident forgiveness for a first "
                 "claim, so it's worth asking yours."],
     "ask": ""},
    {"id": "vehicles.insurance.price_factors",
     "any": ["factors", "what affects", "what determines", "what decides", "how is it calculated", "how are rates",
             "how do insurers", "how do insurance companies", "based on", "why is car insurance", "why is my car insurance",
             "why is auto insurance", "so expensive", "so high", "why did my", "what makes"],
     "also": [INS, CAR + ["car insurance", "auto insurance"]],
     "not": NOT_CAR + NEW_DRIVER + ["accident*", "crash*", "ticket*"],
     "answers": ["Car insurance prices depend mostly on your driving record and past claims, your age and experience, "
                 "where you live and park, the car's value, repair costs and theft risk, how many miles you drive, the "
                 "coverage and deductible you pick, and in most US states your credit. Young drivers, sports cars and "
                 "big-city ZIP codes cost the most."],
     "ask": ""},
    {"id": "vehicles.insurance.legal_minimum",
     "any": ["minimum", "minimums", "required", "requirement*", "by law", "legally", "the law", "mandatory",
             "do i have to have", "do i need insurance", "do i legally", "law require*", "compulsory", "how much coverage",
             "how much insurance", "how much car insurance"],
     "also": [INS, CAR + ["car insurance", "auto insurance"]],
     "not": NOT_CAR + ["deductible", "comprehensive", "collision"],
     "answers": ["Almost every US state requires liability insurance, often with minimums like 25/50/25: $25,000 per "
                 "injured person, $50,000 per accident and $25,000 for property, and some add uninsured motorist or "
                 "injury protection. Those minimums are low, so 100/300/100 is a safer target. In the UK and EU, "
                 "third-party cover is the legal minimum, and a lender will also require collision and comprehensive."],
     "ask": ""},
    {"id": "vehicles.insurance.claim",
     "any": ["claim", "file a claim", "make a claim", "filing a claim", "claims process", "claim process", "report it to",
             "tell my insurance", "call my insurance", "contact my insurance"],
     "also": [["insurance", "insurer", "policy"], CAR + ["accident*", "crash*", "fender bender*", "hit"]],
     "not": NOT_CAR + ["go up", "goes up", "increase*", "raise*", "rates", "premium*"],
     "answers": ["To file a car insurance claim, call your insurer or start one in its app as soon as you can, with photos "
                 "of the damage and the scene, the other driver's name, insurance and plate number, and a police report "
                 "number if there is one. An adjuster then assesses the damage and approves repairs, and you pay your "
                 "deductible to the shop."],
     "ask": ""},
]
