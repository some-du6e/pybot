"""What cultural symbols mean (task #14): sugar skulls and marigolds for the Day of the Dead, red,
dragons, lucky 8 and unlucky 4 in China, the lotus, the evil eye and the hamsa, henna, koi, paper
cranes, the lucky cat, Daruma dolls, poppies, dreamcatchers, totem poles, shamrocks, the maple leaf,
the bald eagle, pinatas, Diwali lamps and rangoli, white for mourning, the lei, nesting dolls, yin and
yang and jack-o'-lanterns. Each entry needs the symbol's own name and an ask about its meaning, so
care and how-to asks (koi ponds, folding a crane, poppy seeds) go elsewhere."""

# Asks about what a symbol means or why people use it.
_MEAN = ["mean", "means", "meaning", "meanings", "symbol", "symbols", "symbolize", "symbolizes", "symbolise",
         "symbolises", "symbolic", "symbolism", "represent", "represents", "representing", "significance",
         "significant", "signify", "signifies", "stand for", "stands for", "important", "tradition", "traditions",
         "traditional", "story behind", "about", "what is", "what are", "why do", "why does", "why is", "why are"]
_CHINA = ["chinese", "china", "lunar new year", "chinese new year", "spring festival"]
_EAST_ASIA = ["chinese", "china", "japan", "japanese", "korea", "korean", "asia", "asian", "east asia*", "taiwan*",
              "vietnam*"]
_HOWTO = ["how do i fold", "how to fold", "how do you fold", "how to make", "how do i make", "how do you make",
          "instructions", "step by step"]

ENTRIES = [
    {"id": "school.culture.sugar_skulls",
     "any": ["sugar skull*", "calavera*", "calaveras de azucar"],
     "also": [_MEAN],
     "not": _HOWTO,
     "answers": ["Sugar skulls, or calaveras, belong to Mexico's Day of the Dead, Día de los Muertos, on November 1 "
                 "and 2. They honor loved ones who have died: families write the person's name on the forehead and "
                 "set the skulls on home altars called ofrendas. The bright colors and smiles show that the dead are "
                 "remembered with joy and affection, not fear."],
     "ask": ""},
    {"id": "school.culture.marigolds_day_of_dead",
     "any": ["marigold*", "cempasuchil"],
     "also": [["day of the dead", "dia de los muertos", "dia de muertos", "ofrenda*", "altar*", "mexican", "mexico"]],
     "answers": ["Marigolds, cempasúchil in Mexico, are the flower of the Day of the Dead: their bright orange color "
                 "and strong scent are believed to guide the spirits of loved ones home, so families scatter petal "
                 "paths from the door to the ofrenda, the altar with photos, candles and favorite foods."],
     "ask": ""},
    {"id": "school.culture.red_china",
     "any": ["red", "the color red", "the colour red"],
     "also": [_CHINA, _MEAN + ["lucky", "luck", "wear", "wearing"]],
     "not": ["red envelope*", "red packet*", "red panda*", "red wine", "red meat"],
     "answers": ["In Chinese culture, red stands for good luck, happiness and prosperity, and it's believed to scare "
                 "away evil spirits. That's why red lanterns and decorations fill Lunar New Year, brides "
                 "traditionally wear red, and money gifts come in red envelopes."],
     "ask": ""},
    {"id": "school.culture.red_envelopes",
     "any": ["red envelope*", "red packet*", "hongbao", "hong bao", "lai see"],
     "also": [_MEAN + ["what", "why", "how much", "give", "giving", "who"]],
     "answers": ["Red envelopes, hongbao, hold gifts of money given at Lunar New Year, weddings and birthdays, mostly "
                 "from married adults to children and unmarried young people. Red brings luck, the amount avoids "
                 "the unlucky number 4 and often includes 8s, and you accept one with both hands."],
     "ask": ""},
    {"id": "school.culture.chinese_dragon",
     "any": ["dragon", "dragons"],
     "also": [_EAST_ASIA + ["lunar new year", "chinese new year"], _MEAN],
     "not": ["game", "games", "movie", "movies", "how to train your dragon", "komodo", "fruit", "bearded"],
     "answers": ["In Chinese culture the dragon is a lucky, kindly creature, not a monster: it stands for power, "
                 "strength, wisdom and good fortune, and it was the emblem of the emperor. Dragons are linked to "
                 "water and rain, which is why dragon dances and dragon boat races are part of big festivals."],
     "ask": ""},
    {"id": "school.culture.lotus",
     "any": ["lotus", "lotus flower*"],
     "also": [_MEAN],
     "not": ["lotus position", "lotus pose", "yoga", "car", "cars", "software", "biscuit*", "cookie*"],
     "answers": ["The lotus stands for purity, rebirth and enlightenment in Hinduism and Buddhism, because it grows "
                 "out of muddy water yet blooms clean and beautiful. It's the national flower of India, and the "
                 "Buddha and Hindu gods are often shown sitting on one."],
     "ask": ""},
    {"id": "school.culture.evil_eye",
     "any": ["evil eye", "nazar"],
     "also": [_MEAN + ["bracelet*", "necklace*", "charm*", "amulet*", "bead*"]],
     "answers": ["The evil eye is the old belief, common around the Mediterranean and the Middle East, that an "
                 "envious look can bring someone bad luck. The blue-and-white eye charm, called a nazar in Turkey, "
                 "is worn or hung at home to reflect that look back and protect you."],
     "ask": ""},
    {"id": "school.culture.hamsa",
     "any": ["hamsa", "hamsa hand", "hand of fatima", "hand of miriam", "khamsa"],
     "also": [_MEAN + ["necklace*", "charm*", "amulet*", "tattoo*"]],
     "answers": ["The hamsa is a palm-shaped amulet, often with an eye in the center, used across the Middle East and "
                 "North Africa to protect against the evil eye and bring good luck. Muslims call it the Hand of "
                 "Fatima and Jews the Hand of Miriam; hamsa comes from the Arabic for five, for its five fingers."],
     "ask": ""},
    {"id": "school.culture.henna",
     "any": ["henna", "mehndi", "mehendi"],
     "also": [_MEAN + ["bride", "brides", "wedding", "weddings", "eid", "diwali", "indian", "culture"]],
     "not": ["hair", "dye", "allergic", "allergy", "black henna", "remove", "get rid", "last"],
     "answers": ["In India, Pakistan, the Middle East and North Africa, henna, or mehndi, is painted on a bride's "
                 "hands and feet before the wedding as a sign of joy, beauty and good luck. Family and friends "
                 "gather for a mehndi party, tradition says the darker the stain, the stronger the couple's love, "
                 "and it's also worn for Eid and Diwali."],
     "ask": ""},
    {"id": "school.culture.koi",
     "any": ["koi", "koi fish", "koi carp"],
     "also": [_MEAN + ["tattoo*"]],
     "not": ["pond", "ponds", "feed", "feeding", "tank", "water temperature", "how big", "how long do", "sick",
             "care", "buy"],
     "answers": ["In Japan and China, koi stand for perseverance, strength and good fortune. A legend tells of a koi "
                 "that swam up a waterfall and became a dragon, so koi tattoos often mean overcoming hardship, and "
                 "Japanese families fly carp streamers called koinobori on Children's Day, May 5."],
     "ask": ""},
    {"id": "school.culture.paper_cranes",
     "any": ["paper crane*", "origami crane*", "thousand cranes", "1000 cranes", "thousand paper cranes",
             "1000 paper cranes", "senbazuru"],
     "also": [_MEAN + ["why", "what", "story", "wish"]],
     "not": _HOWTO,
     "answers": ["In Japan the crane stands for long life and good luck, and an old legend says that folding 1,000 "
                 "paper cranes, called senbazuru, earns you a wish. After Sadako Sasaki, a girl who fell ill from "
                 "the Hiroshima bomb, folded cranes hoping to recover, they also became a worldwide symbol of peace."],
     "ask": ""},
    {"id": "school.culture.lucky_cat",
     "any": ["lucky cat", "maneki neko", "beckoning cat", "waving cat", "money cat"],
     "also": [_MEAN + ["why", "wave", "waving", "paw", "what"]],
     "answers": ["The lucky cat, maneki-neko, is a Japanese charm of a cat with one paw raised in a beckoning wave, "
                 "the Japanese gesture for 'come here'. Shops and restaurants display it to invite in customers and "
                 "money: a raised left paw is said to bring customers, the right paw wealth."],
     "ask": ""},
    {"id": "school.culture.daruma",
     "any": ["daruma", "daruma doll*"],
     "also": [_MEAN + ["what", "why", "eye", "eyes"]],
     "answers": ["A Daruma doll is a round, red Japanese good-luck doll with blank eyes and a symbol of perseverance, "
                 "because it rights itself when knocked over. You paint in one eye when you set a goal and the other "
                 "when you reach it, and many people buy a new one at New Year."],
     "ask": ""},
    {"id": "school.culture.lucky_eight",
     "any": ["number 8", "number eight", "lucky number", "lucky numbers", "8 lucky", "eight lucky", "8 so lucky",
             "eight so lucky"],
     "also": [_CHINA],
     "answers": ["Eight is the luckiest number in Chinese culture because ba, eight, sounds like fa, which means to "
                 "prosper or grow rich. People pay extra for phone numbers and license plates full of 8s, and the "
                 "Beijing Olympics opened on 8/8/08 at 8:08 pm."],
     "ask": ""},
    {"id": "school.culture.unlucky_four",
     "any": ["number 4", "number four", "4 unlucky", "four unlucky", "4 so unlucky", "four so unlucky",
             "unlucky number", "unlucky numbers", "4th floor", "fourth floor"],
     "also": [_EAST_ASIA],
     "answers": ["Four is unlucky in China, Japan and Korea because it sounds almost like the word for death, si in "
                 "Chinese and shi in Japanese. Many buildings there skip the 4th floor, hospitals avoid room 4, and "
                 "people don't give gifts in sets of four."],
     "ask": ""},
    {"id": "school.culture.poppy",
     "any": ["poppy", "poppies", "red poppy", "red poppies"],
     "also": [_MEAN + ["wear", "wearing", "november", "remembrance", "veterans", "memorial", "pin"]],
     "not": ["seed", "seeds", "bagel*", "muffin*", "plant", "plants", "grow", "growing", "garden", "gardening",
             "opium", "california poppy", "playtime"],
     "answers": ["The red poppy is a symbol of remembrance for soldiers who died in war. Poppies were the first "
                 "flowers to bloom on the churned-up battlefields of Belgium and France in World War I, made famous "
                 "by the 1915 poem In Flanders Fields, so people in the UK, Canada and Australia wear one before "
                 "Remembrance Day, November 11."],
     "ask": ""},
    {"id": "school.culture.dreamcatcher",
     "any": ["dreamcatcher", "dreamcatchers", "dream catcher", "dream catchers"],
     "also": [_MEAN + ["why", "hang", "purpose", "work", "works", "what"]],
     "not": _HOWTO,
     "answers": ["Dreamcatchers come from the Ojibwe people of North America: a hoop with a woven web, hung over a "
                 "baby's cradle or a bed. The web is said to catch bad dreams, which vanish in the morning light, "
                 "while good dreams slip through the center and slide down the feathers to the sleeper."],
     "ask": ""},
    {"id": "school.culture.totem_poles",
     "any": ["totem pole", "totem poles"],
     "also": [_MEAN + ["why", "purpose", "for", "who", "carve", "carved", "made", "what"]],
     "answers": ["Totem poles are tall carved cedar poles made by First Nations peoples of the Pacific Northwest coast, "
                 "like the Haida and Tlingit. Their stacked figures, such as eagles, ravens, bears and orcas, tell "
                 "family and clan histories and legends or honor an ancestor or event; they were never worshipped."],
     "ask": ""},
    {"id": "school.culture.shamrock",
     "any": ["shamrock", "shamrocks"],
     "also": [_MEAN + ["why", "st patrick*", "saint patrick*", "ireland", "irish"]],
     "answers": ["The shamrock, a three-leaf clover, is the symbol of Ireland and St. Patrick's Day. Legend says St. "
                 "Patrick used its three leaves to explain the Christian Holy Trinity, which is why people wear one "
                 "on March 17. A four-leaf clover is a different, much rarer lucky find."],
     "ask": ""},
    {"id": "school.culture.four_leaf_clover",
     "any": ["four leaf clover", "four leaf clovers", "4 leaf clover", "4 leaf clovers"],
     "also": [_MEAN + ["why", "lucky", "luck", "rare", "how rare"]],
     "answers": ["A four-leaf clover is lucky because it's so rare: only about 1 in 5,000 clovers grows a fourth "
                 "leaf. In Irish tradition the four leaves stand for faith, hope, love and luck."],
     "ask": ""},
    {"id": "school.culture.maple_leaf",
     "any": ["maple leaf"],
     "also": [["canada", "canadian", "canadians", "flag"], _MEAN + ["why"]],
     "answers": ["The maple leaf has been a Canadian symbol since the 1800s and sits at the center of the flag "
                 "adopted in 1965. Maple trees grow across the country and maple syrup is a big part of Canadian "
                 "life, so the leaf stands for the land and its people."],
     "ask": ""},
    {"id": "school.culture.bald_eagle",
     "any": ["bald eagle", "bald eagles"],
     "also": [["america", "american", "united states", "usa", "national", "us symbol", "symbol"], _MEAN + ["why"]],
     "not": ["see", "spot", "where can i", "nest", "nests", "eat", "eats"],
     "answers": ["The bald eagle has been the national emblem of the United States since 1782, when it was put on the "
                 "Great Seal. It stands for freedom, strength and independence, and it lives only in North America."],
     "ask": ""},
    {"id": "school.culture.pinata",
     "any": ["pinata", "pinatas"],
     "also": [_MEAN + ["why", "where", "history", "origin", "points", "come from", "started"]],
     "not": _HOWTO + ["fill", "filling", "buy", "candy should"],
     "answers": ["Piñatas are a big part of Mexican celebrations, especially birthdays and the Christmas posadas. The "
                 "classic star-shaped piñata has seven points for the seven deadly sins: breaking it blindfolded "
                 "stands for faith beating temptation, and the candy that spills out is the reward."],
     "ask": ""},
    {"id": "school.culture.diwali_lamps",
     "any": ["diya", "diyas", "diwali lamp*", "diwali light*", "oil lamp", "oil lamps", "lamps", "lights"],
     "also": [["diwali", "deepavali"], _MEAN + ["why", "light", "lighting"]],
     "answers": ["During Diwali, the Hindu festival of lights, families light rows of small clay oil lamps called "
                 "diyas to celebrate the victory of light over darkness and good over evil. They set them in "
                 "doorways and windows to welcome Lakshmi, the goddess of wealth and good fortune."],
     "ask": ""},
    {"id": "school.culture.rangoli",
     "any": ["rangoli", "rangolis"],
     "also": [_MEAN + ["why", "what", "make", "made"]],
     "not": _HOWTO + ["design ideas", "easy design*"],
     "answers": ["Rangoli are colorful patterns made on the floor at doorways with colored powder, rice, sand or "
                 "flower petals, mostly in India for Diwali and other festivals. They welcome guests and the "
                 "goddess Lakshmi and are believed to bring good luck."],
     "ask": ""},
    {"id": "school.culture.white_mourning",
     "any": ["white"],
     "also": [["funeral", "funerals", "mourning", "death", "unlucky"], _EAST_ASIA + ["india", "indian", "hindu"]],
     "answers": ["In China, Korea and India, white is traditionally the color of mourning and funerals, the opposite "
                 "of the white wedding dress in the West, so white flowers or gift wrap can feel wrong at happy "
                 "occasions there. In China, red is the color of celebration."],
     "ask": ""},
    {"id": "school.culture.lei",
     "any": ["lei", "leis"],
     "also": [_MEAN + ["hawaii", "hawaiian", "why", "give", "giving", "graduation"]],
     "not": _HOWTO,
     "answers": ["In Hawaii a lei, a garland of flowers, leaves, shells or nuts, is a sign of aloha: love, welcome, "
                 "respect and celebration. People give them to arriving visitors, graduates and couples, and it's "
                 "polite to accept one with a smile and wear it for the rest of the day."],
     "ask": ""},
    {"id": "school.culture.nesting_dolls",
     "any": ["matryoshka", "matryoshkas", "nesting doll", "nesting dolls", "russian doll", "russian dolls",
             "babushka doll*"],
     "also": [_MEAN + ["why", "history", "origin", "what"]],
     "answers": ["Matryoshka dolls, the Russian nesting dolls that fit one inside another, were first made in 1890 "
                 "near Moscow. The mother doll with her smaller and smaller children stands for motherhood, family "
                 "and fertility, and they're now Russia's best-known souvenir."],
     "ask": ""},
    {"id": "school.culture.yin_yang",
     "any": ["yin and yang", "yin yang"],
     "also": [_MEAN],
     "answers": ["Yin and yang is a Chinese idea that opposite forces, like dark and light, cold and hot, or calm and "
                 "active, depend on each other and together make a whole. In the black-and-white symbol each half "
                 "holds a dot of the other color, showing that each contains a little of its opposite."],
     "ask": ""},
    {"id": "school.culture.jack_o_lantern",
     "any": ["jack o lantern*", "jack o lanterns", "jackolantern*", "carve pumpkins", "carving pumpkins",
             "carve a pumpkin", "carved pumpkins"],
     "also": [["why do", "why does", "why did", "origin", "history", "tradition", "mean", "means", "where did",
               "story", "start", "started", "come from"]],
     "not": _HOWTO + ["ideas", "design*", "easy", "last longer", "rotting", "keep"],
     "answers": ["Carving jack-o'-lanterns comes from an Irish legend about Stingy Jack, a man doomed to wander the "
                 "earth with only a coal in a hollowed-out turnip for light. Irish and Scottish families carved "
                 "scary faces into turnips to frighten off spirits at Halloween, and immigrants to America switched "
                 "to pumpkins, which are bigger and easier to carve."],
     "ask": ""},
]
