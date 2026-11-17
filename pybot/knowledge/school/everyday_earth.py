"""Everyday asks the sets file under earth, geology, pollution, environmental science and
energy: earthquake, tsunami and volcano safety, identifying rocks and geodes, crystals, beach
pebbles, Earth's age and shape, Earth Day, using less plastic, bad-air days, batteries, tap
water, sustainable living, standby power, LEDs, thermostats and wind turbines (task #267).
Answer first, two to four sentences."""

_KIDS = ["kid", "kids", "child", "children", "my son", "my daughter", "teach", "toddler", "toddlers",
         "preschool*", "grandkids", "family"]
_GREEN = ["take care of the earth", "taking care of the earth", "care for the earth", "caring for the earth",
          "protect the earth", "protecting the earth", "protect the planet", "protecting the planet",
          "save the planet", "saving the planet", "help the planet", "helping the planet", "help the environment",
          "helping the environment", "protect the environment", "protecting the environment",
          "care for the environment", "be more eco-friendly", "be more eco friendly", "go green", "going green",
          "reduce pollution", "cut pollution", "less pollution", "more sustainable", "be greener"]

ENTRIES = [
    # ---- natural hazards ----
    {"id": "school.earth.earthquake_safety",
     "any": ["earthquake", "earthquakes", "quake", "quakes"],
     "also": [["prepare", "prepared", "preparing", "ready", "safe", "safety", "survive", "kit", "emergency",
               "what should i do", "what do i do", "what to do", "during", "worried", "scared", "afraid",
               "protect", "drop cover"]],
     "not": ["what is an earthquake", "what causes", "why do", "why does", "magnitude", "richter", "what happens",
             "measure*", "dog", "cat", "insurance"],
     "answers": ["During one, drop to your hands and knees, take cover under a sturdy table and hold on until the "
                 "shaking stops, away from windows; outside, move clear of buildings, trees and power lines. To "
                 "prepare, strap tall furniture and the water heater to the wall, keep a kit with three days of water "
                 "and food, a flashlight, first-aid supplies and medicines, and agree on a family meeting spot."],
     "ask": ""},
    {"id": "school.earth.tsunami_safety",
     "any": ["tsunami", "tsunamis", "tidal wave", "tidal waves"],
     "also": [["safe", "safety", "stay safe", "what should i do", "what to do", "survive", "warning", "warnings",
               "prepare", "worried", "escape", "signs", "scared", "afraid", "know if", "coming", "how do i know",
               "how can i tell", "what are the signs"]],
     "answers": ["If you're at the coast and feel a strong earthquake, see the sea suddenly pull far back, or hear a "
                 "roar from the ocean, don't wait for an official warning: get to high ground, at least 30 m (100 "
                 "feet) up or 3 km (2 miles) inland, on foot if the roads jam. Follow the evacuation route signs, and "
                 "stay away until officials say it's safe, since the first wave is often not the biggest."],
     "ask": ""},
    {"id": "school.earth.volcano_safety",
     "any": ["volcano", "volcanoes", "volcanos", "eruption", "erupts", "erupting", "lava"],
     "also": [["safe", "safety", "visit", "visiting", "near me", "what should i do", "what to do", "hike", "hiking",
               "tour", "dangerous", "danger", "evacuat*", "ash", "worried", "scared", "live near"]],
     "not": ["what is a volcano", "how do volcanoes form", "how are volcanoes formed", "why do volcanoes",
             "science project", "model", "baking soda", "experiment", "lava lamp", "lava cake"],
     "answers": ["Visiting is usually safe in parks like Hawai'i Volcanoes or Yellowstone if you stay on marked "
                 "trails, obey closures and check the park's alerts, since gases, hot ground and crumbling edges are "
                 "the real dangers. If one erupts near you, follow evacuation orders at once, stay indoors with the "
                 "windows shut if ash is falling, and wear an N95 mask and goggles outside, because ash is sharp, "
                 "tiny rock that hurts your lungs and eyes."],
     "ask": ""},
    # ---- rocks ----
    {"id": "school.earth.identify_rock",
     "any": ["identify a rock", "identify rocks", "identify this rock", "identify my rock", "what kind of rock",
             "what type of rock", "kind of rock it is", "type of rock it is", "what rock is this",
             "identify a stone", "identify a mineral", "identify minerals", "found a rock", "found a stone",
             "found a shiny rock", "found a strange rock", "found a cool rock", "found an interesting rock",
             "found a weird rock", "found an unusual rock", "what kind of stone"],
     "not": ["music", "band", "song", "climbing", "kidney", "gallstone", "garden", "landscap*", "driveway"],
     "answers": ["Look at a few clues: visible crystals or grains, as in granite (an igneous rock); layers or sandy, "
                 "rounded grains, as in sandstone (sedimentary); or bands and sparkly flat flakes, as in schist "
                 "(metamorphic). Then test hardness: if it scratches glass it may be quartz, and a shiny, brassy, "
                 "cube-shaped crystal is usually pyrite, \"fool's gold.\" A rock identifier app, a local rock and "
                 "mineral club or a natural history museum can confirm it."],
     "ask": ""},
    {"id": "school.earth.geode_tell",
     "any": ["geode", "geodes"],
     "not": ["form", "formed", "forms", "made", "how are geodes", "how do geodes"],
     "answers": ["Geodes usually look like plain, roundish rocks with a bumpy, cauliflower-like skin, and they feel "
                 "light for their size because they're hollow inside; a rattle when you shake one can mean loose "
                 "crystals. To open it, put it in a sock and tap it with a hammer, or have a rock shop cut it. Good "
                 "places to hunt in the US are near the Mississippi where Iowa, Illinois and Missouri meet."],
     "ask": ""},
    {"id": "school.earth.geode_form",
     "any": ["geode", "geodes"],
     "also": [["form", "formed", "forms", "made", "how are", "how do", "inside"]],
     "answers": ["Geodes start as hollow bubbles in volcanic rock or holes in limestone. Over thousands to millions "
                 "of years, groundwater full of dissolved minerals seeps in and leaves crystals on the walls, usually "
                 "quartz or purple amethyst, growing inward toward the center."],
     "ask": ""},
    {"id": "school.earth.crystals_form",
     "any": ["crystals", "crystal"],
     "also": [["form", "formed", "forms", "grow", "grows", "made", "how do", "how are"]],
     "not": ["healing", "power", "powers", "spiritual", "chakra*", "meth", "crystal clear", "crystal ball",
             "swarovski", "glass", "glasses", "crystal meth", "screen", "display"],
     "answers": ["Crystals form when atoms or molecules lock together in a repeating pattern, usually as a liquid "
                 "cools or as mineral-rich water evaporates. Underground, magma that cools slowly grows big crystals "
                 "like those in granite, and water seeping through cracks and caves grows quartz and amethyst over "
                 "thousands of years. You can watch it happen by dissolving lots of salt, sugar or alum in hot water "
                 "and leaving it for a few days."],
     "ask": ""},
    {"id": "school.earth.clean_rocks",
     "any": ["clean rocks", "clean my rocks", "clean the rocks", "cleaning rocks", "clean stones", "clean beach rocks",
             "clean shells", "clean seashells", "clean my shells", "polish rocks", "polish stones", "make rocks shiny",
             "rock tumbler", "tumble rocks", "rocks i found", "stones i found", "shells i found"],
     "also": [["clean", "cleaning", "wash", "polish", "shiny", "shine", "tumbler", "tumble"]],
     "not": ["aquarium", "fish tank", "garden", "driveway", "landscap*", "pool", "grill", "buy", "best rock tumbler",
             "best tumbler", "recommend", "where can i get", "cheap"],
     "answers": ["Soak them in warm, soapy water and scrub with an old toothbrush to get the sand and grime off, then "
                 "rinse and let them dry. For stubborn stains, a soak in white vinegar works on hard stones like "
                 "quartz and agate, but skip it for limestone, marble and shells, which it eats away. To make them "
                 "shine, rub on a little mineral oil, or polish them for a few weeks in a rock tumbler."],
     "ask": ""},
    {"id": "school.earth.smooth_pebbles",
     "any": ["smooth stones", "smooth rocks", "stones smooth", "rocks smooth", "pebbles smooth", "smooth pebbles",
             "round stones", "round rocks", "rounded rocks", "rounded stones", "stones so smooth",
             "rocks so smooth", "pebbles so smooth", "stones on the beach so smooth", "rocks on the beach so smooth"],
     "also": [["why", "how", "what makes", "how come"]],
     "answers": ["Waves and river currents roll the stones against each other and the sand for years, chipping off "
                 "corners and grinding them down like sandpaper. Over hundreds or thousands of years this wears them "
                 "into smooth, rounded pebbles, which is why the farther a stone has traveled, the rounder it "
                 "usually is."],
     "ask": ""},
    {"id": "school.earth.rock_collection",
     "any": ["rock collection", "collecting rocks", "collect rocks", "rock collecting", "rockhounding",
             "rock hounding", "start collecting rocks", "mineral collection", "collecting minerals"],
     "also": [["start", "starting", "begin", "get started", "how", "tips", "where", "beginner"]],
     "answers": ["Start with the rocks around you: pick up interesting ones on walks, beaches and riverbeds, and "
                 "label each with where and when you found it. A beginner field guide or an app helps identify them, "
                 "an egg carton or tackle box keeps them sorted, and a magnifying glass and an unglazed tile for "
                 "streak tests make identifying easier. Local rock and mineral clubs run field trips and swaps."],
     "ask": ""},
    # ---- the planet ----
    {"id": "school.earth.age",
     "any": ["how old", "age of", "when did", "when was", "how long ago"],
     "also": [["earth", "our planet", "the planet"]],
     "not": ["moon", "sun", "universe", "human*", "people", "life", "dinosaur*", "oldest", "rock", "rocks",
             "fossil*", "earth day", "mars", "ocean*", "water", "continent*", "species", "animal*", "plant*",
             "trees", "ice age", "civilization*"],
     "answers": ["Earth is about 4.5 billion years old (4.54 billion, give or take about 50 million). Scientists "
                 "worked this out by radiometric dating, measuring how much of certain radioactive elements in the "
                 "oldest rocks and meteorites has decayed, which happens at a steady, known rate. The oldest bits of "
                 "Earth found so far, tiny zircon crystals from Australia, are about 4.4 billion years old."],
     "ask": ""},
    {"id": "school.earth.why_round",
     "any": ["earth round", "earth is round", "planet round", "planets round", "earth a sphere", "earth spherical",
             "planets spherical", "planets are round", "shape of the earth", "earth flat", "earth not flat",
             "earth is not flat", "earth shaped like a ball", "earth a ball"],
     "answers": ["Gravity pulls everything toward the center, and something as massive as a planet gets squeezed "
                 "into the shape where every part of its surface is as close to the center as possible: a sphere. "
                 "Earth isn't perfectly round, though; its spin makes it bulge a little at the equator, about 43 km "
                 "(27 miles) wider there than from pole to pole."],
     "ask": ""},
    {"id": "school.earth.earth_day",
     "any": ["earth day"],
     "also": [["celebrate", "celebrating", "do", "activities", "ideas", "ways", "what can", "how can", "when is",
               "what is"]],
     "answers": ["Earth Day is April 22, and good ways to mark it are joining a park, beach or neighborhood "
                 "cleanup, planting a tree or native flowers, or starting a compost bin. You could also go car-free "
                 "for a day, swap single-use plastics for reusables, or visit a nature center; many cities and "
                 "schools list Earth Day events."],
     "ask": ""},
    {"id": "school.earth.teach_kids_care",
     "any": _GREEN,
     "also": [_KIDS],
     "not": ["as a student", "my school", "our school", "college", "teenager"],
     "answers": ["Make it hands-on: sort the recycling together, plant seeds or a tree and look after it, start a "
                 "compost bin for fruit scraps, and pick up litter on walks. Kids copy habits, so turn off lights and "
                 "taps, carry reusable bottles and bags, and walk or bike short trips together. Picture books like "
                 "The Lorax and a visit to a nature center make the reasons stick."]},
    {"id": "school.earth.student_green",
     "any": _GREEN,
     "also": [["as a student", "at school", "my school", "our school", "student", "students", "teenager", "teen",
               "college", "campus", "class"]],
     "answers": ["Start with daily habits: carry a reusable bottle and lunch box, walk, bike or take the bus to "
                 "school, and switch off lights and devices you aren't using. Then think bigger: start or join an "
                 "environmental club, set up recycling or composting at school, organize a litter cleanup, or ask "
                 "the school to add bike racks and cut single-use plastics. Small actions spread when friends join "
                 "in."]},
    {"id": "school.earth.conserve_resources",
     "any": ["conserve natural resources", "conserve resources", "save natural resources",
             "conserving natural resources", "conserve energy and water", "use fewer resources",
             "conservation at home", "conserve resources at home", "waste fewer resources"],
     "answers": ["At home the big three are energy, water and stuff: switch to LED bulbs, nudge the thermostat down "
                 "in winter and up in summer, and turn devices off at the wall. Take shorter showers, fix drips, and "
                 "run the dishwasher and washing machine only when full. Buy less and buy used, repair what breaks, "
                 "recycle, and compost food scraps."]},
    {"id": "school.earth.save_water",
     "any": ["save water", "saving water", "use less water", "conserve water", "conserving water", "waste less water",
             "reduce water use", "reduce my water use", "cut water use", "cut down on water", "water saving",
             "save water at home", "use less water at home"],
     "not": ["garden", "lawn", "plants", "pool", "car", "bill", "bills", "drought restrictions"],
     "answers": ["Take shorter showers and fit a low-flow showerhead, turn the tap off while brushing your teeth, and "
                 "fix drips and running toilets, which can waste hundreds of liters a day. Run the dishwasher and "
                 "washing machine only when they're full, keep a jug of cold water in the fridge instead of running "
                 "the tap, and catch rainwater or leftover cooking water for your plants."]},
    # ---- pollution and the environment ----
    {"id": "school.env.less_plastic",
     "any": ["use less plastic", "less plastic", "reduce plastic", "reducing plastic", "cut down on plastic",
             "plastic free", "plastic-free", "avoid plastic", "stop using plastic", "single use plastic",
             "single use plastics", "cut back on plastic", "reduce my plastic", "plastic use"],
     "not": ["surgery", "cosmetic", "credit card", "baby bottle"],
     "answers": ["Start with what you use every day: carry a reusable water bottle, coffee cup and shopping bags, "
                 "and keep a set of cutlery in your bag. Buy loose fruit and vegetables, switch to bar soap and "
                 "shampoo, and store food in glass containers or beeswax wraps instead of cling film. Then replace "
                 "one plastic item at a time as each runs out, so the habit sticks without costing much."]},
    {"id": "school.env.bad_air_day",
     "any": ["air quality", "aqi", "air pollution", "wildfire smoke", "smoke outside", "smog", "haze", "smoky"],
     "also": [["go outside", "outside", "outdoors", "exercise", "run", "walk", "safe", "should i", "kids play",
               "bad today", "poor today", "is bad", "is poor"]],
     "not": ["indoor", "in my home", "in my house", "inside", "purifier", "plants", "what causes", "car", "cars",
             "tomorrow", "forecast"],
     "answers": ["Check the AQI on a weather app or AirNow: under 100 is fine for most people, above 100 sensitive "
                 "groups (children, older adults, and anyone with asthma or heart or lung disease) should cut back on "
                 "long or hard activity outside, and above 150 everyone should. On bad days, exercise indoors, keep "
                 "windows closed, run an air purifier or the AC on recirculate, and wear an N95 if you must be out "
                 "for long."],
     "ask": ""},
    {"id": "school.env.batteries",
     "any": ["old batteries", "used batteries", "dead batteries", "dispose of batteries", "dispose of old batteries",
             "recycle batteries", "recycling batteries", "throw away batteries", "throw out batteries",
             "get rid of batteries", "battery recycling", "battery disposal", "get rid of old batteries",
             "dispose of a battery", "batteries in the trash", "batteries in the garbage", "throw batteries"],
     "not": ["car battery", "car batteries", "battery life", "save battery", "drain*", "charge", "charging"],
     "answers": ["Don't put rechargeable or lithium batteries in the trash or recycling bin, since they can start "
                 "fires in garbage trucks. Take them to a battery drop-off, which many hardware and electronics "
                 "stores like Home Depot, Lowe's and Best Buy have by the door, or to your town's household hazardous "
                 "waste day, and tape the ends of lithium and 9-volt batteries first. Plain AA and AAA alkalines can go "
                 "in the trash in most US areas, but recycling is still better."],
     "ask": ""},
    {"id": "school.env.light_pollution",
     "any": ["light pollution"],
     # effects only: the cause and the fixes have their own entry
     "also": [["affect", "affects", "effect", "effects", "stars", "harm", "harmful", "bad for", "why is"]],
     "not": ["what is light pollution", "cause", "causes", "caused", "reduce", "stop", "prevent", "fix"],
     "answers": ["Light pollution is the glow from streetlights, buildings and signs scattering in the air, and it "
                 "drowns out fainter stars: from a big city you may see a few dozen, while a truly dark sky shows "
                 "thousands and the Milky Way. It also confuses migrating birds, baby sea turtles and insects. "
                 "Shielded, downward-pointing, warm-colored lights help, and dark-sky parks keep the night natural."],
     "ask": ""},
    {"id": "school.env.tap_water",
     "any": ["tap water"],
     "also": [["safe", "drink", "drinking", "okay to drink", "ok to drink", "bad for you", "healthy", "clean",
               "better than bottled"]],
     "not": ["travel", "abroad", "mexico", "india", "country", "countries", "trip", "europe", "asia", "dog", "cat",
             "formula", "plants", "fish", "aquarium", "neti", "boil water notice", "brown", "cloudy", "smells",
             "tastes"],
     "answers": ["In the US, Canada, the UK, most of Europe and Australia, tap water is treated and tested and safe "
                 "to drink, held to standards as strict as bottled water's. Your water utility posts a yearly "
                 "quality report online; older homes with lead pipes, and private wells, are worth testing. A carbon "
                 "filter pitcher improves the taste and cuts chlorine and some lead."],
     "ask": ""},
    {"id": "school.env.bags",
     "any": ["paper or plastic", "paper bags or plastic", "plastic bags or paper", "paper vs plastic",
             "paper versus plastic", "paper bags better", "plastic bags better", "reusable bags better",
             "tote bags better", "paper or plastic bags", "plastic or paper bags"],
     "answers": ["Neither is great: a paper bag takes more energy and water to make, so it needs reusing three or "
                 "four times to match a plastic bag's footprint, while plastic bags last for centuries as litter and "
                 "harm wildlife. The best choice is a reusable bag you use again and again; a cotton tote only pays "
                 "off after dozens of uses, so keep it in your bag or car."],
     "ask": ""},
    {"id": "school.env.sustainable_living",
     "any": ["more sustainable", "sustainable lifestyle", "live sustainably", "living sustainably",
             "live more sustainably", "greener lifestyle", "live greener", "eco-friendly lifestyle",
             "eco friendly lifestyle", "reduce my impact", "lower my impact", "my environmental impact",
             "smaller footprint", "my footprint"],
     "not": ["fashion", "clothes", "wardrobe", "business", "company", "home", "house", "garden", "kitchen",
             "travel", "carbon footprint", "school", "student*", "wedding", "party"],
     "answers": ["Start with the biggest wins: drive and fly less (walk, bike, take transit or share rides), eat less "
                 "beef and waste less food, and use less energy at home with LED bulbs and a lower thermostat. Then "
                 "buy less and buy used, repair what breaks, and carry reusables like a bottle, cup and bags. Two or "
                 "three changes you'll stick with beat trying everything at once."]},
    {"id": "school.env.green_travel",
     "any": ["eco-friendly way to travel", "eco friendly way to travel", "greenest way to travel",
             "most sustainable way to travel", "environmentally friendly way to travel", "eco-friendly travel",
             "eco friendly travel", "sustainable travel", "low carbon travel", "travel sustainably",
             "travel more sustainably", "greener way to travel", "travel greener", "eco-friendly way to get"],
     "answers": ["On land, trains and coaches are the greenest, often a fifth or less of the emissions of flying or "
                 "driving alone, with a full, shared car next. Flying is the most carbon-heavy per trip, so take "
                 "fewer, longer trips, fly nonstop and in economy, and pack light. Walking, biking and public "
                 "transport at your destination round it out."]},
    # ---- energy at home ----
    {"id": "school.energy.unplug_chargers",
     "any": ["unplug my chargers", "unplug chargers", "unplug my charger", "unplug the charger", "unplug devices",
             "unplug appliances", "unplug things", "leave chargers plugged in", "leave my charger plugged in",
             "chargers plugged in", "charger plugged in", "phantom power", "vampire power", "standby power",
             "phantom load"],
     "answers": ["A charger with nothing attached draws very little, usually under half a watt, which costs less than "
                 "a dollar a year, so it isn't worth worrying about. The bigger standby users are TVs, game consoles, "
                 "cable boxes and computers, so plug those into a power strip you switch off at night. Unplugging "
                 "does lower a small fire risk with cheap or damaged chargers."],
     "ask": ""},
    {"id": "school.energy.led",
     "any": ["led lights", "led bulbs", "led light bulbs", "led lighting", "switch to led", "switching to led",
             "leds", "led bulb"],
     "also": [["save", "saving", "worth it", "cheaper", "money", "energy", "electricity", "bill", "efficient"]],
     "answers": ["Yes: an LED uses about 75 to 85% less electricity than an old incandescent bulb for the same light "
                 "and lasts about 25 times longer, so a bulb costing a few dollars saves far more than it costs over "
                 "its life. Swap the lights you use most first, like the kitchen, living room and porch, and pick "
                 "\"warm white\" (2700K) for a cozy look."],
     "ask": ""},
    {"id": "school.energy.biggest_users",
     "any": ["uses the most electricity", "use the most electricity", "uses the most energy", "use the most energy",
             "biggest energy users", "most energy in my home", "most electricity in my home", "most power in my house",
             "uses the most power", "use the most power", "biggest energy hog", "biggest electricity hog",
             "most electricity in my house", "most energy in my house"],
     "answers": ["Heating and cooling are by far the biggest, often 40 to 50% of a home's energy, followed by the "
                 "water heater, then the clothes dryer, fridge, oven and dishwasher, with lighting and electronics "
                 "smaller. So the thermostat, sealing drafts, washing clothes in cold water and air-drying them save "
                 "the most. A plug-in watt meter or your utility's usage chart shows what's using power in your "
                 "home."],
     "ask": ""},
    {"id": "school.energy.thermostat_setback",
     "any": ["leave the heat on", "leave the heating on", "leave my heat on", "leave the heater on",
             "keep the heat on all day", "keep the heating on", "turn the heat off", "turn off the heat",
             "turn down the heat", "turn off the heating", "heat on all day", "heating on all day", "heating on low",
             "heat on low", "ac on all day", "leave the ac on", "leave the air conditioning on",
             "air conditioning on all day"],
     "also": [["cheaper", "save", "saving", "more efficient", "cost", "money", "better", "should i", "when i leave",
               "when i am out"]],
     "answers": ["No, it's almost always cheaper to turn it down when you're out or asleep: a warm house loses heat "
                 "faster, so keeping it warm all day burns more fuel than reheating it later. Setting the thermostat "
                 "back 7 to 10 °F (4 to 6 °C) for eight hours a day saves up to about 10% a year, and a programmable "
                 "or smart thermostat can warm the house just before you get home. The same goes for air "
                 "conditioning in summer."],
     "ask": ""},
    {"id": "school.energy.drying_clothes",
     "any": ["dry clothes", "drying clothes", "dry laundry", "drying laundry", "dryer", "tumble dryer"],
     "also": [["energy efficient", "energy-efficient", "efficient", "save energy", "cheapest", "cheaper",
               "save money", "electricity", "energy", "greenest", "eco-friendly"]],
     "answers": ["Air-drying on a line or rack is the cheapest and greenest, and it's gentler on clothes. With a dryer, "
                 "spin the clothes at the highest speed first so they go in damp rather than wet, clean the lint "
                 "filter every load, dry full loads back to back while the drum is warm, and use the moisture-sensor "
                 "setting instead of a timer. A heat-pump dryer uses about half the energy of a standard one."],
     "ask": ""},
    {"id": "school.energy.wind_turbines",
     "any": ["wind turbine", "wind turbines", "wind farm", "wind farms", "windmills make electricity",
             "wind power", "wind energy"],
     "also": [["how", "work", "works", "make electricity", "generate", "produce", "turn wind"]],
     "not": ["pros and cons", "advantages", "disadvantages", "birds", "cost", "noise"],
     "answers": ["Wind pushes on the long blades, which are shaped like airplane wings so the moving air creates "
                 "lift and spins them. The rotor turns a shaft, usually through a gearbox that speeds it up, into a "
                 "generator, where magnets spinning past coils of wire make electricity that cables carry down the "
                 "tower to the grid. One large modern turbine can power more than a thousand homes when the wind "
                 "blows."],
     "ask": ""},
]
