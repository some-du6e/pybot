"""Ancient history beyond the overview primers: why the first cities grew by rivers, the Nile,
the Fertile Crescent and the Sumerians, Egyptian writing, mummies, food, inventions and
pharaohs, how archaeologists date finds, and what Rome, China and Greece gave us.

The fallback primers (pybot/topics/school.py) give one paragraph per civilization; these
entries answer the narrower asks people make about them, plain ("What did the Romans
invent?") or inside a story ("My kid asked me why early cities were built by rivers")."""

_EGYPT = ["ancient egypt", "ancient egyptian", "ancient egyptians", "egyptians", "pharaoh", "pharaohs"]
_TRAVEL_NOT = ["cruise", "cruises", "tour", "tours", "hotel", "hotels", "flight", "flights", "visa", "itinerary",
               "book", "booking"]

ENTRIES = [
    # ---- rivers and the first cities ----
    {"id": "school.history.river_civilizations",
     "any": ["river", "rivers", "riverbank", "riverbanks", "near water", "next to water", "by water",
             "close to water", "floodplain", "floodplains", "river valley", "river valleys"],
     "also": [["early cities", "first cities", "ancient cities", "old cities", "early civilization*",
               "first civilization*", "ancient civilization*", "civilization", "civilizations", "early people",
               "ancient people", "early humans", "first towns", "early towns", "ancient towns", "settlement*",
               "settle", "settled", "settling", "settlers"],
              ["why", "reason", "reasons", "how come", "what made", "built", "grew", "grow", "start*", "began",
               "develop*", "form", "formed", "chose", "choose", "pick*"]],
     "not": _TRAVEL_NOT + ["fishing", "kayak*", "rafting", "flood insurance", "my house", "swim*"],
     "answers": ["A river gave early farmers almost everything a town needs: water to drink and to irrigate "
                 "fields, rich soil left behind by the yearly floods, fish, and a ready-made road for boats "
                 "carrying grain, stone and trade goods. That's why the first civilizations all grew up beside "
                 "rivers: Mesopotamia on the Tigris and Euphrates, Egypt on the Nile, the Indus Valley in "
                 "Pakistan and India, and China on the Yellow River."]},
    {"id": "school.history.nile",
     "any": ["nile", "nile river", "river nile"],
     "also": [["important", "importance", "why", "matter*", "depend*", "rely", "relied", "role", "need", "needed",
               "gift", "flood", "floods", "flooded", "flooding", "farm*", "survive", "life", "help", "helped"]],
     "not": _TRAVEL_NOT + ["crocodile*", "longest", "how long is"],
     "answers": ["The Nile was Egypt's lifeline. Each summer it flooded and spread a band of black silt along "
                 "its banks, so farmers could grow wheat, barley and flax in the middle of a desert, and the "
                 "river also gave drinking water, fish, papyrus reeds for paper and boats, and an easy way to "
                 "move stone and trade goods. No wonder the Greek historian Herodotus called Egypt 'the gift "
                 "of the Nile.'"]},
    {"id": "school.history.fertile_crescent",
     "any": ["fertile crescent"],
     "answers": ["The Fertile Crescent is a curved belt of good farmland in the Middle East, running from the "
                 "Persian Gulf up the Tigris and Euphrates rivers through Iraq, across Syria and down to the "
                 "Nile in Egypt. People there were among the first in the world to farm, about 11,000 years "
                 "ago, growing wheat, barley and lentils and herding sheep and goats, which is why it's called "
                 "the cradle of civilization."]},
    {"id": "school.history.sumerians",
     "any": ["sumer", "sumerian", "sumerians", "mesopotamia", "mesopotamian", "mesopotamians"],
     "not": ["where is", "where was", "located", "map", "rivers", "river"],
     "answers": ["The Sumerians of southern Mesopotamia (today's Iraq) built some of the world's first cities, "
                 "such as Uruk and Ur, and around 3200 BC invented cuneiform, wedge-shaped marks pressed into "
                 "clay tablets and one of the earliest kinds of writing. They're also credited with early "
                 "wheels, the plow, sailboats and counting in 60s, the reason an hour has 60 minutes and a "
                 "circle 360 degrees. The Epic of Gilgamesh, one of the oldest stories ever written, is "
                 "Sumerian too."]},
    # ---- Egypt ----
    {"id": "school.history.rosetta_stone",
     "any": ["rosetta stone"],
     "also": [["why", "important", "importance", "significant", "significance", "famous", "matter*", "special",
               "big deal", "decipher*", "decode*", "translate*", "read", "help", "helped", "so important"]],
     "answers": ["It gave scholars the key to Egyptian hieroglyphs. Carved in 196 BC, the stone repeats one "
                 "royal decree three times: in hieroglyphs, in the everyday Demotic script, and in ancient "
                 "Greek, which people could still read. Comparing the three, Jean-François Champollion worked "
                 "out how hieroglyphs worked in 1822, and thousands of years of Egyptian writing could finally "
                 "be read. Napoleon's soldiers dug it up in 1799, and it has been in the British Museum since "
                 "1802."]},
    {"id": "school.history.hieroglyphs",
     "any": ["hieroglyph", "hieroglyphs", "hieroglyphic", "hieroglyphics"],
     "not": ["rosetta"],
     "answers": ["Hieroglyphs mixed pictures with sounds. Egyptians used around 700 to 1,000 signs: some stood "
                 "for one or two consonant sounds, a bit like letters, others for whole words, and a silent "
                 "picture at the end of a word showed what kind of thing it meant. They could run left to "
                 "right, right to left or top to bottom, and you read toward the faces of the people and "
                 "animals. Trained scribes wrote them on temple walls and papyrus."]},
    {"id": "school.history.mummies",
     "any": ["mummy", "mummies", "mummified", "mummify", "mummification", "embalm", "embalmed", "embalming"],
     "also": [["egypt", "egyptian", "egyptians", "ancient", "pharaoh*", "museum", "tomb", "tombs", "wrapped",
               "wrap", "bandage*", "linen", "preserve*", "afterlife", "king tut", "tutankhamun", "how did they",
               "how were", "why did they"]],
     "not": ["my mummy", "mummy and daddy", "yummy mummy", "costume", "halloween"],
     "answers": ["Making a mummy took about 70 days. Embalmers pulled the brain out through the nose with a "
                 "hook, removed the lungs, liver, stomach and intestines to store in canopic jars, and usually "
                 "left the heart, which Egyptians believed would be weighed in the afterlife. Then they buried "
                 "the body in natron salt for about 40 days to dry it out, and wrapped it in hundreds of yards "
                 "of linen with lucky charms tucked between the layers. The point was to give the soul a body "
                 "to return to forever."]},
    {"id": "school.history.egypt_food",
     "any": ["eat", "ate", "eating", "food", "foods", "diet", "meals", "drink", "drank"],
     "also": [["ancient egypt", "ancient egyptian", "ancient egyptians", "pharaoh", "pharaohs"]],
     "not": ["restaurant*", "today", "modern", "cairo"],
     "answers": ["Bread and beer were the staples for everyone, both made from emmer wheat and barley, with "
                 "onions, garlic, leeks, lentils, beans, cucumbers and lettuce on the side. Nile fish, ducks, "
                 "figs, dates, melons and honey were common too, while beef was mostly for the rich and for "
                 "festivals. The workers who built the pyramids were even paid partly in bread and beer."]},
    {"id": "school.history.egypt_inventions",
     "any": ["invent", "invented", "inventions", "invention", "came up with", "gave us", "achievement*",
             "contribution*", "contribute", "known for", "famous for"],
     "also": [["ancient egypt", "ancient egyptian", "ancient egyptians", "egyptians"]],
     "not": ["sumer*", "mesopotamia*", "greek*", "greece", "roman*", "rome", "china", "chinese", "tell me about"],
     "answers": ["The ancient Egyptians gave us papyrus, an early paper made from river reeds, plus black ink, "
                 "a 365-day calendar, some of the first sailboats, and big advances in medicine and surgery. "
                 "They also made toothpaste, eye makeup, door locks and wigs, and their surveyors used "
                 "geometry to redraw farm borders after every Nile flood. Their most famous achievement is the "
                 "pyramids, built with ramps, copper tools and huge, well-organized work crews."]},
    {"id": "school.history.famous_pharaohs",
     "any": ["pharaoh", "pharaohs"],
     "also": [["famous", "most famous", "important", "greatest", "best known", "well known", "who was", "who were",
               "first", "last", "female", "woman", "women", "queen", "name", "names", "list", "powerful",
               "longest"]],
     "answers": ["Tutankhamun is the best known today, mostly because his tomb was found nearly untouched in "
                 "1922, though he died at about 19. Ramses II ruled for 66 years and built giant temples like "
                 "Abu Simbel, Khufu built the Great Pyramid of Giza, Hatshepsut was one of the few women to "
                 "rule as pharaoh, and Cleopatra VII was the last before Rome took over Egypt in 30 BC. The "
                 "first is usually said to be Narmer, also called Menes, who united Egypt around 3100 BC."]},
    {"id": "school.history.king_tut",
     "any": ["king tut*", "tutankhamun", "tutankhamen", "tutankhamun's", "tut's tomb"],
     "answers": ["Tutankhamun became pharaoh at about 9 and died around 19, in roughly 1323 BC, so he's famous "
                 "less for his reign than for his tomb. The British archaeologist Howard Carter found it in "
                 "the Valley of the Kings in November 1922, almost untouched by robbers and packed with more "
                 "than 5,000 objects, including his solid-gold death mask, now in the Grand Egyptian Museum "
                 "near Cairo."]},
    {"id": "school.history.sphinx",
     "any": ["sphinx"],
     "not": ["cat", "cats", "kitten*", "breed*", "hairless"],
     "answers": ["The Great Sphinx of Giza is a giant limestone statue with a lion's body and a human head, "
                 "about 73 m (240 ft) long and 20 m (66 ft) high, carved straight out of the bedrock around "
                 "2500 BC. Most archaeologists think its face shows the pharaoh Khafre, whose pyramid stands "
                 "behind it, and it has guarded the Giza plateau for some 4,500 years. Its nose was already "
                 "missing centuries ago."]},
    {"id": "school.history.egypt_span",
     "any": ["end", "ended", "fall", "fell", "collapse*", "decline", "how long did", "last", "lasted"],
     "also": [["ancient egypt", "ancient egyptian", "egyptian empire", "pharaohs", "egyptian civilization"]],
     "not": ["pyramid*", "mummy", "mummies"],
     "answers": ["Ancient Egypt lasted about 3,000 years, from the joining of Upper and Lower Egypt around "
                 "3100 BC to 30 BC. It weakened slowly through civil wars, droughts and invasions by the "
                 "Assyrians and Persians, then Alexander the Great took it in 332 BC, and the Greek Ptolemy "
                 "family ruled until Cleopatra VII died and Rome made Egypt a province in 30 BC."]},
    # ---- how we know ----
    {"id": "school.history.dating_finds",
     "any": ["how old", "age of", "date", "dated", "dating", "carbon dat*", "radiocarbon"],
     "also": [["artifact", "artifacts", "artefact", "artefacts", "archaeolog*", "ruins", "relic", "relics",
               "pottery", "ancient tools", "stone tools", "remains", "excavat*", "dig site", "old bones"],
              ["how do", "how does", "how can", "how did", "figure out", "work out", "know", "tell", "find out",
               "determine", "measure", "work"]],
     "not": ["my house", "dating app*", "date night", "first date", "up to date", "due date", "expiration",
             "best before"],
     "answers": ["For anything that was once alive, like bone, wood, charcoal or cloth, archaeologists use "
                 "radiocarbon dating: living things take in carbon-14, which breaks down at a steady rate "
                 "after they die, so measuring how much is left gives an age back to about 50,000 years. "
                 "Older finds are dated from the volcanic rock layers around them, and the layers themselves "
                 "help, since deeper usually means older. Tree rings, coins and pottery styles narrow it down "
                 "further."]},
    # ---- what other civilizations gave us ----
    {"id": "school.history.roman_inventions",
     "any": ["invent", "invented", "inventions", "invention", "came up with", "gave us", "give us", "known for",
             "famous for", "achievement*", "contribution*", "contribute", "legacy"],
     "also": [["roman", "romans", "ancient rome"]],
     "not": ["roman numeral*", "romance", "rom com", "catholic"],
     "answers": ["The Romans were superb engineers: they made concrete that has lasted 2,000 years, used arches "
                 "and domes on a huge scale, built aqueducts to carry fresh water into cities, and laid about "
                 "400,000 km of roads. They also gave us public baths and sewers, the 365-day Julian calendar "
                 "(July and August are named after Julius and Augustus Caesar), a legal system many countries "
                 "still build on, and Latin, the root of Spanish, French, Italian and much of English."]},
    {"id": "school.history.chinese_inventions",
     "any": ["invent", "invented", "inventions", "invention", "came up with", "achievement*", "contribution*",
             "ancient china known", "ancient chinese known", "ancient china famous", "ancient chinese famous",
             "ancient chinese give", "ancient china give", "ancient chinese gave"],
     "also": [["ancient china", "ancient chinese", "china", "chinese"]],
     "not": ["made in china", "chinese food", "restaurant*", "takeout", "takeaway", "chinese new year", "zodiac",
             "today", "company", "companies", "phone*", "app", "apps"],
     "answers": ["Ancient China is famous for its 'Four Great Inventions': paper (improved by Cai Lun around "
                 "105 AD), the magnetic compass, gunpowder, and printing, first with carved wooden blocks and "
                 "then movable type around 1040. Chinese inventors also gave the world silk, porcelain, the "
                 "wheelbarrow, kites, the first earthquake detector and tea drinking, and the Great Wall is "
                 "their most famous building."]},
    {"id": "school.history.greek_contributions",
     "any": ["invent", "invented", "inventions", "invention", "came up with", "gave us", "give us", "known for",
             "famous for", "achievement*", "contribution*", "contribute", "legacy"],
     "also": [["ancient greece", "ancient greek", "ancient greeks", "greeks"]],
     "not": ["yogurt", "food", "salad", "island*", "vacation", "restaurant*", "mythology", "myth", "myths",
             "gods", "god", "goddess*"],
     "answers": ["The ancient Greeks gave us democracy (in Athens, from about 508 BC), the Olympic Games (from "
                 "776 BC), theater with comedies and tragedies, and philosophers such as Socrates, Plato and "
                 "Aristotle. Pythagoras, Euclid and Archimedes laid the groundwork of geometry and physics, "
                 "Hippocrates of medicine, and Greek columns and temples like the Parthenon still shape "
                 "buildings today."]},
]
