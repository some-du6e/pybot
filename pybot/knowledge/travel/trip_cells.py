"""Food, packing, getting-around and crafts cells (task #296): "What should I eat in Istanbul?", "What
should I pack for Singapore?", "How do we get around Scotland?", "Where can I buy a good rug in
Marrakech?" for the places whose table had no cell for that
aspect, so those asks got the unknown-place template, another area's tip (a nutrition plate for "what
dishes should I not miss in Istanbul?") or nothing. Merged by modules/travel_destinations.py
(CELL_FILES); one key per place and aspect across all cell files, each under 300 characters."""

CELLS = {
    "prague": {
        "food": "In Prague, try svíčková (beef in a creamy sauce with bread dumplings), roast pork with "
                "sauerkraut, goulash, fried cheese (smažený sýr) and open-faced chlebíčky, with a Pilsner "
                "Urquell. A pub like Lokál does them all well; the chimney cake (trdelník) is a tourist snack, "
                "not a tradition.",
        "packing": "For Prague, pack comfortable shoes with good grip for steep cobbled streets, layers and a "
                   "rain jacket in spring and autumn, and a warm coat, hat and gloves from November to March, "
                   "when it often freezes. Bring a Type E plug adapter and a zipped crossbody bag against "
                   "pickpockets.",
    },
    "croatia": {
        "food": "In Croatia, eat seafood on the coast: grilled fish, black risotto with cuttlefish ink, Ston "
                "oysters and mussels buzara, plus peka (meat or octopus slow-cooked under an iron bell; order "
                "it ahead), Dalmatian pršut and Pag cheese. In Istria, try truffle pasta, and in Zagreb, "
                "štrukli.",
        "packing": "For Croatia's coast in summer, pack light clothes, swimwear, water shoes for the pebble and "
                   "rock beaches, sunscreen, a hat and a cover-up for churches and old towns. Add a light "
                   "jacket for evening ferries, shoes with grip for the polished stone streets, and a Type F "
                   "plug adapter.",
        "transport": "In Croatia, buses link Zagreb, Split and Dubrovnik, Jadrolinija ferries and fast "
                     "catamarans hop between the islands (book catamarans ahead in July and August), and a "
                     "rental car is best for Istria and Plitvice Lakes. Trains are slow and don't reach "
                     "Dubrovnik.",
    },
    "istanbul": {
        "crafts": "In Istanbul, look for hand-painted İznik-style ceramics, kilims and carpets, copper "
                  "coffee pots, Turkish cotton towels (peshtemal), evil-eye glass beads and mosaic lamps in "
                  "the Grand Bazaar and the Arasta Bazaar. Haggle politely, and get a certificate for any "
                  "antique carpet.",
        "food": "In Istanbul, start with simit and a Turkish breakfast spread, then try döner and İskender "
                "kebab, balık ekmek (fish sandwiches) by the Galata Bridge, lahmacun, meze with rakı, and "
                "baklava or künefe with tea or Turkish coffee. In Cappadocia, order testi kebab, cooked in a "
                "sealed clay pot.",
    },
    "europe": {
        "food": "Each country has its classics: pasta and gelato in Italy, tapas and paella in Spain, "
                "croissants, cheese and wine in France, pastéis de nata in Portugal, schnitzel and beer halls "
                "in Germany and Austria, and souvlaki and moussaka in Greece. Markets like Barcelona's "
                "La Boqueria are great for grazing.",
    },
    "maldives": {
        "food": "In the Maldives, try mas huni (tuna, coconut and onion) with roshi flatbread for breakfast, "
                "garudhiya fish broth, reef fish curry, and hedhikaa snacks like fish cakes and bajiya. Resorts "
                "serve excellent seafood, and several have underwater or overwater restaurants worth a "
                "splurge.",
        "packing": "For the Maldives, pack swimwear, light cotton or linen clothes, reef-safe sunscreen, a hat, "
                   "sunglasses, a rash guard and your own snorkel mask if you have a good one; resorts are "
                   "barefoot, so sandals are plenty. Cover shoulders and knees on local islands and in Malé.",
        "transport": "Getting around the Maldives means boats and seaplanes: your resort arranges a speedboat "
                     "or seaplane transfer from Malé's Velana airport (seaplanes fly only in daylight), far "
                     "atolls need a domestic flight first, and public ferries link local islands cheaply but "
                     "slowly.",
    },
    "grand_canyon": {
        "food": "At the South Rim, El Tovar's dining room is the classic sit-down meal (book ahead), the "
                "Arizona Steakhouse and the Harvey House Café sit right on the rim, and the market at Market "
                "Plaza has a deli and groceries for picnics. Tusayan, just outside the entrance, has pizza, "
                "burgers and Mexican.",
    },
    "los_angeles": {
        "food": "In LA, eat tacos from a truck or stand (Leo's for al pastor), Korean barbecue in Koreatown, a "
                "French dip at Philippe's, a burger at In-N-Out, and anything at Grand Central Market "
                "downtown. Thai Town, Little Tokyo and the San Gabriel Valley's Chinese restaurants are worth "
                "the drive.",
        "packing": "For LA, pack layers: warm, sunny days turn cool at night and by the ocean, and 'June gloom' "
                   "brings grey, mild mornings in early summer. Bring sunglasses, sunscreen, a swimsuit, "
                   "comfortable shoes and a light jacket or hoodie; dress is casual almost everywhere.",
    },
    "washington_dc": {
        "food": "In D.C., get a half-smoke at Ben's Chili Bowl on U Street, Ethiopian food in Shaw and on U "
                "Street, crab cakes and Maryland blue crabs at the Wharf, and a food hall lunch at Union "
                "Market. On the Mall, the Mitsitam Café in the National Museum of the American Indian is the "
                "best museum lunch.",
        "packing": "For D.C., pack very comfortable walking shoes, since the National Mall alone is about 2 "
                   "miles long, plus light clothes and a water bottle for hot, humid summers, a warm coat for "
                   "winter, and layers in spring and fall. Carry a small bag; every museum screens bags at the "
                   "door.",
    },
    "yellowstone": {
        "food": "In Yellowstone, the dining rooms at the Old Faithful Inn, Lake Yellowstone Hotel and Canyon "
                "Lodge serve hearty meals (bison burgers, trout, huckleberry desserts), and general stores sell "
                "sandwiches and groceries. Options are far apart, so pack a cooler with picnic food for the "
                "drives.",
        "transport": "You need a car in Yellowstone: the Grand Loop Road links Old Faithful, Grand Prismatic, "
                     "the Grand Canyon of the Yellowstone and Lamar Valley in a figure eight about 140 miles "
                     "long, with no park shuttle. Drives between areas take an hour or two, longer in bison "
                     "jams.",
    },
    "yosemite": {
        "food": "In Yosemite, the Ahwahnee's dining room is the splurge, Curry Village has a pizza deck, and "
                "Yosemite Valley Lodge's Base Camp Eatery and the Village Store cover quick meals and "
                "groceries. Choices are limited, so bring picnic supplies, and keep food in the bear lockers.",
        "transport": "In Yosemite Valley, park once and ride the free shuttle, which loops past Yosemite "
                     "Village, Curry Village, the lodges and the main trailheads, or walk and bike the flat "
                     "Valley paths. YARTS buses come in from Merced, Fresno and Mammoth Lakes, so you can skip "
                     "driving.",
    },
    "alaska": {
        "food": "In Alaska, eat wild salmon (king, sockeye or silver), halibut fish and chips, king crab legs "
                "and a reindeer sausage from a street cart in Anchorage. Try birch syrup and wild berry "
                "desserts, and stop at a smokehouse for smoked salmon to take home.",
        "transport": "In Alaska, rent a car in Anchorage for the Seward and Glenn Highways, or ride the Alaska "
                     "Railroad's scenic routes to Seward, Denali and Fairbanks. The Inside Passage is best by "
                     "cruise ship or the Alaska Marine Highway ferry, and remote spots need a small plane.",
    },
    "miami": {
        "food": "In Miami, get a Cuban sandwich and a cafecito (tiny, sweet espresso) in Little Havana, stone "
                "crab claws in season (October to May) at Joe's, ceviche and other Peruvian food, and "
                "croquetas from a ventanita coffee window. In the Keys, finish with key lime pie and conch "
                "fritters.",
        "packing": "For Miami, pack swimwear, light breathable clothes, sandals, sunscreen and sunglasses, plus "
                   "a light layer for the chilly air-conditioning and a compact umbrella for afternoon storms "
                   "(June to October is the rainy season). Add a dressier outfit for South Beach restaurants "
                   "and clubs.",
    },
    "caribbean": {
        "food": "Caribbean food changes island to island: jerk chicken and ackee and saltfish in Jamaica, conch "
                "fritters in the Bahamas, flying fish and cou-cou in Barbados, mofongo in Puerto Rico, and roti "
                "and doubles in Trinidad. Wash it down with rum punch or a cold Carib or Red Stripe.",
        "transport": "It depends on the island: rent a car on the bigger ones like Jamaica, Barbados, Puerto "
                     "Rico or Aruba (Jamaica and Barbados drive on the left), agree taxi fares before you get "
                     "in, or ride the cheap local minibuses. Between islands, take ferries in the Virgin "
                     "Islands or short flights.",
    },
    "safari": {
        "food": "On safari, lodges and camps serve hearty buffets or set menus, with a braai (barbecue), bush "
                "breakfasts and a sundowner drink at sunset. In East Africa, try nyama choma (roast meat) and "
                "ugali; in southern Africa, biltong, boerewors and bobotie. Camps cater to diets if you tell "
                "them ahead.",
        "transport": "On safari you ride in an open or pop-top 4x4 with a guide, and camps arrange transfers. "
                     "Between parks, small bush planes are fastest (soft bags only, often 15 kg), while road "
                     "transfers are cheaper but long and bumpy. Self-driving works well in Kruger and Namibia's "
                     "Etosha.",
    },
    "south_africa": {
        "food": "In South Africa, have a braai (barbecue) with boerewors sausage, biltong, bobotie (spiced "
                "mince with an egg topping), bunny chow (curry in a hollowed loaf) in Durban, and Cape Malay "
                "curries in Cape Town's Bo-Kaap. Pair it with Stellenbosch wine and finish with malva pudding.",
        "packing": "For South Africa, pack layers: Cape Town's weather changes fast, winters (June to August) "
                   "are cool and wet, and summers are hot. For a safari, add neutral colours, a warm jacket for "
                   "dawn game drives, binoculars and sunscreen. Bring a Type M plug adapter, the big round "
                   "three-pin one.",
        "transport": "In South Africa, rent a car for the Garden Route, the Winelands and Kruger (driving is on "
                     "the left and main roads are good), and use Uber rather than walking at night in the "
                     "cities. Cheap domestic flights link Cape Town, Johannesburg and Durban.",
    },
    "france": {
        "packing": "For France, pack comfortable walking shoes that look smart, layers and a light rain "
                   "jacket, a scarf, one nicer outfit for dinner, and a zipped crossbody bag against "
                   "pickpockets in Paris. Summers are warm, winters cold and damp, so bring a warm coat from "
                   "November to March, and a Type E adapter.",
    },
    "amsterdam": {
        "packing": "For Amsterdam, pack a waterproof jacket and layers in any season, since showers and wind "
                   "blow in off the North Sea, plus comfortable shoes for cobbles and bridges, and a warm coat, "
                   "hat and gloves from November to March. Bring a Type F plug adapter and skip anything that "
                   "can't get wet.",
    },
    "germany": {
        "packing": "For Germany, pack layers and a rain jacket in any season, comfortable shoes for cobbled old "
                   "towns, and a warm coat, hat and gloves for winter and the Christmas markets. Bring a Type F "
                   "plug adapter, some cash (plenty of cafés and bakeries still don't take cards) and a "
                   "reusable bag.",
    },
    "china": {
        "packing": "For China, pack comfortable walking shoes, layers for the season (Beijing is hot in summer "
                   "and freezing in winter, the south is humid), tissues and hand sanitizer, since many public "
                   "toilets have no paper, and your medicines. Set up Alipay or WeChat Pay before you go.",
    },
    "korea": {
        "packing": "For Korea, pack for strong seasons: light, breathable clothes for humid summers, layers for "
                   "spring and autumn, and a padded coat, hat and gloves for freezing winters. Bring "
                   "comfortable slip-on shoes, since you'll take them off often, and a Type F plug adapter.",
    },
    "singapore": {
        "packing": "For Singapore, pack light, breathable clothes for the heat and humidity all year, a compact "
                   "umbrella for sudden afternoon storms, sandals and comfortable walking shoes, sunscreen, and a "
                   "light layer for the icy air-conditioning indoors. Bring a Type G (UK-style) plug adapter.",
    },
    "chicago": {
        "packing": "For Chicago, pack for the season: a heavy coat, hat, gloves and waterproof boots from "
                   "December to March, when the wind off Lake Michigan bites, layers and a rain jacket in spring "
                   "and fall, and light clothes for hot, humid summers. Bring comfortable shoes for the "
                   "lakefront.",
    },
    "new_orleans": {
        "packing": "For New Orleans, pack light, breathable clothes for the heat and humidity, an umbrella for "
                   "afternoon storms, comfortable shoes for uneven sidewalks, and a jacket or dress for old-line "
                   "restaurants like Galatoire's and Commander's Palace, which have dress codes. Add a costume "
                   "for Mardi Gras.",
    },
    "scotland": {
        "transport": "Trains link Edinburgh, Glasgow, Stirling and Inverness, and the West Highland Line to "
                     "Fort William and Mallaig is one of the great rail trips. For the Highlands and "
                     "Skye, a rental car gives the most freedom (mind the single-track roads); otherwise "
                     "Citylink buses and day tours cover the sights.",
    },
    "disney_world": {
        "transport": "At Disney World, free buses link every park and Disney resort, the monorail runs between "
                     "the Magic Kingdom, Epcot and three resorts, the Skyliner gondola connects Epcot and "
                     "Hollywood Studios with several hotels, and boats cross to some parks. Allow about an hour "
                     "between parks.",
    },
    "new_zealand": {
        "transport": "In New Zealand, a rental car or campervan is the best way to get around (drive on the "
                     "left; roads wind, so drives take longer than the map suggests), with ferries between the "
                     "islands from Wellington to Picton. InterCity buses link the towns, and domestic flights "
                     "save time.",
    },
    "morocco": {
        "crafts": "Morocco's classic crafts are Berber rugs (thick Beni Ourain wool or flat-woven kilims), "
                  "leather bags and babouche slippers from the Fes tanneries, painted ceramics from Fes and "
                  "Safi, brass lanterns, and argan oil from women's cooperatives. Haggle with a smile, "
                  "starting near a third of the price.",
        "transport": "In Morocco, trains link Tangier, Rabat, Casablanca, Fes and Marrakech (the Al Boraq "
                     "high-speed line runs Tangier to Casablanca), CTM and Supratours buses go almost everywhere "
                     "else, and petit taxis work in the cities (ask for the meter). For the desert, hire a "
                     "driver or join a tour.",
    },
    "mexico": {
        "crafts": "Mexico's best crafts are Talavera pottery from Puebla, Oaxaca's painted wooden alebrijes "
                  "and black clay pottery, hand-woven Zapotec rugs from Teotitlán del Valle, silver from "
                  "Taxco, and embroidered huipiles from Oaxaca and Chiapas. Buy at the artisans' own "
                  "workshops and markets when you can.",
    },
    "peru": {
        "crafts": "Peru's top crafts are alpaca knitwear and blankets, hand-woven textiles from the weaving "
                  "cooperatives in Chinchero and the Sacred Valley, Ayacucho retablos (painted boxes with "
                  "tiny scenes), carved gourds and Chulucanas pottery. Real alpaca feels soft and cool; "
                  "cheap, shiny 'alpaca' is often acrylic.",
    },
    "india": {
        "crafts": "India's crafts vary by region: block-printed cotton and blue pottery in Jaipur, pashmina "
                  "shawls and papier-mâché from Kashmir, marble inlay in Agra, brass and silverwork, and "
                  "silk saris from Varanasi. Government emporiums and Delhi's Dilli Haat market have fair, "
                  "fixed prices.",
    },
    "italy": {
        "crafts": "Italy's crafts are regional: leather bags, gloves and marbled paper in Florence, Murano "
                  "glass and Burano lace in Venice, hand-painted ceramics from Deruta and the Amalfi Coast, "
                  "and inlaid wood in Sorrento. Buy Murano glass at the island's own furnaces to avoid "
                  "imported copies.",
    },
    "thailand": {
        "crafts": "Thailand's crafts include Thai silk (Jim Thompson is the famous name), celadon pottery, "
                  "painted paper umbrellas from Bo Sang near Chiang Mai, wood carvings, and hill tribe "
                  "textiles and silver. Chiang Mai's night markets and Sunday Walking Street are the best "
                  "places to browse.",
    },
    "vietnam": {
        "crafts": "Vietnam's crafts include lacquerware, silk lanterns and made-to-measure clothes from Hoi "
                  "An's tailors (ready in a day or two), Bat Trang ceramics near Hanoi, embroidered hill "
                  "tribe textiles around Sapa, and conical hats.",
    },
    "bali": {
        "crafts": "Bali's crafts go village by village: silver jewelry in Celuk, wood carving in Mas, stone "
                  "carving in Batubulan, paintings in Ubud, and batik and ikat textiles. Ubud Art Market "
                  "is good for browsing; bargain politely, and buy straight from workshops for better "
                  "quality.",
    },
}
