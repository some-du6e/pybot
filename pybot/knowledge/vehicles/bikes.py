"""Bikes and e-scooters: fixing a flat, tire pressure, the chain, shifting, brakes, sizing (adults
and kids), and which bike, e-bike or e-scooter to get. Every entry needs a bike word, and none fires for exercise bikes,
motorbikes or cars. Bike types as definitions ("What is a gravel bike?") are glossary terms."""

BIKE = ["bike", "bikes", "bicycle", "bicycles", "biking", "cycling", "cyclist", "cyclists", "mountain bike*",
        "road bike*", "e bike*", "ebike*"]

# Not a pedal bike, or not a bike problem.
NOT_BIKE = ["exercise bike*", "stationary bike*", "spin bike*", "spin class*", "peloton", "motorbike*", "motor bike*",
            "dirt bike*", "motorcycle*", "car", "cars", "truck", "trucks", "suv", "suvs", "van", "stroller*",
            "pram*", "wheelchair*", "wheelbarrow*", "lawn mower*", "trailer"]

KIDS = ["kid", "kids", "child", "children", "son", "daughter", "toddler*", "year old", "year olds", "grandson",
        "granddaughter", "boy", "girl", "little one", "preschooler*", "my 3", "my 4", "my 5", "my 6", "my 7", "my 8",
        "my 9", "my 10"]

SHIFTING = ("A chain that skips or falls off usually needs a small shifting adjustment, or it's worn out. Turn the barrel "
            "adjuster where the cable enters the rear derailleur a quarter turn at a time until shifts are crisp, and check "
            "the chain with a cheap wear checker, since chains stretch and need replacing about every 2,000 to 3,000 "
            "miles. If that doesn't fix it, a bent derailleur hanger is a quick shop repair.")

ENTRIES = [
    {"id": "vehicles.bike.flat_tire",
     "any": ["flat tire*", "flat tyre*", "flat front tire*", "flat rear tire*", "flat back tire*", "fix a flat",
             "fixing a flat", "repair a flat", "patch a flat", "got a flat", "have a flat", "get a flat", "getting a flat",
             "had a flat", "is flat", "are flat", "went flat", "puncture*", "punctured", "inner tube*", "patch kit*",
             "replace the tube", "change the tube", "replace a tube", "change a tube", "replace my tube", "new tube"],
     "also": [BIKE],
     "not": NOT_BIKE + ["keeps going flat", "keep going flat", "kept going flat", "keeps getting flat*",
                        "keep getting flat*", "losing air", "loses air", "lose air", "slow leak*"],
     "answers": ["To fix a bike flat, take the wheel off, lever one side of the tire off the rim with two tire levers "
                 "and pull out the tube. Run your fingers carefully around the inside of the tire to find the thorn or "
                 "glass that caused it, fit a new or patched tube, push the tire back on by hand and pump it to the "
                 "pressure printed on the sidewall."],
     "ask": ""},
    {"id": "vehicles.bike.keeps_going_flat",
     "any": ["keeps going flat", "keep going flat", "kept going flat", "keeps getting flat*", "keep getting flat*",
             "keeps losing air", "keep losing air", "losing air", "loses air", "lose air", "slow leak*", "slow puncture*",
             "flat again", "another flat", "so many flats", "lots of flats", "always going flat", "goes flat"],
     "also": [BIKE + ["tire", "tires", "tyre", "tyres", "tube", "tubes"]],
     "not": NOT_BIKE,
     "answers": ["A tire that keeps going flat usually still has the culprit inside: run your fingers slowly around the "
                 "inside of the tire for a thorn, glass or wire, and check that the rim tape covers every spoke hole. "
                 "Two small snake-bite holes mean the pressure was too low. Puncture-resistant tires or tubeless "
                 "sealant stop most repeats."],
     "ask": ""},
    {"id": "vehicles.bike.tire_pressure",
     "any": ["tire pressure*", "tyre pressure*", "psi", "how much air", "air pressure", "pump up", "pump my",
             "inflate*", "pressure", "air in my", "air in the", "how hard should", "how firm"],
     "also": [BIKE],
     "not": NOT_BIKE + ["blood pressure", "peer pressure", "pressure washer*", "under pressure"],
     "answers": ["Every tire has a pressure range printed on its sidewall; within it, road bikes usually run about 70 "
                 "to 100 psi, hybrids and city bikes 50 to 70, gravel bikes 35 to 50 and mountain bikes 25 to 35. Go "
                 "toward the low end for lighter riders and rough or wet roads. Tires slowly lose air, so check them "
                 "with a gauge pump every week or so."],
     "ask": ""},
    {"id": "vehicles.bike.chain_care",
     "any": ["chain", "chains"],
     "also": [BIKE, ["lube*", "lubricat*", "oil", "oils", "oiled", "oiling", "grease", "greasing", "clean*", "wash*",
                     "degrease*", "rust*", "dry", "squeak*", "noisy", "how often", "wd 40", "wd40", "take care",
                     "maintain*", "maintenance"]],
     "not": NOT_BIKE + ["food chain*", "supply chain*", "chain store*", "chain restaurant*", "necklace*", "chainsaw*",
                        "chain saw*", "keychain*", "key chain*", "falling off", "falls off", "fell off", "came off",
                        "comes off", "coming off", "skip*", "slip*", "jump*", "replac*", "new chain", "worn",
                        "stretch*"],
     "answers": ["Lube a bike chain about every 100 to 200 miles (150 to 300 km), after any wet ride, or when it looks "
                 "dry or starts to squeak. Wipe it with a rag, put one drop of bike chain lube on each roller while "
                 "you turn the pedals backward, wait a few minutes, then wipe off the excess, since extra oil only "
                 "collects grit. WD-40 cleans but doesn't last as a lube."],
     "ask": ""},
    {"id": "vehicles.bike.shifting",
     "any": ["chain keeps falling off", "chain falls off", "chain fell off", "chain came off", "chain comes off",
             "chain keeps coming off", "chain keeps slipping", "chain slips", "chain slipping", "chain skips",
             "chain skipping", "chain jumps", "chain jumping", "dropped chain", "drops the chain", "drops its chain",
             "gears skip*", "gear skip*", "skipping gears", "skips gears", "gears slip*", "gears are slipping",
             "gears jump*", "jumps gears", "shifting", "shift gears", "shift properly", "will not shift",
             "would not shift", "does not shift", "do not shift", "gears not working", "gears do not work",
             "gears are not working", "derailleur*", "index the gears", "adjust the gears", "adjust my gears",
             "adjust gears", "gear adjustment", "gears are stiff", "hard to shift", "gears are skipping",
             "gear is skipping", "gears keep skipping", "keeps skipping", "chain keeps skipping", "gears keep slipping",
             "gear keeps slipping", "chain is skipping", "chain is slipping", "ghost shifting"],
     "also": [BIKE + ["derailleur*", "chainring*"]],
     "not": NOT_BIKE + ["car", "manual transmission", "stick shift", "night shift*", "shift work*", "work shift*",
                        "morning shift*", "my shift"],
     "answers": [SHIFTING],
     "ask": ""},
    {"id": "vehicles.bike.chain_off",
     "any": ["keeps coming off", "keep coming off", "keeps falling off", "keep falling off", "came off", "comes off",
             "come off", "coming off", "falls off", "falling off", "slipped off", "slips off", "keeps dropping",
             "keeps slipping", "keep slipping", "keeps skipping", "keep skipping", "skips", "slips"],
     "also": [BIKE, ["chain", "chains"]],
     "not": NOT_BIKE + ["chainsaw*", "chain saw*", "necklace*"],
     "answers": [SHIFTING],
     "ask": ""},
    {"id": "vehicles.bike.chain_replace",
     "any": ["chain", "chains"],
     "also": [BIKE + ["chain checker", "derailleur*", "cassette"],
              ["replac*", "new chain", "new one", "worn", "chain wear", "stretch*", "chain checker", "how long does",
               "how long do", "how many miles", "change the chain", "change my chain", "changing the chain",
               "swap the chain"]],
     "not": NOT_BIKE + ["chainsaw*", "chain saw*", "necklace*"],
     "answers": ["Replace a bike chain about every 2,000 to 3,000 miles (3,000 to 5,000 km), sooner if you ride through "
                 "rain and grit. A cheap chain checker tells you for sure: swap it at 0.5% stretch on an 11- or "
                 "12-speed bike, or 0.75% with fewer gears, because a worn chain soon wears out the far pricier cassette "
                 "and chainrings."],
     "ask": ""},
    {"id": "vehicles.bike.disc_vs_rim",
     "any": ["disc brake*", "disk brake*"],
     "also": [["rim brake*", "v brake*", "caliper brake*", "rim brakes"]],
     "not": ["car", "cars", "truck", "trucks", "motorcycle*", "motorbike*"],
     "answers": ["Disc brakes stop better in rain and mud, need less hand effort and don't wear out your rims, which is "
                 "why most new mountain, gravel and road bikes use them. Rim brakes are lighter, cheaper and easier to "
                 "fix at home, and they work fine for dry riding on pavement."],
     "ask": ""},
    {"id": "vehicles.bike.brakes",
     "any": ["brake*", "braking"],
     "also": [BIKE],
     "not": NOT_BIKE + ["squeak*", "squeal*", "screech*", "noisy", "noise*", "rubbing", "rubs", "grinding",
                        "disc brakes or", "rim brakes or", "or disc brakes", "or rim brakes", "versus", "vs",
                        "difference"],
     "answers": ["Check bike brakes before rides: squeeze each lever, and it should stop the wheel firmly well before it "
                 "touches the handlebar. If it pulls too far, turn the barrel adjuster by the lever outward a couple of "
                 "turns to take up cable slack. Replace pads once their grooves are worn away and keep rims or rotors "
                 "clean; spongy hydraulic brakes need bleeding, a quick job for a bike shop."],
     "ask": ""},
    {"id": "vehicles.bike.brakes_noise",
     "any": ["squeak*", "squeal*", "screech*", "noisy", "noise*", "rubbing", "rubs", "grinding", "squeaky"],
     "also": [BIKE, ["brake*", "braking", "rotor*", "rims", "rim", "pads", "when i stop"]],
     "not": NOT_BIKE,
     "answers": ["Squeaky bike brakes usually mean dirt or oil on the rims or rotors, or glazed, worn pads. Wipe rims "
                 "with a damp cloth, or disc rotors with rubbing alcohol, lightly sand glazed pads and replace them once "
                 "the grooves are gone. A brake that rubs when you're not braking needs its caliper or pads re-centered "
                 "on the wheel."],
     "ask": ""},
    {"id": "vehicles.bike.size",
     "any": ["size", "sizes", "sizing", "frame size*", "what size", "right size", "right bike size", "bike size", "bicycle size", "bike size chart",
             "size bike", "size of bike", "size frame", "right fit", "fit me", "fits me", "too big", "too small",
             "inseam"],
     "also": [BIKE],
     "not": NOT_BIKE + KIDS + ["tire size*", "tyre size*", "wheel size*", "helmet*", "lock*", "rack*", "garage*",
                               "storage", "store*", "box", "shed", "seat*", "saddle*", "race*", "tour"],
     "answers": ["Bike size goes by your height and inseam, and each brand has its own chart. As a guide, riders about "
                 "5'5\" to 5'9\" (165 to 175 cm) ride a medium, around 54 cm on a road bike, and 5'10\" to 6'1\" (178 "
                 "to 185 cm) a large, around 56 to 58 cm. Standing over the frame you want an inch or two of "
                 "clearance, and your knee should stay slightly bent at the bottom of the pedal stroke."],
     "weight": 0.1,
     "ask": ""},
    {"id": "vehicles.bike.kids_size",
     "any": ["size", "sizes", "sizing", "what size", "how big", "wheel size*", "too big", "too small", "inch bike",
             "inch wheels", "inch wheel", "grow into"],
     "also": [BIKE, KIDS],
     "not": NOT_BIKE + ["helmet*", "seat*", "trailer*"],
     "answers": ["Kids' bikes go by wheel size and your child's height more than age: 12-inch wheels for about ages 2 "
                 "to 4, 14 or 16-inch for 4 to 6, 20-inch for 6 to 9 and 24-inch for 8 to 12, then a small adult frame. "
                 "Seated, your child should touch the ground with the balls of both feet, and skip buying one to grow "
                 "into, since a too-big bike is hard to control."],
     "weight": 0.1,
     "ask": ""},
    {"id": "vehicles.bike.commute_choice",
     "any": ["commut*", "to work", "ride to work", "cycle to work", "bike to work", "get to work", "getting to work",
             "the office", "to the office", "to campus", "to school"],
     "also": [BIKE, ["what type", "which type", "what kind", "which kind", "type of bike", "kind of bike", "type should",
                     "kind should", "what bike", "which bike", "best bike", "good bike", "recommend a", "recommend any",
                     "choose", "choosing", "pick", "best type", "best kind", "suggest a", "suggest any"]],
     "not": NOT_BIKE + KIDS + ["lane*", "path*", "route*", "lock*", "helmet*", "light*", "wear", "shower*", "e bike*",
                               "ebike*", "electric"],
     "answers": ["For commuting, a hybrid bike is the best all-round pick: upright and comfortable, with flat bars, "
                 "medium-width tires and mounts for a rack and fenders. If your ride is long and smooth, a road or "
                 "gravel bike is faster; a folding bike suits commutes that mix in a train, and an e-bike flattens hills "
                 "and long distances. Expect to spend about $500 to $1,000 for a reliable one."],
     "ask": "How long is your ride?"},
    {"id": "vehicles.bike.choose",
     "any": ["what bike", "which bike", "what kind of bike", "what type of bike", "kind of bike should",
             "type of bike should", "best bike", "good bike", "bike should i get", "bike should i buy", "bike to buy",
             "bike to get", "choose a bike", "choosing a bike", "pick a bike", "picking a bike", "buy a bike",
             "buying a bike", "first bike", "bike for a beginner", "bike for beginners", "beginner bike*",
             "starter bike*", "what bicycle", "which bicycle", "buy a bicycle", "buying a bicycle", "best bicycle",
             "get a bike", "getting a bike", "bike for long rides", "bike for fitness"],
     "not": NOT_BIKE + KIDS + ["commut*", "to work", "the office", "maint*", "repair*", "fix*", "lane*", "lock*",
                               "insurance", "stolen", "storage", "store*", "e bike*", "ebike*", "electric",
                               "mountain biking", "trail*", "size", "what size"],
     "answers": ["Choose by where you'll ride: a hybrid for commuting, bike paths and fitness, a road bike for fast rides "
                 "on pavement, a mountain bike for trails, a gravel bike for a mix of roads and dirt, and a cruiser for "
                 "easy flat rides. A good entry-level bike costs about $500 to $1,000; get the right frame size and "
                 "test-ride a couple before you buy."],
     "ask": "Where will you ride it most?"},
    {"id": "vehicles.bike.choose_ebike",
     "any": ["e bike*", "ebike*", "electric bike*", "electric bicycle*"],
     "also": [["what kind", "which kind", "what type", "which type", "which one", "which e bike", "what e bike",
               "best e bike", "good e bike", "choose", "choosing", "pick", "look for", "which brand", "what brand",
               "which model", "what model"]],
     "not": NOT_BIKE + KIDS + ["battery life", "charge", "charging", "range", "law*", "legal*", "rules", "insurance",
                               "stolen", "lock*", "rain", "winter", "store*", "storage", "maintenance"],
     "answers": ["Pick an e-bike by how you'll ride: a commuter or hybrid e-bike suits most people, a mid-drive motor "
                 "climbs hills best, a folding one fits trains and small homes, and a cargo e-bike carries kids and "
                 "shopping. Look for a battery of at least 400 to 500 Wh for 30 miles or more, and expect about $1,500 "
                 "to $3,000 for a reliable brand with local service."],
     "ask": "How far would you ride on a typical day?"},
    {"id": "vehicles.scooter.choose",
     "any": ["e scooter*", "escooter*", "electric scooter*", "scooter", "scooters", "kick scooter*"],
     "also": [["what kind", "which kind", "what type", "which type", "which one", "which scooter", "what scooter",
               "best scooter", "good scooter", "choose", "choosing", "pick", "look for", "which brand", "what brand",
               "which model", "what model", "features", "what to buy"]],
     "not": KIDS + ["mobility scooter*", "vespa*", "moped*", "motor scooter*", "gas scooter*", "50cc", "125cc",
                    "license", "licence", "insurance", "stolen", "lock*", "rain", "winter", "law*", "legal*", "rules"],
     "answers": ["For commuting, look for a real-world range of at least 20 to 25 miles (expect about a third less than "
                 "advertised), 10-inch air-filled tires and some suspension for rough streets, two brakes, bright "
                 "lights, IP54 or better water resistance, and a weight you can carry if it folds. A reliable commuter "
                 "model like a Segway Ninebot Max costs about $500 to $1,000."],
     "ask": "How long is your ride?"},
]
