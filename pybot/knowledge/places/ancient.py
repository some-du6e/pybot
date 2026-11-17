"""Ancient civilizations, empires, ruins and lost cities for pybot/modules/places.py: "Where was
Mesopotamia?", "What continent was ancient Egypt on?", "Where did the Maya live?". One row each:

    (names, continent sentence, where sentence, when sentence)

names      how people type it, matched after normalize() with "the " and "ancient " optional and a trailing
           "empire", "civilization" or "people" allowed ("the inca empire", "the ancient greeks")
continent  answers "which continent": the continent first, one sentence
where      answers "where was it": region, modern countries, a landmark
when       one sentence of dates, added after either answer ("" for none)
"""

ANCIENT = [
    (["ancient egypt", "ancient egyptians", "ancient egyptian civilization", "egyptian civilization", "egyptian empire",
      "ancient egyptian empire", "pharaonic egypt", "the pharaohs"],
     "Ancient Egypt was in Africa, along the Nile River in the northeast corner of the continent.",
     "Ancient Egypt grew up along the Nile River in northeast Africa, in what is now Egypt, from the Nile Delta on the "
     "Mediterranean south to Aswan.",
     "It lasted about 3,000 years, from around 3100 BC until Rome took it over in 30 BC."),
    (["ancient greece", "ancient greeks", "ancient greek civilization", "greek civilization", "classical greece"],
     "Ancient Greece was in Europe, at the southern tip of the Balkan Peninsula, with colonies around the "
     "Mediterranean and the Black Sea.",
     "Ancient Greece covered what is now Greece, at the southern tip of the Balkan Peninsula in southeastern Europe, "
     "plus the Aegean islands, the west coast of modern Turkey and colonies around the Mediterranean and Black Sea.",
     "It was at its height in the Classical period, around 500 to 300 BC."),
    (["ancient rome", "roman empire", "romans", "ancient romans", "roman republic", "roman civilization"],
     "Ancient Rome began in Europe, as a city in central Italy, and at its height the Roman Empire spread across "
     "three continents: Europe, North Africa and western Asia.",
     "Ancient Rome began as a city on the Tiber River in central Italy and grew into an empire around the whole "
     "Mediterranean Sea, from Britain and Spain in the west to Egypt and Syria in the east.",
     "Rome was traditionally founded in 753 BC, and the Western Roman Empire fell in AD 476."),
    (["mesopotamia", "mesopotamians", "ancient mesopotamia", "mesopotamian civilization"],
     "Mesopotamia was in Asia, in the Middle East, between the Tigris and Euphrates rivers.",
     "Mesopotamia was the land between the Tigris and Euphrates rivers in western Asia, mostly in what is now Iraq, "
     "plus parts of Syria, Turkey and Iran.",
     "Its first cities, such as Uruk and Ur, rose more than 5,000 years ago, and writing was invented there around 3200 BC."),
    (["sumer", "sumerians", "sumerian civilization", "ancient sumer"],
     "Sumer was in Asia, in southern Mesopotamia, in what is now southern Iraq.",
     "Sumer was in southern Mesopotamia, between the Tigris and Euphrates rivers near the Persian Gulf, in what is "
     "now southern Iraq.",
     "Its city-states, such as Uruk and Ur, flourished from about 4500 to 1900 BC, and the Sumerians invented "
     "cuneiform, one of the first writing systems."),
    (["babylon", "babylonia", "babylonians", "ancient babylon", "babylonian empire"],
     "Babylon was in Asia, in Mesopotamia, in what is now Iraq.",
     "Babylon was a city on the Euphrates River in Mesopotamia, about 85 km (55 miles) south of Baghdad in modern "
     "Iraq, and its ruins stand near the town of Hillah.",
     "It was the capital of the Babylonian empire under kings such as Hammurabi, around 1750 BC, and "
     "Nebuchadnezzar II, around 600 BC."),
    (["assyria", "assyrians", "assyrian empire", "ancient assyria"],
     "Assyria was in Asia, in northern Mesopotamia, in what is now northern Iraq.",
     "Assyria was in northern Mesopotamia, along the upper Tigris River in what is now northern Iraq, and its great "
     "capital Nineveh stood across the river from modern Mosul.",
     "At its height, from about 900 to 612 BC, its empire stretched from Iran to Egypt."),
    (["indus valley civilization", "indus valley civilisation", "indus valley", "indus civilization", "harappa",
      "harappan civilization", "harappans", "mohenjo daro", "mohenjo-daro"],
     "The Indus Valley civilization was in Asia, in South Asia, along the Indus River.",
     "The Indus Valley civilization grew up along the Indus River in what is now Pakistan and northwest India, with "
     "great planned cities such as Harappa and Mohenjo-daro.",
     "It flourished from about 2600 to 1900 BC."),
    (["ancient china", "ancient chinese", "ancient chinese civilization", "chinese civilization"],
     "Ancient China was in Asia, in East Asia, where it grew up along the Yellow River.",
     "Ancient Chinese civilization grew up along the Yellow River (Huang He) in northern China, in East Asia, and "
     "later spread south to the Yangtze.",
     "The Shang dynasty, the first with written records, ruled from about 1600 to 1046 BC, and China was first "
     "unified under the Qin in 221 BC."),
    (["maya", "mayans", "maya civilization", "mayan civilization", "mayan empire", "ancient maya", "mayan people"],
     "The Maya lived in North America, in Mesoamerica, which covers southern Mexico and Central America.",
     "The Maya lived in Mesoamerica: Mexico's Yucatán Peninsula and the south of Mexico, Guatemala, Belize and parts "
     "of Honduras and El Salvador, where cities like Tikal and Chichén Itzá stood.",
     "Their Classic period peaked around AD 250 to 900, and millions of Maya people still live in the region today."),
    (["aztecs", "aztec", "aztec empire", "aztec civilization", "mexica", "tenochtitlan"],
     "The Aztec Empire was in North America, in central Mexico.",
     "The Aztec Empire was in central Mexico, with its capital Tenochtitlan on an island in Lake Texcoco, where "
     "Mexico City stands today.",
     "It ruled from the 1420s until the Spanish conquest in 1521."),
    (["inca", "incas", "inca empire", "incan empire", "inca civilization", "incan civilization"],
     "The Inca Empire was in South America, along the Andes Mountains.",
     "The Inca Empire stretched about 4,000 km (2,500 miles) along the Andes in western South America, from Ecuador "
     "through Peru and Bolivia to central Chile and northwest Argentina, with its capital at Cusco in Peru.",
     "It was the largest empire in the Americas in the 1400s and early 1500s, until the Spanish conquest that began in 1532."),
    (["persian empire", "ancient persia", "persia", "persians", "ancient persians", "achaemenid empire"],
     "The Persian Empire was centered in Asia, in what is now Iran, and at its height it reached into Europe and "
     "Africa too.",
     "The Persian Empire was centered in what is now Iran, in western Asia, and at its height it stretched from the "
     "Balkans and Egypt in the west to the Indus Valley in the east.",
     "Cyrus the Great founded it around 550 BC, and Alexander the Great conquered it in 330 BC."),
    (["phoenicia", "phoenicians", "ancient phoenicia"],
     "Phoenicia was in Asia, on the eastern Mediterranean coast, mostly in what is now Lebanon.",
     "Phoenicia was a string of trading cities, such as Tyre, Sidon and Byblos, on the eastern Mediterranean coast, "
     "mostly in what is now Lebanon, plus parts of Syria and northern Israel.",
     "The Phoenicians were the great sailors and traders of about 1500 to 300 BC, and their alphabet is the ancestor "
     "of the Greek and Latin ones."),
    (["carthage", "carthaginians", "ancient carthage"],
     "Carthage was in Africa, on the coast of what is now Tunisia.",
     "Carthage was a city on the coast of North Africa, near modern Tunis in Tunisia, founded by Phoenician settlers.",
     "Founded around 814 BC, it was Rome's great rival until the Romans destroyed it in 146 BC."),
    (["kingdom of kush", "kush", "kushites", "nubia", "ancient nubia", "nubians"],
     "The Kingdom of Kush was in Africa, along the Nile south of Egypt.",
     "The Kingdom of Kush was in Nubia, along the Nile River south of Egypt, in what is now northern Sudan, with "
     "capitals at Kerma, Napata and later Meroë.",
     "Its kingdoms lasted from about 2500 BC to AD 350, and its kings even ruled Egypt as pharaohs around 700 BC."),
    (["mali empire", "empire of mali", "ancient mali"],
     "The Mali Empire was in Africa, in West Africa along the Niger River.",
     "The Mali Empire was in West Africa, along the upper Niger River, covering parts of what are now Mali, Senegal, "
     "the Gambia, Guinea, Niger and Mauritania, and it included the trading city of Timbuktu.",
     "It was at its height in the 1300s under Mansa Musa, often called the richest person in history."),
    (["ghana empire", "empire of ghana", "ancient ghana", "wagadu"],
     "The Ghana Empire was in Africa, in West Africa.",
     "The Ghana Empire was in West Africa, in what is now southeastern Mauritania and western Mali, several hundred "
     "miles northwest of the modern country of Ghana, which took its name.",
     "It grew rich on the gold trade from about AD 300 until about 1200."),
    (["songhai empire", "songhai", "songhay empire"],
     "The Songhai Empire was in Africa, in West Africa along the Niger River.",
     "The Songhai Empire was in West Africa, along the middle Niger River in what is now Mali and Niger, with its "
     "capital at Gao.",
     "It was one of the largest empires in African history in the 1400s and 1500s, until a Moroccan invasion in 1591."),
    (["great zimbabwe"],
     "Great Zimbabwe is in Africa, in southeastern Zimbabwe.",
     "Great Zimbabwe is a ruined stone city in southeastern Zimbabwe, near the town of Masvingo, in southern Africa.",
     "It was built between the 1000s and 1400s and gave the modern country its name."),
    (["aksum", "axum", "aksumite empire", "kingdom of aksum", "kingdom of axum"],
     "Aksum was in Africa, in the Horn of Africa.",
     "The Kingdom of Aksum was in the Horn of Africa, in what is now northern Ethiopia and Eritrea, with its capital "
     "at the city of Aksum.",
     "It was a major trading power from about AD 100 to 940 and one of the first states to adopt Christianity."),
    (["ottoman empire", "ottomans", "ottoman turks"],
     "The Ottoman Empire spanned three continents, southeastern Europe, western Asia and North Africa, with its "
     "heart in what is now Turkey.",
     "The Ottoman Empire was centered in what is now Turkey, with its capital at Constantinople (Istanbul), and at "
     "its height it ruled southeastern Europe, the Middle East and North Africa.",
     "It lasted from about 1299 until 1922."),
    (["byzantine empire", "byzantium", "byzantines", "eastern roman empire"],
     "The Byzantine Empire was in Europe and Asia, centered on Constantinople (now Istanbul), with lands around the "
     "eastern Mediterranean.",
     "The Byzantine Empire was the eastern half of the Roman Empire, ruled from Constantinople (now Istanbul), and it "
     "covered Greece, the Balkans and Anatolia (modern Turkey), and at times Egypt, the Levant and Italy.",
     "It lasted from AD 330, when Constantinople became the capital, until the Ottomans captured the city in 1453."),
    (["mongol empire", "mongols"],
     "The Mongol Empire was mostly in Asia, and it reached into Eastern Europe too.",
     "The Mongol Empire began on the steppes of Mongolia and at its height stretched from Korea and China across "
     "Central Asia and Persia to Eastern Europe, the largest land empire in history.",
     "Genghis Khan founded it in 1206, and it split into separate khanates in the late 1200s."),
    (["vikings", "viking", "norse", "norsemen", "the viking people"],
     "The Vikings came from Europe, from Scandinavia in the north of the continent.",
     "The Vikings came from Scandinavia, today's Norway, Sweden and Denmark, and sailed as far as Britain, Ireland, "
     "France, Russia, Iceland, Greenland and even Newfoundland in North America.",
     "The Viking Age ran from about AD 793 to 1066."),
    (["olmecs", "olmec", "olmec civilization"],
     "The Olmecs lived in North America, in Mesoamerica.",
     "The Olmecs lived on the Gulf of Mexico coast in southern Mexico, in today's states of Veracruz and Tabasco.",
     "Their civilization flourished from about 1200 to 400 BC, and they are known for their giant carved stone heads."),
    (["khmer empire", "angkor empire", "ancient khmer"],
     "The Khmer Empire was in Asia, in Southeast Asia.",
     "The Khmer Empire was centered in what is now Cambodia, in Southeast Asia, and at its height also ruled much of "
     "Thailand, Laos and southern Vietnam, with its capital at Angkor.",
     "It lasted from about AD 802 to 1431 and built Angkor Wat in the 1100s."),
    (["minoans", "minoan civilization", "minoan crete", "minoan"],
     "The Minoans lived in Europe, on the Greek island of Crete.",
     "The Minoans lived on the island of Crete, in the Aegean Sea south of mainland Greece, where the ruins of their "
     "palace at Knossos still stand.",
     "Their civilization flourished from about 2000 to 1450 BC."),
    (["hittites", "hittite empire", "hittite"],
     "The Hittites lived in Asia, in Anatolia, in what is now Turkey.",
     "The Hittites lived in Anatolia, in what is now central Turkey, with their capital at Hattusa, east of modern Ankara.",
     "Their empire was a great power from about 1650 to 1180 BC."),
    (["celts", "ancient celts", "celtic people", "celtic tribes"],
     "The ancient Celts lived in Europe, across much of the center and west of the continent.",
     "The ancient Celts lived across much of central and western Europe, from Austria and southern Germany to France "
     "(Gaul), Spain, Britain and Ireland.",
     "They were widespread from about 800 BC until the Roman conquests, and Celtic languages are still spoken in "
     "Ireland, Scotland, Wales and Brittany."),
    (["troy", "ancient troy", "city of troy"],
     "Troy was in Asia, in northwest Anatolia, in what is now Turkey.",
     "Troy was an ancient city in northwest Anatolia, near the Dardanelles in what is now Turkey, and its ruins are "
     "at Hisarlik, near the town of Çanakkale.",
     "It was lived in for about 4,000 years, from around 3000 BC, and is famous as the setting of the Trojan War in "
     "Homer's Iliad."),
    (["sparta", "ancient sparta", "spartans"],
     "Sparta was in Europe, in southern Greece.",
     "Sparta was a city-state of ancient Greece, in the Peloponnese in southern Greece, on the Eurotas River, and a "
     "modern town of the same name stands there today.",
     "It was Greece's top military power in the 500s and 400s BC."),
    (["maurya empire", "mauryan empire", "mauryas"],
     "The Maurya Empire was in Asia, in South Asia.",
     "The Maurya Empire ruled most of the Indian subcontinent, from Afghanistan to Bangladesh, from its capital "
     "Pataliputra, modern Patna in India.",
     "It lasted from about 322 to 185 BC, and its most famous ruler was Ashoka."),
    (["holy roman empire"],
     "The Holy Roman Empire was in Europe, in the center of the continent.",
     "The Holy Roman Empire covered much of central Europe: mostly what is now Germany, Austria, the Czech Republic "
     "and the Low Countries, plus parts of northern Italy and eastern France.",
     "It lasted from 800, when Charlemagne was crowned, or 962 by some counts, until 1806."),
    (["atlantis", "lost city of atlantis"],
     "Atlantis is a legend, not a real place, so it has no continent: the Greek philosopher Plato described it "
     "around 360 BC as an island beyond the Pillars of Hercules that sank into the sea.",
     "Atlantis is a legend rather than a real place: the Greek philosopher Plato described it around 360 BC as a "
     "great island beyond the Pillars of Hercules (the Strait of Gibraltar) that sank into the sea, and no trace of "
     "it has ever been found.",
     ""),
    (["teotihuacan"],
     "Teotihuacan is in North America, in central Mexico.",
     "Teotihuacan is an ancient city about 50 km (30 miles) northeast of Mexico City, famous for its Pyramids of the "
     "Sun and the Moon.",
     "It was one of the largest cities in the world around AD 500."),
    (["petra", "nabataeans", "ancient petra"],
     "Petra is in Asia, in southern Jordan in the Middle East.",
     "Petra is an ancient city carved into rose-red sandstone cliffs in southern Jordan, about 240 km (150 miles) "
     "south of Amman.",
     "The Nabataeans built it as their capital more than 2,000 years ago."),
    (["pompeii", "ancient pompeii"],
     "Pompeii is in Europe, in southern Italy.",
     "Pompeii is an ancient Roman town near Naples in southern Italy, at the foot of Mount Vesuvius.",
     "The eruption of Vesuvius buried it in ash in AD 79, preserving it so well that you can still walk its streets."),
    (["ancestral puebloans", "ancestral pueblo people", "anasazi"],
     "The Ancestral Puebloans lived in North America, in the southwestern United States.",
     "The Ancestral Puebloans lived in the Four Corners region of the southwestern United States, where Arizona, New "
     "Mexico, Colorado and Utah meet, and built cliff dwellings like those at Mesa Verde.",
     "Their culture flourished from about AD 750 to 1300."),
    (["mesoamerica"],
     "Mesoamerica is in North America: it runs from central Mexico through Central America.",
     "Mesoamerica is the region from central Mexico through Guatemala, Belize, El Salvador and western Honduras, home "
     "to the Olmec, Maya and Aztec civilizations.",
     ""),
    (["fertile crescent"],
     "The Fertile Crescent is in Asia and Africa: it curves through the Middle East and reaches the Nile in Egypt.",
     "The Fertile Crescent is a curved band of fertile land in the Middle East, running from the Persian Gulf up the "
     "Tigris and Euphrates through Iraq and Syria and down the Mediterranean coast to the Nile in Egypt.",
     "Farming began there about 11,000 years ago."),
    (["constantinople"],
     "Constantinople was on the border of Europe and Asia: it is today's Istanbul, in Turkey.",
     "Constantinople is today's Istanbul, in Turkey, on the Bosphorus strait where Europe meets Asia.",
     "Emperor Constantine made it the Roman capital in AD 330, and after the Ottoman conquest of 1453 it came to be "
     "called Istanbul, officially from 1930."),
]
