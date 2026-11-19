"""Passports, visas, entry rules and travel insurance (task #201): how long a passport takes, a
lost or stolen passport, passport validity, visa-free Europe (Schengen) and the UK's ETA, land
crossings to Canada and Mexico, what documents a trip abroad needs, and whether cancellation
cover, travel insurance and your own health insurance are worth it or enough.

The destinations module skips visa and document asks on purpose, so these answer with or
without a place. Rules change: keep each answer to the stable rule plus where to check."""

TRIP = ["trip", "trips", "travel*", "vacation*", "holiday*", "abroad", "overseas", "international*",
        "foreign", "another country", "visit*", "going to", "flying to", "fly to", "heading to", "cruise*"]

# Countries in the Schengen area that people ask about most, plus "Europe" itself.
SCHENGEN = ["europe", "european", "schengen", "eu", "france", "paris", "italy", "rome", "venice", "florence",
            "spain", "barcelona", "madrid", "germany", "berlin", "munich", "greece", "athens", "santorini",
            "portugal", "lisbon", "netherlands", "amsterdam", "holland", "belgium", "brussels", "austria", "vienna",
            "switzerland", "zurich", "geneva", "czech republic", "czechia", "prague", "hungary", "budapest",
            "poland", "krakow", "croatia", "dubrovnik", "denmark", "copenhagen", "sweden", "stockholm", "norway",
            "oslo", "finland", "helsinki", "iceland", "reykjavik", "malta", "slovenia", "estonia", "latvia",
            "lithuania", "luxembourg", "slovakia"]

UK = ["uk", "united kingdom", "britain", "great britain", "england", "london", "scotland", "edinburgh", "wales",
      "manchester", "liverpool"]

ENTRIES = [
    {"id": "travel.docs.passport_time",
     "any": ["passport*"],
     "also": [["how long", "how many weeks", "how soon", "how fast", "how quickly", "processing time*",
               "take to get", "takes to get", "take to arrive", "take to come", "wait time*", "turnaround",
               "expedit*", "rush", "in time", "urgent*", "last minute"]],
     "not": ["valid", "validity", "expire*", "expiring", "lost", "stolen", "lose", "photo*", "picture*",
             "how long can i stay", "how long can you stay", "stay for", "stamp*"],
     "answers": ["In the US, routine passport processing takes about 4 to 6 weeks and expedited service 2 to 3 "
                 "weeks for an extra $60, not counting mailing time, so apply two to three months before you "
                 "travel. If you're flying within 14 days, book an urgent appointment at a passport agency, and "
                 "track your application online at travel.state.gov."],
     "ask": ""},
    {"id": "travel.docs.lost_passport",
     "any": ["lost my passport", "lose my passport", "lost our passports", "lose our passports", "lost passport",
             "lose your passport", "lost your passport", "passport was stolen", "passport got stolen",
             "passport is stolen", "passport stolen", "stolen passport", "passport is missing",
             "passport went missing", "misplaced my passport", "can not find my passport",
             "replace my passport", "replace a lost passport", "passport gets stolen", "passport gets lost",
             "passport is lost", "passport was lost", "passport got lost", "passports were stolen",
             "passports got stolen", "passports stolen", "stole my passport", "stole our passports"],
     "answers": ["If you're abroad, report it to the local police and contact your country's nearest embassy or "
                 "consulate, which can issue an emergency passport, often within a day or two; bring a passport "
                 "photo, other ID and a copy of the lost passport if you have one. At home in the US, report it "
                 "with form DS-64 and apply for a new one in person with form DS-11."],
     "ask": ""},
    {"id": "travel.docs.passport_validity",
     "any": ["passport expires", "passport expire*", "passport is expiring", "passport expiring",
             "passport validity", "passport valid", "passport be valid", "passport still valid", "valid passport",
             "months left on my passport", "months on my passport", "months left on our passports",
             "expired passport", "six month rule", "6 month rule", "six months validity", "six months of validity"],
     "not": ["lost", "stolen", "how long does it take", "how long will it take", "photo*"],
     "answers": ["Many countries, especially in Asia, Africa and the Middle East, want your passport valid for six "
                 "months beyond your stay, and Europe's Schengen countries require at least three months after "
                 "you leave, so with only a few months left you could be refused boarding. Check your "
                 "destination's entry rules, and if you're close, renew now: routine US renewals take about 4 "
                 "to 6 weeks."],
     "ask": ""},
    {"id": "travel.docs.europe_visa",
     "any": ["visa*", "schengen", "etias", "travel authori*", "need a visa", "need visas"],
     "also": [SCHENGEN],
     "not": ["work visa", "student visa", "work permit", "working holiday", "study", "studying", "move to",
             "moving to", "live in", "living in", "job", "jobs", "visa card", "visa debit", "visa credit",
             "visa gift", "retire*", "digital nomad*"] + UK,
     "answers": ["Americans, Canadians, Australians and Britons don't need a visa for a short trip to most of "
                 "Europe: you can stay up to 90 days in any 180-day period across the Schengen countries, "
                 "which include France, Italy, Spain and Germany. Your passport must be valid for three months "
                 "after you leave, and check whether the new ETIAS travel authorization (a short online form, "
                 "about €20) is required by the time you go."],
     "ask": ""},
    {"id": "travel.docs.uk_eta",
     "any": ["eta", "electronic travel authori*", "travel authori*", "visa*", "need a visa", "need visas"],
     "also": [UK],
     "not": ["work visa", "student visa", "work permit", "study", "studying", "move to", "moving to", "live in",
             "living in", "job", "jobs", "visa card", "visa debit", "visa credit", "visa gift", "arrival time",
             "estimated time", "package", "delivery", "order"],
     "answers": ["You don't need a visa for a visit of up to six months if you're from the US, Canada, Australia "
                 "or the EU, but you do need a UK Electronic Travel Authorisation (ETA) before you travel. Apply "
                 "on the UK ETA app or GOV.UK: it costs £16, usually comes within three working days and lasts "
                 "two years. Irish citizens don't need one."],
     "ask": ""},
    {"id": "travel.docs.land_border",
     "any": ["passport*", "passport card", "documents", "papers", "id", "drivers license", "driver license",
             "birth certificate", "enhanced license", "enhanced drivers license", "nexus"],
     "also": [["canada", "canadian border", "mexico", "mexican border", "tijuana", "vancouver", "toronto",
               "montreal", "niagara falls", "quebec", "ensenada"],
              ["drive", "driving", "drove", "cross", "crossing", "by car", "road trip", "by land", "walk across",
               "border", "land border", "bus", "train", "fly", "flying", "flight*", "trip", "trips", "travel*",
               "visit*", "vacation*", "holiday*", "going to", "cruise*", "need"]],
     "not": ["canadian citizen*", "mexican citizen*", "green card", "visa*", "work", "move to", "moving to",
             "rental car*", "car rental*", "rent a car", "insurance", "international driving permit"],
     "answers": ["US citizens flying to Canada or Mexico need a passport book. For a land or sea crossing, a "
                 "passport card, an enhanced driver's license or a NEXUS card also works, but a regular driver's "
                 "license doesn't, and you need the same documents to get back into the US. Children under 16 can "
                 "use a birth certificate at land crossings."],
     "ask": ""},
    {"id": "travel.docs.entry_documents",
     "any": ["documents", "paperwork", "travel documents", "entry requirements", "entry rules", "need to enter",
             "required to enter", "what do i need to travel", "what do i need to bring to enter",
             "what do i need to get into"],
     "also": [TRIP + ["countr*", "enter", "entry"]],
     "not": ["pet*", "dog*", "cat*", "puppy", "kitten*", "car", "drive", "driving", "rent*", "job", "work",
             "mortgage", "loan*", "apartment*", "school*", "college*", "bank account*", "tax*", "word",
             "google doc*", "pdf*", "printer*", "scan*", "computer*", "file*", "folder*", "minor*",
             "canada", "mexico"],
     "answers": ["For most international trips you need a passport valid for at least six months past your return, "
                 "plus any visa or e-visa your nationality requires, which the destination's official immigration "
                 "site or your government's travel advice pages will list. Keep a return or onward ticket and "
                 "your hotel details handy for immigration, and save copies of everything on your phone."],
     "ask": ""},
    {"id": "travel.insurance.cancellation",
     "any": ["cancellation insurance", "cancellation cover*", "cancellation protection", "trip cancellation",
             "cancel for any reason", "cfar", "trip protection", "cancellation policy insurance"],
     "answers": ["It's worth it if you've prepaid a lot you can't get back, like a cruise, a tour or nonrefundable "
                 "flights and hotels. It costs about 4 to 10% of the trip and repays those costs if you cancel for a "
                 "covered reason, such as illness, injury or a death in the family; to cancel for any reason, you "
                 "need a 'cancel for any reason' upgrade, which repays about 50 to 75%."],
     "ask": ""},
    {"id": "travel.insurance.cost",
     "any": ["travel insurance", "trip insurance", "travel medical insurance", "vacation insurance",
             "holiday insurance"],
     "also": [["cost", "costs", "how much", "price", "prices", "pricey", "expensive", "cheap", "cheapest",
               "average", "typical"]],
     "not": ["car insurance", "auto insurance", "pet insurance", "home insurance", "life insurance"],
     "answers": ["Comprehensive travel insurance usually costs about 4 to 10% of your prepaid trip, so roughly $200 "
                 "to $400 on a $4,000 trip, and more if you're older or add 'cancel for any reason' cover. A "
                 "medical-only policy is much cheaper, often $30 to $100 for a week or two abroad. Compare plans "
                 "on Squaremouth or InsureMyTrip."],
     "ask": ""},
    {"id": "travel.insurance.health_abroad",
     "any": ["health insurance", "medical insurance", "health plan", "my insurance", "medicare", "medicaid",
             "health coverage", "medical coverage"],
     "also": [["abroad", "overseas", "international*", "another country", "foreign", "out of the country",
               "outside the us", "outside the united states", "europe", "mexico", "canada", "japan", "trip",
               "vacation", "holiday", "traveling", "travelling", "cruise"],
              ["cover*", "work", "works", "valid", "use", "enough", "pay", "pays"]],
     "not": ["pet*", "car", "cars", "auto", "home", "renters", "dentist*", "dental", "copay*", "in network",
             "doctor s appointment", "move to", "moving to", "live in", "living in"],
     "answers": ["Often not, or only for emergencies: many US health plans pay little or nothing overseas, and "
                 "Medicare doesn't cover care outside the US at all. Call your insurer before you go, and if "
                 "coverage is thin, buy a travel medical policy that includes emergency evacuation, often just a "
                 "few dollars a day."],
     "ask": ""},
    {"id": "travel.insurance.activities",
     "any": ["ski*", "snowboard*", "scuba", "diving", "dive", "trekking", "climbing", "mountaineering",
             "adventure sport*", "winter sport*", "extreme sport*", "bungee", "skydiv*", "paraglid*", "rafting"],
     "also": [["insurance", "insured", "insure", "policy", "policies", "cover", "covered", "coverage"]],
     "not": ["homeowner*", "renters", "home insurance", "car insurance", "auto insurance", "health insurance",
             "life insurance", "pet insurance", "ski pass", "lift ticket*"],
     "answers": ["Check the fine print: many standard travel policies exclude skiing, snowboarding, scuba diving "
                 "and other 'hazardous activities' unless you add a sports or winter-sports option. Make sure it "
                 "covers mountain rescue and helicopter evacuation, which can cost thousands, plus your gear and "
                 "prepaid lift passes; off-piste skiing or diving below a set depth may need extra cover."],
     "ask": ""},
]
