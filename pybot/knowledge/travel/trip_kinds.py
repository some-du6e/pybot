"""More kinds of trip with named destinations (task #201): luxury, volunteering, sailing, wildlife, hot
springs, teens, staycations, last-minute trips, deserts, lakes, writing and art retreats,
nightlife, art cities, birthdays, stargazing, seniors, wheelchair users, fishing, language
immersion, and the regions people ask about as a whole (Asia, Southeast Asia, South America,
Central America, Scandinavia).

"I'm looking for a <kind of> vacation. Any suggestions?" is the pool's commonest travel shape after
"I'm planning a trip to <place>". Before these rows, an unknown kind got the catch-all list of
vacation types (travel.vacation_types), and a few went to other areas: a desert getaway got the
world's largest deserts, a lake vacation summer activities, a fishing trip beginner tackle.

Rows follow knowledge/lists/travel_trips.py (same shared word lists and the same where-ask twins):
the kind in `also`, generic trip nouns in `any`, weight -0.04, so the destinations module still wins
when the message names a place it knows."""

from ..lists.travel_trips import GO, NOT_TRIP, NOT_WHERE, TRIP

_TWINS = []


def _row(key, kind, answer, also=None, extra_any=(), extra_not=(), weight=-0.04, where=None, area="travel."):
    row = {"id": area + key, "any": list(kind) + list(extra_any) + TRIP,
           "also": [also if also is not None else list(kind)], "not": NOT_TRIP + list(extra_not),
           "weight": weight, "answers": [answer]}
    _TWINS.append({"id": row["id"] + ".where", "any": list(where if where is not None else kind),
                   "also": [["where"], GO], "not": row["not"] + NOT_WHERE, "weight": -0.1,
                   "answers": [answer]})
    return row


# School and fact asks about a region or a landscape ("the largest country in Asia", "how deserts form").
NOT_FACT = ["largest", "biggest", "smallest", "longest", "deepest", "highest", "capital*", "population",
            "how many", "border*", "continent*", "map", "located", "formed", "form", "climate", "biome*",
            "history", "war", "wars", "economy", "religion*", "facts", "science", "animals live", "plants"]

LISTS = [
    _row("luxury_trips", ["luxury vacation*", "luxury trip*", "luxury getaway*", "luxury destination*",
                          "luxury holiday*", "luxury travel", "luxurious vacation*", "luxurious getaway*",
                          "splurge vacation*", "splurge trip*", "high end vacation*", "high end trip*",
                          "five star vacation*", "5 star vacation*"],
         "For a luxury trip, top picks are the Maldives and Bora Bora for overwater villas, the Amalfi Coast and "
         "Santorini, Dubai's resorts, a ryokan in Kyoto, St. Barts, and a safari lodge in Botswana or Kenya. Look "
         "at Aman, Four Seasons, Belmond or Ritz-Carlton, and book through a travel advisor, who can often add "
         "upgrades and breakfast.",
         also=["luxury", "luxurious", "splurge", "high end", "five star", "5 star", "lavish", "upscale"],
         extra_not=["car*", "watch*", "brand*", "bag*", "handbag*", "apartment*", "condo*", "fashion"]),
    _row("volunteer_trips", ["volunteer vacation*", "volunteer trip*", "volunteer travel", "volunteering abroad",
                             "volunteer abroad", "voluntourism", "volunteer holiday*", "service trip*",
                             "mission trip*"],
         "Good volunteer trips include wildlife conservation in Costa Rica or South Africa, sea turtle projects in "
         "Mexico and Greece, building homes on Habitat for Humanity's Global Village trips, and trail work with "
         "the American Hiking Society. Go through an established group like Projects Abroad, GVI or a local "
         "nonprofit, and skip orphanage tourism.",
         also=["volunteer*", "voluntourism", "service trip*", "mission trip*", "give back", "giving back"],
         extra_not=["resume", "college application*", "hospital*", "local shelter*", "animal shelter*",
                    "food bank*", "near me"]),
    _row("sailing_trips", ["sailing vacation*", "sailing trip*", "sailing holiday*", "sailing destination*",
                           "sailing getaway*", "sailing charter*", "yacht charter*", "bareboat charter*",
                           "boat vacation*", "yacht vacation*", "catamaran trip*", "catamaran vacation*"],
         "Great sailing trips are the British Virgin Islands, the easiest Caribbean waters for beginners, "
         "Croatia's Dalmatian coast, the Greek islands, Turkey's Turquoise Coast and Australia's Whitsundays. "
         "Without sailing experience, book a skippered or crewed charter, or a small sailing ship like Star "
         "Clippers or Windstar.",
         also=["sailing", "sail", "sailboat*", "yacht*", "catamaran*", "bareboat*", "charter*", "boat"],
         extra_not=["learn to sail", "sailing lesson*", "sailing class*", "knot*", "buy a boat", "buying a boat",
                    "fishing"]),
    _row("wildlife_trips", ["wildlife vacation*", "wildlife trip*", "wildlife destination*", "wildlife holiday*",
                            "wildlife watching", "wildlife viewing", "wildlife spot*", "see wildlife", "see animals",
                            "animal watching", "places to see wildlife", "places to see animals"],
         "For wildlife, go on safari in Kenya, Tanzania or Botswana, visit the Galápagos Islands, spot sloths and "
         "toucans in Costa Rica, watch bears and whales in Alaska, see bison and wolves in Yellowstone, or "
         "orangutans in Borneo. Timing matters, such as July to October for the Great Migration.",
         also=["wildlife", "animals", "animal watching", "whale watching", "birding", "bird watching"],
         extra_not=["zoo*", "pet", "pets", "backyard", "garden", "school", "safari"],
         where=["see wildlife", "wildlife vacation*", "wildlife trip*", "wildlife watching", "wildlife viewing"]),
    _row("hot_springs", ["hot spring*", "thermal bath*", "thermal spring*", "onsen*", "geothermal pool*",
                         "thermal spa*", "natural spring*"],
         "Famous hot springs getaways are Iceland's Blue Lagoon and Sky Lagoon, Japan's onsen towns like Hakone "
         "and Beppu, Banff Upper Hot Springs in Canada, Budapest's thermal baths and Pamukkale in Turkey, and in "
         "the US, Hot Springs in Arkansas, Glenwood Springs in Colorado and Calistoga in California.",
         # Not "travel.": senses blanks "springs" after "hot" for travel ids, which mean the season.
         area="leisure.",
         extra_not=NOT_FACT + ["how do", "how are", "what causes", "what makes", "why are", "why do", "geyser*",
                               "volcan*", "what is", "what are", "temperature", "bacteria"]),
    _row("teen_trips", ["vacation* for teens", "vacation* for teenagers", "trip* for teens", "trip* for teenagers",
                        "vacation* with teens", "vacation* with teenagers", "trip* with teens", "trip* with teenagers",
                        "vacation* for my teen*", "trip* for my teen*", "destination* for teens",
                        "destination* for teenagers", "teen friendly"],
         "Teens love trips with action and a little independence: Costa Rica for zip-lining and surfing, "
         "Iceland's glaciers and hot springs, Orlando's Universal parks, Hawaii for snorkeling, New York City, "
         "London, Japan, and national parks like Zion or Yellowstone with rafting and big hikes. Let them help "
         "pick the activities.",
         also=["teen", "teens", "teenager*", "teenage", "high schooler*", "my 13 year old", "my 14 year old",
               "my 15 year old", "my 16 year old", "my 17 year old"],
         extra_not=["exchange", "camp", "camps", "job*", "school trip*", "class trip*", "alone", "without parents",
                    "by themselves", "party", "parties"]),
    _row("staycations", ["staycation*"],
         "For a staycation, play tourist in your own area: explore a museum or neighborhood you've never visited, "
         "book a night at a nice local hotel or an Airbnb across town, try a new restaurant, and take a day trip "
         "to a nearby state park, lake or beach. Turning off work email is what makes it feel like a real break."),
    _row("last_minute_trips", ["last minute vacation*", "last minute trip*", "last minute getaway*",
                               "last minute destination*", "last minute holiday*", "spontaneous trip*",
                               "spontaneous getaway*", "spur of the moment trip*", "spur of the moment getaway*"],
         "For a last-minute trip, pick somewhere with lots of flights and hotels, like Las Vegas, Orlando, Cancún, "
         "New York or Miami, or Mexico City, London or Lisbon abroad. Google Flights' Explore map shows the "
         "cheapest places for your dates, and a road trip to a town a few hours away is easiest of all.",
         also=["last minute", "spontaneous", "spur of the moment"],
         extra_not=["gift*", "costume*", "dinner", "pack", "packing", "cancel*"]),
    _row("desert_trips", ["desert getaway*", "desert vacation*", "desert trip*", "desert destination*",
                          "desert holiday*", "desert escape*", "desert retreat*", "desert resort*"],
         "Striking desert getaways include Joshua Tree and Palm Springs in California, Sedona and Scottsdale in "
         "Arizona, Moab's Arches and Canyonlands in Utah, Death Valley in winter, Wadi Rum in Jordan, Morocco's "
         "Sahara near Merzouga, Dubai's dunes and Chile's Atacama for stargazing. Go between October and April "
         "to miss the worst heat.",
         also=["desert", "deserts", "dunes"],
         extra_not=NOT_FACT + ["survive", "dessert*", "rain"]),
    _row("lake_trips", ["lake vacation*", "lake trip*", "lake getaway*", "lake destination*", "lakeside getaway*",
                        "lakeside vacation*", "lake town*", "lakes to visit", "lake resort*", "lake cabin*",
                        "lake holiday*", "lake weekend*"],
         "Lovely lake vacations are Lake Tahoe, Lake George and the Finger Lakes in New York, Michigan's Traverse "
         "City and Mackinac Island, the Lake of the Ozarks, and abroad Lake Como, Slovenia's Lake Bled, Lake "
         "Louise in Canada and Switzerland's Lake Lucerne. Renting a cabin with a dock is half the fun.",
         also=["lake", "lakes", "lakeside", "lakefront"],
         extra_not=NOT_FACT + ["fish*", "decor*", "decorat*", "pollut*", "algae", "great lakes"]),
    _row("creative_retreats", ["writing retreat*", "writers retreat*", "writer s retreat*", "writing residenc*",
                               "artist residenc*", "creative retreat*", "art retreat*", "painting retreat*",
                               "retreat to write", "retreat to focus on my writing", "writing getaway*",
                               "place to write"],
         "Well-known writing retreats are Hedgebrook on Whidbey Island and the MacDowell and Yaddo residencies, "
         "which take applications, and workshops like Bread Loaf or the Iowa Summer Writing Festival. Or make "
         "your own: a quiet cabin, a monastery guesthouse or a small town like Taos, Big Sur or the Scottish "
         "Highlands, with a daily word goal.",
         also=["writing", "writer", "writers", "write", "creative", "artist*", "painting", "novel", "book"],
         extra_not=["essay*", "college", "school", "resume", "cover letter*", "song*", "code", "coding"]),
    _row("nightlife_trips", ["nightlife", "party destination*", "party vacation*", "party trip*", "places to party",
                             "party city", "party cities", "clubbing", "bar scene"],
         "For nightlife, top picks are Las Vegas, Miami, New Orleans, Austin and New York in the US, and abroad "
         "Ibiza, Berlin, Barcelona, Amsterdam, Mykonos, Tokyo, Rio de Janeiro and Cancún. Nights start late in "
         "Spain and Latin America, so plan on dinner around ten and clubs after midnight.",
         also=["nightlife", "party", "partying", "clubbing", "clubs", "bars", "night out", "nights out"],
         extra_not=["birthday party", "kids", "dinner party", "house party", "party games", "party ideas",
                    "party food", "bachelor*", "bachelorette*", "throw a party", "host*", "tea party",
                    "political", "sober", "quiet", "avoid"]),
    _row("art_trips", ["art vacation*", "art trip*", "art lover*", "art focused", "art destination*",
                       "art cities", "art city", "museum trip*", "museum vacation*", "art museums"],
         "For art lovers, the classics are Paris (the Louvre, Orsay and Orangerie), Florence's Uffizi, Rome and "
         "the Vatican Museums, Madrid's Prado, Amsterdam's Rijksmuseum and Van Gogh Museum, New York's Met and "
         "MoMA, and Santa Fe for galleries and Georgia O'Keeffe. Book the big museums online to skip the lines.",
         also=["art", "arts", "museum*", "galler*", "paintings", "painters"],
         extra_not=["supplies", "class", "classes", "lesson*", "draw*", "kids art", "project*", "craft*", "tattoo*",
                    "nail art", "martial art*", "art of", "state of the art", "degree", "sell"]),
    _row("birthday_trips", ["birthday trip*", "birthday getaway*", "birthday vacation*", "birthday destination*",
                            "birthday weekend*", "birthday holiday*"],
         "Fun birthday trips are a weekend in Las Vegas, New Orleans or Nashville, a spa resort in Sedona or Palm "
         "Springs, a beach escape to Tulum, Miami or Hawaii, a wine weekend in Napa, or a bucket-list city like "
         "Paris, New York or Tokyo. Mention the birthday when you book; hotels and restaurants often add a treat.",
         also=["birthday", "birthdays"],
         extra_not=["party", "kids", "child*", "son s", "daughter s", "gift*", "cake*", "present*", "card*"]),
    _row("stargazing_trips", ["stargazing", "star gazing", "dark sky", "dark skies", "see the stars",
                              "see the milky way", "milky way"],
         "The best stargazing trips are dark-sky parks like Big Bend in Texas, Death Valley, Utah's Bryce Canyon "
         "and Natural Bridges, Cherry Springs in Pennsylvania and Mauna Kea on Hawaii's Big Island, and abroad "
         "Chile's Atacama Desert, New Zealand's Aoraki Mackenzie reserve and Namibia's NamibRand. Go near a new "
         "moon for the darkest skies.",
         extra_not=NOT_FACT + ["telescope*", "app", "apps", "constellation*", "tonight", "meteor*", "planet*",
                               "what is", "how far", "backyard", "binocular*"]),
    _row("senior_trips", ["vacation* for seniors", "trip* for seniors", "vacation* for retirees", "trip* for retirees",
                          "vacation* for older adults", "trip* for older adults", "senior friendly",
                          "destination* for seniors", "vacation* for elderly", "trip* for elderly",
                          "vacation* for my elderly", "trip* for my elderly", "vacation* for my parents",
                          "trip* for my parents", "senior travel"],
         "Easy, rewarding trips for seniors are river cruises on the Rhine or Danube, an Alaska or Mediterranean "
         "cruise, guided tours with Road Scholar or Tauck, national parks like the Grand Canyon or Yellowstone "
         "with lodge stays, Hawaii, Portugal, and train trips like the Rocky Mountaineer. A slower pace and "
         "hotels with elevators help.",
         also=["senior*", "retiree*", "retired", "elderly", "older adults", "older couple*", "older parents",
               "aging parents", "my parents", "in their 70s", "in their 80s", "grandparents"],
         extra_not=["live", "living", "retire to", "move", "moving", "housing", "apartment*", "communit*",
                    "assisted", "home care", "nursing", "discount*", "insurance", "medicare", "anniversary"]),
    _row("accessible_trips", ["wheelchair accessible vacation*", "accessible vacation*", "accessible travel",
                              "accessible trip*", "accessible destination*", "wheelchair friendly",
                              "wheelchair accessible", "disability friendly", "vacation* for wheelchair users",
                              "trip* for wheelchair users", "limited mobility"],
         "Wheelchair-friendly trips include Orlando's theme parks, Las Vegas, San Diego, Washington DC's museums, "
         "cruises with accessible cabins, and Barcelona, London and Singapore, which have step-free transit. The "
         "Grand Canyon's South Rim and Yosemite Valley have paved trails, and the free Access Pass covers US "
         "national parks.",
         also=["wheelchair*", "accessible", "accessibility", "disabilit*", "disabled", "mobility"],
         extra_not=["ramp*", "bathroom*", "home", "house", "car", "cars", "van", "vans", "office", "workplace",
                    "website*", "app", "apps", "taxi*", "uber"]),
    _row("fishing_trips", ["fishing trip*", "fishing vacation*", "fishing destination*", "fishing getaway*",
                           "fishing lodge*", "fly fishing trip*", "fishing charter*", "places to fish",
                           "best fishing"],
         "Top fishing trips are the Florida Keys for tarpon and bonefish, Alaska for salmon and halibut, Montana's "
         "rivers for fly fishing, Costa Rica and Cabo San Lucas for marlin and sailfish, Minnesota's lakes for "
         "walleye and the lodges of Canada. Book a local guide or charter for the first day: they know where the "
         "fish are and sort out the licenses.",
         also=["fishing", "fish", "angling", "fly fishing", "anglers"],
         extra_not=["rod*", "reel*", "bait*", "lure*", "how to fish", "learn to fish", "knot*", "tank*", "aquarium*",
                    "goldfish", "beginner*", "gear", "equipment", "license", "eat", "eating", "cook*"]),
    _row("language_trips", ["language immersion", "immersion trip*", "immersion program*", "language school*",
                            "learn spanish abroad", "learn a language abroad", "study spanish abroad",
                            "language course* abroad", "vacation where i can learn", "trip where i can learn"],
         "Spanish immersion is easiest in Antigua, Guatemala, Oaxaca or Guanajuato in Mexico, Costa Rica, or "
         "Seville and Salamanca in Spain; for French, try Montpellier, Lyon or Quebec City, and for Italian, "
         "Florence or Bologna. Pick a school with a homestay: four hours of class a day plus daily life works "
         "fast.",
         also=["language*", "spanish", "french", "italian", "japanese", "german", "immersion"],
         extra_not=["app", "apps", "online", "duolingo", "easiest language", "hardest language",
                    "which language should", "best language to learn", "sign language", "body language",
                    "programming", "coding"]),
    # Regions asked about as a whole ("a vacation in Asia"): the places tables answer a named country.
    _row("asia_trips", ["asia", "east asia", "asian countr*"],
         "For a first trip to Asia, Japan is the easiest and safest, Thailand and Vietnam are great value with "
         "beaches and street food, Bali mixes temples, rice terraces and surf, Singapore is an easy stopover, and "
         "South Korea pairs Seoul's energy with great food. In two weeks, pair two countries, like Japan and South "
         "Korea or Thailand and Vietnam.",
         also=["asia", "asian countr*"],
         extra_not=NOT_FACT + ["southeast asia", "south east asia", "food", "dish*", "restaurant*", "recipe*",
                               "language*", "asian american*", "minor"]),
    _row("southeast_asia_trips", ["southeast asia", "south east asia"],
         "For Southeast Asia, Thailand is the easiest start (Bangkok, Chiang Mai and the islands), Vietnam runs "
         "from Hanoi and Ha Long Bay to Hoi An and Ho Chi Minh City, Cambodia has Angkor Wat, Bali has beaches "
         "and temples, and Malaysia and Singapore are easy and modern. Backpackers get by on about $30 to $50 a "
         "day.",
         extra_not=NOT_FACT + ["food", "dish*", "restaurant*", "recipe*", "language*"]),
    _row("south_america_trips", ["south america", "south american"],
         "For South America, Peru has Machu Picchu and Cusco, Argentina has Buenos Aires, Mendoza's wine and "
         "Patagonia, Colombia has Cartagena and the coffee region, Chile has the Atacama and Torres del Paine, "
         "Ecuador has the Galápagos, and Brazil has Rio and Iguazu Falls. Two weeks is enough for one or two "
         "countries.",
         extra_not=NOT_FACT + ["food", "dish*", "restaurant*", "recipe*", "language*", "football", "soccer"]),
    _row("central_america_trips", ["central america", "central american"],
         "Central America's easiest picks are Costa Rica for rainforests, volcanoes, wildlife and surf, Belize "
         "for the barrier reef, diving and Maya ruins, Guatemala for Antigua, Lake Atitlán and Tikal, and Panama "
         "for its canal, the San Blas Islands and Bocas del Toro. The dry season, December to April, is the best "
         "time.",
         extra_not=NOT_FACT + ["food", "dish*", "restaurant*", "recipe*", "language*"]),
    _row("scandinavia_trips", ["scandinavia", "scandinavian", "nordic countries"],
         "For Scandinavia, see Norway's fjords from Bergen and the Flåm Railway, Copenhagen's Nyhavn and Tivoli "
         "Gardens, Stockholm's old town and archipelago, and Finnish Lapland or Tromsø for the northern lights in "
         "winter. June to August brings long days and the best weather; it's pricey, so trains and picnic "
         "lunches help.",
         extra_not=NOT_FACT + ["design", "furniture", "decor*", "food", "recipe*", "language*", "names"]),
]

# The where-ask twins, read by modules/knowledge.py (same replies as the rows above), plus the
# staycation answer for "What can I do?", which the examples module does not treat as a list ask.
ENTRIES = list(_TWINS) + [
    {"id": "travel.staycations.ideas",
     "any": ["staycation*"],
     "not": NOT_TRIP,
     "answers": [r["answers"][0] for r in LISTS if r["id"] == "travel.staycations"],
     "ask": ""},
]
