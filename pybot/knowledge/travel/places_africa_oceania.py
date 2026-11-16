"""Travel destinations in Africa and Oceania: place x aspect cells for
modules/travel_destinations.py. See that module's docstring for the keys."""

PLACES = [
    {"id": "safari", "names": ["africa", "safari", "safaris", "kenya", "tanzania", "serengeti", "masai mara",
                               "maasai mara", "kruger", "botswana", "okavango", "namibia", "zambia",
                               "zimbabwe", "victoria falls", "rwanda", "uganda"],
     "adj": ["african"], "ambiguous": True,
     "not": ["safari browser", "safari app", "in safari", "on safari browser", "african violet", "african grey",
             "african american", "african elephant facts"],
     "overview": "A safari is a once-in-a-lifetime trip. For classic big-game viewing, pick Kenya's Masai Mara, "
                 "Tanzania's Serengeti or South Africa's Kruger, and go in the dry season (June to October). Book "
                 "a reputable operator, pack neutral colours and binoculars, and check vaccine and malaria advice "
                 "early.",
     "attractions": "Africa's top safari spots are Tanzania's Serengeti and Ngorongoro Crater, Kenya's Masai "
                    "Mara, South Africa's Kruger National Park, Botswana's Okavango Delta and Chobe, and Victoria "
                    "Falls on the Zambia-Zimbabwe border. Gorilla trekking in Rwanda or Uganda is another "
                    "unforgettable experience.",
     "best_time": "The best time for a safari in most of East and Southern Africa is the dry season, roughly June "
                  "to October, when the grass is short and animals gather at waterholes, making them easy to spot "
                  "and photograph. For the Great Migration's river crossings in the Masai Mara and northern "
                  "Serengeti, aim for July to September.",
     "packing": "For a safari, pack neutral-coloured clothes (khaki, olive, tan; skip bright colours and the dark "
                "blue and black that attract tsetse flies), warm layers for chilly dawn drives, a sun hat, "
                "sunscreen, insect repellent, binoculars and a camera with a zoom lens. Bush flights often require "
                "a soft duffel bag with a strict weight limit.",
     "photo": "For wildlife photography in Africa, bring a telephoto zoom (around 100-400mm), a beanbag to steady "
              "it on the vehicle, and spare batteries and memory cards. Shoot in the golden hours after sunrise and "
              "before sunset, when animals are most active, and use a fast shutter speed (1/1000 s or faster) for "
              "action.",
     "stay": "Most safaris use lodges or tented camps inside or right next to the parks; tented camps feel closest "
             "to nature, with real beds and bathrooms under canvas. In the Masai Mara and Serengeti, a camp that "
             "moves with the migration puts you near the action, and South Africa's private reserves beside "
             "Kruger allow off-road and night drives.",
     "safety": "Safaris with a reputable operator are very safe: stay in the vehicle unless your guide says "
               "otherwise, don't walk around camp alone at night, and follow your guide near animals. Check "
               "vaccine requirements such as yellow fever, and whether you need malaria tablets, well before you "
               "go.",
     "budget": "Safari costs vary a lot: a self-drive trip in South Africa's Kruger with rest-camp stays can cost "
               "under $150 a day, mid-range lodge safaris in Kenya and Tanzania typically run $300-600 per person "
               "per day with game drives and meals, and luxury camps in Botswana can top $1,000. Shoulder months "
               "and group tours save a lot."},

    {"id": "south_africa", "names": ["south africa", "cape town", "johannesburg"],
     "attractions": "South Africa's highlights are Cape Town's Table Mountain, Cape Point and the penguins at "
                    "Boulders Beach, the Winelands of Stellenbosch and Franschhoek, the Garden Route drive, and "
                    "Kruger National Park for Big Five safaris.",
     "best_time": "For Kruger safaris, visit in the dry winter, May to September, when animals are easiest to spot. "
                  "Cape Town is best in its warm, dry summer from November to March, and whale watching in "
                  "Hermanus peaks from September to November."},

    {"id": "egypt", "names": ["egypt", "cairo", "luxor", "giza", "aswan"], "adj": ["egyptian"],
     "not": ["ancient egypt", "egyptian mythology", "egyptian gods", "egyptian cat"],
     "overview": "Egypt is amazing. Spend a couple of days in Cairo for the Pyramids of Giza and the Grand "
                 "Egyptian Museum, then take a Nile cruise between Luxor and Aswan with an early trip to Abu Simbel. "
                 "Go between October and April, and dress modestly, covering shoulders and knees.",
     "attractions": "Egypt's highlights are the Pyramids of Giza and the Sphinx, the Grand Egyptian Museum next "
                    "to them, a Nile cruise between Luxor and Aswan, Luxor's Valley of the Kings and Karnak "
                    "Temple, Abu Simbel, and diving in the Red Sea at Hurghada or Sharm el-Sheikh.",
     "best_time": "The best time to visit Egypt is October to April, when it's warm and sunny but not scorching; "
                  "December and January are busiest. June to August is extremely hot, often above 40°C in Luxor "
                  "and Aswan, though the Red Sea resorts stay pleasant."},

    {"id": "morocco", "names": ["morocco", "marrakech", "marrakesh", "fes", "fez morocco", "chefchaouen"],
     "adj": ["moroccan"],
     "attractions": "Morocco's highlights are Marrakech's Jemaa el-Fnaa square and souks, the blue town of "
                    "Chefchaouen, the medieval medina of Fes, a night at a desert camp in the Sahara dunes near "
                    "Merzouga, the Atlas Mountains, and the breezy coastal town of Essaouira.",
     "best_time": "The best times to visit Morocco are spring (March to May) and autumn (September to November), "
                  "with warm days and cool nights. Summer is very hot inland, especially in Marrakech and the "
                  "desert, and winter nights in the desert and mountains get cold."},

    {"id": "great_barrier_reef", "names": ["great barrier reef", "barrier reef", "whitsundays", "whitsunday islands",
                                           "cairns", "port douglas"], "parent": "australia",
     "overview": "The Great Barrier Reef is a bucket-list trip. Base yourself in Cairns or Port Douglas for "
                 "outer-reef day trips, or Airlie Beach for the Whitsundays. Go between June and October for calm "
                 "seas and great visibility, pick an eco-certified operator, and use reef-safe sunscreen.",
     "attractions": "The Great Barrier Reef is easiest to reach from Cairns or Port Douglas, with day trips to "
                    "outer reefs like Agincourt, or from Airlie Beach for the Whitsunday Islands and Whitehaven "
                    "Beach. Highlights include snorkelling or diving the outer reef, a scenic flight over Heart "
                    "Reef, and a stay on a reef island like Lady Elliot or Heron Island.",
     "best_time": "The best time to visit the Great Barrier Reef is June to October: dry, sunny weather, calm "
                  "seas and great visibility, outside jellyfish season. November to May is hotter and wetter, with "
                  "stinger season (wear the stinger suits tours provide) and the chance of cyclones from about "
                  "January to March.",
     "photo": "For underwater photos at the Great Barrier Reef, an action camera like a GoPro or a waterproof "
              "compact such as the OM System Tough TG-7 is the easiest choice, while a mirrorless camera in an "
              "underwater housing gives the best quality. Get within a metre of your subject, shoot in shallow, "
              "sunlit water for the brightest colours, and use a red filter deeper down.",
     "packing": "For the Great Barrier Reef, pack reef-safe sunscreen, a rash guard, a hat and polarised "
                "sunglasses, seasickness tablets for the boat trip, and an underwater camera. Tours provide "
                "snorkel gear and stinger suits, but your own well-fitting mask helps.",
     "beaches": "For the best snorkelling on the Great Barrier Reef, take a boat to the outer reefs from Port "
                "Douglas (Agincourt Reef) or Cairns (Norman, Saxon and Moore Reefs), or stay on an island with a "
                "reef right off the beach, like Lady Elliot, Heron or Fitzroy Island. Whitehaven Beach in the "
                "Whitsundays is the famous white-sand stop."},

    {"id": "australia", "names": ["australia", "sydney", "melbourne", "uluru", "great ocean road"],
     "adj": ["australian"], "ambiguous": True,
     "not": ["australian shepherd", "australian cattle dog"],
     "overview": "Australia is a fantastic choice. It's huge, so pick two or three regions, such as Sydney, the "
                 "Great Barrier Reef from Cairns, Uluru, or Melbourne with the Great Ocean Road. Allow at least two "
                 "weeks, fly between regions, and remember the seasons are reversed.",
     "attractions": "Australia's highlights are Sydney's Opera House, Harbour Bridge and Bondi Beach, the Great "
                    "Barrier Reef from Cairns or the Whitsundays, Uluru in the Red Centre, Melbourne's laneways "
                    "and the Great Ocean Road, and Tasmania's wilderness. It's huge, so pick two or three regions "
                    "and fly between them.",
     "best_time": "Australia's seasons are reversed: spring (September to November) and autumn (March to May) are "
                  "best for most of the country. The tropical north and the Great Barrier Reef are best in the dry "
                  "season, May to October, and Sydney and Melbourne shine in their summer, December to February.",
     "transport": "Australia is huge, so fly between regions (Sydney to Cairns is about three hours), then rent a "
                  "car or campervan for road trips like the Great Ocean Road. Cities have good trains, buses and "
                  "ferries; in Sydney, just tap a contactless card on the Opal readers. They drive on the left."},

    {"id": "new_zealand", "names": ["new zealand", "queenstown", "auckland", "milford sound"], "adj": ["kiwi"],
     "not": ["kiwi fruit", "kiwis fruit"],
     "attractions": "New Zealand's highlights are Queenstown for adventure (bungee jumping, jet boats and skiing), "
                    "the fjords of Milford Sound, the Hobbiton movie set near Matamata, Rotorua's geysers and Māori "
                    "culture, the Tongariro Alpine Crossing, and the glaciers and lakes of the South Island. A "
                    "campervan road trip is the classic way to see it.",
     "best_time": "The best time to visit New Zealand is December to March, its summer, for hiking, beaches and "
                  "long days, or the shoulder months of March to April and November for fewer crowds. June to "
                  "August is ski season around Queenstown and Wanaka."},
]
