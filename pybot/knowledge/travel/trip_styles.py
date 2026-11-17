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
        "romantic": "For romance in Paris, take a sunset Seine cruise, picnic on the Champ de Mars while the "
                    "Eiffel Tower sparkles on the hour after dark, stroll Montmartre's lanes up to Sacré-Cœur, "
                    "wander the Île Saint-Louis, and book a candlelit dinner in Le Marais or Saint-Germain.",
        "theme_parks": "Disneyland Paris is about 40 minutes from central Paris on the RER A, with two parks side "
                       "by side, and Parc Astérix, north of the city, has France's best roller coasters.",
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
        "theme_parks": "Britain's biggest theme parks are Alton Towers in Staffordshire, Thorpe Park near London, "
                       "Legoland Windsor for younger kids, and the Warner Bros. Studio Tour for Harry Potter fans.",
    },
    "italy": {
        "kids": "Italy is easy with kids: gelato stops, the Colosseum's gladiator stories, a gondola in Venice, "
                "climbing the Leaning Tower of Pisa (age 8 and up), Pompeii's ruined streets, and beaches on the "
                "Amalfi Coast or in Sardinia. Gardaland, near Lake Garda, is Italy's biggest theme park.",
        "hidden": "For a less touristy Italy, try Puglia's trulli and whitewashed towns, Matera's cave dwellings, "
                  "Umbrian hill towns like Orvieto and Spello, Bologna's food scene, and the Dolomites.",
        "romantic": "Italy's most romantic spots are Venice by gondola, Positano and Ravello on the Amalfi Coast, "
                    "the lakeside villas of Lake Como, Tuscany's hill towns and vineyards, and Rome's Trevi "
                    "Fountain at night.",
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
        "romantic": "For a romantic Greek trip, watch the sunset in Oia on Santorini, stay in a cave hotel with a "
                    "caldera view, take a private catamaran cruise, and add a quieter island like Milos or Naxos "
                    "for empty beaches and seaside tavernas.",
    },
    "iceland": {
        "hidden": "Beyond the Golden Circle, try the Westfjords, the Snæfellsnes peninsula, Húsavík for whale "
                  "watching, Seyðisfjörður in the east, and the highland hot springs of Landmannalaugar (summer "
                  "only).",
        "romantic": "For a romantic Iceland trip, chase the northern lights from a countryside cabin or "
                    "glass-roofed hut, soak in the Sky Lagoon or the Blue Lagoon, stay at a south-coast lodge, and "
                    "catch the midnight sun in June.",
    },
    "japan": {
        "kids": "Japan is wonderful with kids: Tokyo Disneyland and DisneySea, Universal Studios Japan in Osaka, "
                "the Ghibli Museum, teamLab's digital art, Nara's bowing deer, Pokémon Centers and the bullet train "
                "itself. Trains, stations and restaurants are spotless and very family-friendly.",
        "hidden": "Beyond Tokyo and Kyoto, try Kanazawa's gardens and geisha district, the Kumano Kodo pilgrimage "
                  "trails, Takayama and the thatched farmhouses of Shirakawa-go, the art islands of Naoshima, and "
                  "the onsen town of Kinosaki.",
        "romantic": "For a romantic Japan trip, stay in a ryokan with a private onsen, walk Kyoto's Philosopher's "
                    "Path or Arashiyama at dawn, see Tokyo's night views from Shibuya Sky, and time it for the "
                    "cherry blossoms or autumn leaves.",
        "theme_parks": "Japan's top theme parks are Tokyo Disneyland and DisneySea, the most unusual Disney park "
                       "anywhere, Universal Studios Japan in Osaka with Super Nintendo World and the Wizarding "
                       "World of Harry Potter, and Fuji-Q Highland's record-breaking roller coasters near Mount "
                       "Fuji.",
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
        "romantic": "For a romantic Bali trip, stay in a private pool villa in Ubud or Uluwatu, have a sunset "
                    "seafood dinner on Jimbaran Beach, see the Tegallalang rice terraces at sunrise, book a "
                    "couples' spa treatment, and watch the sunset at Uluwatu Temple.",
    },
    "nyc": {
        "kids": "With kids in New York, try the American Museum of Natural History, the Central Park Zoo and "
                "carousel, the Statue of Liberty ferry, the Intrepid Museum's aircraft carrier and the Bronx Zoo. "
                "Kids under 44 inches (112 cm) ride the subway free with a paying adult.",
        "hidden": "Off the usual tourist trail, New York has the Cloisters' medieval art in Fort Tryon Park, "
                  "Roosevelt Island's aerial tram, Little Island, the Brooklyn Botanic Garden, Arthur Avenue's "
                  "Italian food in the Bronx, and Flushing's food halls in Queens.",
        "romantic": "For romance in New York, walk the Brooklyn Bridge at sunset, row a boat or take a carriage "
                    "ride in Central Park, see the city lights from Top of the Rock, catch a Broadway show and end "
                    "with dinner in the West Village.",
    },
    "hawaii": {
        "kids": "Hawaii is perfect with kids: snorkelling with turtles at Hanauma Bay on Oahu, a luau, the Pearl "
                "Harbor memorials for older kids, Volcanoes National Park on the Big Island, and calm beaches like "
                "the Ko Olina lagoons or Kauai's Poipu Beach.",
        "hidden": "For a quieter Hawaii, try Molokai and Lanai, Kauai's North Shore and Waimea Canyon, the Big "
                  "Island's Hilo side, and the lesser-known stops along Maui's Road to Hana.",
        "romantic": "For romance in Hawaii, watch the sunrise from Haleakalā on Maui, drive the Road to Hana, take "
                    "a sunset sail off Kaanapali, stay on Kauai's North Shore, and share a beachfront dinner or a "
                    "luau.",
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
        "romantic": "For romance in Mexico, try Tulum's beachfront boutique hotels and cenotes, a sunset sail in "
                    "Los Cabos, the rooftop restaurants and colourful streets of San Miguel de Allende, and an "
                    "adults-only resort on the Riviera Maya.",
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
    "venice": {
        "romantic": "For romance in Venice, take a gondola through the quieter canals at dusk, watch the sunset "
                    "from the Accademia Bridge, have a drink on a terrace over the Grand Canal, and explore "
                    "Burano's colourful houses.",
    },
    "maldives": {
        "romantic": "The Maldives is made for couples: book an overwater villa, snorkel the house reef together, "
                    "take a sunset dolphin cruise, and try a private dinner on a sandbank.",
    },
    "caribbean": {
        "romantic": "For a romantic Caribbean trip, the classics are St Lucia's Pitons and rainforest resorts, "
                    "Grace Bay in Turks and Caicos, sunset on Negril's cliffs in Jamaica, and the adults-only "
                    "all-inclusives of Antigua and Aruba.",
    },
    "los_angeles": {
        "theme_parks": "LA's big theme parks are Disneyland and Disney California Adventure in Anaheim, Universal "
                       "Studios Hollywood with its studio tour and Super Nintendo World, Six Flags Magic Mountain "
                       "for roller coasters, and Knott's Berry Farm.",
    },
    "korea": {
        "theme_parks": "Seoul's big theme parks are Lotte World, the world's largest indoor theme park, and "
                       "Everland, about an hour south, with Korea's best roller coasters and a safari.",
    },
    "china": {
        "theme_parks": "China's top theme parks are Shanghai Disneyland and Universal Beijing Resort, plus Hong "
                       "Kong Disneyland and Ocean Park if you pass through Hong Kong.",
    },
    "dubai": {
        "theme_parks": "Dubai's theme parks include IMG Worlds of Adventure (indoors), Dubai Parks and Resorts "
                       "with Motiongate and Legoland, and the Aquaventure and Wild Wadi water parks; Ferrari World "
                       "and Warner Bros. World are on Yas Island in Abu Dhabi.",
    },
    "singapore": {
        "theme_parks": "Singapore's Universal Studios is on Sentosa Island, next to the S.E.A. Aquarium and "
                       "Adventure Cove Waterpark, and the Night Safari is another family favourite.",
    },
}
