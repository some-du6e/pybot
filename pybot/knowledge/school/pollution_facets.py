"""Pollution in daily life: traffic fumes and asthma, PM2.5, testing garden soil, bag bans,
noise, thermal and point-source pollution, light pollution and wildlife, smog on hot days, how
much cleaner the air is than in the 1970s, houseplants and gas stoves, and dark-sky places."""

_MILKY_WAY = ("city skyglow washes it out, and the Milky Way is hidden from about 80 percent of people in North "
              "America. You'll need a dark site, typically an hour or more from a big city, on a moonless night, "
              "with your eyes given 20 minutes to adjust away from your phone screen. Dark sky parks are the "
              "easiest places to find one.")


def _milky_way(turn, ctx):
    """"Why can't I see it?" gets the reason first; "Can you see it from a city?" a no."""
    if turn.focus.startswith("why") or turn.text.startswith("why"):
        return "Because " + _MILKY_WAY
    return "Usually not: " + _MILKY_WAY


ENTRIES = [
    {"id": "school.pollution.traffic_asthma",
     "any": ["asthma", "asthmatic", "wheez*"],
     "also": [["traffic", "highway*", "freeway*", "motorway*", "busy road*", "busy street*", "main road*", "fumes",
               "exhaust", "smog", "pollution", "polluted", "air quality", "diesel"]],
     "not": ["inhaler brand*", "cat", "cats", "dog", "dogs", "pollen", "mold", "mould", "dust mite*"],
     "answers": ["Very likely, yes. Living near heavy traffic, roughly within 150 meters (500 feet) of a busy "
                 "road, is linked to more asthma flare-ups in children, because exhaust carries fine particles and "
                 "nitrogen dioxide that inflame the airways. Keep windows shut at rush hour, run a HEPA air "
                 "purifier in their bedroom, check the air quality index before outdoor play, and ask their doctor "
                 "whether the asthma action plan needs a tweak."],
     "ask": "", "weight": 0.1},
    {"id": "school.pollution.pm25",
     "any": ["pm2 5", "pm 2 5", "pm25", "pm10", "pm 10", "fine particle*", "fine particulate*", "particulate*",
             "particle pollution", "particle levels"],
     "answers": ["PM2.5 means airborne particles 2.5 micrometers across or smaller, about 30 times thinner than a "
                 "hair, from car exhaust, wood smoke, wildfires, power plants and factories. They're small enough "
                 "to get deep into the lungs and even the bloodstream, which is why they're linked to asthma, "
                 "heart disease and strokes. The WHO guideline is a yearly average under 5 micrograms per cubic "
                 "meter."],
     "ask": ""},
    {"id": "school.pollution.soil_test",
     "any": ["test my soil", "tests my soil", "tested my soil", "testing my soil", "test the soil", "tests the soil", "tested the soil", "testing the soil", "test our soil", "tests our soil", "tested our soil", "testing our soil", "soil test*", "test soil", "tests soil", "tested soil", "testing soil", "soil is contaminated",
             "soil contaminated", "contaminated soil", "soil contamination", "lead in soil", "lead in the soil",
             "lead in my soil", "lead in our soil", "soil is safe", "soil safe", "soil is polluted", "polluted soil",
             "toxic soil", "soil is toxic", "lead paint", "old house", "old home", "contaminat*"],
     "also": [["soil", "dirt", "garden*", "vegetable*", "veggie*", "yard", "backyard"]],
     "not": ["ph", "acidic", "alkaline", "compost*", "fertiliz*"],
     "answers": ["Send a sample to a soil lab, such as your county extension office or a state university lab; a "
                 "lead and metals test usually costs about $15 to $50, and you mix a little soil scooped from "
                 "several spots. Old houses are the main worry, since paint from before 1978 can leave lead in the "
                 "soil near the walls. If it comes back high, grow food in raised beds filled with fresh soil, set "
                 "away from the house, and wash and peel root vegetables."],
     "ask": "", "weight": 0.1},
    {"id": "school.pollution.bag_bans",
     "any": ["bag ban*", "ban plastic bag*", "bans plastic bag*", "banned plastic bag*", "banning plastic bag*", "banned plastic bag*", "banning plastic bag*", "plastic bag ban*",
             "bag tax*", "bag fee*", "bag charge*", "plastic bag tax*", "plastic bag fee*", "plastic bag charge*",
             "charge for bags", "charge for plastic bags", "ban on plastic bags", "ban on plastic", "plastic ban*",
             "banned plastic", "ban plastic", "banning plastic", "straw ban*", "ban plastic straw*", "bans plastic straw*", "banned plastic straw*", "banning plastic straw*"],
     "answers": ["They do help, mostly against litter. Ireland's 2002 bag tax cut plastic bag use by about 90 "
                 "percent, and England's bag charge cut supermarket bag sales by more than 95 percent, with fewer "
                 "bags turning up on beaches. The catch is the replacement: paper bags and thick totes have a bigger "
                 "footprint, so they only come out ahead if you reuse them, a cotton tote more than 100 times."],
     "ask": "", "weight": 0.1},
    {"id": "school.pollution.noise",
     "any": ["noise pollution", "sound pollution", "noise", "noises", "noisy", "loud"],
     "also": [["pollution", "polluting", "pollutant*", "pollute*"]],
     "answers": ["Yes. Noise pollution is unwanted or harmful sound, from traffic, planes, construction, loud music "
                 "or a dog barking all night, and it counts as pollution because it harms health: long-term "
                 "exposure is linked to poor sleep, stress, high blood pressure and heart disease, and in Europe "
                 "it's the second-biggest environmental health risk after air pollution. Many towns set quiet hours "
                 "at night, often 10 p.m. to 7 a.m."],
     "ask": "", "weight": 0.1},
    {"id": "school.pollution.thermal",
     "any": ["thermal pollution", "heat pollution", "warm water pollution", "hot water pollution"],
     "answers": ["Thermal pollution is water warmed up by people, mostly by power plants and factories that draw "
                 "cooling water from a river or lake and send it back hotter. Warm water holds less oxygen, so fish "
                 "and other wildlife struggle, and sudden jumps in temperature can kill them. Cooling towers and "
                 "ponds that let the water cool before it goes back cut the damage."],
     "ask": ""},
    {"id": "school.pollution.light_wildlife",
     "any": ["animal*", "wildlife", "bird*", "turtle*", "insect*", "bug*", "moth*", "frog*", "bat", "bats",
             "nature", "ecosystem*", "fireflies", "firefly"],
     "also": [["light pollution", "artificial light*", "lights at night", "night lighting", "city lights",
               "streetlight*", "street light*", "outdoor light*", "bright lights"]],
     "answers": ["Yes, quite a lot. Sea turtle hatchlings crawl toward city lights instead of the sea, birds that "
                 "migrate at night get drawn to lit buildings, where hundreds of millions die in collisions each "
                 "year in the US alone, and moths and other insects circle streetlights until they're exhausted. "
                 "Shielded, warm-colored lights pointed down, and switching off what you don't need, help most."],
     "ask": "", "weight": 0.1},
    {"id": "school.pollution.point_nonpoint",
     "any": ["point source*", "nonpoint", "non point", "point and non"],
     "answers": ["Point source pollution comes from one spot you can trace, like a factory pipe or a sewage plant "
                 "outlet, so it's easier to regulate. Nonpoint source pollution comes from many scattered places at "
                 "once, like rain washing fertilizer, oil and pet waste off farms, lawns and streets into rivers, "
                 "and it's now the biggest cause of water pollution in the US."],
     "ask": ""},
    {"id": "school.pollution.smog_heat",
     "any": ["smog", "ozone", "air quality", "air pollution", "pollution"],
     "also": [["hot", "heat", "summer", "sunny", "heat wave*", "heatwave*", "afternoon*", "warm"],
              ["why", "worse", "higher", "bad", "more"]],
     "not": ["ozone layer", "ozone hole", "smoke", "wildfire*", "fire"],
     "answers": ["Heat and sunlight cook car exhaust and other fumes into ground-level ozone, the main part of "
                 "smog, so it builds up most on hot, sunny, still afternoons, while calm air and heat domes keep it "
                 "from blowing away. That's why ozone alerts come in summer: on those days, exercise outside in the "
                 "early morning, when levels are lowest."],
     "ask": ""},
    {"id": "school.pollution.cleaner_than_before",
     "any": ["cleaner", "1970s", "1970", "1960s", "1950s", "decades ago", "years ago", "back then", "clean air act",
             "improved", "improving", "better than"],
     "also": [["air", "skies", "smog", "air pollution", "air quality"]],
     "not": ["air purifier*", "air filter*", "air fryer*", "air conditioner*", "carpet", "house", "room"],
     "answers": ["Much cleaner in many rich countries. In the US, the six main air pollutants have fallen by about "
                 "78 percent since the Clean Air Act of 1970, even as the economy and the number of cars grew, and "
                 "lead in the air dropped by over 95 percent once leaded gas was phased out. London's deadly smogs "
                 "ended decades ago, though fast-growing cities in South Asia and Africa still have very dirty air."],
     "ask": ""},
    {"id": "school.pollution.houseplants",
     "any": ["houseplant*", "house plant*", "indoor plant*", "plants", "snake plant*", "spider plant*", "peace lil*"],
     "also": [["clean the air", "clean air", "cleaner air", "purify*", "purif*", "air quality", "filter the air",
               "clean my air", "remove toxins", "toxins", "pollutant*", "pollution", "nasa"]],
     # "Can pollution affect animals and plants?" asks about harm to living things, not air-cleaning plants.
     "not": ["affect*", "harm*", "hurt*", "damag*", "kill*", "effect*", "impact*", "animals", "wildlife", "crops",
             "ocean*", "fish", "trees", "forest*", "ecosystem*", "acid rain"],
     "answers": ["Not by much, sadly. The famous 1989 NASA study tested plants in small sealed chambers, and later "
                 "work found you'd need hundreds of plants in a room to match what ordinary ventilation does. Opening "
                 "windows for a few minutes, running kitchen and bathroom fans, and a HEPA purifier clean indoor "
                 "air far better; keep the plants for how they make the room feel."],
     "ask": "", "weight": 0.1},
    {"id": "school.pollution.gas_stove",
     "any": ["gas stove*", "gas cooker*", "gas hob*", "gas range*", "gas burner*", "cooking with gas",
             "gas cooking", "gas oven*"],
     "also": [["air", "pollution", "polluting", "fumes", "health*", "healthy", "safe", "bad", "harmful", "asthma",
               "nitrogen dioxide", "benzene", "toxic"]],
     "answers": ["It does add pollution: gas burners give off nitrogen dioxide and small amounts of benzene, which "
                 "irritate the lungs and are linked to childhood asthma, especially in small kitchens. Turn on a "
                 "range hood that vents outside every time you cook, or crack a window, and use the back burners. "
                 "If you're replacing the stove anyway, an induction cooktop avoids the problem."],
     "ask": "", "weight": 0.1},
    {"id": "school.pollution.milky_way_city",
     "any": ["milky way", "see the stars", "see stars", "see any stars", "see more stars", "stargaz*",
             "night sky"],
     "also": [["city", "cities", "town", "suburb*", "light pollution", "skyglow", "bright", "lights"]],
     "not": ["telescope*", "app", "apps"],
     "answers": [_milky_way],
     "ask": ""},
    {"id": "school.pollution.dark_sky_parks",
     "any": ["dark sky park*", "dark sky reserve*", "dark sky place*", "dark sky sanctuar*", "dark sky site*",
             "dark sky communit*", "international dark sky", "darksky"],
     "answers": ["A dark sky park is a place certified by DarkSky International for an exceptionally dark night "
                 "sky and careful, shielded lighting, so on a clear, moonless night you can see the Milky Way with "
                 "your own eyes. There are hundreds worldwide, including Big Bend and Death Valley in the US, Exmoor "
                 "in England and Aoraki Mackenzie in New Zealand."],
     "ask": ""},
]
