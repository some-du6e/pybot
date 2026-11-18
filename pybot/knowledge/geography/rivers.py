"""Major rivers, for pybot/modules/geo_followups.py: which countries (or states) each crosses, how long
it is, where it starts and where it ends. One row per river:

    (name, other names, bare name ok, crosses borders, through, length, source, mouth)

name             the river as the reply names it, without "the" or "River" ("Nile")
other names      extra spellings ("huang he"); "the X", "X river" and "river X" are added for every name
bare name ok     True when the plain name never means anything else ("danube"); False for names that
                 are also places, people or companies ("amazon", "mississippi", "jordan"), which then
                 count only as "the X", "X river" or "river X"
crosses borders  True when the river flows through more than one country (answers "does it flow
                 through other countries?" with yes or no)
through, length, source, mouth   whole sentences, each one a complete reply
"""

RIVERS = [
    ("Nile", [], True, True,
     "The Nile and its branches flow through 11 countries: Tanzania, Uganda, Rwanda, Burundi, the Democratic "
     "Republic of the Congo, Kenya, Ethiopia, Eritrea, South Sudan, Sudan and Egypt. The main river runs north "
     "through Uganda, South Sudan and Sudan before crossing Egypt to the Mediterranean.",
     "The Nile is about 6,650 km (4,130 miles) long, usually counted as the longest river in the world, though some "
     "measurements put the Amazon slightly ahead.",
     "The Nile has two main branches. The White Nile flows out of Lake Victoria (its farthest headwaters are streams "
     "in Burundi and Rwanda), and the Blue Nile starts at Lake Tana in Ethiopia and carries most of the water. They "
     "meet at Khartoum in Sudan.",
     "The Nile flows north into the Mediterranean Sea, fanning out into a wide delta just north of Cairo in Egypt."),
    ("Amazon", [], False, True,
     "The Amazon flows through Peru, Colombia and Brazil: it starts in the Peruvian Andes, touches Colombia near "
     "Leticia and crosses Brazil to the Atlantic. Its huge basin also reaches into Bolivia, Ecuador, Venezuela, "
     "Guyana, Suriname and French Guiana.",
     "The Amazon is about 6,400 km (4,000 miles) long, second only to the Nile, and it carries more water than any "
     "other river, about a fifth of all the fresh water that rivers pour into the oceans.",
     "The Amazon starts high in the Andes of southern Peru, where meltwater streams on Mount Mismi form its farthest "
     "headwaters.",
     "The Amazon empties into the Atlantic Ocean on Brazil's northern coast, around Marajó Island, through a mouth "
     "about 300 km (200 miles) wide."),
    ("Yangtze", ["yangtse", "chang jiang", "changjiang"], True, False,
     "The Yangtze flows entirely within China, from the Tibetan Plateau through Chongqing, the Three Gorges and "
     "Wuhan to the East China Sea at Shanghai.",
     "The Yangtze is about 6,300 km (3,900 miles) long, the longest river in Asia and the third longest in the "
     "world.",
     "The Yangtze rises on the Tibetan Plateau in Qinghai province, from glaciers in the Tanggula Mountains.",
     "The Yangtze empties into the East China Sea at Shanghai."),
    ("Mississippi", [], False, False,
     "The Mississippi runs through or along 10 US states: Minnesota, Wisconsin, Iowa, Illinois, Missouri, Kentucky, "
     "Tennessee, Arkansas, Mississippi and Louisiana. It stays in the United States the whole way, though its basin "
     "reaches into two Canadian provinces.",
     "The Mississippi is about 3,770 km (2,340 miles) long, and together with the Missouri it forms a river system "
     "of about 6,275 km (3,900 miles), the fourth longest in the world.",
     "The Mississippi starts as a small stream flowing out of Lake Itasca in northern Minnesota.",
     "The Mississippi empties into the Gulf of Mexico about 160 km (100 miles) below New Orleans, Louisiana."),
    ("Missouri", [], False, False,
     "The Missouri flows through or along seven US states: Montana, North Dakota, South Dakota, Nebraska, Iowa, "
     "Kansas and Missouri, and joins the Mississippi just north of St. Louis.",
     "The Missouri is about 3,770 km (2,340 miles) long, the longest river in North America, a little longer than "
     "the Mississippi it flows into.",
     "The Missouri begins at Three Forks, Montana, where the Jefferson, Madison and Gallatin rivers meet below the "
     "Rocky Mountains.",
     "The Missouri flows into the Mississippi just north of St. Louis, Missouri."),
    ("Danube", ["donau"], True, True,
     "The Danube flows through 10 countries, more than any other river: Germany, Austria, Slovakia, Hungary, "
     "Croatia, Serbia, Romania, Bulgaria, Moldova and Ukraine. It passes four capitals on the way: Vienna, "
     "Bratislava, Budapest and Belgrade.",
     "The Danube is about 2,850 km (1,770 miles) long, the second longest river in Europe after the Volga.",
     "The Danube starts in Germany's Black Forest, where the Brigach and Breg streams meet at Donaueschingen.",
     "The Danube empties into the Black Sea through a huge delta on the border of Romania and Ukraine."),
    ("Rhine", ["rhein"], True, True,
     "The Rhine flows through or along six countries: Switzerland, Liechtenstein, Austria, Germany, France and the "
     "Netherlands, passing Basel, Strasbourg, Cologne and Düsseldorf on the way.",
     "The Rhine is about 1,230 km (760 miles) long, one of the busiest shipping rivers in Europe.",
     "The Rhine rises in the Swiss Alps in the canton of Graubünden, where its two headwaters, the Anterior and "
     "Posterior Rhine, meet.",
     "The Rhine flows into the North Sea in the Netherlands, near Rotterdam, Europe's biggest port."),
    ("Thames", [], True, False,
     "The Thames flows only through England, east from the Cotswolds through Oxford, Reading, Windsor and London to "
     "the North Sea.",
     "The Thames is about 346 km (215 miles) long, the longest river entirely in England.",
     "The Thames starts at Thames Head, near the village of Kemble in the Cotswolds in Gloucestershire.",
     "The Thames flows into the North Sea through a wide estuary east of London."),
    ("Ganges", ["ganga"], True, True,
     "The Ganges flows through India and Bangladesh: from the Himalayas across the plains of northern India, past "
     "Varanasi, and into Bangladesh, where it joins the Brahmaputra.",
     "The Ganges is about 2,525 km (1,570 miles) long.",
     "The Ganges starts at the Gangotri Glacier in the Himalayas of Uttarakhand, India, where it is called the "
     "Bhagirathi.",
     "The Ganges reaches the Bay of Bengal through the Sundarbans, part of the world's largest river delta, shared "
     "by India and Bangladesh."),
    ("Mekong", [], True, True,
     "The Mekong flows through six countries: China, Myanmar, Laos, Thailand, Cambodia and Vietnam, and it forms "
     "much of the border between Laos and Thailand.",
     "The Mekong is roughly 4,350 to 4,900 km (2,700 to 3,000 miles) long depending on how it is measured, the "
     "longest river in Southeast Asia.",
     "The Mekong starts on the Tibetan Plateau in China's Qinghai province, where it is called the Lancang.",
     "The Mekong empties into the South China Sea through the Mekong Delta in southern Vietnam."),
    ("Volga", [], True, False,
     "The Volga flows entirely within Russia, from the Valdai Hills northwest of Moscow through Nizhny Novgorod, "
     "Kazan and Volgograd to the Caspian Sea.",
     "The Volga is about 3,530 km (2,190 miles) long, the longest river in Europe.",
     "The Volga starts in the Valdai Hills, between Moscow and Saint Petersburg.",
     "The Volga flows into the Caspian Sea through a wide delta near Astrakhan."),
    ("Congo", ["zaire"], False, True,
     "The Congo flows mainly through the Democratic Republic of the Congo and forms part of its border with the "
     "Republic of the Congo. Its basin also takes in parts of Angola, Zambia, Tanzania, Cameroon and the Central "
     "African Republic.",
     "The Congo is about 4,700 km (2,900 miles) long, Africa's second longest river and the deepest river in the "
     "world, over 220 meters (720 feet) deep in places.",
     "The Congo's farthest source is the Chambeshi River in the highlands of northeastern Zambia.",
     "The Congo empties into the Atlantic Ocean between Angola and the Democratic Republic of the Congo."),
    ("Niger", [], False, True,
     "The Niger flows through Guinea, Mali, Niger and Nigeria, and forms part of the border of Benin, in a big "
     "boomerang-shaped arc.",
     "The Niger is about 4,180 km (2,600 miles) long, the third longest river in Africa.",
     "The Niger rises in the Guinea Highlands only about 240 km (150 miles) from the Atlantic, then flows inland, "
     "away from the sea.",
     "The Niger empties into the Gulf of Guinea through the Niger Delta in southern Nigeria."),
    ("Zambezi", ["zambesi"], True, True,
     "The Zambezi flows through or along six countries: Zambia, Angola, Namibia, Botswana, Zimbabwe and Mozambique. "
     "It forms the border between Zambia and Zimbabwe, where it plunges over Victoria Falls.",
     "The Zambezi is about 2,575 km (1,600 miles) long, the fourth longest river in Africa.",
     "The Zambezi starts at a marshy spring in northwestern Zambia, near the borders with Angola and the Democratic "
     "Republic of the Congo.",
     "The Zambezi empties into the Indian Ocean in Mozambique."),
    ("Colorado", [], False, True,
     "The Colorado flows through Colorado, Utah and Arizona, where it carved the Grand Canyon, then along the "
     "borders of Nevada and California into Mexico.",
     "The Colorado is about 2,330 km (1,450 miles) long.",
     "The Colorado starts in the Rocky Mountains, in Rocky Mountain National Park in northern Colorado.",
     "The Colorado used to empty into the Gulf of California in Mexico, but so much water is taken out for cities "
     "and farms that it rarely reaches the sea today."),
    ("Rio Grande", ["rio bravo"], True, True,
     "The Rio Grande flows from Colorado through New Mexico, then forms the border between Texas and Mexico all the "
     "way to the Gulf of Mexico.",
     "The Rio Grande is about 3,050 km (1,900 miles) long.",
     "The Rio Grande starts in the San Juan Mountains of southern Colorado.",
     "The Rio Grande empties into the Gulf of Mexico near Brownsville, Texas."),
    ("St. Lawrence", ["st lawrence", "saint lawrence"], True, True,
     "The St. Lawrence flows from Lake Ontario along the border between New York State and Ontario, then across "
     "Quebec past Montreal and Quebec City to the Atlantic.",
     "The St. Lawrence is about 1,200 km (750 miles) long from Lake Ontario to the Gulf of St. Lawrence.",
     "The St. Lawrence flows out of Lake Ontario at Kingston, and it drains all of the Great Lakes.",
     "The St. Lawrence widens into the Gulf of St. Lawrence and the Atlantic Ocean."),
    ("Seine", [], True, False,
     "The Seine flows only through France, from Burgundy through Paris and Rouen to the English Channel.",
     "The Seine is about 775 km (480 miles) long.",
     "The Seine starts on the Langres plateau in Burgundy, northwest of Dijon.",
     "The Seine empties into the English Channel at Le Havre."),
    ("Indus", [], True, True,
     "The Indus flows through China (Tibet), India (Ladakh) and Pakistan, which it crosses from north to south.",
     "The Indus is about 3,180 km (1,980 miles) long.",
     "The Indus rises in Tibet near Mount Kailash and Lake Manasarovar.",
     "The Indus empties into the Arabian Sea near Karachi, Pakistan."),
    ("Yellow River", ["huang he", "huanghe"], False, False,
     "The Yellow River flows entirely within China, looping north around the Loess Plateau and then running east "
     "across the North China Plain to the sea.",
     "The Yellow River is about 5,460 km (3,390 miles) long, the second longest river in China, and it is named "
     "for the yellow silt it carries.",
     "The Yellow River starts in the Bayan Har Mountains of Qinghai province, on the Tibetan Plateau.",
     "The Yellow River empties into the Bohai Sea in Shandong province."),
    ("Tigris", [], True, True,
     "The Tigris flows from Turkey along a short stretch of the Syrian border and then through Iraq, past Mosul and "
     "Baghdad.",
     "The Tigris is about 1,850 km (1,150 miles) long.",
     "The Tigris rises in the Taurus Mountains of eastern Turkey, near Lake Hazar.",
     "The Tigris joins the Euphrates in southern Iraq to form the Shatt al-Arab, which flows into the Persian Gulf."),
    ("Euphrates", [], True, True,
     "The Euphrates flows through Turkey, Syria and Iraq.",
     "The Euphrates is about 2,800 km (1,740 miles) long, the longest river in Western Asia.",
     "The Euphrates rises in the mountains of eastern Turkey, where its two branches, the Karasu and the Murat, "
     "meet.",
     "The Euphrates joins the Tigris in southern Iraq to form the Shatt al-Arab, which empties into the Persian "
     "Gulf."),
    ("Jordan", [], False, True,
     "The Jordan River flows south from the slopes of Mount Hermon through the Sea of Galilee to the Dead Sea, "
     "forming the border between Israel and the West Bank on one side and Jordan on the other.",
     "The Jordan River is about 250 km (155 miles) long, though it winds so much that the valley it follows is "
     "only about half that.",
     "The Jordan River's headwaters rise at the foot of Mount Hermon, where Syria, Lebanon and Israel meet.",
     "The Jordan River ends in the Dead Sea, the lowest point on land, and has no outlet to the ocean."),
    ("Murray", [], False, False,
     "The Murray flows only through Australia, forming most of the border between New South Wales and Victoria "
     "before crossing South Australia to the sea.",
     "The Murray is about 2,500 km (1,560 miles) long, the longest river in Australia.",
     "The Murray starts in the Australian Alps, near Mount Kosciuszko.",
     "The Murray reaches the Southern Ocean through Lake Alexandrina, southeast of Adelaide."),
    ("Orinoco", [], True, True,
     "The Orinoco flows through Venezuela and along part of its border with Colombia.",
     "The Orinoco is about 2,140 km (1,330 miles) long.",
     "The Orinoco rises in the Parima mountains in southern Venezuela, near the border with Brazil.",
     "The Orinoco empties into the Atlantic Ocean through a large delta in eastern Venezuela."),
    ("Paraná", ["parana"], True, True,
     "The Paraná flows through Brazil, along the borders of Paraguay, and through Argentina, where it joins the "
     "Uruguay River to form the Río de la Plata.",
     "The Paraná is about 4,880 km (3,030 miles) long, the second longest river in South America.",
     "The Paraná begins in southern Brazil, where the Paranaíba and Grande rivers meet.",
     "The Paraná joins the Uruguay River to form the Río de la Plata estuary near Buenos Aires, which opens into "
     "the Atlantic."),
    ("Columbia", [], False, True,
     "The Columbia flows from British Columbia in Canada into Washington State, then forms most of the border "
     "between Washington and Oregon.",
     "The Columbia is about 2,000 km (1,240 miles) long.",
     "The Columbia starts at Columbia Lake in the Rocky Mountains of British Columbia.",
     "The Columbia empties into the Pacific Ocean near Astoria, Oregon."),
    ("Hudson", [], False, False,
     "The Hudson runs through New York State, south from the Adirondacks past Albany to New York City, and its "
     "lower stretch forms the border with New Jersey.",
     "The Hudson is about 507 km (315 miles) long.",
     "The Hudson starts at Lake Tear of the Clouds on the slopes of Mount Marcy, the highest point in New York "
     "State.",
     "The Hudson flows into Upper New York Bay at the tip of Manhattan, and from there out to the Atlantic."),
    ("Elbe", [], True, True,
     "The Elbe flows through the Czech Republic and Germany, past Dresden, Magdeburg and Hamburg.",
     "The Elbe is about 1,094 km (680 miles) long.",
     "The Elbe rises in the Krkonoše (Giant) Mountains in the northern Czech Republic.",
     "The Elbe empties into the North Sea at Cuxhaven, downstream from Hamburg."),
    ("Loire", [], True, False,
     "The Loire flows only through France, from the Massif Central north and then west past Orléans, Tours and "
     "Nantes, through a valley famous for its châteaux.",
     "The Loire is about 1,006 km (625 miles) long, the longest river in France.",
     "The Loire starts on the slopes of Mont Gerbier de Jonc in the Massif Central.",
     "The Loire empties into the Atlantic Ocean at Saint-Nazaire."),
    ("Po", [], False, False,
     "The Po flows only through Italy, east across the north from the Alps past Turin to the Adriatic.",
     "The Po is about 650 km (405 miles) long, the longest river in Italy.",
     "The Po rises on Monte Viso in the Cottian Alps, near the French border.",
     "The Po empties into the Adriatic Sea through a delta south of Venice."),
    ("Tiber", ["tevere"], True, False,
     "The Tiber flows only through Italy, from the Apennines south through Umbria and Rome to the sea.",
     "The Tiber is about 405 km (252 miles) long, the third longest river in Italy.",
     "The Tiber rises on Monte Fumaiolo in the Apennine Mountains.",
     "The Tiber empties into the Tyrrhenian Sea at Ostia, Rome's ancient port."),
    ("Brahmaputra", ["yarlung tsangpo"], True, True,
     "The Brahmaputra flows through China (in Tibet, where it is called the Yarlung Tsangpo), India and Bangladesh.",
     "The Brahmaputra is about 2,900 km (1,800 miles) long.",
     "The Brahmaputra rises in southwestern Tibet, near Mount Kailash.",
     "The Brahmaputra joins the Ganges in Bangladesh, and together they reach the Bay of Bengal."),
    ("Mackenzie", [], False, False,
     "The Mackenzie flows through Canada's Northwest Territories, north from Great Slave Lake to the Arctic Ocean.",
     "The Mackenzie is about 1,740 km (1,080 miles) long, and with its headwaters it forms Canada's longest river "
     "system, about 4,240 km (2,630 miles).",
     "The Mackenzie flows out of Great Slave Lake in the Northwest Territories.",
     "The Mackenzie empties into the Beaufort Sea in the Arctic Ocean."),
    ("Yukon", [], False, True,
     "The Yukon flows through Canada (British Columbia and the Yukon territory) and then all the way across Alaska.",
     "The Yukon is about 3,190 km (1,980 miles) long.",
     "The Yukon starts in northern British Columbia, near Atlin Lake.",
     "The Yukon empties into the Bering Sea on Alaska's west coast."),
    ("Shannon", [], False, False,
     "The Shannon flows only through Ireland, from County Cavan south and west past Athlone and Limerick.",
     "The Shannon is about 360 km (224 miles) long, the longest river in Ireland or Britain.",
     "The Shannon starts at the Shannon Pot in County Cavan.",
     "The Shannon flows into the Atlantic Ocean through a long estuary west of Limerick."),
    ("Severn", [], True, True,
     "The Severn flows through Wales and England, from the Welsh mountains past Shrewsbury, Worcester and "
     "Gloucester.",
     "The Severn is about 354 km (220 miles) long, the longest river in Great Britain.",
     "The Severn rises on Plynlimon in the Cambrian Mountains of mid Wales.",
     "The Severn flows into the Bristol Channel through a wide estuary with one of the biggest tidal ranges in the "
     "world."),
]
