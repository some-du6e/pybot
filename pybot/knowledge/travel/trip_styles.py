"""Trip-style cells: {place id: {aspect: text}}, merged into the places tables by
modules/travel_destinations.py. "kids" answers family asks ("What are some family-friendly things to
do in London?"); "hidden" answers off-the-beaten-path asks ("Any hidden gems in Paris?"). Cities
inherit their country's cells through `parent`. Each cell answers its ask in the first sentence."""

CELLS = {
    "paris": {
        "kids": "Kids love Paris's Jardin du Luxembourg (puppet shows, toy sailboats and a big playground), the "
                "Jardin d'Acclimatation amusement park, the Cité des Sciences, a Seine boat ride and the Eiffel "
                "Tower. Disneyland Paris is about 40 minutes away by RER, and crêpes make every walk easier.",
        "hidden": "For a quieter Paris, explore the Canal Saint-Martin, the Coulée Verte elevated walkway, the Parc "
                  "des Buttes-Chaumont, the Musée de la Vie Romantique, covered passages like Galerie Vivienne, and "
                  "the village-like Butte-aux-Cailles. The Marché des Enfants Rouges is a local favourite for lunch.",
    },
    "france": {
        "hidden": "For a quieter France, try the Dordogne's castles and cliff villages, Alsace's wine route, the "
                  "Basque coast around Biarritz, lakeside Annecy, and the Gorges du Verdon.",
    },
    "london": {
        "kids": "London is great with kids: the Natural History and Science Museums (both free), the London Eye, "
                "the Tower of London's Beefeater tours, London Zoo, Hamleys toy shop and the Harry Potter studio "
                "tour. Kids under 11 ride the Tube and buses free with a paying adult.",
        "hidden": "Lesser-known London gems include Sir John Soane's Museum, Leighton House, the canals of Little "
                  "Venice, Columbia Road Flower Market on Sundays, Highgate Cemetery and the free views from the Sky "
                  "Garden (book ahead).",
    },
    "uk": {
        "hidden": "For a less touristy Britain, try Northumberland's castles and empty beaches, the Peak District, "
                  "the Pembrokeshire coast in Wales, the cathedral city of Wells, and the Yorkshire Dales.",
    },
    "italy": {
        "kids": "Italy is easy with kids: gelato stops, the Colosseum's gladiator stories, a gondola in Venice, "
                "climbing the Leaning Tower of Pisa (age 8 and up), Pompeii's ruined streets, and beaches on the "
                "Amalfi Coast or in Sardinia. Gardaland, near Lake Garda, is Italy's biggest theme park.",
        "hidden": "For a less touristy Italy, try Puglia's trulli and whitewashed towns, Matera's cave dwellings, "
                  "Umbrian hill towns like Orvieto and Spello, Bologna's food scene, and the Dolomites.",
    },
    "rome": {
        "hidden": "Beyond Rome's classics, try the Quartiere Coppedè, the Aventine Keyhole view of St. Peter's, the "
                  "layered underground of the Basilica di San Clemente, Testaccio's food market, and a walk along "
                  "the ancient Appian Way.",
    },
    "spain": {
        "kids": "Spain is very family-friendly, and kids are welcome everywhere, even at late dinners. Try "
                "PortAventura near Barcelona, Madrid's Retiro Park, the Oceanogràfic aquarium in Valencia, "
                "Barcelona's beaches and Park Güell, and the CosmoCaixa science museum.",
        "hidden": "For a less touristy Spain, try the green coast of Asturias and Galicia, Andalusia's white "
                  "villages like Ronda and Vejer, Cuenca's hanging houses, and the medieval old town of Cáceres.",
    },
    "barcelona": {
        "hidden": "Barcelona's quieter corners include the Bunkers del Carmel for sunset views, the squares of "
                  "Gràcia, the Art Nouveau Hospital de Sant Pau, Montjuïc's gardens and the Poblenou neighbourhood.",
    },
    "portugal": {
        "hidden": "Off Portugal's beaten track, explore the Alentejo's cork forests and Évora, the schist villages "
                  "of the centre, the Douro Valley's wine estates, Peneda-Gerês National Park and the Azores.",
    },
    "greece": {
        "hidden": "For quieter Greek islands, skip Santorini and Mykonos for Milos, Folegandros, Naxos's mountain "
                  "villages, Sifnos or Ikaria; on the mainland, try Nafplio, the Mani peninsula and the Zagori "
                  "villages.",
    },
    "iceland": {
        "hidden": "Beyond the Golden Circle, try the Westfjords, the Snæfellsnes peninsula, Húsavík for whale "
                  "watching, Seyðisfjörður in the east, and the highland hot springs of Landmannalaugar (summer "
                  "only).",
    },
    "japan": {
        "kids": "Japan is wonderful with kids: Tokyo Disneyland and DisneySea, Universal Studios Japan in Osaka, "
                "the Ghibli Museum, teamLab's digital art, Nara's bowing deer, Pokémon Centers and the bullet train "
                "itself. Trains, stations and restaurants are spotless and very family-friendly.",
        "hidden": "Beyond Tokyo and Kyoto, try Kanazawa's gardens and geisha district, the Kumano Kodo pilgrimage "
                  "trails, Takayama and the thatched farmhouses of Shirakawa-go, the art islands of Naoshima, and "
                  "the onsen town of Kinosaki.",
    },
    "tokyo": {
        "hidden": "Tokyo's quieter side includes the old-style Yanaka neighbourhood, Shimokitazawa's thrift shops "
                  "and cafés, the leafy Todoroki Valley, Koenji's tiny music bars, and the Rikugien and Kiyosumi "
                  "gardens.",
    },
    "kyoto": {
        "hidden": "To escape Kyoto's crowds, visit Ohara's temples, the moss garden at Gio-ji, the mountain hike "
                  "from Kurama to Kibune, the Philosopher's Path early in the morning, and Fushimi Inari's upper "
                  "trails beyond the first gates.",
    },
    "thailand": {
        "kids": "Thailand works well with kids: ethical elephant sanctuaries near Chiang Mai (no riding), Bangkok's "
                "Safari World and SEA LIFE aquarium, calm island beaches on Koh Samui and around Krabi, and night "
                "markets full of snacks.",
        "hidden": "Beyond Bangkok and Phuket, try Pai and Chiang Rai in the north, quiet islands like Koh Lanta, "
                  "Koh Mook and Koh Kood, Khao Sok's floating lake bungalows, and the temples and food of Isan.",
    },
    "bali": {
        "kids": "Bali is great with kids: the Bali Safari and Marine Park, Waterbom Bali in Kuta, the Ubud Monkey "
                "Forest (hold on to your bags), rice-terrace walks, and calm beaches in Sanur and Nusa Dua.",
        "hidden": "For a quieter Bali, head to the rice valleys of Sidemen, Amed's black-sand beaches and "
                  "snorkelling, Munduk's waterfalls and lakes, and the east coast of Nusa Penida.",
    },
    "nyc": {
        "kids": "With kids in New York, try the American Museum of Natural History, the Central Park Zoo and "
                "carousel, the Statue of Liberty ferry, the Intrepid Museum's aircraft carrier and the Bronx Zoo. "
                "Kids under 44 inches (112 cm) ride the subway free with a paying adult.",
        "hidden": "Off the usual tourist trail, New York has the Cloisters' medieval art in Fort Tryon Park, "
                  "Roosevelt Island's aerial tram, Little Island, the Brooklyn Botanic Garden, Arthur Avenue's "
                  "Italian food in the Bronx, and Flushing's food halls in Queens.",
    },
    "hawaii": {
        "kids": "Hawaii is perfect with kids: snorkelling with turtles at Hanauma Bay on Oahu, a luau, the Pearl "
                "Harbor memorials for older kids, Volcanoes National Park on the Big Island, and calm beaches like "
                "the Ko Olina lagoons or Kauai's Poipu Beach.",
        "hidden": "For a quieter Hawaii, try Molokai and Lanai, Kauai's North Shore and Waimea Canyon, the Big "
                  "Island's Hilo side, and the lesser-known stops along Maui's Road to Hana.",
    },
    "washington_dc": {
        "kids": "Washington, DC is great for kids because the Smithsonian museums are free: the Air and Space "
                "Museum, Natural History with its dinosaurs and the Hope Diamond, and the National Zoo. Add the "
                "monuments by bike and the International Spy Museum for older kids.",
    },
    "san_francisco": {
        "kids": "With kids in San Francisco, ride a cable car, see the sea lions at Pier 39, explore the "
                "Exploratorium and the California Academy of Sciences, walk part of the Golden Gate Bridge, and "
                "take the ferry to Alcatraz with older kids.",
    },
    "mexico": {
        "kids": "Mexico is great with kids: the Xcaret and Xel-Há eco-parks near Cancún, swimming in cenotes, the "
                "pyramids at Teotihuacán or Chichén Itzá, and calm Riviera Maya beaches. Many resorts have kids' "
                "clubs.",
        "hidden": "For a less touristy Mexico, try Oaxaca's food and markets, San Miguel de Allende, Guanajuato, "
                  "the cenotes around Valladolid, Holbox island, and San Cristóbal de las Casas in Chiapas.",
    },
    "costa_rica": {
        "kids": "Costa Rica is a hit with kids: zip-lining in Monteverde or Arenal, spotting sloths and monkeys in "
                "Manuel Antonio, hanging bridges through the cloud forest, Arenal's hot springs, and baby sea "
                "turtles in Tortuguero in season.",
    },
    "australia": {
        "kids": "Australia is great for families: Sydney's Taronga Zoo and beaches, the Great Barrier Reef by "
                "glass-bottom boat or snorkel, Australia Zoo near Brisbane, the Gold Coast theme parks, and "
                "cuddling a koala at a Queensland wildlife sanctuary.",
    },
}
