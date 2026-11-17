"""Records of the Earth and the places people built: mountains, rivers, oceans, lakes, deserts,
countries, continents, islands, waterfalls, volcanoes, cities, buildings, natural disasters.

Format: pybot/knowledge/records/__init__.py. Left to other files: the hottest, coldest, wettest,
sunniest and windiest places (weather), the coldest continent, planes, trains, cars, flights and
airports (transport)."""

NOUNS = {
    "mountain": ("mountains", "peak", "peaks", "mount", "mountain peak", "mountain peaks", "summit"),
    "mountain range": ("mountain ranges", "range of mountains", "mountain chain", "mountain chains"),
    "river": ("rivers",),
    "ocean": ("oceans",),
    "place": ("places", "point", "points", "spot", "spots", "part", "location", "point on land"),
    "settlement": ("settlements", "permanent settlement", "inhabited place", "place to live", "town",
                   "towns", "village", "villages"),
    "trench": ("trenches", "ocean trench", "sea trench"),
    "lake": ("lakes",),
    "desert": ("deserts",),
    "hot desert": ("hot deserts", "sand desert", "sandy desert", "hot and dry desert"),
    "country": ("countries", "nation", "nations", "sovereign country", "independent country"),
    "state": ("states", "us state", "us states", "american state", "state in america"),
    "continent": ("continents",),
    "island": ("islands",),
    "waterfall": ("waterfalls", "falls", "water fall", "water falls"),
    "volcano": ("volcanoes", "volcanos", "active volcano", "active volcanoes"),
    "city": ("cities", "metropolis", "urban area", "metro area"),
    "capital city": ("capital", "capitals", "capital cities"),
    "building": ("buildings", "structure", "man made structure", "human made structure", "tower block"),
    "skyscraper": ("skyscrapers",),
    "tower": ("towers",),
    "bridge": ("bridges",),
    "wall": ("walls",),
    "statue": ("statues",),
    "pyramid": ("pyramids",),
    "forest": ("forests",),
    "rainforest": ("rainforests", "rain forest", "rain forests", "tropical rainforest", "jungle",
                   "jungles"),
    "cave": ("caves", "cave system", "cavern", "caverns"),
    "canyon": ("canyons", "gorge"),
    "coral reef": ("coral reefs", "reef", "reefs", "barrier reef"),
    "coastline": ("coastlines", "coast"),
    "earthquake": ("earthquakes", "quake", "quakes"),
    "hurricane": ("hurricanes", "typhoon", "typhoons", "cyclone", "cyclones", "storm", "storms",
                  "tropical storm", "tropical storms"),
    "tunnel": ("tunnels",),
    "railway": ("railways", "railroad", "railroads", "train line", "rail line", "train journey",
                "train ride", "train route", "train trip"),
    "road": ("roads", "highway", "highways", "motorway"),
    "ship": ("ships", "boat", "boats", "vessel"),
    "port": ("ports", "seaport", "seaports", "container port", "container ports", "harbor", "harbour",
             "shipping port"),
    "canal": ("canals",),
}

COUNTED = {
    "people": ("population", "inhabitants", "residents", "citizens", "humans"),
    "countries": ("country", "nations"),
    "islands": ("island",),
    "lakes": ("lake",),
    "time zones": ("time zone", "timezones"),
    "neighbors": ("neighbours", "neighboring countries", "neighbouring countries", "borders",
                  "bordering countries", "countries bordering it", "land borders"),
    "pyramids": ("pyramid",),
    "languages": ("language", "languages spoken", "spoken languages"),
}

_EVEREST = ("Mount Everest is the tallest mountain in the world, rising 8,849 meters (29,032 feet) "
            "above sea level in the Himalayas on the border of Nepal and China. Edmund Hillary and "
            "Tenzing Norgay were the first to reach its summit, in 1953.")
_OLYMPUS = ("Olympus Mons on Mars is the tallest mountain and biggest volcano in the solar system: it "
            "rises about 22 km (13.6 miles), nearly two and a half times the height of Mount Everest, "
            "and is about 600 km (370 miles) wide.")
_NILE = ("The Nile is usually named the longest river in the world, flowing about 6,650 km (4,130 "
         "miles) north through 11 African countries to the Mediterranean Sea. The Amazon is a close "
         "second, and some measurements even put it slightly longer.")
_SAHARA = ("The Sahara in North Africa is the largest hot desert in the world, about 9.2 million "
           "square km (3.6 million square miles), nearly as big as the United States. Only the cold "
           "deserts of Antarctica and the Arctic are larger.")
_TOKYO = ("Tokyo has long been ranked the world's largest city, with about 37 million people in its "
          "metropolitan area, though a 2025 UN study that draws city limits differently puts Jakarta "
          "first, with about 42 million. Delhi and Shanghai also top 30 million.")

RECORDS = [
    # ---- mountains ----
    {"id": "earth.mountain", "dims": ("tall", "high", "big"), "noun": "mountain",
     "where": ("", "earth", "asia", "land"), "holder": ("everest", "chomolungma", "sagarmatha"),
     "text": _EVEREST},
    {"id": "earth.highest_place", "dims": ("high",), "noun": "place", "where": ("", "earth", "asia", "land"),
     "holder": ("everest",),
     "text": "The highest point on Earth is the summit of Mount Everest, 8,849 meters (29,032 feet) above "
             "sea level, in the Himalayas on the border of Nepal and China. Measured from base to peak, "
             "Hawaii's Mauna Kea is taller, about 10,200 meters (33,500 feet), but most of it is underwater."},
    {"id": "space.mountain", "dims": ("tall", "high", "big"), "noun": ("mountain", "place", "volcano"),
     "where": ("space",), "holder": ("olympus mons",), "text": _OLYMPUS},
    {"id": "earth.mountain_africa", "dims": ("tall", "high", "big"), "noun": ("mountain", "place"),
     "where": ("africa",), "holder": ("kilimanjaro",),
     "text": "Mount Kilimanjaro in Tanzania is the highest mountain in Africa, at 5,895 meters (19,341 "
             "feet). It's a dormant volcano and the tallest free-standing mountain in the world, and "
             "hikers can reach its snowy summit without climbing gear."},
    {"id": "earth.mountain_north_america", "dims": ("tall", "high", "big"), "noun": ("mountain", "place"),
     "where": ("north america", "us"), "holder": ("denali", "mount mckinley", "mckinley"),
     "text": "Denali, also called Mount McKinley, in Alaska is the highest mountain in North America and "
             "the United States, at 6,190 meters (20,310 feet) above sea level. In the lower 48 states, "
             "the highest is Mount Whitney in California, at 4,421 meters (14,505 feet)."},
    {"id": "earth.mountain_south_america", "dims": ("tall", "high", "big"), "noun": ("mountain", "place"),
     "where": ("south america",), "holder": ("aconcagua",),
     "text": "Aconcagua, in the Andes of Argentina, is the highest mountain in South America at 6,961 "
             "meters (22,838 feet), and the highest anywhere outside Asia."},
    {"id": "earth.mountain_europe", "dims": ("tall", "high", "big"), "noun": ("mountain", "place"),
     "where": ("europe",), "holder": ("elbrus", "mont blanc"),
     "text": "Mount Elbrus, in Russia's Caucasus Mountains, is usually named Europe's highest mountain, at "
             "5,642 meters (18,510 feet). In the Alps and Western Europe, the highest is Mont Blanc on the "
             "French-Italian border, about 4,806 meters (15,770 feet)."},
    {"id": "earth.mountain_oceania", "dims": ("tall", "high", "big"), "noun": ("mountain", "place"),
     "where": ("oceania",), "holder": ("kosciuszko", "puncak jaya"),
     "text": "Mount Kosciuszko, at 2,228 meters (7,310 feet), is the highest mountain on mainland Australia. "
             "Counting all of Oceania, Puncak Jaya in Indonesian New Guinea, 4,884 meters (16,024 feet), "
             "is the highest."},
    {"id": "earth.mountain_antarctica", "dims": ("tall", "high", "big"), "noun": ("mountain", "place"),
     "where": ("antarctica",), "holder": ("vinson",),
     "text": "Mount Vinson, at 4,892 meters (16,050 feet), is the highest mountain in Antarctica, in the "
             "Ellsworth Mountains about 1,200 km (750 miles) from the South Pole."},
    {"id": "earth.mountain_uk", "dims": ("tall", "high", "big"), "noun": ("mountain", "place"),
     "where": ("uk", "scotland"), "holder": ("ben nevis",),
     "text": "Ben Nevis, in the Scottish Highlands, is the highest mountain in the UK, at 1,345 meters "
             "(4,413 feet). England's highest is Scafell Pike, 978 meters (3,209 feet), and Wales's is "
             "Snowdon, 1,085 meters (3,560 feet)."},
    {"id": "earth.mountain_england", "dims": ("tall", "high", "big"), "noun": ("mountain", "place"),
     "where": ("england",), "holder": ("scafell pike",),
     "text": "Scafell Pike, in the Lake District, is the highest mountain in England, at 978 meters "
             "(3,209 feet). The highest in the whole UK is Ben Nevis in Scotland, 1,345 meters (4,413 feet)."},
    {"id": "earth.mountain_japan", "dims": ("tall", "high", "big"), "noun": ("mountain", "place"),
     "where": ("japan",), "holder": ("fuji", "mount fuji"),
     "text": "Mount Fuji, at 3,776 meters (12,388 feet), is Japan's highest mountain, an active volcano "
             "about 100 km (60 miles) southwest of Tokyo that last erupted in 1707."},
    {"id": "earth.mountain_canada", "dims": ("tall", "high", "big"), "noun": ("mountain", "place"),
     "where": ("canada",), "holder": ("mount logan", "logan"),
     "text": "Mount Logan, in Yukon, is Canada's highest mountain at 5,959 meters (19,551 feet), and the "
             "second highest in North America after Denali."},
    {"id": "earth.mountain_range_long", "dims": ("long",), "noun": "mountain range", "holder": ("andes",),
     "text": "The Andes are the longest mountain range above water, running about 7,000 km (4,300 miles) "
             "down the west side of South America through seven countries. Counting the sea floor, the "
             "mid-ocean ridge system is far longer, about 65,000 km (40,000 miles)."},
    {"id": "earth.mountain_range_high", "dims": ("tall", "high", "big"), "noun": "mountain range",
     "holder": ("himalaya", "himalayas"),
     "text": "The Himalayas are the highest mountain range on Earth, stretching about 2,400 km (1,500 "
             "miles) across Nepal, India, Bhutan, China and Pakistan, with more than 100 peaks above "
             "7,200 meters (23,600 feet), including Mount Everest."},

    # ---- rivers ----
    {"id": "earth.river_long", "dims": ("long",), "noun": "river", "where": ("", "earth", "africa"),
     "holder": ("nile",), "text": _NILE},
    {"id": "earth.river_big", "dims": ("big", "wide"), "noun": "river", "where": ("", "earth", "south america"),
     "holder": ("amazon",),
     "text": "The Amazon is the biggest river in the world by far: it carries about a fifth of all the "
             "fresh water that rivers pour into the oceans, more than the next seven largest rivers "
             "combined. The Nile is usually counted as slightly longer."},
    {"id": "earth.river_deep", "dims": ("deep",), "noun": "river", "where": ("", "earth", "africa"),
     "holder": ("congo",),
     "text": "The Congo River in Central Africa is the deepest river in the world, with stretches more than "
             "220 meters (720 feet) deep, enough to swallow a 60-story building. It's also Africa's second "
             "longest river, after the Nile."},
    {"id": "earth.river_south_america", "dims": ("long",), "noun": "river", "where": ("south america",),
     "holder": ("amazon",),
     "text": "The Amazon is the longest river in South America, flowing about 6,400 km (4,000 miles) from "
             "the Andes in Peru across Brazil to the Atlantic, and it carries more water than any other "
             "river on Earth."},
    {"id": "earth.river_us", "dims": ("long",), "noun": "river", "where": ("us", "north america"),
     "holder": ("missouri",),
     "text": "The Missouri River is the longest river in the United States, about 3,770 km (2,340 miles), "
             "slightly longer than the Mississippi, which it joins near St. Louis. Together they form the "
             "fourth-longest river system in the world."},
    {"id": "earth.river_us_big", "dims": ("big",), "noun": "river", "where": ("us", "north america"),
     "holder": ("mississippi",),
     "text": "The Mississippi is the biggest river in the United States by the water it carries, draining "
             "all or part of 31 states and two Canadian provinces. The Missouri, which joins it near "
             "St. Louis, is slightly longer."},
    {"id": "earth.river_asia", "dims": ("long", "big"), "noun": "river", "where": ("asia", "china"),
     "holder": ("yangtze",),
     "text": "The Yangtze in China is the longest river in Asia, about 6,300 km (3,900 miles) from the "
             "Tibetan Plateau to the East China Sea, and the third longest in the world after the Nile "
             "and the Amazon."},
    {"id": "earth.river_europe", "dims": ("long", "big"), "noun": "river", "where": ("europe",),
     "holder": ("volga",),
     "text": "The Volga in Russia is Europe's longest river, about 3,530 km (2,190 miles), flowing into the "
             "Caspian Sea. The Danube, about 2,850 km (1,770 miles), is the longest in the European Union "
             "and passes through ten countries."},
    {"id": "earth.river_uk", "dims": ("long", "big"), "noun": "river", "where": ("uk", "england"),
     "holder": ("severn", "thames"),
     "text": "The River Severn is the longest river in the UK, about 354 km (220 miles), flowing from the "
             "Welsh mountains to the Bristol Channel. The Thames, about 346 km (215 miles), is the "
             "longest entirely in England."},
    {"id": "earth.river_oceania", "dims": ("long", "big"), "noun": "river", "where": ("oceania",),
     "holder": ("murray",),
     "text": "The Murray is Australia's longest river, about 2,508 km (1,558 miles), flowing from the "
             "Australian Alps to the sea in South Australia; with the Darling, it drains a seventh of "
             "the country."},
    {"id": "earth.river_india", "dims": ("long", "big"), "noun": "river", "where": ("india",),
     "holder": ("ganges", "ganga"),
     "text": "The Ganges is the longest river in India, flowing about 2,525 km (1,570 miles) from the "
             "Himalayas to the Bay of Bengal, and it is sacred in Hinduism."},
    {"id": "earth.river_canada", "dims": ("long", "big"), "noun": "river", "where": ("canada",),
     "holder": ("mackenzie",),
     "text": "The Mackenzie is Canada's longest river, flowing about 1,740 km (1,080 miles) from Great "
             "Slave Lake to the Arctic Ocean, or about 4,240 km (2,635 miles) counting the rivers that "
             "feed it."},

    # ---- oceans, the deep and the low ----
    {"id": "earth.ocean_big", "dims": ("big", "deep"), "noun": "ocean", "holder": ("pacific",),
     "text": "The Pacific is the largest and deepest ocean, covering about 165 million square km (63 "
             "million square miles), a third of Earth's surface and more than all the land put together. "
             "Its Mariana Trench plunges nearly 11,000 meters (36,000 feet)."},
    {"id": "earth.ocean_small", "dims": ("small",), "noun": "ocean", "holder": ("arctic",),
     "text": "The Arctic Ocean is the smallest and shallowest of the five oceans, about 14 million square "
             "km (5.4 million square miles), and much of it is covered by floating sea ice for most of "
             "the year."},
    {"id": "earth.ocean_warm", "dims": ("hot",), "noun": "ocean", "holder": ("indian",),
     "text": "The Indian Ocean is the warmest ocean, with surface water often above 28 °C (82 °F) in its "
             "tropical parts, which fuels the monsoon rains of South Asia and powerful cyclones."},
    {"id": "earth.deepest_point", "dims": ("deep",), "noun": ("place", "trench"), "where": ("", "earth", "sea"),
     "holder": ("challenger deep", "mariana trench", "marianas trench"),
     "text": "The deepest point in the ocean is the Challenger Deep in the Mariana Trench, in the western "
             "Pacific near Guam, nearly 11,000 meters (about 36,000 feet) down. If Mount Everest sat on "
             "the bottom, its peak would still be about 2 km (over a mile) underwater."},
    {"id": "earth.lowest_point", "dims": ("low",), "noun": "place", "where": ("", "earth", "land"),
     "holder": ("dead sea",),
     "text": "The lowest point on dry land is the shore of the Dead Sea, between Jordan and Israel, about "
             "430 meters (1,400 feet) below sea level. The lowest point of Earth's whole surface is the "
             "Challenger Deep, nearly 11,000 meters down in the Pacific."},
    {"id": "earth.driest_place", "dims": ("dry",), "noun": ("place", "desert"), "holder": ("atacama",),
     "text": "The Atacama Desert in northern Chile is the driest place outside the poles: some of its "
             "weather stations have never recorded a drop of rain. Only Antarctica's McMurdo Dry Valleys "
             "are drier."},

    # ---- lakes and deserts ----
    {"id": "earth.lake_big", "dims": ("big",), "noun": "lake", "holder": ("caspian",),
     "text": "The Caspian Sea, between Europe and Asia, is the largest lake in the world, about 371,000 "
             "square km (143,000 square miles), though its water is salty. The largest freshwater lake by "
             "area is Lake Superior in North America, and the one holding the most water is Lake Baikal."},
    {"id": "earth.lake_deep", "dims": ("deep",), "noun": "lake", "holder": ("baikal",),
     "text": "Lake Baikal in Siberia, Russia, is the deepest lake in the world, about 1,642 meters (5,387 "
             "feet) deep. It's also the oldest, around 25 million years, and holds about a fifth of the "
             "world's unfrozen fresh surface water."},
    {"id": "earth.lake_old", "dims": ("old",), "noun": "lake", "holder": ("baikal",),
     "text": "Lake Baikal in Siberia, Russia, is the oldest lake in the world, about 25 million years old, "
             "and also the deepest, at about 1,642 meters (5,387 feet). It holds about a fifth of the "
             "world's unfrozen fresh surface water."},
    {"id": "earth.lake_us", "dims": ("big",), "noun": "lake", "where": ("us", "north america", "canada"),
     "holder": ("superior", "lake superior"),
     "text": "Lake Superior, shared by the US and Canada, is the largest of the Great Lakes and the "
             "largest freshwater lake in the world by area, about 82,100 square km (31,700 square miles). "
             "The largest lake entirely inside the US is Lake Michigan."},
    {"id": "earth.lake_africa", "dims": ("big",), "noun": "lake", "where": ("africa",),
     "holder": ("victoria", "lake victoria"),
     "text": "Lake Victoria, shared by Uganda, Kenya and Tanzania, is Africa's largest lake and the "
             "largest tropical lake in the world, about 68,800 square km (26,600 square miles), and a "
             "source of the White Nile."},
    {"id": "earth.desert_big", "dims": ("big",), "noun": "desert", "holder": ("antarctica", "sahara"),
     "text": "Antarctica is technically the largest desert in the world, about 14 million square km (5.5 "
             "million square miles), because a desert is any place that gets very little rain or snow. "
             "The largest hot desert is the Sahara in North Africa, about 9.2 million square km."},
    {"id": "earth.hot_desert_big", "dims": ("big",), "noun": "hot desert", "holder": ("sahara",),
     "text": _SAHARA},
    {"id": "earth.desert_africa", "dims": ("big",), "noun": "desert", "where": ("africa",),
     "holder": ("sahara",), "text": _SAHARA},
    {"id": "earth.desert_us", "dims": ("big",), "noun": "desert", "where": ("us",),
     "holder": ("great basin",),
     "text": "The Great Basin Desert, covering most of Nevada and parts of Utah, Oregon and Idaho, is the "
             "largest desert in the United States, about 492,000 square km (190,000 square miles), a cold "
             "desert of sagebrush and salt flats."},
    {"id": "earth.desert_hot", "dims": ("hot",), "noun": ("desert", "hot desert"), "holder": ("lut",),
     "text": "The Lut Desert in Iran has the hottest ground ever measured, about 70.7 °C (159 °F) by "
             "satellite, while Death Valley in California's Mojave Desert holds the record for the hottest "
             "air, 56.7 °C (134 °F)."},

    # ---- countries, states and continents ----
    {"id": "earth.country_big", "dims": ("big",), "noun": "country", "where": ("", "earth", "europe", "asia"),
     "holder": ("russia",),
     "text": "Russia is the largest country in the world, about 17.1 million square km (6.6 million square "
             "miles), stretching across Europe and Asia over 11 time zones. Canada is second, and the "
             "United States and China are close behind."},
    {"id": "earth.country_small", "dims": ("small",), "noun": "country", "where": ("", "earth", "europe"),
     "holder": ("vatican",),
     "text": "Vatican City is the smallest country in the world: it covers less than half a square "
             "kilometer (about 120 acres) inside Rome, Italy, and has fewer than 1,000 residents. It's "
             "home to the Pope, and Monaco is the second smallest."},
    {"id": "earth.country_populous", "dims": ("populous", "most people"), "noun": "country",
     "where": ("", "earth", "asia"), "holder": ("india",),
     "text": "India is the most populous country in the world, with about 1.45 billion people. It overtook "
             "China, which has about 1.41 billion, in 2023, and together the two are home to more than a "
             "third of humanity."},
    {"id": "earth.country_visited", "dims": ("visited", "popular"), "noun": "country", "holder": ("france",),
     "text": "France is the most visited country in the world, welcoming about 100 million international "
             "tourists a year for Paris, the Riviera, the Alps and its food and wine. Spain and the United "
             "States come next."},
    {"id": "earth.country_africa", "dims": ("big",), "noun": "country", "where": ("africa",),
     "holder": ("algeria",),
     "text": "Algeria is the largest country in Africa, about 2.38 million square km (920,000 square "
             "miles), most of it covered by the Sahara. It took the title in 2011, when South Sudan split "
             "from Sudan."},
    {"id": "earth.country_africa_small", "dims": ("small",), "noun": "country", "where": ("africa",),
     "holder": ("seychelles",),
     "text": "The Seychelles, an island nation in the Indian Ocean, is the smallest country in Africa, about "
             "460 square km (175 square miles) with fewer than 150,000 people. On the mainland, the smallest "
             "is The Gambia."},
    {"id": "earth.country_young", "dims": ("young",), "noun": "country", "holder": ("south sudan",),
     "text": "South Sudan is the youngest country in the world: it became independent from Sudan on July 9, "
             "2011, after a vote in which almost 99% of voters chose to split."},
    {"id": "earth.country_old", "dims": ("old",), "noun": "country", "holder": ("san marino", "egypt"),
     "text": "There's no single answer, since borders and rulers changed so often, but Egypt, Iran, China and "
             "Ethiopia trace their states back thousands of years, and San Marino, founded in 301, is the "
             "oldest republic still existing."},
    {"id": "earth.country_south_america", "dims": ("big",), "noun": "country", "where": ("south america",),
     "holder": ("brazil",),
     "text": "Brazil is the largest country in South America, about 8.5 million square km (3.3 million "
             "square miles), nearly half the continent, and the fifth largest in the world."},
    {"id": "earth.country_north_america", "dims": ("big",), "noun": "country", "where": ("north america",),
     "holder": ("canada",),
     "text": "Canada is the largest country in North America and the second largest in the world, about "
             "10 million square km (3.9 million square miles), just ahead of the United States."},
    {"id": "earth.country_oceania", "dims": ("big",), "noun": "country", "where": ("oceania",),
     "holder": ("australia",),
     "text": "Australia is by far the largest country in Oceania, about 7.7 million square km (3 million "
             "square miles), and the sixth largest in the world."},
    {"id": "earth.country_africa_pop", "dims": ("populous", "most people"), "noun": "country",
     "where": ("africa",), "holder": ("nigeria",),
     "text": "Nigeria is the most populous country in Africa, with more than 230 million people, and its "
             "biggest city, Lagos, is one of the largest on the continent. Ethiopia and Egypt come next."},
    {"id": "earth.country_europe_pop", "dims": ("populous", "most people"), "noun": "country",
     "where": ("europe",), "holder": ("russia", "germany"),
     "text": "Russia is the most populous country in Europe, with about 145 million people, most of them "
             "in its European part. Germany, with about 84 million, is the most populous country entirely "
             "in Europe."},
    {"id": "earth.country_south_america_pop", "dims": ("populous", "most people"), "noun": "country",
     "where": ("south america",), "holder": ("brazil",),
     "text": "Brazil is the most populous country in South America, with about 212 million people, about "
             "half of the continent's population. Colombia and Argentina come next."},
    {"id": "earth.state_big", "dims": ("big",), "noun": "state", "where": ("", "us"), "holder": ("alaska",),
     "text": "Alaska is the largest US state, about 1.72 million square km (665,000 square miles), more "
             "than twice the size of Texas, the second largest, yet it has fewer than a million people."},
    {"id": "earth.state_small", "dims": ("small",), "noun": "state", "where": ("", "us"),
     "holder": ("rhode island",),
     "text": "Rhode Island is the smallest US state, about 4,000 square km (1,545 square miles), and you "
             "can drive across it in under an hour. Delaware is the second smallest."},
    {"id": "earth.state_populous", "dims": ("populous", "most people"), "noun": "state", "where": ("", "us"),
     "holder": ("california",),
     "text": "California is the most populous US state, with about 39 million people, roughly one American "
             "in eight. Texas is second, with more than 30 million, and Florida third."},
    {"id": "earth.continent_big", "dims": ("big",), "noun": "continent", "holder": ("asia",),
     "text": "Asia is the largest continent, covering about 44.6 million square km (17.2 million square "
             "miles), roughly 30% of Earth's land. It's also home to about 60% of the world's people, more "
             "than 4.7 billion."},
    {"id": "earth.continent_small", "dims": ("small",), "noun": "continent", "holder": ("australia", "oceania"),
     "text": "Australia is the smallest continent, about 7.7 million square km (3 million square miles), "
             "which is why it's sometimes called an island continent. It's also the flattest and, after "
             "Antarctica, the driest."},
    {"id": "earth.continent_populous", "dims": ("populous", "most people"), "noun": "continent",
     "holder": ("asia",),
     "text": "Asia is the most populated continent, home to about 4.8 billion people, nearly 60% of everyone "
             "on Earth, including India and China, the two most populous countries. Africa is second, "
             "with about 1.5 billion."},
    {"id": "earth.continent_countries", "dims": ("most countries",), "noun": "continent", "holder": ("africa",),
     "text": "Africa has the most countries of any continent: 54 nations recognized by the United Nations, "
             "from Algeria, the largest, to the Seychelles, the smallest. Asia is second, with about 48."},
    {"id": "earth.continent_hot", "dims": ("hot",), "noun": "continent", "holder": ("africa",),
     "text": "Africa is the hottest continent: deserts cover much of it, and Dallol in Ethiopia has the "
             "highest average temperature of any inhabited place, about 35 °C (95 °F) all year."},
    {"id": "earth.continent_dry", "dims": ("dry",), "noun": "continent", "holder": ("antarctica",),
     "text": "Antarctica is the driest continent: its interior gets only about 50 mm (2 inches) of water a "
             "year as snow, less than the Sahara, and it's also the coldest and windiest. Australia is the "
             "driest inhabited continent."},
    {"id": "earth.country_islands", "dims": ("most islands",), "noun": "country", "holder": ("sweden",),
     "text": "Sweden has the most islands of any country, about 267,000, most of them small, uninhabited "
             "rocks along its coast and in its lakes. Norway and Finland are next."},
    {"id": "earth.country_lakes", "dims": ("most lakes",), "noun": "country", "holder": ("canada",),
     "text": "Canada has more lakes than any other country, by many counts more than half of all the lakes "
             "on Earth, from the Great Lakes it shares with the US to hundreds of thousands of small ones."},
    {"id": "earth.country_time_zones", "dims": ("most time zones",), "noun": "country", "holder": ("france",),
     "text": "France has the most time zones, 12, thanks to overseas territories like French Polynesia, "
             "Réunion and Guadeloupe. Russia has the most across one stretch of land, 11."},
    {"id": "earth.country_neighbors", "dims": ("most neighbors",), "noun": "country", "holder": ("china", "russia"),
     "text": "China and Russia share the record for the most neighbors, each bordering 14 countries by land. "
             "China's neighbors run from North Korea and Vietnam to India, Pakistan and Kazakhstan."},
    {"id": "earth.country_pyramids", "dims": ("most pyramids",), "noun": "country", "holder": ("sudan",),
     "text": "Sudan has the most pyramids of any country, more than 200, built by the kings and queens of "
             "ancient Kush at sites like Meroë. That's more than Egypt, which has about 120."},
    {"id": "earth.country_languages", "dims": ("most languages",), "noun": "country",
     "holder": ("papua new guinea",),
     "text": "Papua New Guinea has the most languages of any country, about 840, more than 10% of all the "
             "world's languages, spoken by about 10 million people in its mountain valleys and islands."},

    # ---- islands, waterfalls, volcanoes, forests, caves, reefs ----
    {"id": "earth.island_big", "dims": ("big",), "noun": "island", "holder": ("greenland",),
     "text": "Greenland is the largest island in the world, about 2.17 million square km (836,000 square "
             "miles), most of it under an ice sheet up to 3 km (2 miles) thick. It's a self-governing "
             "part of Denmark; Australia is bigger but counts as a continent."},
    {"id": "earth.island_populous", "dims": ("populous", "most people"), "noun": "island", "holder": ("java",),
     "text": "Java, in Indonesia, is the most populated island in the world, with about 150 million people, "
             "more than half of Indonesia's population, including the capital, Jakarta."},
    {"id": "earth.waterfall_tall", "dims": ("tall", "high"), "noun": "waterfall", "holder": ("angel falls",),
     "text": "Angel Falls in Venezuela is the tallest waterfall in the world, plunging 979 meters (3,212 "
             "feet) with an unbroken drop of 807 meters (2,648 feet), nearly 20 times the height of "
             "Niagara Falls."},
    {"id": "earth.waterfall_big", "dims": ("big",), "noun": "waterfall", "holder": ("victoria falls",),
     "text": "Victoria Falls, on the border of Zambia and Zimbabwe, is often called the largest waterfall, a "
             "curtain of water about 1.7 km (1 mile) wide and 108 meters (354 feet) high. The tallest is "
             "Angel Falls in Venezuela, at 979 meters (3,212 feet)."},
    {"id": "earth.volcano_big", "dims": ("big",), "noun": "volcano", "holder": ("mauna loa",),
     "text": "Mauna Loa in Hawaii is the largest active volcano on Earth: it rises about 9 km (5.6 miles) "
             "from the sea floor and covers half of the Big Island. In the whole solar system, Olympus "
             "Mons on Mars is bigger still, about 22 km (13.6 miles) high."},
    {"id": "earth.volcano_tall", "dims": ("tall", "high"), "noun": "volcano", "holder": ("ojos del salado",),
     "text": "Ojos del Salado, on the border of Chile and Argentina, is the highest volcano on Earth, 6,893 "
             "meters (22,615 feet) above sea level. Measured from its base on the sea floor, Mauna Kea in "
             "Hawaii is taller, about 10,200 meters (33,500 feet)."},
    {"id": "earth.volcano_active", "dims": ("active",), "noun": "volcano", "holder": ("kilauea",),
     "text": "Kilauea in Hawaii is often called the world's most active volcano: it erupted almost nonstop "
             "from 1983 to 2018 and has erupted many times since. Mount Etna in Sicily is Europe's most "
             "active, and Stromboli in Italy has been erupting for about 2,000 years."},
    {"id": "earth.forest_big", "dims": ("big",), "noun": "forest", "holder": ("taiga", "boreal"),
     "text": "The largest forest on Earth is the taiga, or boreal forest, a belt of conifers that circles "
             "the far north across Russia, Scandinavia, Canada and Alaska. The largest rainforest is the "
             "Amazon, about 5.5 million square km (2.1 million square miles)."},
    {"id": "earth.rainforest_big", "dims": ("big",), "noun": "rainforest", "holder": ("amazon",),
     "text": "The Amazon is the largest rainforest in the world, covering about 5.5 million square km (2.1 "
             "million square miles) across nine countries, with about 60% in Brazil. It's home to about "
             "one in ten known species on Earth."},
    {"id": "earth.cave_big", "dims": ("big",), "noun": "cave", "holder": ("son doong",),
     "text": "Son Doong Cave in Vietnam has the largest known cave passage in the world, more than 5 km (3 "
             "miles) long and up to 200 meters (650 feet) high, with its own jungle and river inside. The "
             "longest cave system is Mammoth Cave in Kentucky."},
    {"id": "earth.cave_long", "dims": ("long",), "noun": "cave", "holder": ("mammoth cave",),
     "text": "Mammoth Cave in Kentucky is the longest known cave system in the world, with more than 680 km "
             "(420 miles) of passages mapped so far, and explorers keep finding more."},
    {"id": "earth.canyon", "dims": ("big", "deep", "long"), "noun": "canyon",
     "holder": ("grand canyon", "yarlung tsangpo"),
     "text": "The Grand Canyon in Arizona is the most famous giant canyon, about 446 km (277 miles) long and "
             "up to 1.8 km (6,000 feet) deep, but the Yarlung Tsangpo Grand Canyon in Tibet is deeper, "
             "more than 5 km (3 miles) in places, and is often called the world's largest."},
    {"id": "earth.coral_reef", "dims": ("big", "long"), "noun": "coral reef", "holder": ("great barrier reef",),
     "text": "The Great Barrier Reef off Queensland, Australia, is the largest coral reef system in the "
             "world, stretching about 2,300 km (1,400 miles) with nearly 3,000 separate reefs. It's the "
             "biggest structure made by living things and can be seen from space."},
    {"id": "earth.coastline", "dims": ("long",), "noun": "coastline", "holder": ("canada",),
     "text": "Canada has the longest coastline of any country, more than 200,000 km (125,000 miles) counting "
             "its thousands of Arctic islands, enough to circle the Earth about five times. Norway and "
             "Indonesia come next."},

    # ---- cities ----
    {"id": "earth.city_big", "dims": ("big", "populous"), "noun": "city", "where": ("", "earth", "asia", "japan"),
     "holder": ("tokyo",), "text": _TOKYO},
    {"id": "earth.city_old", "dims": ("old", "first"), "noun": "city", "holder": ("jericho",),
     "text": "Jericho, in the West Bank, is often called the oldest city in the world: people have lived "
             "there for about 11,000 years, and it had a stone wall and tower by around 8000 BC. Damascus "
             "and Byblos are among the oldest cities still lived in."},
    {"id": "earth.city_high", "dims": ("high",), "noun": ("city", "capital city", "settlement"),
     "holder": ("la paz", "el alto", "la rinconada"),
     "text": "La Paz, Bolivia's seat of government, is the highest capital in the world, at about 3,640 "
             "meters (11,900 feet), and its neighbor El Alto, at about 4,150 meters (13,600 feet), is the "
             "highest big city. The highest town is La Rinconada in Peru, at about 5,100 meters."},
    {"id": "earth.city_us", "dims": ("big", "populous"), "noun": "city", "where": ("us",),
     "holder": ("new york", "new york city", "nyc"),
     "text": "New York City is the largest city in the United States, with about 8.5 million people, and "
             "about 20 million in its metro area. Los Angeles and Chicago come next."},
    {"id": "earth.city_north_america", "dims": ("big", "populous"), "noun": "city", "where": ("north america",),
     "holder": ("mexico city",),
     "text": "Mexico City is the largest city in North America, with about 22 million people in its metro "
             "area, ahead of New York at about 20 million."},
    {"id": "earth.city_south_america", "dims": ("big", "populous"), "noun": "city", "where": ("south america",),
     "holder": ("sao paulo", "são paulo"),
     "text": "São Paulo in Brazil is the largest city in South America, with about 22 million people in its "
             "metro area, followed by Buenos Aires and Lima."},
    {"id": "earth.city_europe", "dims": ("big", "populous"), "noun": "city", "where": ("europe",),
     "holder": ("istanbul", "moscow"),
     "text": "Istanbul, with about 16 million people, is usually counted as Europe's largest city, though "
             "part of it lies in Asia. Moscow, with about 13 million, and London, with about 9 million, "
             "come next."},
    {"id": "earth.city_uk", "dims": ("big", "populous"), "noun": "city", "where": ("uk", "england"),
     "holder": ("london",),
     "text": "London is the largest city in the UK, with about 9 million people in Greater London, far "
             "ahead of Birmingham, the second largest, with about 1.2 million."},
    {"id": "earth.city_canada", "dims": ("big", "populous"), "noun": "city", "where": ("canada",),
     "holder": ("toronto",),
     "text": "Toronto is Canada's largest city, with about 3 million people, or about 7 million in the wider "
             "Greater Toronto Area. Montreal and Vancouver come next."},
    {"id": "earth.city_oceania", "dims": ("big", "populous"), "noun": "city", "where": ("oceania",),
     "holder": ("sydney", "melbourne"),
     "text": "Sydney and Melbourne are Australia's largest cities, each with about 5 million people. Sydney "
             "has long been the biggest, though Melbourne has caught up by some measures."},
    {"id": "earth.city_africa", "dims": ("big", "populous"), "noun": "city", "where": ("africa",),
     "holder": ("cairo", "lagos"),
     "text": "Cairo and Lagos are usually ranked Africa's largest cities, with roughly 20 million people "
             "each in their metro areas, and Kinshasa is close behind."},
    {"id": "earth.city_china", "dims": ("big", "populous"), "noun": "city", "where": ("china",),
     "holder": ("shanghai",),
     "text": "Shanghai is China's largest city, with about 25 million people, ahead of Beijing, the capital, "
             "with about 22 million."},
    {"id": "earth.city_india", "dims": ("big", "populous"), "noun": "city", "where": ("india",),
     "holder": ("delhi",),
     "text": "Delhi is India's largest city, with more than 30 million people in its metro area, ahead of "
             "Mumbai, the country's financial capital."},

    # ---- buildings and other things people built ----
    {"id": "earth.building_tall", "dims": ("tall", "high", "big"), "noun": ("building", "skyscraper"),
     "holder": ("burj khalifa",),
     "text": "The Burj Khalifa in Dubai, United Arab Emirates, is the tallest building in the world, at 828 "
             "meters (2,717 feet) with 163 floors. It opened in 2010, and its tip can be seen from about "
             "95 km (60 miles) away."},
    {"id": "earth.building_us", "dims": ("tall", "high", "big"), "noun": ("building", "skyscraper"), "where": ("us",),
     "holder": ("one world trade center", "freedom tower"),
     "text": "One World Trade Center in New York is the tallest building in the United States, at 541 "
             "meters (1,776 feet) to the tip of its spire, a height that honors the year of the "
             "Declaration of Independence."},
    {"id": "earth.building_uk", "dims": ("tall", "high", "big"), "noun": "building", "where": ("uk", "england"),
     "holder": ("the shard", "shard"),
     "text": "The Shard in London is the tallest building in the UK, at 310 meters (1,016 feet), a glass "
             "pyramid-like tower that opened in 2012."},
    {"id": "earth.building_europe", "dims": ("tall", "high", "big"), "noun": "building", "where": ("europe",),
     "holder": ("lakhta",),
     "text": "The Lakhta Center in St. Petersburg, Russia, is Europe's tallest building, at 462 meters "
             "(1,516 feet). In the European Union, the tallest is the Varso Tower in Warsaw, at 310 meters "
             "(1,017 feet)."},
    {"id": "earth.building_china", "dims": ("tall", "high", "big"), "noun": "building", "where": ("china",),
     "holder": ("shanghai tower",),
     "text": "The Shanghai Tower is China's tallest building and the third tallest in the world, at 632 "
             "meters (2,073 feet), with a twisting shape that cuts the force of the wind."},
    {"id": "earth.building_old", "dims": ("old", "first"), "noun": "building", "holder": ("gobekli tepe", "göbekli tepe"),
     "text": "The oldest known monumental building is Göbekli Tepe in Turkey, rings of carved stone pillars "
             "raised about 11,500 years ago, before farming or writing. Among buildings still standing "
             "whole, stone tombs like the Barnenez cairn in France date to about 4800 BC."},
    {"id": "earth.skyscraper_old", "dims": ("old", "first"), "noun": "skyscraper", "holder": ("home insurance building",),
     "text": "The Home Insurance Building in Chicago, finished in 1885 with 10 floors on a steel frame, is "
             "usually called the first skyscraper; it was torn down in 1931."},
    {"id": "earth.port_busiest", "dims": ("busy", "big"), "noun": "port", "holder": ("shanghai",),
     "text": "Shanghai is the world's busiest container port, handling about 50 million standard containers "
             "a year, ahead of Singapore and Ningbo-Zhoushan, also in China."},
    {"id": "earth.canal_long", "dims": ("long", "old", "big"), "noun": "canal", "holder": ("grand canal",),
     "text": "The Grand Canal of China is the longest canal in the world, about 1,800 km (1,100 miles) from "
             "Beijing to Hangzhou, and its oldest sections were dug about 2,500 years ago."},
    {"id": "earth.tower_tall", "dims": ("tall", "high"), "noun": "tower", "holder": ("skytree",),
     "text": "The Tokyo Skytree, 634 meters (2,080 feet), is the tallest tower in the world, built for TV "
             "and radio broadcasting. The Burj Khalifa in Dubai is taller, at 828 meters, but counts as a "
             "building."},
    {"id": "earth.bridge_long", "dims": ("long", "big"), "noun": "bridge", "holder": ("danyang",),
     "text": "The Danyang-Kunshan Grand Bridge in China is the longest bridge in the world, a 164 km (102 "
             "mile) viaduct carrying the high-speed railway between Shanghai and Nanjing. The longest "
             "bridge over water is Louisiana's Lake Pontchartrain Causeway, about 38 km (24 miles)."},
    {"id": "earth.wall_long", "dims": ("long", "big"), "noun": "wall", "holder": ("great wall",),
     "text": "The Great Wall of China is the longest wall ever built: counting all its branches, built over "
             "about 2,000 years, it stretches about 21,000 km (13,000 miles). Despite the myth, it can't be "
             "seen from space with the naked eye."},
    {"id": "earth.statue_tall", "dims": ("tall", "big", "high"), "noun": "statue", "holder": ("statue of unity",),
     "text": "The Statue of Unity in Gujarat, India, is the tallest statue in the world, at 182 meters (597 "
             "feet), about twice the height of the Statue of Liberty with its pedestal. It shows Sardar "
             "Vallabhbhai Patel, a leader of India's independence movement."},
    {"id": "earth.pyramid_big", "dims": ("big", "tall", "high"), "noun": "pyramid",
     "holder": ("great pyramid", "giza", "khufu"),
     "text": "The Great Pyramid of Giza in Egypt is the largest of the Egyptian pyramids, built for Pharaoh "
             "Khufu about 4,500 years ago and originally 146 meters (481 feet) tall. By volume, the Great "
             "Pyramid of Cholula in Mexico, now under a hill, is even bigger."},
    {"id": "earth.pyramid_old", "dims": ("old", "first"), "noun": "pyramid", "holder": ("djoser",),
     "text": "The Pyramid of Djoser at Saqqara, Egypt, is the oldest known pyramid, built around 2670 BC by "
             "the architect Imhotep as a stack of six stone steps. The smooth-sided pyramids of Giza came "
             "about a century later."},
    {"id": "earth.tunnel_long", "dims": ("long",), "noun": "tunnel", "holder": ("gotthard",),
     "text": "The Gotthard Base Tunnel in Switzerland is the longest railway tunnel in the world, 57 km (35 "
             "miles) under the Alps, opened in 2016. The longest road tunnel is the Laerdal Tunnel in "
             "Norway, 24.5 km (15 miles)."},
    {"id": "earth.railway_long", "dims": ("long",), "noun": "railway", "holder": ("trans siberian",),
     "text": "The Trans-Siberian Railway is the longest railway line in the world, about 9,289 km (5,772 "
             "miles) from Moscow to Vladivostok, crossing eight time zones in about a week of nonstop "
             "travel."},
    {"id": "earth.road_long", "dims": ("long",), "noun": "road", "holder": ("pan american",),
     "text": "The Pan-American Highway is the longest road in the world, about 30,000 km (19,000 miles) from "
             "Alaska to the southern tip of Argentina, broken only by about 100 km of rainforest at the "
             "Darién Gap between Panama and Colombia."},
    {"id": "earth.ship_big", "dims": ("big", "long"), "noun": "ship", "holder": ("seawise giant",),
     "text": "The largest ship ever built was the supertanker Seawise Giant, 458 meters (1,504 feet) long, "
             "scrapped in 2010. Today's biggest are container ships about 400 meters (1,300 feet) long, "
             "and the largest cruise ships, Royal Caribbean's Icon class, are about 365 meters (1,200 feet)."},

    # ---- natural disasters ----
    {"id": "earth.earthquake_strong", "dims": ("strong", "big"), "noun": "earthquake", "holder": ("valdivia", "chile"),
     "text": "The strongest earthquake ever recorded struck near Valdivia, Chile, on May 22, 1960, at "
             "magnitude 9.5. It set off a tsunami that crossed the Pacific and caused damage as far away "
             "as Hawaii and Japan."},
    {"id": "earth.earthquake_deadly", "dims": ("deadly",), "noun": "earthquake", "holder": ("shaanxi",),
     "text": "The deadliest earthquake on record struck Shaanxi, China, in 1556, killing about 830,000 "
             "people, many in cave homes that collapsed. In modern times, the 2010 Haiti earthquake killed "
             "more than 100,000."},
    {"id": "earth.hurricane_strong", "dims": ("strong", "fast"), "noun": "hurricane", "holder": ("patricia",),
     "text": "Hurricane Patricia, off Mexico's Pacific coast in October 2015, had the strongest winds ever "
             "measured in a hurricane, about 345 km/h (215 mph). It weakened quickly before landfall, which "
             "spared many lives."},
    {"id": "earth.hurricane_big", "dims": ("big",), "noun": "hurricane", "holder": ("tip", "typhoon tip"),
     "text": "Typhoon Tip, over the western Pacific in 1979, was the largest tropical cyclone ever recorded, "
             "about 2,220 km (1,380 miles) across, nearly half the width of the United States."},
    {"id": "space.storm_big", "dims": ("big", "strong"), "noun": "hurricane", "where": ("space",),
     "holder": ("great red spot",),
     "text": "Jupiter's Great Red Spot is the biggest storm in the solar system, a swirling high-pressure "
             "storm wider than Earth that has been raging for at least 190 years, with winds of about "
             "430 km/h (270 mph)."},
    {"id": "earth.hurricane_deadly", "dims": ("deadly",), "noun": "hurricane", "holder": ("bhola",),
     "text": "The deadliest tropical cyclone on record was the 1970 Bhola cyclone, which killed an "
             "estimated 300,000 to 500,000 people in what is now Bangladesh, mostly from its storm surge."},
]
