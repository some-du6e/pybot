"""Getting around without driving yourself: rides for older or disabled people, and Nordic walking
gear and benefits. Wheelchair taxis are the transport.accessible fallback and the examples row
transport.accessible_rides; "What is Nordic walking?" is the fitness_sports glossary term."""

ENTRIES = [
    {"id": "vehicles.rides.older_or_disabled",
     "any": ["paratransit", "accessible transport*", "accessible transit", "senior transport*",
             "transportation for seniors", "transport for seniors", "transport for the elderly", "rides for seniors",
             "senior shuttle*", "elderly", "senior", "seniors", "can no longer drive", "can not drive anymore",
             "stopped driving", "does not drive anymore", "gave up driving", "no longer drives", "can not drive",
             "disabled", "disability", "mobility issue*", "uses a wheelchair", "in a wheelchair", "uses a walker"],
     "also": [["transport*", "ride", "rides", "get around", "getting around", "appointments", "taxi*", "shuttle*",
               "bus", "buses", "lift", "lifts", "get to"]],
     "not": ["discount*", "fare*", "pass", "passes", "car seat*", "insurance", "airport", "flight*", "fly", "flying",
             "cruise*", "hotel*", "vacation*", "holiday*"],
     "answers": ["Ask your transit agency about paratransit, door-to-door rides for people who can't manage regular "
                 "buses, usually booked a day ahead. Senior centers and the local area agency on aging often run "
                 "shuttles or volunteer driver programs, wheelchair-accessible taxis and Uber WAV cover other trips, "
                 "and Medicaid or some health plans pay for rides to medical appointments."],
     "ask": "Which city or area is this in?"},
    {"id": "vehicles.walking.nordic_gear",
     "any": ["nordic walking", "nordic walk", "nordic poles", "nordic walking poles", "nordic pole"],
     "also": [["equipment", "gear", "need", "poles", "pole", "buy", "start", "begin", "beginner*", "how long",
               "length", "size", "shoes"]],
     "not": ["better than", "benefit*", "calories", "versus", "vs", "compared"],
     "answers": ["All you really need is a pair of Nordic walking poles, which differ from hiking poles: they have a "
                 "glove-like strap and angled rubber paws for pavement, and should be about 0.68 times your height, "
                 "around 115 to 125 cm for most adults. Add comfortable walking shoes, and a short class or video "
                 "teaches the arm swing."],
     "ask": ""},
    {"id": "vehicles.walking.nordic_benefits",
     "any": ["nordic walking", "nordic walk", "nordic walkers"],
     "also": [["better than", "benefit*", "calories", "versus", "vs", "compared", "good for", "worth it", "advantages",
               "harder than", "more than walking", "regular walking", "normal walking", "why"]],
     "answers": ["Nordic walking burns roughly 20% more calories than ordinary walking at the same pace, because the "
                 "poles bring in your arms, shoulders and core as well as your legs, and they ease the load on your "
                 "knees and help your balance. It feels easier than it is, so it's a good step up when regular walks "
                 "stop challenging you."],
     "ask": ""},
]
