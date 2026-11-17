"""Travel: kinds of trip with named destinations (honeymoons, winter sun, northern lights, diving,
food and history trips, group trips, seasonal getaways). Answered by modules/examples.py.

Most rows pair the trip kind ("honeymoon*") with generic trip nouns ("destination*", "getaway*")
in `any` and require the kind in an `also` group, so both "What are some good honeymoon
destinations?" and "We're planning our honeymoon. Any suggestions?" land here.

weight -0.04 puts a bare ask answered from context at 0.60, a tie that the destinations module
wins (higher priority) when the message names a place it knows ("our honeymoon in Italy").
Broad rows elsewhere yield to these on specificity (more content words in the matched phrase).

The examples module never answers "where" asks ("Where should we go for our honeymoon?",
"Where can I see the northern lights?"), so each row also gets a knowledge twin in ENTRIES:
the row's trip-kind phrases plus "where" and a go/visit/see word, at about 0.59, the same reply.
"""

# Generic trip nouns: one of these (or the kind itself) must be in the ask clause.
TRIP = ["destination*", "place*", "spot*", "getaway*", "vacation*", "holiday*", "trip*", "where to go",
        "location*", "escape*"]

# Not a trip at all: date nights, gifts, media, school.
NOT_TRIP = ["near me", "nearby", "in my area", "game*", "song*", "playlist*", "movie*", "film*", "books",
            "novel*", "podcast*", "recipe*", "gift*", "present*", "card*", "pack*", "bring", "wear",
            "outfit*", "clothes", "budget tip*", "insurance"]

# The where-ask twins: "where" plus a word that makes it about going somewhere. Animals and
# nature go places too ("Where do birds go to escape the cold?"): those are school questions.
GO = TRIP + ["go", "going", "travel*", "visit*", "see", "spend", "head", "fly", "celebrate", "take", "best"]
NOT_WHERE = ["come from", "came from", "originat*", "tradition*", "history of", "word", "buy", "shop*",
             "order", "find a job", "live", "living", "move to", "study", "studying", "work", "today",
             "tonight", "tomorrow", "this weekend", "right now", "around here", "in town", "bird*", "animal*",
             "bear", "bears", "butterfl*", "geese", "goose", "duck*", "whale*", "fish", "insect*", "bees",
             "bats", "squirrel*", "frog*", "turtle*", "snake*", "penguin*", "salmon", "migrat*", "hibernat*",
             "plant*", "tree*", "monarch*", "they go", "does it go",
             # chores at home: "I'm cleaning my house for the holidays. Where should I start?"
             "clean*", "tidy*", "declutter*", "decorat*", "my house", "the house", "my apartment", "host*",
             "cook*", "bake*", "baking"]

_TWINS = []


def _row(key, kind, answer, also=None, extra_any=(), extra_not=(), weight=-0.04, where=None):
    row = {"id": "travel." + key, "any": list(kind) + list(extra_any) + TRIP,
           "also": [also if also is not None else list(kind)], "not": NOT_TRIP + list(extra_not),
           "weight": weight, "answers": [answer]}
    _TWINS.append({"id": row["id"] + ".where", "any": list(where if where is not None else kind),
                   "also": [["where"], GO], "not": row["not"] + NOT_WHERE, "weight": -0.1,
                   "answers": [answer]})
    return row


LISTS = [
    _row("honeymoon", ["honeymoon*", "romantic getaway*", "romantic destination*", "romantic trip*",
                       "romantic vacation*", "romantic holiday*", "romantic weekend*", "romantic escape*",
                       "couples getaway*", "couples trip*", "couples vacation*", "couples resort*", "babymoon*"],
         "Dreamy honeymoon and romantic spots include the Maldives and Bora Bora for overwater villas, "
         "Santorini and the Amalfi Coast for sunset views, Bali for beaches and jungle resorts, Maui, St. Lucia "
         "with its twin Pitons, Tuscany and Paris. For a shorter getaway, a wine-country inn or a cabin with a "
         "hot tub is just as romantic.",
         also=["honeymoon*", "romantic*", "romance", "couples", "anniversary", "for two", "babymoon*",
               "wife and i", "husband and i", "partner and i", "girlfriend and i", "boyfriend and i",
               "just the two of us"],
         extra_any=["resort*"],
         extra_not=["kids", "children", "family", "families", "dinner*", "restaurant*", "date night*",
                    "date idea*", "propos*", "ring*", "wedding venue*", "party", "parties", "picnic*", "local*",
                    "in town", "in my city", "around here", "date spot*"],
         where=["honeymoon*", "romantic getaway*", "romantic trip*", "romantic vacation*", "romantic weekend*",
                "romantic holiday*", "romantic escape*", "babymoon*", "for our anniversary",
                "anniversary trip*", "anniversary getaway*", "couples getaway*", "couples trip*"]),
    _row("winter_sun", ["somewhere warm", "somewhere warmer", "somewhere sunny", "somewhere hot",
                        "warm destination*", "warm weather destination*", "warm place*", "warm getaway*",
                        "warm vacation*", "warm holiday*", "warm countr*", "sunny destination*",
                        "sunny place*", "winter sun", "escape the cold", "escape winter"],
         "Warm winter escapes include the Caribbean (Aruba, Barbados, Turks and Caicos), Cancun and the Riviera "
         "Maya, Hawaii, Florida and the Keys, Costa Rica in its dry season, the Canary Islands, with highs "
         "around 21°C (70°F) even in January, Thailand and Dubai. December to April is peak season for most of "
         "them, so book early.",
         also=["warm", "warmer", "warmth", "sunny", "sunshine", "hot weather", "escape the cold",
               "get away from the cold", "winter sun"],
         extra_not=["coat*", "jacket*", "heat*", "home", "house", "beach*", "tropical"],
         where=["somewhere warm", "somewhere warmer", "somewhere sunny", "somewhere hot", "winter sun",
                "escape the cold", "get away from the cold"]),
    _row("winter_trips", ["winter destination*", "winter vacation*", "winter getaway*", "winter trip*",
                          "winter holiday destination*", "snowy destination*", "winter wonderland*",
                          "places to visit in winter", "places to go in winter", "christmas vacation*",
                          "christmas getaway*", "christmas trip*", "christmas destination*"],
         "For a snowy winter trip, try Banff and Lake Louise in Canada, Quebec City's Winter Carnival, Finnish "
         "Lapland for the Northern Lights and husky rides, the Swiss and Austrian Alps, the Christmas markets of "
         "Vienna, Prague and Strasbourg, or ski towns like Aspen and Park City. If you'd rather escape the cold, "
         "the Caribbean, Mexico and Hawaii stay warm all winter.",
         also=["winter", "snowy", "december", "january", "february", "christmas", "the holidays"],
         extra_not=["warm", "warmer", "sunny", "tropical", "beach*", "escape the cold", "ski resort*", "skiing",
                    "camping", "coat*", "jacket*", "boots", "tire*", "car", "driving", "kids", "children", "son",
                    "daughter", "bored", "home"],
         where=["winter destination*", "winter vacation*", "winter getaway*", "winter trip*", "snowy destination*",
                "winter wonderland*", "this winter", "for christmas", "over christmas", "for the holidays",
                "christmas vacation*", "christmas trip*", "christmas getaway*"]),
    _row("summer_trips", ["summer destination*", "summer vacation destination*", "summer getaway*",
                          "summer trip*", "summer holiday destination*", "places to visit in summer",
                          "places to go in summer", "summer travel*"],
         "Classic summer trips are the Greek islands, Italy's Amalfi Coast, Croatia's Dalmatian coast, Iceland "
         "and Norway's fjords under the midnight sun, the Canadian Rockies, Alaska, and US favorites like Maine, "
         "Cape Cod and national parks such as Glacier and Yellowstone. June to August is peak season, so book "
         "flights and stays early.",
         also=["summer", "june", "july", "august"],
         extra_not=["kids", "children", "family", "families", "son", "daughter", "teen*", "bored", "camp",
                    "camps", "job*", "intern*", "school", "reading", "beach*", "home"],
         where=["summer destination*", "summer getaway*", "summer trip*", "summer travel*", "this summer",
                "for summer vacation", "on summer vacation"]),
    _row("scuba", ["scuba*", "diving", "dive site*", "dive spot*", "dive destination*", "places to dive",
                   "dive trip*"],
         "Top scuba diving spots are the Great Barrier Reef in Australia, Raja Ampat in Indonesia, the Red Sea "
         "off Egypt, Palau, Cozumel in Mexico, Bonaire, the Maldives for manta rays and whale sharks, and "
         "Belize's Great Blue Hole. To learn, get PADI Open Water certified somewhere calm and warm, like Koh "
         "Tao in Thailand or Roatán in Honduras.",
         also=["scuba*", "diving", "dive", "dives", "divers"],
         extra_not=["gear", "equipment", "mask*", "wetsuit*", "watch*", "computer*", "brand*", "sky diving",
                    "skydiving", "cliff diving", "high diving", "springboard", "olympic*", "dumpster", "board*",
                    "pool*", "backyard", "platform", "competition*"]),
    _row("snorkeling", ["snorkel*"],
         "Great snorkeling spots are Hanauma Bay and Molokini in Hawaii, the Great Barrier Reef, Cozumel and the "
         "Riviera Maya in Mexico, the Maldives, the Florida Keys, Belize's Hol Chan reserve, the Virgin Islands "
         "and the Galápagos. Go in the morning when the water is calmest, and wear reef-safe sunscreen.",
         extra_not=["gear", "equipment", "mask*", "fins", "brand*"]),
    _row("northern_lights", ["northern lights", "aurora*"],
         "The best places to see the Northern Lights are Tromsø and the Lofoten Islands in Norway, Abisko in "
         "Swedish Lapland, Rovaniemi and the rest of Finnish Lapland, Iceland, Fairbanks in Alaska and "
         "Yellowknife in Canada. Go between September and March, get away from city lights on a clear, dark "
         "night, and check an aurora forecast app.",
         extra_any=["countr*"],
         extra_not=["cause*", "science", "made of", "color*", "colour*", "solar wind", "camera*", "photo*",
                    "picture*", "settings"]),
    _row("glamping", ["glamping", "glamp*", "luxury camping"],
         "Popular glamping options are Under Canvas safari tents near Yellowstone, Zion, Moab and the Grand "
         "Canyon, Collective Retreats, AutoCamp's Airstream trailers in Yosemite and Cape Cod, and treehouses, "
         "yurts, domes and shepherd's huts listed on Hipcamp, Glamping Hub or Airbnb. Look for one with a real "
         "bed, a private bathroom and a fire pit.",
         extra_any=["site*", "option*"]),
    _row("wine_regions", ["wine region*", "wine countr*", "wine tour*", "wine tasting trip*", "wineries",
                          "winery", "vineyards", "vineyard", "wine destination*", "wine trip*", "wine getaway*"],
         "Famous wine regions to visit are Napa and Sonoma in California, Bordeaux, Burgundy and Champagne in "
         "France, Tuscany and Piedmont in Italy, Spain's Rioja, Portugal's Douro Valley, Mendoza in Argentina, "
         "Australia's Barossa Valley and South Africa's Stellenbosch. Book tastings ahead and use a tour or "
         "driver so nobody has to drive.",
         also=["wine*", "winery", "wineries", "vineyard*"],
         extra_any=["region*"],
         extra_not=["glass*", "pair*", "cheese", "cook*", "grape*", "red or white", "bottle*", "store*"],
         where=["wine region*", "wine countr*", "wine tour*", "wine tasting", "wineries", "vineyards",
                "wine trip*", "wine getaway*"]),
    _row("bucket_list", ["bucket list*", "once in a lifetime", "must see places", "must visit places",
                         "must see destination*", "must visit destination*", "places to see before",
                         "places to visit before", "dream destination*", "dream trip*", "dream vacation*",
                         "most beautiful places", "most beautiful destination*", "places in the world",
                         "destinations in the world", "best places to visit", "best places to travel",
                         "best destinations", "best travel destination*", "top destinations",
                         "top travel destination*"],
         "Classic bucket-list trips include Machu Picchu in Peru, the Great Wall of China, Petra in Jordan, a "
         "safari in the Serengeti, the Northern Lights in Iceland or Norway, Santorini's sunsets, Kyoto's "
         "temples, the Grand Canyon, the Great Barrier Reef and the pyramids of Giza. Pick the one that excites "
         "you most and plan it around the best season.",
         also=["bucket list*", "once in a lifetime", "must see", "must visit", "before i die", "dream*",
               "most beautiful", "in the world", "best places", "best destination*", "best travel",
               "top destination*", "top travel"],
         extra_not=["work", "job*", "live", "living", "retire*", "raise a family", "study", "kids", "family"]),
    _row("food_trips", ["foodie*", "food lover*", "food destination*", "culinary destination*",
                        "culinary trip*", "culinary vacation*", "food trip*", "food vacation*", "food cities",
                        "cities for food", "countries for food"],
         "Great trips for food lovers are Tokyo and Osaka for sushi and ramen, Bangkok and Hanoi for street "
         "food, Mexico City and Oaxaca for tacos and mole, Lima for ceviche, Bologna and Naples in Italy, Lyon, "
         "San Sebastián for pintxos, Istanbul, and New Orleans in the US. Book one special restaurant and eat "
         "the rest at markets and street stalls.",
         also=["foodie*", "food lover*", "culinary", "for food", "food scene*", "the food", "great food",
               "good food", "best food", "street food", "food destination*", "food trip*", "food vacation*",
               "food cities", "eat my way"],
         extra_any=["cities", "countr*"],
         extra_not=["restaurant*", "healthy", "diet*", "dog*", "cat*", "pet*", "cheap food", "baby", "kid*",
                    "cook*", "dish*", "meal*", "lunch*", "dinner*", "snack*", "groceries", "store*"]),
    _row("history_trips", ["historical destination*", "historic destination*", "historical place*",
                           "historic place*", "historical sites", "historic sites", "history buff*",
                           "history lover*", "cultural destination*", "cultural trip*", "culture trip*",
                           "historical trip*", "history trip*"],
         "For history and culture, Rome, Athens, Istanbul, Kyoto, Cairo and Luxor in Egypt, Cusco and Machu "
         "Picchu in Peru, Petra in Jordan, Jerusalem, Beijing and Prague are hard to beat. In the US, "
         "Washington, D.C., Boston, Philadelphia and Colonial Williamsburg bring early American history to life. "
         "A local guide at the big sites adds the stories behind the stones.",
         also=["history", "historical", "historic", "ancient", "ruins", "cultural", "culture"],
         extra_any=["cities", "countr*", "sites"],
         extra_not=["school", "class*", "homework", "test", "exam*", "essay*", "documentar*", "black history",
                    "family history", "art history", "pop culture", "company culture", "work culture",
                    "museum*"],
         where=["historical destination*", "historic destination*", "historical place*", "historic place*",
                "historical sites", "historic sites", "history buff*", "history lover*", "ancient ruins",
                "rich history", "lots of history", "cultural trip*", "cultural destination*"]),
    _row("group_trips", ["girls trip*", "girls getaway*", "girls weekend*", "guys trip*", "boys trip*",
                         "bachelor party", "bachelor parties", "bachelor weekend*", "bachelor trip*",
                         "bachelorette party", "bachelorette*", "stag do",
                         "stag party", "hen do", "hen party", "friends trip*", "group trip*",
                         "trip with friends", "trip with my friends", "vacation with friends",
                         "vacation with my friends", "getaway with friends"],
         "Fun group-trip spots are Nashville and New Orleans for live music and nightlife, Las Vegas, Miami and "
         "Austin, Scottsdale for pools and golf, Napa or Sonoma for a wine weekend, and Cancun, Tulum, Barcelona "
         "or Lisbon abroad. Rent a house together and agree on the budget early so nobody is surprised.",
         also=["girls", "guys", "boys", "bachelor party", "bachelor parties", "bachelor weekend*",
               "bachelor trip*", "bachelorette*", "stag", "hen do", "hen party", "with friends",
               "with my friends", "friends trip*", "group of friends", "group trip*", "my friends and i",
               "college friends", "best friends", "besties"],
         extra_any=["cities", "city", "weekend*"],
         extra_not=["kids", "children", "family", "families", "split*", "activit*", "things to do", "food",
                    "snack*", "degree*", "bachelor of", "bachelors in", "college", "university", "major*",
                    "career*", "job*", "school"],
         where=["girls trip*", "girls getaway*", "girls weekend*", "guys trip*", "boys trip*", "bachelor party",
                "bachelorette party", "bachelorette*", "stag do", "stag party", "hen do", "hen party",
                "friends trip*", "group trip*", "my friends and i", "group of friends"]),
    _row("spring_break", ["spring break*"],
         "Popular spring break spots are Cancun, Cabo San Lucas and Puerto Vallarta in Mexico, Punta Cana, the "
         "Bahamas, Miami Beach, Panama City Beach and South Padre Island. For families, Orlando's theme parks, "
         "San Diego and Washington, D.C. in cherry blossom season are favorites. Prices jump in March, so book "
         "early.",
         extra_not=["school", "homework", "study", "studying", "revision", "job*", "work*", "activit*",
                    "things to do"]),
    _row("eco_trips", ["eco tourism", "ecotourism", "eco friendly destination*", "eco destination*",
                       "sustainable destination*", "green destination*", "eco lodge*", "eco friendly trip*",
                       "eco friendly vacation*", "eco friendly travel*", "sustainable trip*", "sustainable vacation*",
                       "sustainable travel destination*", "eco travel*", "responsible travel destination*"],
         "Great eco-friendly destinations are Costa Rica, with its rainforest eco-lodges and protected parks, "
         "the Galápagos Islands, Iceland, Norway, New Zealand, Slovenia, Bhutan, Palau and Borneo. Choose "
         "locally owned eco-lodges and small-group tours, and take trains instead of short flights to keep your "
         "footprint low.",
         also=["eco*", "sustainab*", "green", "responsible", "environment*"],
         extra_not=["product*", "home", "house", "cleaning", "car", "cars"]),
    _row("hiking_trips", ["hiking destination*", "hiking trip*", "hiking vacation*", "hiking holiday*",
                          "trekking destination*", "trekking trip*", "trekking holiday*", "hiking countr*"],
         "Top hiking destinations are Patagonia (Torres del Paine and El Chaltén), the Swiss Alps and Italy's "
         "Dolomites, Zion, Yosemite and Glacier national parks, New Zealand's Great Walks, Nepal's Everest and "
         "Annapurna regions, Peru's Inca Trail and the Scottish Highlands. Go in the dry season and book "
         "permits early for the famous trails.",
         also=["hiking", "hike", "hikes", "trek*", "trails"],
         extra_any=["countr*"],
         extra_not=["near*", "local*", "gear", "essential*", "shoe*", "boot*", "first aid", "snack*", "safety",
                    "tips"],
         where=["hiking destination*", "hiking trip*", "hiking vacation*", "hiking holiday*", "trekking",
                "best hiking", "great hiking", "good hiking", "hiking in the world"]),
    _row("city_breaks", ["city break*", "city trip*", "city getaway*", "city destination*", "city vacation*",
                         "city weekend*", "cities to visit", "cities to travel to", "cities to see",
                         "cities worth visiting", "cities to explore", "best cities to visit"],
         "Great city breaks are Paris, Rome, Barcelona, Amsterdam, Lisbon, Prague and Copenhagen in Europe, New "
         "York, Chicago and New Orleans in the US, and Tokyo, Singapore or Istanbul further afield. Two or three "
         "nights is plenty for one city if you stay central and walk or take the metro.",
         also=["city", "cities"],
         extra_not=["europe*", "live", "living", "move", "moving", "relocat*", "job*", "retire*", "safest",
                    "biggest", "largest", "capital*", "population", "kids", "family"]),
    _row("weekend_getaways", ["weekend getaway*", "weekend trip*", "weekend away", "weekend break*",
                              "weekend escape*", "weekend destination*", "short getaway*", "quick getaway*",
                              "short trip*", "quick trip*", "long weekend*", "mini vacation*", "mini break*",
                              "three day weekend*", "3 day weekend*", "overnight trip*"],
         "Good weekend getaways are within a two- or three-hour drive or a short flight: a city you haven't "
         "explored, a beach or lake town, a mountain cabin, wine country, or a state or national park. Classic "
         "US picks are Charleston, Savannah, Asheville, Napa, Lake Tahoe and New Orleans. Stay in one place so "
         "you're not packing up twice.",
         also=["weekend*", "short getaway*", "quick getaway*", "short trip*", "quick trip*", "mini vacation*",
               "mini break*", "overnight trip*"],
         extra_not=["kids", "children", "family", "families", "romantic*", "honeymoon*", "anniversary",
                    "girls", "guys", "bachelor*", "friends", "business", "work", "europe*", "school",
                    "field trip*", "class", "classes", "students"]),
    _row("relaxing_trips", ["relaxing vacation*", "relaxing destination*", "relaxing getaway*", "relaxing trip*",
                            "relaxing holiday*", "relaxing place*", "relaxing spot*", "peaceful destination*",
                            "peaceful getaway*", "quiet getaway*", "quiet destination*", "places to relax",
                            "place to relax", "somewhere to relax", "somewhere relaxing", "somewhere quiet",
                            "somewhere peaceful"],
         "For a truly relaxing trip, the Maldives, Bali, Kauai and Maui in Hawaii, Tulum, quieter Caribbean "
         "islands like St. Lucia or Anguilla, Costa Rica's Nicoya Peninsula, Santorini outside July and August, "
         "and Lake Como are hard to beat. An all-inclusive or a spa resort means there's nothing to organize "
         "once you arrive.",
         also=["relax*", "unwind*", "peaceful", "quiet", "tranquil", "calm", "chill", "recharge", "de stress",
               "destress", "stress free"],
         extra_not=["home", "house", "room", "bedroom", "music", "app*", "kids", "baby", "sleep", "evening",
                    "tonight", "after work", "yoga", "meditat*", "breath*", "massage*", "bath*", "read",
                    "reading", "study*", "nap*", "office", "cafe*", "coffee shop*", "library"],
         where=["relaxing vacation*", "relaxing destination*", "relaxing getaway*", "relaxing trip*",
                "relaxing holiday*", "go to relax", "travel to relax", "go to unwind", "to recharge",
                "somewhere relaxing", "somewhere quiet", "somewhere peaceful"]),
    _row("fall_trips", ["fall foliage", "foliage", "fall colors", "fall colours", "autumn colors", "autumn colours",
                        "autumn leaves", "fall leaves", "leaf peeping", "fall destination*", "autumn destination*",
                        "fall getaway*", "autumn getaway*", "fall trip*", "autumn trip*", "fall vacation*",
                        "autumn holiday*"],
         "For fall colors, head to Vermont, New Hampshire and Maine in New England, New York's Adirondacks and "
         "Hudson Valley, the Great Smoky Mountains and the Blue Ridge Parkway, Michigan's Upper Peninsula, "
         "Quebec, or Kyoto in late November. In New England the leaves usually peak from late September to "
         "mid-October.",
         also=["fall", "autumn", "foliage", "leaf peeping"],
         extra_not=["plant*", "tree", "trees", "garden*", "shrub*", "decor*", "fashion", "recipe*",
                    "activit*", "things to do", "why do", "chlorophyll", "leaves turn", "leaves change"],
         where=["fall foliage", "foliage", "fall colors", "fall colours", "autumn colors", "autumn colours",
                "autumn leaves", "fall leaves", "leaf peeping", "fall getaway*", "autumn getaway*", "fall trip*",
                "autumn trip*", "this fall", "this autumn"]),
    _row("christmas_markets", ["christmas market*", "holiday market*", "christmas fair*", "advent market*"],
         "The best Christmas markets in Europe are in Vienna, Prague, Strasbourg in France, Nuremberg and "
         "Cologne in Germany, Salzburg, Budapest and Copenhagen, with Tallinn and Zurich close behind. In the US, "
         "New York's Rockefeller Center tree and holiday windows are a classic. Most markets run from late "
         "November until Christmas Eve.",
         extra_any=["cities", "countr*"],
         weight=-0.02),
    _row("new_years_eve", ["new year's eve", "new years eve", "new year eve", "new year's", "new years", "nye",
                          "hogmanay"],
         "The biggest New Year's Eve celebrations are Sydney Harbour's fireworks, Times Square in New York, "
         "Edinburgh's Hogmanay, Copacabana Beach in Rio, London's fireworks on the Thames, Reykjavik's bonfires "
         "and Dubai's Burj Khalifa show. Book months ahead, since hotels near the fireworks sell out early.",
         extra_any=["cities", "countr*", "celebrat*"],
         extra_not=["resolution*", "party idea*", "home", "house", "kids", "food", "snack*", "drink*",
                    "traditions", "activit*", "things to do", "outfit*"]),
    _row("surfing", ["surf destination*", "surf spot*", "surfing destination*", "surfing spot*", "places to surf",
                     "surf trip*", "surfing trip*", "surf vacation*", "surf camp*", "surf holiday*"],
         "Top surf destinations are the North Shore of Oahu in Hawaii, Bali, Costa Rica, Portugal's Ericeira and "
         "Peniche, Australia's Gold Coast and Byron Bay, Biarritz in France, Taghazout in Morocco, Sri Lanka and "
         "California spots like Huntington Beach and Santa Cruz. Beginners learn fastest at a surf school on a "
         "gentle, sandy beach break.",
         also=["surf", "surfing", "surfer*"],
         extra_not=["web", "internet", "channel*", "board*", "wetsuit*", "gear"],
         where=["surf destination*", "surf spot*", "surfing destination*", "surfing spot*", "go surfing",
                "learn to surf", "surf trip*", "surfing trip*", "best surf", "best surfing", "good surf"]),
    _row("first_trip_abroad", ["first trip abroad", "first time abroad", "first international trip*",
                               "first overseas trip*"],
         "Easy first trips abroad are Canada, Mexico, the UK and Ireland, where English makes things simple, plus "
         "Iceland, Japan, Costa Rica, Portugal and big Western European cities like Amsterdam or Barcelona. "
         "They're safe, well set up for visitors and easy to get around, so you can relax and enjoy the trip.",
         also=["first trip abroad", "first time abroad", "first time traveling abroad",
               "first time travelling abroad", "first time going abroad", "first international",
               "first overseas", "first time out of the country", "first time leaving the country",
               "never been abroad", "never traveled abroad", "never travelled abroad",
               "never been out of the country", "first time traveling internationally"],
         extra_any=["countr*"],
         extra_not=["passport*", "visa*", "tips", "advice", "checklist", "phone", "money"],
         where=["first trip abroad", "first time abroad", "first international trip*", "first overseas trip*",
                "first time traveling abroad", "first time travelling abroad", "first time out of the country",
                "first time leaving the country"]),
]

# The where-ask twins, read by modules/knowledge.py (same replies as the rows above).
ENTRIES = list(_TWINS)
