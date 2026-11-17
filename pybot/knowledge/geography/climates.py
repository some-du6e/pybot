"""The climate of countries, US states and big regions, for pybot/modules/place_climate.py.

CLIMATES maps a place's display name in pybot/knowledge/geography/capitals.py (its names and aliases
are matched from there) to one or two sentences: the kind of climate first, then the seasons and one
number. REGIONS adds places that table lacks, as {display name: [aliases]}; their text is in
CLIMATES too. Keep each text under about 400 characters."""

REGIONS = {
    "Antarctica": ["antarctica", "the antarctic", "antarctic", "the south pole", "south pole"],
    "the Sahara": ["the sahara", "sahara", "sahara desert", "the sahara desert"],
    "the Arctic": ["the arctic", "arctic", "the north pole", "north pole", "the arctic circle"],
    "Siberia": ["siberia"],
    "the Caribbean": ["the caribbean", "caribbean", "the caribbean islands", "caribbean islands"],
    "Scandinavia": ["scandinavia", "the nordic countries", "nordic countries"],
    "the Mediterranean": ["the mediterranean", "mediterranean region", "the mediterranean region"],
    "the Amazon": ["the amazon", "amazon rainforest", "the amazon rainforest", "amazon basin", "the amazon basin"],
    "the Middle East": ["the middle east", "middle east"],
    "Southeast Asia": ["southeast asia", "south east asia"],
    "Patagonia": ["patagonia"],
}

# Cities whose country's text fits them, matched as more names for that place.
ALIASES = {
    "the United Arab Emirates": ["dubai", "abu dhabi"],
    "Singapore": ["singapore city"],
}

CLIMATES = {
    # ---- the Americas ----
    "the United States": "The US is so big it has almost every climate: humid subtropical in the Southeast, hot "
                         "desert in the Southwest, Mediterranean in California, mild and rainy in the Pacific "
                         "Northwest, continental with cold, snowy winters in the Midwest and Northeast, subarctic in "
                         "Alaska and tropical in Hawaii and southern Florida.",
    "Canada": "Most of Canada has a continental or subarctic climate: warm summers and long, cold, snowy winters, "
              "often below -20 °C (-4 °F) on the Prairies and in the north. The west coast around Vancouver is "
              "milder and rainy with little snow, and the far north is Arctic tundra.",
    "Mexico": "Mexico ranges from hot desert in the north to tropical in the south and along the coasts, with a "
              "rainy season from about June to October. The central highlands, including Mexico City at 2,240 m, "
              "are mild all year, with warm days and cool nights.",
    "Brazil": "Most of Brazil is tropical: hot and humid all year, with the Amazon rainforest in the north getting "
              "rain almost daily. The south, around São Paulo and Porto Alegre, is subtropical, with warm summers "
              "and cooler winters, and the interior of the northeast is hot and dry.",
    "Argentina": "Argentina runs from the hot, humid subtropical north through the temperate Pampas around Buenos "
                 "Aires, with hot summers and mild winters, to cold, windy Patagonia in the south. The Andes in the "
                 "west are high and dry, and the seasons are the reverse of the Northern Hemisphere's.",
    "Chile": "Chile is so long it has nearly every climate: the Atacama in the north is one of the driest deserts "
             "on Earth, the middle around Santiago is Mediterranean, with dry summers and rainy winters, and the "
             "south is cool, wet and windy, ending in icy Patagonia.",
    "Peru": "Peru has three main climates: the coast, including Lima, is a mild, cloudy desert with almost no rain; "
            "the Andes are cool to cold, with a rainy season from December to March; and the Amazon in the east is "
            "hot, humid and rainy all year.",
    "Colombia": "Colombia sits near the equator, so temperatures barely change through the year and altitude "
                "decides the climate: the coasts and the Amazon are hot and humid, Medellín is springlike at about "
                "1,500 m, and Bogotá, at 2,600 m, is cool, around 14 °C (57 °F). Most areas have two rainy seasons.",
    "Ecuador": "Ecuador sits on the equator, so altitude sets the climate: the coast is hot and humid, Quito, at "
               "2,850 m, is mild and springlike all year, around 10 to 20 °C, the Amazon is hot and rainy, and the "
               "Galápagos are dry and mild.",
    "Cuba": "Cuba is tropical: warm to hot all year, around 25 to 32 °C (77 to 90 °F), with a dry season from "
            "November to April and a hot, rainy season from May to October, when hurricanes can strike.",
    "Jamaica": "Jamaica is tropical and warm all year, about 27 to 32 °C (81 to 90 °F) on the coast, cooled by sea "
               "breezes. Its rainiest months are May and September to November, and hurricane season runs from June "
               "to November.",
    "Costa Rica": "Costa Rica is tropical, with a dry season from December to April and a green, rainy season from "
                  "May to November. The coasts are hot and humid, the central valley around San José is mild and "
                  "springlike all year, and the cloud forests in the mountains are cool.",
    # ---- US states ----
    "Alaska": "Alaska ranges from mild and rainy in the southeast panhandle, to subarctic in the interior, where "
              "Fairbanks swings from about -40 °C (-40 °F) in winter to 30 °C (86 °F) in summer, to Arctic tundra "
              "in the far north. Summers bring nearly 24 hours of daylight.",
    "Hawaii": "Hawaii is warm all year, around 24 to 31 °C (75 to 88 °F) at sea level, with little change between "
              "summer and winter. Trade winds keep it pleasant; the windward northeast sides of the islands are "
              "rainy and green, the leeward sides sunny and dry, and the highest peaks can get snow.",
    "California": "California is mostly Mediterranean: warm to hot, dry summers and mild, rainy winters along the "
                  "coast. The inland valleys get hotter summers, the Sierra Nevada gets heavy snow, and the "
                  "southeast, including Death Valley, is hot desert.",
    "Florida": "Florida is humid subtropical in the north and center and tropical at the southern tip and the Keys: "
               "hot, humid summers with almost daily afternoon thunderstorms, and mild, sunny winters. Hurricane "
               "season runs from June to November.",
    "Texas": "Texas is big and varied: the east is humid subtropical, with hot, sticky summers and mild winters, the "
             "west is semi-desert, hot and dry, and the Panhandle in the north gets colder winters with some snow. "
             "Summers across the state are long and hot, often above 35 °C (95 °F).",
    "New York": "New York has a humid continental climate: hot, humid summers around 28 to 30 °C (82 to 86 °F), "
                "cold winters around freezing with some snowstorms, and rain spread through the year. Upstate is "
                "colder and snowier, especially near the Great Lakes.",
    "Arizona": "Arizona is mostly hot desert: Phoenix has some of the hottest summers in the US, often above 40 °C "
               "(104 °F), with mild, sunny winters, and a summer monsoon brings thunderstorms. The higher north, "
               "around Flagstaff and the Grand Canyon rim, is cooler, with snowy winters.",
    "Colorado": "Colorado has a dry, sunny highland climate: warm summers with afternoon thunderstorms and cold, "
                "snowy winters in the mountains, while Denver and the plains get mild, sunny spells even in winter. "
                "The weather can change fast.",
    # ---- Europe ----
    "the United Kingdom": "The UK has a mild, damp oceanic climate: cool summers around 20 °C (68 °F), winters that "
                          "rarely fall far below freezing, and rain spread through the year, heaviest in the west and "
                          "in Scotland. The weather changes quickly, so a sunny morning can turn showery by lunch.",
    "England": "England has a mild, damp oceanic climate: cool summers around 20 to 22 °C (68 to 72 °F), winters "
               "that rarely fall far below freezing, and rain spread through the year, more in the west than the "
               "east. The weather changes quickly, often several times a day.",
    "Scotland": "Scotland has a cool, wet oceanic climate: mild summers around 15 to 19 °C (59 to 66 °F), chilly, "
                "windy winters with snow in the Highlands, and plenty of rain, especially in the west.",
    "Ireland": "Ireland has a mild, wet oceanic climate: cool summers around 18 to 20 °C (64 to 68 °F), mild winters "
               "that rarely freeze, and rain on more days than not, especially in the west. That steady rain is why "
               "it's so green.",
    "France": "France is mostly temperate: the northwest is mild and rainy, the east and center have warmer summers "
              "and colder winters, and the south along the Mediterranean has hot, dry summers and mild winters. The "
              "Alps and Pyrenees are cold and snowy in winter.",
    "Spain": "Spain is one of Europe's sunniest countries. The east and south have a Mediterranean climate with hot, "
             "dry summers and mild winters, the interior around Madrid has very hot summers and chilly winters, and "
             "the north coast is green, mild and rainy.",
    "Portugal": "Portugal has a Mediterranean climate: warm to hot, dry summers and mild, rainy winters, with lots "
                "of sunshine, especially in the Algarve in the south. The north is cooler and wetter, and the "
                "Atlantic keeps the coast from getting too hot.",
    "Italy": "Italy is mostly Mediterranean: hot, dry summers and mild, wet winters, especially in the south and on "
             "Sicily and Sardinia. The north, around Milan and the Po Valley, has hotter, humid summers and cold, "
             "foggy winters, and the Alps get heavy snow.",
    "Germany": "Germany has a temperate climate: warm summers around 22 to 25 °C (72 to 77 °F), cool to cold winters "
               "near freezing, and rain spread through the year. The northwest is milder and damper, while the east "
               "and south swing more between summer and winter, with snow in the Alps.",
    "the Netherlands": "The Netherlands has a mild oceanic climate: cool summers around 20 to 22 °C (68 to 72 °F), "
                       "mild winters near or just above freezing, frequent wind, and rain or drizzle spread "
                       "throughout the year.",
    "Belgium": "Belgium has a mild, damp oceanic climate: cool summers around 22 °C (72 °F), winters from about "
               "freezing to 6 °C, and cloud and rain spread through the year.",
    "Switzerland": "Switzerland's climate depends on altitude: lowland cities like Zurich and Geneva have warm "
                   "summers and cold winters, while the Alps are cold and snowy for much of the year. South of the "
                   "Alps, around Lugano, it's milder and sunnier.",
    "Austria": "Austria has a mostly continental climate: warm summers and cold winters, with lots of snow in the "
               "Alps, which cover most of the country. Vienna in the east is drier and sunnier, with hot spells in "
               "summer.",
    "Greece": "Greece has a classic Mediterranean climate: hot, dry, sunny summers, often above 30 °C (86 °F), and "
              "mild, rainy winters. The northern mountains get cold and snowy in winter, while the islands stay "
              "milder and are often windy.",
    "Turkey": "Turkey's southern and western coasts are Mediterranean, with hot, dry summers and mild, wet winters, "
              "and the Black Sea coast is mild and rainy all year. The central plateau around Ankara has hot, dry "
              "summers and cold, snowy winters, and the east is colder still.",
    "Norway": "Norway's coast is mild for its latitude thanks to the Gulf Stream: cool summers, winters around "
              "freezing and lots of rain, especially around Bergen. Inland and in the north it's much colder, with "
              "long, snowy winters, the midnight sun in summer and polar night in winter.",
    "Sweden": "Sweden has cold winters and mild summers. The south is temperate, with winters near freezing, while "
              "the north, inside the Arctic Circle, is subarctic, with long, snowy winters well below -10 °C (14 °F) "
              "and the midnight sun in June.",
    "Finland": "Finland has long, cold winters and short, mild summers. Winters average below freezing everywhere "
               "and reach -30 °C (-22 °F) in Lapland in the north, where snow lies for over half the year, while "
               "summers are around 20 °C (68 °F) with very long days.",
    "Denmark": "Denmark has a mild, breezy oceanic climate: cool summers around 20 °C (68 °F), winters around "
               "freezing, and rain or drizzle in every season. Being low and surrounded by sea, it's often windy.",
    "Iceland": "Iceland is cooler than you'd think in summer and milder than you'd think in winter: the Gulf Stream "
               "keeps Reykjavík around 0 °C (32 °F) in winter and 11 to 13 °C (52 to 55 °F) in summer. It's windy, "
               "wet and changeable, with colder, snowier weather inland and in the north.",
    "Russia": "Most of Russia has a continental or subarctic climate: short, warm summers and long, very cold "
              "winters, with Moscow around -10 °C (14 °F) in January and Siberia often below -40 °C. The far north is "
              "Arctic tundra, while the Black Sea coast around Sochi is mild and subtropical.",
    "Poland": "Poland has a temperate climate with continental touches: warm summers around 24 °C (75 °F), cold "
              "winters around or below freezing with some snow, and the most rain in summer. The east and the "
              "mountains in the south are colder.",
    # ---- Africa and the Middle East ----
    "Egypt": "Egypt has a hot desert climate: almost no rain, very hot summers often above 35 °C (95 °F), and mild, "
             "sunny winters around 20 °C (68 °F). The Mediterranean coast around Alexandria is a little cooler with "
             "some winter rain, and the south around Aswan is the hottest and driest.",
    "Morocco": "Morocco's coast has a mild Mediterranean climate, with warm, dry summers and wet winters, while "
               "inland cities like Marrakech get very hot summers. The Atlas Mountains have snow in winter, and the "
               "south and east fade into the hot, dry Sahara.",
    "Kenya": "Kenya is tropical but varied: the coast around Mombasa is hot and humid, while the highlands, including "
             "Nairobi at about 1,700 m, are mild all year, around 20 to 25 °C (68 to 77 °F) by day. The long rains "
             "come from March to May and the short rains in November, and the north is hot and dry.",
    "Tanzania": "Tanzania is tropical: the coast and Zanzibar are hot and humid, the central plateau is drier, and "
                "the highlands around Kilimanjaro are cooler. The long rains come from March to May and the short "
                "rains in November and December.",
    "Ethiopia": "Ethiopia is tropical but high: much of it is a plateau above 2,000 m, so places like Addis Ababa are "
                "mild all year, around 20 to 25 °C (68 to 77 °F) by day, with the main rains from June to September. "
                "The lowlands, like the Danakil Depression, are among the hottest places on Earth.",
    "South Africa": "South Africa is mostly sunny and mild: Cape Town has a Mediterranean climate with dry summers "
                    "and rainy winters, Durban and the east coast are subtropical and humid, and the high interior "
                    "around Johannesburg has warm, stormy summers and dry, cool winters. Seasons are the reverse of "
                    "Europe's.",
    "Nigeria": "Nigeria is tropical and hot all year. The south is humid, with a long rainy season from about April "
               "to October, while the north is drier, with a short rainy season and the dusty Harmattan wind from the "
               "Sahara in winter.",
    "Saudi Arabia": "Saudi Arabia has a hot desert climate: summers are extremely hot and dry, often above 45 °C "
                    "(113 °F) in Riyadh, while winters are mild. The Red Sea coast around Jeddah is hot and humid, "
                    "and the southwest highlands are cooler and get some rain.",
    "the United Arab Emirates": "The UAE has a hot desert climate: summers from June to September are scorching and "
                                "humid, often 40 to 45 °C (104 to 113 °F), while winters are warm and pleasant, around "
                                "20 to 28 °C. Rain is rare, falling on only a few days a year.",
    "Israel": "Israel has a Mediterranean climate along the coast and in the north, with hot, dry summers and mild, "
              "rainy winters, while the south, including the Negev, is desert. Jerusalem, in the hills, is cooler and "
              "sometimes even sees snow in winter.",
    "Iran": "Iran is mostly arid: hot, dry summers and cold winters on the central plateau, with deserts in the "
            "interior. The Caspian Sea coast in the north is mild and rainy, and the Persian Gulf coast in the south "
            "is very hot and humid.",
    # ---- Asia and Oceania ----
    "India": "India's climate is ruled by the monsoon: hot, dry weather from March to May, often above 40 °C "
             "(104 °F) on the plains, then heavy rains from June to September, and a cooler, dry winter. The "
             "Himalayas in the north are cold, the south stays hot and humid, and the northwest is desert.",
    "Pakistan": "Pakistan is mostly hot and dry: the plains have scorching summers, often above 40 °C (104 °F), mild "
                "winters and a monsoon in July and August, while the far north, in the Himalayas and Karakoram, has "
                "cold winters and some of the world's highest mountains.",
    "Nepal": "Nepal's climate depends on altitude: the southern plains are hot and humid, Kathmandu at about 1,400 m "
             "is mild, with warm summers and cool winters, and the Himalayas are freezing. The monsoon brings most of "
             "the year's rain from June to September.",
    "China": "China is huge, so its climate varies: the north, including Beijing, has hot summers and cold, dry "
             "winters; the south, around Guangzhou and Hong Kong, is subtropical, hot and humid with typhoons; and "
             "the west has deserts and the high, cold Tibetan Plateau. Most rain falls in summer.",
    "Mongolia": "Mongolia has an extreme continental climate: long, bitterly cold winters, with Ulaanbaatar, the "
                "world's coldest capital, averaging about -20 °C (-4 °F) in January, and short, warm summers. It's "
                "dry and sunny, with the Gobi Desert in the south.",
    "Japan": "Japan has four distinct seasons: hot, humid summers with a rainy season in June and typhoons in late "
             "summer, and cold winters, with heavy snow in Hokkaido and on the Sea of Japan side. Spring and autumn "
             "are mild, and Okinawa in the far south is subtropical.",
    "South Korea": "South Korea has four distinct seasons: hot, humid summers with a monsoon rainy season in July, "
                   "and cold, dry winters, often below freezing in Seoul. Spring and autumn are short, mild and sunny, "
                   "and Jeju Island in the south is milder.",
    "Thailand": "Thailand is tropical and hot all year, with three seasons: a cooler, dry season from November to "
                "February, a very hot season from March to May, when Bangkok often tops 35 °C (95 °F), and a rainy "
                "monsoon season from June to October.",
    "Vietnam": "Vietnam is tropical in the south, hot all year with a rainy season from May to October, while the "
               "north, around Hanoi, has hot, humid summers and cool winters. The central coast gets its heaviest "
               "rain and typhoons in autumn.",
    "Indonesia": "Indonesia sits on the equator, so it's hot and humid all year, around 27 to 32 °C (81 to 90 °F) on "
                 "the coasts, with a wet season from about November to March and a drier one from April to October. "
                 "The mountains are cooler, and the rainforests get rain almost daily.",
    "the Philippines": "The Philippines is tropical: hot and humid all year, around 25 to 32 °C (77 to 90 °F), with a "
                       "dry season from about December to May and a rainy season from June to November, when "
                       "typhoons often strike.",
    "Singapore": "Singapore lies just north of the equator, so it's hot, humid and rainy all year: around 25 to 32 °C "
                 "(77 to 90 °F) every day, with short, heavy thunderstorms most afternoons and the wettest months "
                 "from November to January.",
    "Malaysia": "Malaysia is tropical and humid all year, around 25 to 33 °C (77 to 91 °F), with plenty of rain from "
                "two monsoons; the east coast is wettest from November to February. Highland areas, like the Cameron "
                "Highlands, are cooler.",
    "Australia": "Most of Australia is dry: the vast interior is hot desert or semi-desert. The tropical north around "
                 "Darwin is hot, with a wet summer and dry winter, the southeast and southwest, including Sydney, "
                 "Melbourne and Perth, are temperate or Mediterranean, and Tasmania is cool and wet. Seasons are the "
                 "reverse of the Northern Hemisphere's.",
    "New Zealand": "New Zealand has a mild, temperate climate with rain through the year: warm summers around 20 to "
                   "25 °C (68 to 77 °F) and cool winters. The north is subtropical and milder, the south cooler, with "
                   "snow on the Southern Alps, and the west coast is very wet.",
    # ---- regions ----
    "Antarctica": "Antarctica is the coldest, windiest and driest continent: the yearly average is about -10 °C "
                  "(14 °F) on the coast and -49 °C (-56 °F) at the South Pole, and the record low is -89 °C. It gets "
                  "so little snow that most of it counts as a desert.",
    "the Sahara": "The Sahara is a hot desert: summer days often reach 40 to 45 °C (104 to 113 °F), but nights can be "
                  "cool and winter nights near freezing. Most of it gets less than 100 mm (4 inches) of rain a year, "
                  "and some areas go years without any.",
    "the Arctic": "The Arctic is cold all year: winters average around -30 °C (-22 °F), with weeks of polar night, "
                  "and summers hover around 0 to 10 °C under the midnight sun. It's dry, with little snowfall, and "
                  "it's warming about four times faster than the rest of the world.",
    "Siberia": "Siberia has one of the harshest climates on Earth: winters often fall below -40 °C (-40 °F), and "
               "Oymyakon has hit -68 °C, while short summers can be surprisingly warm, around 20 to 30 °C. Most of it "
               "is subarctic forest, the taiga, with permafrost underground.",
    "the Caribbean": "The Caribbean is tropical: warm to hot all year, around 25 to 32 °C (77 to 90 °F), with steady "
                     "trade winds, a drier season from December to April and a wetter, stormier season from June to "
                     "November, when hurricanes can hit.",
    "Scandinavia": "Scandinavia has cold winters and mild summers. The coasts of Norway and Denmark are kept mild and "
                   "wet by the Atlantic, while inland Sweden and the far north, inside the Arctic Circle, have long, "
                   "snowy winters, the midnight sun in summer and polar night in winter.",
    "the Mediterranean": "The Mediterranean gave its name to the Mediterranean climate: hot, dry, sunny summers and "
                         "mild, rainy winters, around the coasts of Spain, France, Italy, Greece, Turkey and North "
                         "Africa. California, central Chile, Cape Town and southwest Australia have the same climate.",
    "the Amazon": "The Amazon rainforest is hot and humid all year, around 26 to 32 °C (79 to 90 °F), with heavy rain "
                  "on most days, about 2,000 to 3,000 mm a year. Many areas have a wetter season from December to "
                  "May, when the rivers flood the forest.",
    "the Middle East": "Most of the Middle East is hot and dry, desert or semi-desert, with very hot summers, often "
                       "above 40 °C (104 °F), and mild winters. The Mediterranean coasts of Lebanon, Israel and Syria "
                       "get winter rain, and the mountains of Turkey and Iran have cold, snowy winters.",
    "Southeast Asia": "Southeast Asia is tropical: hot and humid all year, around 25 to 33 °C (77 to 91 °F), with the "
                      "year split into dry and rainy monsoon seasons rather than summer and winter. The northern "
                      "parts, like Hanoi and northern Thailand, have a cooler dry season from November to February.",
    "Patagonia": "Patagonia, at the southern tip of Argentina and Chile, is cool and famously windy: summers are mild, "
                 "around 10 to 20 °C (50 to 68 °F), and winters cold with snow in the mountains. The Andes side is wet "
                 "and glaciated, while the eastern steppe is dry.",
}
