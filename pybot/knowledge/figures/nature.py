"""Mountains, ranges, canyons, parks, deserts, waterfalls, lakes, seas, oceans, reefs and islands
(format: pybot/knowledge/figures/__init__.py). Rivers live in pybot/knowledge/geography/rivers.py."""

_MOUNTAIN = ["mountain", "peak", "summit", "mount"]
_VOLCANO = ["mountain", "peak", "volcano", "summit"]

FIGURES = [
    # Mountains
    {"name": "Mount Everest", "names": ["everest", "mount everest", "mt everest", "chomolungma", "sagarmatha"],
     "nouns": _MOUNTAIN,
     "tall": "Mount Everest is 8,849 m (29,032 ft) tall, the highest point on Earth, by the 2020 China-Nepal "
             "survey. Its summit is nearly as high as jets cruise.",
     "old": "Everest's summit rocks formed on an ancient sea floor some 450 million years ago, and the mountain "
            "was pushed up as India crashed into Asia starting about 50 million years ago; it still rises a few "
            "millimeters a year.",
     "climb": "Climbing Everest usually takes about two months, mostly spent acclimatizing between camps; the "
              "final push from the top camp to the summit takes about 8 to 12 hours, often starting around "
              "midnight.",
     "cost": "A guided Everest climb usually costs about $45,000 to $100,000 or more, including Nepal's climbing "
             "permit, which rose to $15,000 in 2025, plus oxygen, gear and Sherpa support.",
     "first": "Edmund Hillary and Tenzing Norgay were the first to reach Everest's summit, on May 29, 1953.",
     "died": "More than 300 people have died on Everest since the first expeditions in the 1920s, many in the "
             "death zone above 8,000 m, where the air holds a third of the oxygen at sea level.",
     "n:climber": "Everest has been summited more than 11,000 times, by about 7,000 different people, and a "
                  "good spring season now sees several hundred summits.",
     "cold": "Everest's summit averages about -36 C (-33 F) in January and about -19 C (-2 F) in July, and the "
             "winds can top 160 km/h (100 mph)."},
    {"name": "K2", "names": ["k2", "mount godwin austen"], "nouns": _MOUNTAIN,
     "tall": "K2 is 8,611 m (28,251 ft) tall, the second-highest mountain on Earth, on the border of Pakistan "
             "and China.",
     "first": "Italians Lino Lacedelli and Achille Compagnoni first climbed K2 in 1954, and a Nepali team made "
              "the first winter ascent in January 2021."},
    {"name": "Mount Kilimanjaro", "names": ["kilimanjaro", "mount kilimanjaro", "mt kilimanjaro"],
     "nouns": _VOLCANO,
     "tall": "Mount Kilimanjaro is 5,895 m (19,341 ft) tall at Uhuru Peak, the highest mountain in Africa and "
             "the tallest free-standing mountain in the world.",
     "climb": "Climbing Kilimanjaro usually takes 6 to 8 days round trip, depending on the route; the longer "
              "routes give your body time to acclimatize and raise the odds of reaching the top."},
    {"name": "Mont Blanc", "names": ["mont blanc", "mount blanc", "monte bianco"], "nouns": _MOUNTAIN,
     "tall": "Mont Blanc is about 4,806 m (15,768 ft) tall, the highest mountain in the Alps and western Europe; "
             "its exact height shifts a meter or two with its ice cap.",
     "climb": "Most climbers take two days to climb Mont Blanc by the Gouter route, sleeping in a mountain hut, "
              "after a few days of acclimatizing.",
     "first": "Jacques Balmat and Michel-Gabriel Paccard first climbed Mont Blanc in 1786, the start of modern "
              "mountaineering."},
    {"name": "the Matterhorn", "names": ["matterhorn"], "nouns": _MOUNTAIN,
     "tall": "The Matterhorn is 4,478 m (14,692 ft) tall, on the border of Switzerland and Italy above Zermatt.",
     "first": "Edward Whymper's party first climbed the Matterhorn on July 14, 1865, and four of the seven died "
              "on the way down."},
    {"name": "Mount Olympus", "names": ["mount olympus", "mt olympus"], "nouns": _MOUNTAIN,
     "tall": "Mount Olympus is 2,918 m (9,573 ft) tall at its Mytikas peak, the highest mountain in Greece.",
     "climb": "Most hikers take two days to climb Mount Olympus from Prionia, staying overnight at the Refuge A "
              "hut before the summit."},
    {"name": "Mount Vesuvius", "names": ["vesuvius", "mount vesuvius", "mt vesuvius"], "nouns": _VOLCANO,
     "tall": "Mount Vesuvius is about 1,281 m (4,203 ft) tall, rising over the Bay of Naples.",
     "old": "Vesuvius is one of the youngest volcanoes in Europe, built over the last 25,000 years or so; it "
            "buried Pompeii in AD 79 and last erupted in 1944."},
    {"name": "Mount Etna", "names": ["etna", "mount etna", "mt etna"], "nouns": _VOLCANO,
     "tall": "Mount Etna is about 3,300 to 3,400 m (around 11,000 ft) tall, but its height changes with each "
             "eruption; it's the tallest active volcano in Europe."},
    {"name": "Mount Fuji", "names": ["mount fuji", "mt fuji", "fujisan", "fuji san"], "nouns": _VOLCANO,
     "tall": "Mount Fuji is 3,776 m (12,388 ft) tall, Japan's highest mountain.",
     "climb": "Climbing Mount Fuji takes about 5 to 7 hours up and 3 to 4 hours down from the 5th Station; the "
              "official season runs from early July to early September.",
     "old": "Mount Fuji's present cone is about 10,000 years old, built on top of older volcanoes, and it last "
            "erupted in 1707."},
    {"name": "Denali", "names": ["denali", "mount mckinley", "mt mckinley"], "nouns": _MOUNTAIN,
     "tall": "Denali is 6,190 m (20,310 ft) tall, the highest peak in North America, and it rises about 5,500 m "
             "(18,000 ft) from its base, more than Everest does from its own.",
     "climb": "Climbing Denali usually takes 17 to 21 days on the West Buttress route, hauling your own gear on "
              "sleds."},
    {"name": "Aconcagua", "names": ["aconcagua"], "nouns": _MOUNTAIN,
     "tall": "Aconcagua is 6,961 m (22,838 ft) tall, the highest mountain outside Asia, in the Andes of "
             "Argentina.",
     "climb": "Climbing Aconcagua usually takes about 18 to 20 days, much of it spent acclimatizing."},
    {"name": "Mount St. Helens", "names": ["mount st helens", "mt st helens", "st helens", "mount saint helens"],
     "nouns": _VOLCANO,
     "tall": "Mount St. Helens is 2,549 m (8,363 ft) tall today; its 1980 eruption blew about 400 m (1,300 ft) "
             "off the top."},
    {"name": "Table Mountain", "names": ["table mountain"], "nouns": _MOUNTAIN,
     "tall": "Table Mountain is 1,085 m (3,560 ft) tall at its highest point, Maclear's Beacon, and its flat top "
             "is about 3 km (2 miles) across.",
     "old": "Table Mountain's sandstone is about 450 million years old, resting on even older granite, so it's "
            "several times older than the Himalayas.",
     "climb": "Hiking up Table Mountain by Platteklip Gorge takes about 2 to 3 hours, or the cable car gets you "
              "to the top in about 5 minutes."},
    {"name": "Uluru", "names": ["uluru", "ayers rock"], "nouns": ["rock", "monolith"],
     "tall": "Uluru rises 348 m (1,142 ft) above the plain and is about 9.4 km (5.8 miles) around its base.",
     "climb": "The walk around Uluru's base is about 10.6 km (6.6 miles) and takes 3 to 4 hours; climbing it has "
              "been banned since 2019 at the request of its Anangu owners.",
     "old": "Uluru's sandstone began forming about 550 million years ago from sand washed off ancient "
            "mountains."},
    # Ranges
    {"name": "the Himalayas", "names": ["himalayas", "himalaya", "himalayan mountains"],
     "nouns": ["mountains", "range"], "plural": True,
     "long": "The Himalayas stretch about 2,400 km (1,500 miles) across Pakistan, India, Nepal, Bhutan and "
             "China, and ten of the world's fourteen peaks over 8,000 m are in the range.",
     "tall": "The highest Himalayan peak is Mount Everest, 8,849 m (29,032 ft), and ten of the world's fourteen "
             "8,000-meter peaks are in the range.",
     "old": "The Himalayas began rising about 50 million years ago, when India collided with Asia, and they're "
            "still growing a few millimeters a year."},
    {"name": "the Alps", "names": ["alps", "the alps", "swiss alps", "french alps"], "nouns": ["mountains", "range"],
     "plural": True,
     "long": "The Alps arc about 1,200 km (750 miles) across eight countries, from France to Slovenia.",
     "tall": "The highest peak in the Alps is Mont Blanc, about 4,806 m (15,768 ft), and there are 82 official "
             "summits over 4,000 m.",
     "old": "The Alps began forming around 65 million years ago as Africa pushed into Europe, and they're still "
            "rising slowly."},
    {"name": "the Andes", "names": ["andes", "andes mountains"], "nouns": ["mountains", "range"], "plural": True,
     "long": "The Andes run about 7,000 km (4,300 miles) along western South America through seven countries, "
             "the longest mountain range on land.",
     "tall": "The highest peak in the Andes is Aconcagua, 6,961 m (22,838 ft), the tallest mountain outside "
             "Asia."},
    {"name": "the Rocky Mountains", "names": ["rocky mountains", "rockies"], "nouns": ["mountains", "range"],
     "plural": True,
     "long": "The Rocky Mountains stretch about 4,800 km (3,000 miles) from British Columbia in Canada to New "
             "Mexico.",
     "tall": "The highest peak in the Rockies is Mount Elbert in Colorado, 4,401 m (14,440 ft).",
     "old": "The Rockies rose mostly between about 80 and 55 million years ago, so they're far younger than the "
            "Appalachians."},
    {"name": "the Appalachian Mountains", "names": ["appalachian mountains", "appalachians"],
     "nouns": ["mountains", "range"], "plural": True,
     "old": "The Appalachians began forming about 480 million years ago and may once have been as tall as the "
            "Alps before erosion wore them down.",
     "tall": "The highest peak in the Appalachians is Mount Mitchell in North Carolina, 2,037 m (6,684 ft).",
     "long": "The Appalachians run from Alabama up into eastern Canada, and the Appalachian Trail along them is "
             "about 3,500 km (2,200 miles) from Georgia to Maine."},
    {"name": "the Ural Mountains", "names": ["ural mountains", "urals"], "nouns": ["mountains", "range"],
     "plural": True,
     "long": "The Ural Mountains run about 2,500 km (1,550 miles) north to south through western Russia, the "
             "traditional border between Europe and Asia.",
     "old": "The Urals formed about 250 to 300 million years ago, among the oldest mountains still standing.",
     "tall": "The highest peak in the Urals is Mount Narodnaya, 1,895 m (6,217 ft)."},
    # Canyons and parks
    {"name": "the Grand Canyon", "names": ["grand canyon"], "nouns": ["canyon"],
     "deep": "The Grand Canyon is up to about 1.8 km (6,000 ft) deep, about 446 km (277 miles) long and up to "
             "29 km (18 miles) wide.",
     "big": "The Grand Canyon is about 446 km (277 miles) long, up to 29 km (18 miles) wide and about 1.8 km "
            "(6,000 ft) deep.",
     "long": "The Grand Canyon is about 446 km (277 miles) long, following the Colorado River across northern "
             "Arizona.",
     "wide": "The Grand Canyon is up to 29 km (18 miles) wide; at the main viewpoints the rims are about 16 km "
             "(10 miles) apart.",
     "old": "The Colorado River carved the Grand Canyon over about 5 to 6 million years, but the rocks at the "
            "bottom are nearly 2 billion years old.",
     "visitors": "The Grand Canyon gets about 4.5 to 5 million visitors a year, most of them at the South Rim.",
     "climb": "Hiking from the South Rim down to the river and back takes most people two days; rangers warn "
              "against trying it in one day, especially in summer."},
    {"name": "Yellowstone", "names": ["yellowstone", "yellowstone national park", "yellowstone park"],
     "nouns": ["park"],
     "big": "Yellowstone covers about 8,991 square km (3,472 square miles), bigger than Rhode Island and "
            "Delaware combined, mostly in Wyoming.",
     "old": "Yellowstone became the world's first national park on March 1, 1872, so it's over 150 years old.",
     "n:geyser": "Yellowstone has about 500 active geysers, roughly half of all the geysers on Earth, among more "
                 "than 10,000 hot springs, mud pots and other thermal features.",
     "visitors": "Yellowstone gets about 4 to 5 million visitors a year, most of them between June and "
                 "August."},
    {"name": "Yosemite", "names": ["yosemite", "yosemite national park", "yosemite park"], "nouns": ["park"],
     "big": "Yosemite National Park covers about 3,000 square km (1,169 square miles), about the size of Rhode "
            "Island.",
     "old": "Yosemite was first protected in 1864, when Abraham Lincoln signed the Yosemite Grant, and became a "
            "national park in 1890.",
     "tall": "El Capitan rises about 900 m (3,000 ft) above Yosemite Valley, and Yosemite Falls drops 739 m "
             "(2,425 ft), one of the tallest waterfalls in North America.",
     "visitors": "Yosemite gets about 4 million visitors a year, most of them in summer."},
    {"name": "Death Valley", "names": ["death valley", "death valley national park"], "nouns": ["valley", "park"],
     "hot": "Death Valley holds the record for the hottest air temperature ever measured, 56.7 C (134 F) in July "
            "1913, and summer days often pass 49 C (120 F).",
     "low": "Badwater Basin in Death Valley is 86 m (282 ft) below sea level, the lowest point in North America.",
     "big": "Death Valley is the largest national park in the lower 48 states, about 13,650 square km (5,270 "
            "square miles)."},
    # Deserts and poles
    {"name": "the Sahara", "names": ["sahara", "sahara desert"], "nouns": ["desert"],
     "big": "The Sahara covers about 9.2 million square km (3.6 million square miles), nearly the size of the "
            "United States or China, across 11 countries.",
     "hot": "Summer days in the Sahara often reach 40 to 45 C (104 to 113 F) or more, but nights can drop close "
            "to freezing, because the dry air and sand lose heat fast.",
     "old": "The Sahara has been a desert on and off for millions of years, but as recently as 6,000 to 11,000 "
            "years ago it was a green savanna with lakes, hippos and giraffes."},
    {"name": "the Gobi Desert", "names": ["gobi", "gobi desert"], "nouns": ["desert"],
     "big": "The Gobi Desert covers about 1.3 million square km (500,000 square miles) across Mongolia and "
            "northern China, the largest desert in Asia.",
     "cold": "The Gobi is a cold desert: winter nights can drop to -40 C (-40 F), while summer days can top "
             "40 C (104 F).",
     "hot": "The Gobi swings from summer days above 40 C (104 F) to winter nights near -40 C (-40 F)."},
    {"name": "the Kalahari Desert", "names": ["kalahari", "kalahari desert"], "nouns": ["desert"],
     "big": "The Kalahari covers about 900,000 square km (350,000 square miles) across Botswana, Namibia and "
            "South Africa."},
    {"name": "the Atacama Desert", "names": ["atacama", "atacama desert"], "nouns": ["desert"],
     "big": "The Atacama Desert covers about 105,000 square km (41,000 square miles) along Chile's Pacific "
            "coast, and some spots there get less than 1 mm of rain a year."},
    {"name": "Antarctica", "names": ["antarctica"], "nouns": ["continent"],
     "big": "Antarctica covers about 14 million square km (5.4 million square miles), about one and a half times "
            "the size of the United States, and almost all of it is under ice.",
     "cold": "Antarctica is the coldest place on Earth: Vostok Station recorded -89.2 C (-128.6 F) in 1983, and "
             "even the coast stays below freezing most of the year.",
     "deep": "Antarctica's ice sheet averages about 1.9 km (1.2 miles) thick and reaches about 4.8 km (3 miles) "
             "in places, holding around 70% of the world's fresh water.",
     "pop": "Nobody lives in Antarctica for good: about 1,000 scientists and staff stay through the winter, and "
            "around 4,000 to 5,000 in summer, at research stations."},
    # Waterfalls
    {"name": "Niagara Falls", "names": ["niagara falls", "niagara", "horseshoe falls"],
     "nouns": ["falls", "waterfall", "waterfalls"], "plural": True,
     "tall": "Niagara's Horseshoe Falls drops about 51 m (167 ft), and the American Falls about 21 to 30 m (70 "
             "to 100 ft) onto the rocks below; Niagara is famous for its width and power more than its height.",
     "wide": "Horseshoe Falls is about 670 m (2,200 ft) wide, and with the American and Bridal Veil Falls the "
             "whole of Niagara spans about a kilometer.",
     "old": "Niagara Falls formed about 12,000 years ago, as glaciers melted at the end of the last ice age, and "
            "the falls have worn their way about 11 km (7 miles) upstream since.",
     "flow": "During summer days, about 2,800 cubic meters (100,000 cubic feet) of water go over Niagara Falls "
             "every second; at night more is diverted to power plants."},
    {"name": "Victoria Falls", "names": ["victoria falls", "mosi oa tunya"], "nouns": ["falls", "waterfall"],
     "plural": True,
     "tall": "Victoria Falls is about 108 m (355 ft) tall and 1,708 m (5,604 ft) wide, the largest single sheet "
             "of falling water in the world.",
     "wide": "Victoria Falls is about 1,708 m (5,604 ft) wide and 108 m (355 ft) tall, on the Zambezi River "
             "between Zambia and Zimbabwe."},
    {"name": "Angel Falls", "names": ["angel falls", "salto angel"], "nouns": ["falls", "waterfall"],
     "plural": True,
     "tall": "Angel Falls in Venezuela is the tallest waterfall in the world, 979 m (3,212 ft) high, with an "
             "unbroken drop of 807 m (2,648 ft)."},
    {"name": "Iguazu Falls", "names": ["iguazu falls", "iguacu falls", "iguassu falls", "iguazu"],
     "nouns": ["falls", "waterfalls"], "plural": True,
     "tall": "Iguazu Falls is a chain of about 275 waterfalls along 2.7 km (1.7 miles) of the Iguazu River, up "
             "to about 80 m (262 ft) tall at the Devil's Throat.",
     "wide": "Iguazu Falls stretches about 2.7 km (1.7 miles) along the Argentina-Brazil border, a chain of about "
             "275 separate waterfalls.",
     "n:fall": "Iguazu Falls is made up of about 275 separate waterfalls, depending on the water level."},
    # Lakes and seas
    {"name": "the Great Lakes", "names": ["great lakes"], "nouns": ["lakes"], "plural": True,
     "big": "The five Great Lakes cover about 244,000 square km (94,000 square miles) and hold about a fifth of "
            "the world's fresh surface water.",
     "deep": "Lake Superior, the deepest Great Lake, reaches 406 m (1,333 ft); Lake Erie, the shallowest, is "
             "only about 64 m (210 ft) at its deepest.",
     "old": "The Great Lakes formed at the end of the last ice age, about 10,000 to 14,000 years ago, when "
            "melting glaciers filled the basins they had carved.",
     "n:lake": "There are five Great Lakes: Superior, Michigan, Huron, Erie and Ontario."},
    {"name": "Lake Superior", "names": ["lake superior"], "nouns": ["lake"],
     "big": "Lake Superior covers about 82,100 square km (31,700 square miles), the largest freshwater lake in "
            "the world by area.",
     "deep": "Lake Superior is about 406 m (1,333 ft) deep at its deepest, the deepest of the Great Lakes."},
    {"name": "Lake Victoria", "names": ["lake victoria"], "nouns": ["lake"],
     "big": "Lake Victoria covers about 68,800 square km (26,600 square miles), the largest lake in Africa and "
            "the largest tropical lake in the world.",
     "deep": "Lake Victoria is shallow for its size: about 80 m (270 ft) at its deepest and about 40 m (130 ft) "
             "on average.",
     "old": "Lake Victoria formed about 400,000 years ago, and it has dried out completely at least three times "
            "since, most recently about 15,000 years ago."},
    {"name": "Lake Baikal", "names": ["lake baikal", "baikal"], "nouns": ["lake"],
     "deep": "Lake Baikal is 1,642 m (5,387 ft) deep, the deepest lake in the world, and it holds about a fifth "
             "of all the unfrozen fresh water on Earth's surface.",
     "old": "Lake Baikal is about 25 to 30 million years old, the oldest lake in the world.",
     "long": "Lake Baikal is about 636 km (395 miles) long and up to 79 km (49 miles) wide.",
     "big": "Lake Baikal covers about 31,500 square km (12,200 square miles), about the size of Belgium, but it "
            "holds more water than all of North America's Great Lakes combined."},
    {"name": "Lake Titicaca", "names": ["lake titicaca", "titicaca"], "nouns": ["lake"],
     "tall": "Lake Titicaca sits about 3,812 m (12,507 ft) above sea level on the Peru-Bolivia border, the "
             "highest lake that large boats sail on.",
     "big": "Lake Titicaca covers about 8,370 square km (3,230 square miles), the largest lake in South America.",
     "deep": "Lake Titicaca is up to about 280 m (920 ft) deep."},
    {"name": "Loch Ness", "names": ["loch ness"], "nouns": ["loch", "lake"],
     "deep": "Loch Ness is up to about 230 m (755 ft) deep, and it holds more fresh water than all the lakes in "
             "England and Wales combined.",
     "long": "Loch Ness is about 37 km (23 miles) long and only about 1.5 km (1 mile) wide.",
     "old": "Loch Ness formed about 10,000 years ago, when glaciers melted at the end of the last ice age, in a "
            "valley along an ancient fault line."},
    {"name": "the Dead Sea", "names": ["dead sea"], "nouns": ["sea", "lake"],
     "low": "The Dead Sea's shore is about 430 m (1,410 ft) below sea level, the lowest land on Earth, and the "
            "water drops about 1 m (3 ft) a year.",
     "deep": "The Dead Sea is about 300 m (980 ft) deep at its deepest point, and its shore sits about 430 m "
             "below sea level.",
     "salty": "The Dead Sea is about 34% salt, nearly ten times saltier than the ocean, so you float without "
              "trying.",
     "big": "The Dead Sea is about 50 km (31 miles) long and 15 km (9 miles) wide, and it shrinks every year."},
    {"name": "the Caspian Sea", "names": ["caspian sea", "caspian"], "nouns": ["sea", "lake"],
     "big": "The Caspian Sea covers about 371,000 square km (143,000 square miles), the largest lake in the "
            "world, bordered by Russia, Kazakhstan, Turkmenistan, Iran and Azerbaijan.",
     "deep": "The Caspian Sea is about 1,025 m (3,363 ft) deep in the south, but its northern part is only about "
             "5 m (16 ft) deep.",
     "salty": "The Caspian Sea is about a third as salty as the ocean, around 1.2% salt."},
    {"name": "the Mediterranean Sea", "names": ["mediterranean sea"], "nouns": ["sea"],
     "big": "The Mediterranean Sea covers about 2.5 million square km (970,000 square miles), with more than 20 "
            "countries on its shores.",
     "deep": "The Mediterranean averages about 1,500 m (4,900 ft) deep, and its deepest point, the Calypso Deep "
             "off Greece, is about 5,267 m (17,280 ft).",
     "old": "The Mediterranean nearly dried up about 6 million years ago and refilled about 5.3 million years "
            "ago, when the Atlantic broke through at Gibraltar."},
    {"name": "the Red Sea", "names": ["red sea"], "nouns": ["sea"],
     "deep": "The Red Sea reaches about 3,040 m (9,970 ft) at its deepest, and averages about 490 m (1,600 ft).",
     "long": "The Red Sea is about 2,250 km (1,400 miles) long and up to 355 km (220 miles) wide.",
     "salty": "The Red Sea is one of the saltiest seas, about 4% salt, because the hot sun evaporates so much "
              "water and few rivers feed it."},
    # Oceans and trenches
    {"name": "the Pacific Ocean", "names": ["pacific", "pacific ocean"], "nouns": ["ocean"],
     "big": "The Pacific Ocean covers about 165 million square km (63.8 million square miles), more than all the "
            "land on Earth put together.",
     "deep": "The Pacific averages about 4,000 m (13,000 ft) deep, and its deepest point, the Challenger Deep in "
             "the Mariana Trench, is about 10,935 m (35,876 ft).",
     "wide": "At its widest, between Indonesia and Colombia, the Pacific is about 19,800 km (12,300 miles) "
             "across, nearly halfway around the world."},
    {"name": "the Atlantic Ocean", "names": ["atlantic", "atlantic ocean"], "nouns": ["ocean"],
     "big": "The Atlantic Ocean covers about 106 million square km (41 million square miles), about a fifth of "
            "Earth's surface, the second-largest ocean.",
     "deep": "The Atlantic averages about 3,600 m (11,800 ft) deep, and its deepest point, in the Puerto Rico "
             "Trench, is about 8,400 m (27,500 ft).",
     "wide": "The Atlantic is about 2,800 km (1,700 miles) across at its narrowest, between Brazil and West "
             "Africa, and New York to London over it is about 5,600 km (3,500 miles).",
     "old": "The Atlantic began opening about 180 million years ago as the supercontinent Pangaea split apart, "
            "and it's still widening by a few centimeters a year."},
    {"name": "the Indian Ocean", "names": ["indian ocean"], "nouns": ["ocean"],
     "big": "The Indian Ocean covers about 70 million square km (27 million square miles), the third-largest "
            "ocean.",
     "deep": "The Indian Ocean averages about 3,700 m (12,100 ft) deep, and its deepest point, in the Java "
             "Trench, is about 7,200 m (23,600 ft).",
     "hot": "The Indian Ocean is the warmest ocean, with surface water often above 28 C (82 F) in the tropics."},
    {"name": "the Southern Ocean", "names": ["southern ocean", "antarctic ocean"], "nouns": ["ocean"],
     "big": "The Southern Ocean around Antarctica covers about 20 million square km (7.8 million square miles).",
     "deep": "The Southern Ocean is about 4,000 to 5,000 m deep over most of its area, and its deepest point, in "
             "the South Sandwich Trench, is about 7,400 m (24,400 ft)."},
    {"name": "the Arctic Ocean", "names": ["arctic ocean"], "nouns": ["ocean"],
     "big": "The Arctic Ocean is the smallest ocean, about 14 million square km (5.4 million square miles), much "
            "of it covered by sea ice.",
     "deep": "The Arctic is the shallowest ocean, averaging about 1,200 m (3,900 ft) deep, and its deepest point, "
             "the Molloy Deep, is about 5,550 m (18,200 ft)."},
    {"name": "the Mariana Trench", "names": ["mariana trench", "marianas trench", "challenger deep"],
     "nouns": ["trench"],
     "deep": "The Mariana Trench reaches about 10,935 m (35,876 ft) at the Challenger Deep, so Mount Everest "
             "could sit inside with about 2 km (over a mile) of water above its peak.",
     "long": "The Mariana Trench is about 2,550 km (1,580 miles) long, a crescent in the western Pacific east of "
             "the Mariana Islands.",
     "first": "Jacques Piccard and Don Walsh first reached the bottom of the Mariana Trench in 1960 in the "
              "bathyscaphe Trieste, and James Cameron made the first solo dive in 2012."},
    # Reefs, forests and plains
    {"name": "the Great Barrier Reef", "names": ["great barrier reef", "barrier reef"], "nouns": ["reef"],
     "big": "The Great Barrier Reef stretches about 2,300 km (1,400 miles) along Queensland and covers about "
            "344,000 square km (133,000 square miles), with nearly 3,000 separate reefs and 900 islands.",
     "long": "The Great Barrier Reef stretches about 2,300 km (1,400 miles) along the coast of Queensland, the "
             "largest structure built by living things.",
     "old": "Corals have built reefs there for about 500,000 years, but today's living reef began growing on "
            "older ones about 20,000 years ago, after the last ice age."},
    {"name": "the Amazon rainforest", "names": ["amazon rainforest", "amazon rain forest", "amazon jungle",
                                                "amazon forest"], "nouns": ["rainforest", "forest", "jungle"],
     "big": "The Amazon rainforest covers about 5.5 million square km (2.1 million square miles) across nine "
            "countries, about 60% of it in Brazil, the largest tropical rainforest on Earth.",
     "old": "The Amazon rainforest is at least 55 million years old.",
     "n:tree": "The Amazon has around 390 billion trees of about 16,000 different species."},
    {"name": "the Serengeti", "names": ["serengeti", "serengeti national park"], "nouns": ["park", "plains"],
     "big": "The Serengeti ecosystem covers about 30,000 square km (12,000 square miles), and Serengeti National "
            "Park alone about 14,750 square km (5,700 square miles).",
     "n:animal": "About 1.5 million wildebeest, with hundreds of thousands of zebras and gazelles, loop through "
                 "the Serengeti and Masai Mara every year in the Great Migration."},
    # Islands
    {"name": "the Galapagos Islands", "names": ["galapagos", "galapagos islands", "galápagos",
                                                "galápagos islands"], "nouns": ["islands"], "plural": True,
     "n:island": "The Galapagos has 13 major islands, 7 smaller ones and more than 100 islets and rocks, and "
                 "only 4 of them are inhabited.",
     "far": "The Galapagos Islands are about 1,000 km (600 miles) off the coast of Ecuador, about a 2-hour "
            "flight from Guayaquil.",
     "pop": "About 30,000 people live in the Galapagos, on four of the islands.",
     "old": "The oldest Galapagos islands formed about 4 million years ago, and the youngest, Isabela and "
            "Fernandina, are under a million years old and still volcanically active."},
    {"name": "Ha Long Bay", "names": ["ha long bay", "halong bay"], "nouns": ["bay"],
     "n:island": "Ha Long Bay has around 1,600 limestone islands and islets, most of them uninhabited, across "
                 "about 1,550 square km (600 square miles).",
     "big": "Ha Long Bay covers about 1,550 square km (600 square miles), with around 1,600 limestone islands "
            "and islets."},
    {"name": "Hawaii", "names": ["hawaii", "hawaiian islands"], "nouns": ["islands", "state"], "plural": True,
     "n:island": "Hawaii has 8 main islands and 137 islands, islets and atolls in all, strung out over about "
                 "2,400 km (1,500 miles) of the Pacific.",
     "far": "Hawaii is about 3,900 km (2,400 miles) from California, about a 5 to 6 hour flight, which makes it "
            "one of the most isolated island chains on Earth.",
     "old": "The main Hawaiian islands range from about 5 million years old (Kauai) to under a million (the Big "
            "Island), which is still growing from Kilauea's eruptions."},
    {"name": "Bali", "names": ["bali"], "nouns": ["island"],
     "big": "Bali covers about 5,780 square km (2,230 square miles), about 145 km (90 miles) across, and it's "
            "home to about 4.4 million people.",
     "pop": "About 4.4 million people live on Bali, most of them Balinese Hindus, unlike the rest of mostly "
            "Muslim Indonesia."},
    {"name": "Sicily", "names": ["sicily"], "nouns": ["island"],
     "big": "Sicily is the largest island in the Mediterranean, about 25,700 square km (9,900 square miles), "
            "with about 4.8 million people.",
     "pop": "About 4.8 million people live in Sicily, about a quarter of them in and around Palermo."},
    {"name": "Crete", "names": ["crete"], "nouns": ["island"],
     "big": "Crete is Greece's largest island, about 8,450 square km (3,260 square miles) and about 260 km (160 "
            "miles) long.",
     "pop": "About 620,000 people live on Crete, the most of any Greek island."},
    {"name": "Tasmania", "names": ["tasmania"], "nouns": ["island", "state"],
     "big": "Tasmania covers about 68,400 square km (26,400 square miles), and almost half of it is protected as "
            "national parks and reserves.",
     "pop": "About 575,000 people live in Tasmania, about 2% of Australia's population.",
     "far": "Tasmania is about 240 km (150 miles) south of mainland Australia across Bass Strait; the overnight "
            "ferry from Melbourne takes about 9 to 11 hours, or it's about an hour by plane."},
    {"name": "Tahiti", "names": ["tahiti"], "nouns": ["island"],
     "big": "Tahiti covers about 1,045 square km (403 square miles), the largest island in French Polynesia.",
     "pop": "About 190,000 people live on Tahiti, about two thirds of French Polynesia's population."},
    {"name": "Bermuda", "names": ["bermuda"], "nouns": ["island", "islands"],
     "big": "Bermuda is tiny: about 54 square km (21 square miles) of land spread over 181 islands.",
     "pop": "About 64,000 people live in Bermuda.",
     "far": "Bermuda is about 1,050 km (650 miles) off North Carolina, about a 2-hour flight from New York."},
    {"name": "Greenland", "names": ["greenland"], "nouns": ["island"],
     "big": "Greenland is the largest island in the world, about 2.17 million square km (836,000 square miles), "
            "and about 80% of it is covered by an ice sheet.",
     "pop": "Only about 56,000 people live in Greenland, mostly along the southwest coast, and about a third of "
            "them in the capital, Nuuk."},
    {"name": "Easter Island", "names": ["easter island", "rapa nui"], "nouns": ["island"],
     "n:statue": "Easter Island has close to 1,000 moai statues, most carved from volcanic rock at the Rano "
                 "Raraku quarry between about 1250 and 1500.",
     "tall": "The Easter Island moai average about 4 m (13 ft) tall and 12.5 tonnes; the tallest one ever raised, "
             "Paro, was nearly 10 m (33 ft).",
     "big": "Easter Island covers only about 164 square km (63 square miles), so you can drive around it in a "
            "day.",
     "pop": "About 7,700 people live on Easter Island, most of them in the town of Hanga Roa.",
     "far": "Easter Island is about 3,500 km (2,200 miles) off the coast of Chile, one of the most remote "
            "inhabited islands on Earth; the flight from Santiago takes about 5 hours.",
     "old": "Polynesian settlers reached Easter Island around AD 800 to 1200, and the moai were carved mainly "
            "between about 1250 and 1500."},
    {"name": "Siberia", "names": ["siberia"], "nouns": ["region"],
     "big": "Siberia covers about 13 million square km (5 million square miles), roughly three quarters of "
            "Russia, but less than a quarter of Russians live there.",
     "cold": "Siberia's winters are among the coldest anywhere people live: Oymyakon recorded about -68 C (-90 F) "
             "in 1933, and January days of -40 C are normal in Yakutsk."},
]
