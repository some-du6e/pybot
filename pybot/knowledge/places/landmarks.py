"""Landmarks, natural wonders, regions and big non-capital cities for pybot/modules/places.py: "Where is
the Eiffel Tower?", "Which country is Machu Picchu in?", "What state is the Grand Canyon in?", "What
continent is the Sahara in?". One row each:

    (display, names, continent, where)

display    how a continent answer names it ("the Sahara")
names      how people type it, matched after normalize() with "the " optional
continent  a continent name, or a whole sentence (ending in ".") that answers "which continent" by itself
where      the answer to "where is it": city, region, country first, then one fact
Capital cities are answered from pybot/knowledge/geography/capitals.py, so they are not repeated here.
"""

LANDMARKS = [
    # Buildings and monuments
    ("the Eiffel Tower", ["eiffel tower"], "Europe",
     "The Eiffel Tower is in Paris, France, on the Champ de Mars beside the Seine River. Gustave Eiffel's company "
     "finished it in 1889, and at about 330 m (1,083 ft) it is still the tallest structure in Paris."),
    ("the Statue of Liberty", ["statue of liberty", "lady liberty"], "North America",
     "The Statue of Liberty stands on Liberty Island in New York Harbor, in New York City. France gave it to the "
     "United States in 1886."),
    ("the Taj Mahal", ["taj mahal"], "Asia",
     "The Taj Mahal is in Agra, in the state of Uttar Pradesh in northern India, on the banks of the Yamuna River. "
     "Emperor Shah Jahan built it in the 1600s as a tomb for his wife Mumtaz Mahal."),
    ("the Great Wall of China", ["great wall of china", "great wall", "chinese wall"], "Asia",
     "The Great Wall of China runs across northern China for thousands of kilometers, from the Bohai Sea near "
     "Beijing west into the Gobi Desert. The most visited sections, such as Badaling and Mutianyu, are just north "
     "of Beijing."),
    ("Machu Picchu", ["machu picchu", "machu pichu"], "South America",
     "Machu Picchu is in Peru, high in the Andes above the Urubamba River valley, about 80 km (50 miles) northwest "
     "of Cusco. The Inca built it in the 1400s."),
    ("the Colosseum", ["colosseum", "coliseum", "roman colosseum"], "Europe",
     "The Colosseum is in the center of Rome, Italy, just east of the Roman Forum. It was finished in AD 80 and "
     "held around 50,000 spectators."),
    ("the Pyramids of Giza", ["pyramids of giza", "great pyramid", "great pyramids", "great pyramid of giza",
                              "pyramids", "egyptian pyramids", "giza pyramids", "pyramids of egypt"], "Africa",
     "The Great Pyramids are at Giza, on the western edge of Cairo in Egypt, on the west bank of the Nile. The Great "
     "Pyramid was built around 2560 BC for the pharaoh Khufu."),
    ("the Great Sphinx", ["sphinx", "great sphinx", "great sphinx of giza"], "Africa",
     "The Great Sphinx is at Giza, on the edge of Cairo in Egypt, beside the pyramids."),
    ("Stonehenge", ["stonehenge"], "Europe",
     "Stonehenge is on Salisbury Plain in Wiltshire, in southern England, about 140 km (90 miles) west of London. "
     "Its stones were raised around 2500 BC."),
    ("Big Ben", ["big ben"], "Europe",
     "Big Ben is the great bell in the clock tower at the north end of the Houses of Parliament in Westminster, "
     "London. The tower itself is officially called the Elizabeth Tower."),
    ("the Tower of London", ["tower of london"], "Europe",
     "The Tower of London is on the north bank of the River Thames in central London, England, next to Tower Bridge."),
    ("Buckingham Palace", ["buckingham palace"], "Europe",
     "Buckingham Palace is in Westminster, in central London, at the end of The Mall beside St James's Park."),
    ("the Leaning Tower of Pisa", ["leaning tower of pisa", "tower of pisa", "leaning tower"], "Europe",
     "The Leaning Tower of Pisa is in Pisa, in the Tuscany region of central Italy, on the city's Piazza dei "
     "Miracoli. It is the bell tower of Pisa Cathedral."),
    ("the Acropolis", ["acropolis", "parthenon"], "Europe",
     "The Acropolis is a rocky hill in the center of Athens, Greece, and the Parthenon, a temple to the goddess "
     "Athena built in the 400s BC, stands on top of it."),
    ("the Sagrada Família", ["sagrada familia", "sagrada família"], "Europe",
     "The Sagrada Família is in Barcelona, Spain. Antoni Gaudí's basilica has been under construction since 1882."),
    ("Christ the Redeemer", ["christ the redeemer", "christ the redeemer statue"], "South America",
     "Christ the Redeemer stands on top of Corcovado mountain in Rio de Janeiro, Brazil, about 700 m (2,300 ft) "
     "above the city."),
    ("the Sydney Opera House", ["sydney opera house"], "Oceania",
     "The Sydney Opera House is on Bennelong Point in Sydney Harbour, in Sydney, Australia, near the Harbour Bridge."),
    ("the Golden Gate Bridge", ["golden gate bridge", "golden gate"], "North America",
     "The Golden Gate Bridge spans the strait at the entrance to San Francisco Bay, linking San Francisco to Marin "
     "County in California."),
    ("Mount Rushmore", ["mount rushmore", "mt rushmore"], "North America",
     "Mount Rushmore is in the Black Hills of South Dakota, near the town of Keystone. It shows the faces of "
     "Presidents Washington, Jefferson, Theodore Roosevelt and Lincoln."),
    ("the White House", ["white house"], "North America",
     "The White House is at 1600 Pennsylvania Avenue NW in Washington, D.C. Every US president since John Adams, "
     "in 1800, has lived there."),
    ("the Empire State Building", ["empire state building"], "North America",
     "The Empire State Building is on Fifth Avenue at 34th Street in Midtown Manhattan, New York City."),
    ("Times Square", ["times square"], "North America",
     "Times Square is in Midtown Manhattan, New York City, where Broadway crosses Seventh Avenue between 42nd and "
     "47th Streets."),
    ("Hollywood", ["hollywood"], "North America",
     "Hollywood is a neighborhood of Los Angeles, California, and the home of the American film industry. The "
     "Hollywood Sign stands on Mount Lee in the hills above it."),
    ("Silicon Valley", ["silicon valley"], "North America",
     "Silicon Valley is the southern part of the San Francisco Bay Area in northern California, around San Jose, "
     "Palo Alto and Mountain View, home to tech companies such as Apple and Google."),
    ("the Burj Khalifa", ["burj khalifa"], "Asia",
     "The Burj Khalifa is in downtown Dubai, in the United Arab Emirates. At 828 m (2,717 ft), it is the tallest "
     "building in the world."),
    ("the Petronas Towers", ["petronas towers", "petronas twin towers"], "Asia",
     "The Petronas Twin Towers are in the center of Kuala Lumpur, Malaysia."),
    ("Angkor Wat", ["angkor wat", "angkor"], "Asia",
     "Angkor Wat is near the city of Siem Reap in northwestern Cambodia. Built in the 1100s, it is the largest "
     "religious monument in the world."),
    ("the Forbidden City", ["forbidden city"], "Asia",
     "The Forbidden City is in the center of Beijing, China, just north of Tiananmen Square. It was the palace of "
     "China's emperors from 1420 to 1912."),
    ("the Terracotta Army", ["terracotta army", "terracotta warriors", "terra cotta warriors", "terra cotta army"], "Asia",
     "The Terracotta Army is near Xi'an, in Shaanxi province in northwest China, buried beside the tomb of China's "
     "first emperor, Qin Shi Huang."),
    ("Chichén Itzá", ["chichen itza", "chichén itzá"], "North America",
     "Chichén Itzá is on Mexico's Yucatán Peninsula, about 120 km (75 miles) east of Mérida. It was a great Maya "
     "city, famous for the El Castillo pyramid."),
    ("Easter Island", ["easter island", "rapa nui", "moai", "easter island statues"], "Oceania",
     "Easter Island (Rapa Nui) is a remote island in the southeastern Pacific Ocean, about 3,500 km (2,200 miles) "
     "west of Chile, which it belongs to. It is famous for its giant moai statues."),
    ("the Louvre", ["louvre", "louvre museum"], "Europe",
     "The Louvre is in the center of Paris, France, on the Right Bank of the Seine. It is the world's most visited "
     "art museum and home of the Mona Lisa."),
    ("the Mona Lisa", ["mona lisa"], "Europe",
     "The Mona Lisa hangs in the Louvre Museum in Paris, France, behind protective glass."),
    ("Notre-Dame", ["notre dame", "notre dame cathedral", "notre-dame", "notre-dame cathedral"], "Europe",
     "Notre-Dame Cathedral is on the Île de la Cité, an island in the Seine in the heart of Paris, France. It "
     "reopened in December 2024 after the 2019 fire."),
    ("the Arc de Triomphe", ["arc de triomphe"], "Europe",
     "The Arc de Triomphe is in Paris, France, at the western end of the Champs-Élysées."),
    ("the Brandenburg Gate", ["brandenburg gate"], "Europe",
     "The Brandenburg Gate is in central Berlin, Germany, at the western end of the boulevard Unter den Linden."),
    ("the Berlin Wall", ["berlin wall"], "Europe",
     "The Berlin Wall divided Berlin, Germany, from 1961 to 1989. Its longest surviving stretch is the East Side "
     "Gallery along the Spree River."),
    ("Neuschwanstein Castle", ["neuschwanstein castle", "neuschwanstein"], "Europe",
     "Neuschwanstein Castle is in Bavaria, in southern Germany, on a hill above the village of Hohenschwangau near "
     "Füssen, close to the Austrian border."),
    ("the Kremlin", ["kremlin", "red square", "st basil's cathedral", "saint basil's cathedral"], "Europe",
     "The Kremlin is in the center of Moscow, Russia, on the Moskva River, beside Red Square and St. Basil's Cathedral."),
    ("the Sistine Chapel", ["sistine chapel", "st peter's basilica", "saint peter's basilica"], "Europe",
     "The Sistine Chapel is in Vatican City, inside Rome, Italy, in the Apostolic Palace next to St. Peter's Basilica."),
    ("the Trevi Fountain", ["trevi fountain"], "Europe",
     "The Trevi Fountain is in central Rome, Italy, in the Trevi district near the Quirinal Palace."),
    ("the Alhambra", ["alhambra"], "Europe",
     "The Alhambra is a Moorish palace and fortress on a hill above Granada, in Andalusia in southern Spain."),
    ("Tower Bridge", ["tower bridge"], "Europe",
     "Tower Bridge crosses the River Thames in London, England, right next to the Tower of London."),
    ("the London Eye", ["london eye"], "Europe",
     "The London Eye is on the South Bank of the River Thames in London, across the river from the Houses of Parliament."),
    ("the Space Needle", ["space needle"], "North America",
     "The Space Needle is in Seattle, Washington, at the Seattle Center just north of downtown."),
    ("the Gateway Arch", ["gateway arch", "st louis arch"], "North America",
     "The Gateway Arch is in St. Louis, Missouri, on the west bank of the Mississippi River."),
    ("Alcatraz", ["alcatraz", "alcatraz island"], "North America",
     "Alcatraz is a small island in San Francisco Bay, California, about 2 km (1.25 miles) off the city's shore. "
     "Its famous federal prison closed in 1963."),
    ("the CN Tower", ["cn tower"], "North America",
     "The CN Tower is in downtown Toronto, Ontario, Canada, near the shore of Lake Ontario."),
    ("the Panama Canal", ["panama canal"], "North America",
     "The Panama Canal cuts across the Isthmus of Panama in Central America, linking the Caribbean Sea and the "
     "Atlantic to the Pacific Ocean in about 82 km (51 miles)."),
    ("the Suez Canal", ["suez canal"], "The Suez Canal runs through Egypt along the line where Africa meets Asia.",
     "The Suez Canal is in Egypt, linking the Mediterranean Sea to the Red Sea across the Isthmus of Suez, which "
     "separates Africa from Asia."),
    ("Hagia Sophia", ["hagia sophia", "aya sofya"], "Europe",
     "Hagia Sophia is in Istanbul, Turkey, in the Sultanahmet district of the old city, on the European side of "
     "the Bosphorus."),
    ("the Blue Mosque", ["blue mosque", "sultan ahmed mosque"], "Europe",
     "The Blue Mosque (Sultan Ahmed Mosque) is in Istanbul, Turkey, across a square from Hagia Sophia."),
    # Mountains and volcanoes
    ("Mount Everest", ["mount everest", "mt everest", "everest"], "Asia",
     "Mount Everest is in the Himalayas, on the border between Nepal and the Tibet region of China. At 8,849 m "
     "(29,032 ft), it is the highest mountain on Earth."),
    ("K2", ["k2", "mount k2"], "Asia",
     "K2 is in the Karakoram range on the border between Pakistan and China. At 8,611 m (28,251 ft), it is the "
     "second-highest mountain on Earth."),
    ("Mount Kilimanjaro", ["mount kilimanjaro", "mt kilimanjaro", "kilimanjaro"], "Africa",
     "Mount Kilimanjaro is in northeastern Tanzania, near the border with Kenya. At 5,895 m (19,341 ft), it is the "
     "highest mountain in Africa."),
    ("Mont Blanc", ["mont blanc", "mount blanc"], "Europe",
     "Mont Blanc is in the Alps on the border between France and Italy, above Chamonix. At about 4,806 m (15,768 ft), "
     "it is the highest peak in the Alps."),
    ("the Matterhorn", ["matterhorn"], "Europe",
     "The Matterhorn is in the Alps on the border between Switzerland and Italy, above the Swiss town of Zermatt."),
    ("Mount Olympus", ["mount olympus", "mt olympus", "olympus"], "Europe",
     "Mount Olympus is in northern Greece, between Thessaly and Macedonia near the Aegean coast. At 2,917 m "
     "(9,570 ft), it is Greece's highest mountain, and in Greek myth it was the home of the gods."),
    ("Mount Vesuvius", ["mount vesuvius", "mt vesuvius", "vesuvius"], "Europe",
     "Mount Vesuvius is on the Bay of Naples in southern Italy, about 9 km (6 miles) east of Naples. Its eruption "
     "in AD 79 buried Pompeii."),
    ("Mount Etna", ["mount etna", "mt etna", "etna"], "Europe",
     "Mount Etna is on the east coast of Sicily, Italy, near Catania, and it is one of the most active volcanoes in "
     "the world."),
    ("Mount Fuji", ["mount fuji", "mt fuji", "fuji", "fujisan"], "Asia",
     "Mount Fuji is on Honshu, Japan's main island, about 100 km (60 miles) southwest of Tokyo. At 3,776 m "
     "(12,388 ft), it is Japan's highest mountain."),
    ("Denali", ["denali", "mount mckinley", "mt mckinley"], "North America",
     "Denali is in the Alaska Range in south-central Alaska. At 6,190 m (20,310 ft), it is the highest mountain in "
     "North America."),
    ("Aconcagua", ["aconcagua", "mount aconcagua"], "South America",
     "Aconcagua is in the Andes in western Argentina, near the border with Chile. At 6,961 m (22,838 ft), it is the "
     "highest mountain in the Americas."),
    ("Mount St. Helens", ["mount st helens", "mt st helens", "mount saint helens"], "North America",
     "Mount St. Helens is in southwestern Washington State, about 80 km (50 miles) northeast of Portland, Oregon. "
     "It erupted in 1980."),
    ("Table Mountain", ["table mountain"], "Africa",
     "Table Mountain is in Cape Town, South Africa, a flat-topped mountain overlooking the city and Table Bay."),
    # Parks, canyons, deserts and forests
    ("the Grand Canyon", ["grand canyon"], "North America",
     "The Grand Canyon is in northern Arizona, carved by the Colorado River. It is about 446 km (277 miles) long "
     "and up to 1.8 km (over a mile) deep."),
    ("Yellowstone", ["yellowstone", "yellowstone national park", "yellowstone park", "old faithful"], "North America",
     "Yellowstone National Park is mostly in northwestern Wyoming, with small parts in Montana and Idaho. It became "
     "the world's first national park in 1872, and Old Faithful is its most famous geyser."),
    ("Yosemite", ["yosemite", "yosemite national park"], "North America",
     "Yosemite National Park is in the Sierra Nevada mountains of eastern California, about 270 km (170 miles) east "
     "of San Francisco."),
    ("Death Valley", ["death valley"], "North America",
     "Death Valley is in eastern California, near the Nevada border, in the Mojave Desert. It is the hottest, "
     "driest and lowest place in North America."),
    ("the Sahara", ["sahara", "sahara desert"], "Africa",
     "The Sahara covers most of North Africa, from the Atlantic coast to the Red Sea, across 11 countries including "
     "Algeria, Libya, Egypt, Mali and Niger. It is the largest hot desert in the world."),
    ("the Gobi Desert", ["gobi", "gobi desert"], "Asia",
     "The Gobi Desert is in East Asia, across southern Mongolia and northern China."),
    ("the Kalahari Desert", ["kalahari", "kalahari desert"], "Africa",
     "The Kalahari Desert is in southern Africa, covering most of Botswana and parts of Namibia and South Africa."),
    ("the Atacama Desert", ["atacama", "atacama desert"], "South America",
     "The Atacama Desert is in northern Chile, along the Pacific coast of South America, and it is one of the "
     "driest places on Earth."),
    ("the Amazon rainforest", ["amazon rainforest", "amazon rain forest", "amazon jungle", "amazon"], "South America",
     "The Amazon rainforest covers much of northern South America, mostly in Brazil, with parts in Peru, Colombia, "
     "Venezuela, Ecuador, Bolivia, Guyana, Suriname and French Guiana. It is the largest rainforest in the world."),
    ("the Serengeti", ["serengeti", "serengeti national park", "maasai mara", "masai mara"], "Africa",
     "The Serengeti is in northern Tanzania, in East Africa, and it continues into southwestern Kenya as the Maasai "
     "Mara."),
    ("the Galápagos Islands", ["galapagos", "galapagos islands", "galápagos islands"], "South America",
     "The Galápagos Islands are in the Pacific Ocean about 1,000 km (600 miles) off the coast of Ecuador, which "
     "they belong to."),
    ("the Great Barrier Reef", ["great barrier reef", "barrier reef"], "Oceania",
     "The Great Barrier Reef is off the northeast coast of Australia, in the Coral Sea along Queensland. It "
     "stretches about 2,300 km (1,400 miles) and is the world's largest coral reef system."),
    ("Uluru", ["uluru", "ayers rock"], "Oceania",
     "Uluru (Ayers Rock) is in the middle of Australia, in the south of the Northern Territory, about 450 km "
     "(280 miles) southwest of Alice Springs."),
    ("Ha Long Bay", ["ha long bay", "halong bay"], "Asia",
     "Ha Long Bay is in northern Vietnam, on the Gulf of Tonkin, about 165 km (100 miles) east of Hanoi."),
    # Waterfalls, rivers, lakes and seas
    ("Niagara Falls", ["niagara falls", "niagara"], "North America",
     "Niagara Falls is on the Niagara River on the border between Canada and the United States, between Ontario "
     "and New York State, about 27 km (17 miles) north of Buffalo."),
    ("Victoria Falls", ["victoria falls"], "Africa",
     "Victoria Falls is on the Zambezi River, on the border between Zambia and Zimbabwe in southern Africa."),
    ("Angel Falls", ["angel falls"], "South America",
     "Angel Falls is in Canaima National Park in southeastern Venezuela. At 979 m (3,212 ft), it is the world's "
     "tallest uninterrupted waterfall."),
    ("Iguazu Falls", ["iguazu falls", "iguacu falls", "iguassu falls"], "South America",
     "Iguazu Falls is on the Iguazu River, on the border between Argentina and Brazil."),
    ("the Nile", ["nile", "nile river", "river nile"], "Africa",
     "The Nile flows north through northeast Africa, about 6,650 km (4,130 miles) from its sources near Lake "
     "Victoria and in the Ethiopian Highlands, through Sudan and Egypt, to the Mediterranean Sea."),
    ("the Amazon River", ["amazon river", "river amazon"], "South America",
     "The Amazon River flows across northern South America, from the Andes in Peru through Colombia and Brazil to "
     "the Atlantic Ocean. It carries more water than any other river."),
    ("the Mississippi River", ["mississippi river"], "North America",
     "The Mississippi River flows south through the middle of the United States, about 3,730 km (2,320 miles) from "
     "Lake Itasca in Minnesota to the Gulf of Mexico below New Orleans."),
    ("the Yangtze", ["yangtze", "yangtze river", "chang jiang"], "Asia",
     "The Yangtze flows east across China, about 6,300 km (3,900 miles) from the Tibetan Plateau to the East China "
     "Sea at Shanghai. It is the longest river in Asia."),
    ("the Danube", ["danube", "danube river"], "Europe",
     "The Danube flows east across central and southeastern Europe, from Germany's Black Forest through Vienna, "
     "Budapest and Belgrade to the Black Sea, passing through ten countries."),
    ("the Rhine", ["rhine", "rhine river"], "Europe",
     "The Rhine flows from the Swiss Alps along the borders of Liechtenstein, Austria, Germany and France, then "
     "through Germany and the Netherlands to the North Sea."),
    ("the Thames", ["thames", "river thames", "thames river"], "Europe",
     "The River Thames flows east across southern England, through Oxford and London, to the North Sea."),
    ("the Ganges", ["ganges", "ganges river", "ganga"], "Asia",
     "The Ganges flows from the Himalayas in northern India across the plains to Bangladesh, where it empties into "
     "the Bay of Bengal."),
    ("the Congo River", ["congo river", "river congo"], "Africa",
     "The Congo River flows through Central Africa, mostly in the Democratic Republic of the Congo, to the Atlantic "
     "Ocean. It is the deepest river in the world."),
    ("the Mekong", ["mekong", "mekong river"], "Asia",
     "The Mekong flows from the Tibetan Plateau through China, Myanmar, Laos, Thailand, Cambodia and Vietnam to the "
     "South China Sea."),
    ("the Colorado River", ["colorado river"], "North America",
     "The Colorado River flows from the Rocky Mountains in Colorado through Utah and Arizona, where it carved the "
     "Grand Canyon, toward the Gulf of California in Mexico."),
    ("the Great Lakes", ["great lakes"], "North America",
     "The Great Lakes are on the border between the United States and Canada: Superior, Michigan, Huron, Erie and "
     "Ontario. Lake Michigan is the only one entirely in the US."),
    ("Lake Victoria", ["lake victoria"], "Africa",
     "Lake Victoria is in East Africa, shared by Uganda, Kenya and Tanzania. It is Africa's largest lake."),
    ("Lake Baikal", ["lake baikal", "baikal"], "Asia",
     "Lake Baikal is in southern Siberia, in Russia, north of the border with Mongolia. It is the deepest lake in "
     "the world."),
    ("Lake Titicaca", ["lake titicaca", "titicaca"], "South America",
     "Lake Titicaca is high in the Andes on the border between Peru and Bolivia, at about 3,810 m (12,500 ft)."),
    ("Loch Ness", ["loch ness"], "Europe",
     "Loch Ness is in the Scottish Highlands, just southwest of Inverness, in Scotland."),
    ("the Dead Sea", ["dead sea"], "Asia",
     "The Dead Sea lies between Jordan to the east and Israel and the West Bank to the west. Its shore is the "
     "lowest point on land, about 430 m (1,410 ft) below sea level."),
    ("the Caspian Sea", ["caspian sea", "caspian"],
     "The Caspian Sea lies on the border of Europe and Asia, between Russia, Kazakhstan, Turkmenistan, Iran and "
     "Azerbaijan.",
     "The Caspian Sea lies between Europe and Asia, bordered by Russia, Kazakhstan, Turkmenistan, Iran and "
     "Azerbaijan. It is the largest lake in the world."),
    ("the Mediterranean Sea", ["mediterranean", "mediterranean sea"],
     "The Mediterranean Sea lies between three continents: Europe to the north, Africa to the south and Asia to the east.",
     "The Mediterranean Sea lies between Europe to the north, Africa to the south and western Asia to the east, and "
     "it joins the Atlantic through the Strait of Gibraltar."),
    ("the Red Sea", ["red sea"], "The Red Sea lies between Africa and Asia.",
     "The Red Sea lies between northeast Africa and the Arabian Peninsula, linked to the Mediterranean by the Suez "
     "Canal and to the Indian Ocean by the Gulf of Aden."),
    ("the Bermuda Triangle", ["bermuda triangle"], "North America",
     "The Bermuda Triangle is a loosely defined area of the western North Atlantic between Bermuda, Miami and "
     "Puerto Rico."),
    # Mountain ranges and regions
    ("the Himalayas", ["himalayas", "himalaya", "himalayan mountains"], "Asia",
     "The Himalayas stretch about 2,400 km (1,500 miles) across South Asia, through Nepal, Bhutan, northern India, "
     "Pakistan and the Tibet region of China, and they hold the world's highest peaks, including Everest."),
    ("the Alps", ["alps", "alps mountains", "swiss alps"], "Europe",
     "The Alps stretch about 1,200 km (750 miles) across south-central Europe, through France, Switzerland, Italy, "
     "Liechtenstein, Germany, Austria and Slovenia."),
    ("the Andes", ["andes", "andes mountains"], "South America",
     "The Andes run about 7,000 km (4,300 miles) down the west side of South America, through Venezuela, Colombia, "
     "Ecuador, Peru, Bolivia, Chile and Argentina. They are the longest mountain range on land."),
    ("the Rocky Mountains", ["rocky mountains", "rockies"], "North America",
     "The Rocky Mountains run about 4,800 km (3,000 miles) through western North America, from British Columbia in "
     "Canada to New Mexico in the United States."),
    ("the Appalachian Mountains", ["appalachian mountains", "appalachians", "appalachia"], "North America",
     "The Appalachian Mountains run through eastern North America, from Newfoundland in Canada to Alabama in the "
     "United States."),
    ("the Ural Mountains", ["ural mountains", "urals"],
     "The Ural Mountains are on the border of Europe and Asia: they run through western Russia and are the "
     "traditional dividing line between the two continents.",
     "The Ural Mountains run north to south through western Russia, from the Arctic Ocean toward Kazakhstan, and "
     "they are the traditional boundary between Europe and Asia."),
    ("Siberia", ["siberia"], "Asia",
     "Siberia is the huge region of Russia east of the Ural Mountains, stretching across northern Asia to the Pacific."),
    ("Scandinavia", ["scandinavia"], "Europe",
     "Scandinavia is the region of northern Europe made up of Norway, Sweden and Denmark, and Finland and Iceland "
     "are often included too."),
    ("the Balkans", ["balkans", "balkan peninsula"], "Europe",
     "The Balkans are a region of southeastern Europe that includes Greece, Albania, Bulgaria, Serbia, Croatia, "
     "Bosnia and Herzegovina, Montenegro, North Macedonia and Kosovo."),
    ("the Middle East", ["middle east"], "The Middle East is mostly in western Asia, plus Egypt in northeast Africa.",
     "The Middle East is the region where Asia meets Africa and Europe. It includes countries such as Saudi Arabia, "
     "Iran, Iraq, Israel, Jordan, Syria, Lebanon, Turkey and Egypt."),
    ("the Caribbean", ["caribbean", "caribbean islands", "west indies"], "North America",
     "The Caribbean is the region of the Caribbean Sea and its islands, southeast of the Gulf of Mexico between "
     "North and South America, including Cuba, Jamaica, Hispaniola and Puerto Rico."),
    ("Central America", ["central america"], "North America",
     "Central America is the narrow strip of land joining North and South America: Guatemala, Belize, Honduras, El "
     "Salvador, Nicaragua, Costa Rica and Panama."),
    ("Patagonia", ["patagonia"], "South America",
     "Patagonia is the region at the southern tip of South America, shared by Argentina and Chile."),
    ("Transylvania", ["transylvania"], "Europe",
     "Transylvania is a historic region in central Romania, ringed by the Carpathian Mountains."),
    ("Tasmania", ["tasmania"], "Oceania",
     "Tasmania is an island state of Australia, about 240 km (150 miles) south of the mainland across the Bass Strait."),
    ("Bali", ["bali"], "Asia",
     "Bali is an island in Indonesia, in Southeast Asia, just east of Java."),
    ("Tahiti", ["tahiti"], "Oceania",
     "Tahiti is the largest island of French Polynesia, in the South Pacific Ocean."),
    ("Sicily", ["sicily"], "Europe",
     "Sicily is a large Italian island in the Mediterranean, just off the toe of Italy's boot."),
    ("Crete", ["crete"], "Europe",
     "Crete is the largest Greek island, in the Mediterranean south of the Greek mainland."),
    ("Hawaii", ["hawaii", "hawaiian islands"],
     "Hawaii isn't on a continent: it's a US state made up of islands in the middle of the Pacific Ocean, part of "
     "Polynesia in Oceania.",
     "Hawaii is a US state made up of islands in the middle of the Pacific Ocean, about 3,800 km (2,400 miles) "
     "southwest of California."),
    ("Alaska", ["alaska"], "North America",
     "Alaska is the largest US state, in the far northwest of North America, bordering Canada and just across the "
     "Bering Strait from Russia."),
    ("Bermuda", ["bermuda"], "North America",
     "Bermuda is a British island territory in the North Atlantic, about 1,050 km (650 miles) east of North Carolina."),
    ("Antarctica", ["antarctica"], "Antarctica is a continent of its own, the southernmost one.",
     "Antarctica is the continent around the South Pole, surrounded by the Southern Ocean. It is the coldest, "
     "windiest and driest continent."),
    ("the North Pole", ["north pole"], "The North Pole isn't on a continent: it sits on drifting sea ice in the Arctic Ocean.",
     "The North Pole is in the middle of the Arctic Ocean, on drifting sea ice, about 700 km (450 miles) north of "
     "Greenland."),
    ("the South Pole", ["south pole"], "The South Pole is in Antarctica.",
     "The South Pole is on the high, ice-covered plateau of Antarctica, where the US Amundsen-Scott research station "
     "stands."),
    ("the Arctic", ["arctic", "arctic circle"], "The Arctic is the polar region at the top of the world, not a continent.",
     "The Arctic is the region around the North Pole: the Arctic Ocean plus the northern parts of Canada, Alaska, "
     "Greenland, Scandinavia and Russia."),
    ("the equator", ["equator"], "The equator crosses South America, Africa and Asia (through Indonesia), plus the Pacific, Atlantic and Indian Oceans.",
     "The equator is an imaginary line around the middle of the Earth, halfway between the North and South Poles. "
     "It passes through countries such as Ecuador, Brazil, Kenya, the Democratic Republic of the Congo and Indonesia."),
    # Big cities that are not national capitals
    ("Sydney", ["sydney"], "Oceania",
     "Sydney is on the southeast coast of Australia, in the state of New South Wales, and it is the country's "
     "largest city, though the capital is Canberra."),
    ("Melbourne", ["melbourne"], "Oceania",
     "Melbourne is on Port Phillip Bay in southeastern Australia. It is the capital of the state of Victoria and "
     "Australia's second-largest city."),
    ("Dubai", ["dubai"], "Asia",
     "Dubai is a city on the Persian Gulf coast of the United Arab Emirates, about 130 km (80 miles) northeast of "
     "the capital, Abu Dhabi."),
    ("Istanbul", ["istanbul"], "Istanbul is in both Europe and Asia: the Bosphorus strait runs through the middle of the city.",
     "Istanbul is in northwest Turkey, on the Bosphorus strait, and it spans two continents, Europe and Asia. It is "
     "Turkey's largest city, though the capital is Ankara."),
    ("New York City", ["new york city", "nyc", "new york", "manhattan"], "North America",
     "New York City is on the Atlantic coast of the northeastern United States, at the mouth of the Hudson River in "
     "New York State. It is the largest city in the US."),
    ("Los Angeles", ["los angeles"], "North America",
     "Los Angeles is on the Pacific coast of Southern California, and it is the second-largest city in the United "
     "States."),
    ("Chicago", ["chicago"], "North America",
     "Chicago is in northeastern Illinois, in the Midwest of the United States, on the southwestern shore of Lake "
     "Michigan. It is the third-largest US city."),
    ("San Francisco", ["san francisco"], "North America",
     "San Francisco is at the tip of a peninsula between the Pacific Ocean and San Francisco Bay, in northern California."),
    ("Miami", ["miami"], "North America",
     "Miami is on the Atlantic coast of southeastern Florida, near the southern tip of the US mainland."),
    ("Las Vegas", ["las vegas", "vegas"], "North America",
     "Las Vegas is in the Mojave Desert in southern Nevada, about 435 km (270 miles) northeast of Los Angeles."),
    ("Toronto", ["toronto"], "North America",
     "Toronto is in southern Ontario, Canada, on the northwest shore of Lake Ontario, and it is Canada's largest city."),
    ("Vancouver", ["vancouver"], "North America",
     "Vancouver is on the Pacific coast of British Columbia, in western Canada, just north of the US border."),
    ("Montreal", ["montreal"], "North America",
     "Montreal is on an island in the St. Lawrence River in Quebec, Canada, and it is the largest French-speaking "
     "city in the Americas."),
    ("Rio de Janeiro", ["rio de janeiro", "rio"], "South America",
     "Rio de Janeiro is on the Atlantic coast of southeastern Brazil, famous for Copacabana beach, Sugarloaf "
     "Mountain and the Christ the Redeemer statue. It was Brazil's capital until 1960."),
    ("São Paulo", ["sao paulo", "são paulo"], "South America",
     "São Paulo is in southeastern Brazil, inland from the Atlantic coast, and it is the largest city in South America."),
    ("Barcelona", ["barcelona"], "Europe",
     "Barcelona is on the Mediterranean coast of northeastern Spain, and it is the capital of Catalonia."),
    ("Venice", ["venice"], "Europe",
     "Venice is in northeastern Italy, built on more than 100 small islands in a lagoon at the top of the Adriatic Sea."),
    ("Florence", ["florence"], "Europe",
     "Florence is in central Italy, on the Arno River, and it is the capital of the Tuscany region."),
    ("Milan", ["milan"], "Europe",
     "Milan is in northern Italy, the capital of the Lombardy region, and it is Italy's center of business and fashion."),
    ("Naples", ["naples"], "Europe",
     "Naples is on the Bay of Naples in southern Italy, in the shadow of Mount Vesuvius."),
    ("Munich", ["munich"], "Europe",
     "Munich is in southern Germany, the capital of Bavaria, about 50 km (30 miles) north of the Alps."),
    ("Geneva", ["geneva"], "Europe",
     "Geneva is in western Switzerland, at the southwestern tip of Lake Geneva, right by the French border."),
    ("Zurich", ["zurich"], "Europe",
     "Zurich is in northern Switzerland, at the northern end of Lake Zurich, and it is the country's largest city."),
    ("Hong Kong", ["hong kong"], "Asia",
     "Hong Kong is on the southern coast of China, at the mouth of the Pearl River on the South China Sea. It is a "
     "special administrative region of China."),
    ("Shanghai", ["shanghai"], "Asia",
     "Shanghai is on the east coast of China, at the mouth of the Yangtze River, and it is China's largest city."),
    ("Mumbai", ["mumbai", "bombay"], "Asia",
     "Mumbai is on the west coast of India, on the Arabian Sea. It is the capital of Maharashtra state and India's "
     "largest city."),
    ("Kyoto", ["kyoto"], "Asia",
     "Kyoto is in central Honshu, Japan, about 370 km (230 miles) west of Tokyo, and it was Japan's capital for more "
     "than 1,000 years."),
    ("Osaka", ["osaka"], "Asia",
     "Osaka is on Osaka Bay in western Honshu, Japan, about 400 km (250 miles) west of Tokyo."),
    ("Cape Town", ["cape town"], "Africa",
     "Cape Town is on the southwest coast of South Africa, below Table Mountain and near the Cape of Good Hope."),
    ("Marrakesh", ["marrakesh", "marrakech"], "Africa",
     "Marrakesh is in western Morocco, at the foot of the Atlas Mountains."),
    ("Casablanca", ["casablanca"], "Africa",
     "Casablanca is on Morocco's Atlantic coast, and it is the country's largest city."),
    ("Auckland", ["auckland"], "Oceania",
     "Auckland is on New Zealand's North Island, and it is the country's largest city, though the capital is Wellington."),
    ("Mecca", ["mecca", "makkah"], "Asia",
     "Mecca is in western Saudi Arabia, about 70 km (45 miles) inland from the Red Sea port of Jeddah, and it is "
     "the holiest city in Islam."),
    ("Timbuktu", ["timbuktu", "timbuktoo"], "Africa",
     "Timbuktu is a city in Mali, in West Africa, near the Niger River on the southern edge of the Sahara. It was a "
     "great center of trade and Islamic learning from the 1300s to the 1500s."),
]
