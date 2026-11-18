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
     "answers": ["Farming needs water, and a river brings it right to the door: early towns could drink from "
                 "it, irrigate fields with it and plant in the rich mud its floods left behind, while it also "
                 "supplied fish and carried boats loaded with grain, stone and trade goods. So the oldest "
                 "civilizations sit on rivers: the Tigris and Euphrates for Mesopotamia, the Nile for Egypt, "
                 "the Indus for the Harappans of Pakistan and India, and the Yellow River for early China."]},
    {"id": "school.history.nile",
     "any": ["nile", "nile river", "river nile"],
     "also": [["important", "importance", "why", "matter*", "depend*", "rely", "relied", "role", "need", "needed",
               "gift", "flood", "floods", "flooded", "flooding", "farm*", "survive", "life", "help", "helped"]],
     "not": _TRAVEL_NOT + ["crocodile*", "longest", "how long is"],
     "answers": ["Without the Nile there would have been no Egypt. Every summer the river rose over its banks "
                 "and, as it went down, left a strip of dark, fertile silt where farmers planted wheat, barley "
                 "and flax: farmland in the middle of a desert. It also meant drinking water, fish, papyrus "
                 "reeds for paper, rope and boats, and the easiest highway for hauling stone and trading, which "
                 "is why the Greek historian Herodotus called Egypt the Nile's gift."]},
    {"id": "school.history.fertile_crescent",
     "any": ["fertile crescent"],
     "answers": ["It's the name for a boomerang-shaped arc of good farmland in the Middle East, curving from "
                 "the Persian Gulf up the Tigris and Euphrates through Iraq, over into Syria and the Levant, "
                 "and down toward the Nile. Around 11,000 years ago people there became some of the earliest "
                 "farmers anywhere, growing wheat, barley and lentils and keeping sheep and goats, so it's "
                 "often called the cradle of civilization."]},
    {"id": "school.history.sumerians",
     "any": ["sumer", "sumerian", "sumerians", "mesopotamia", "mesopotamian", "mesopotamians"],
     "not": ["where is", "where was", "located", "map", "rivers", "river"],
     "answers": ["Sumer, in the south of Mesopotamia (modern Iraq), was home to some of the first true cities, "
                 "Uruk and Ur among them, and around 3200 BC its scribes began pressing wedge-shaped cuneiform "
                 "signs into wet clay, one of the oldest writing systems we know of. Sumerians are also "
                 "credited with early wheels, the plow and sailboats, and with counting in sixties, which is "
                 "where our 60-minute hours and 360-degree circles come from. The Epic of Gilgamesh, among the "
                 "oldest written stories, grew out of their tradition."]},
    # ---- Egypt ----
    {"id": "school.history.rosetta_stone",
     "any": ["rosetta stone"],
     "also": [["why", "important", "importance", "significant", "significance", "famous", "matter*", "special",
               "big deal", "decipher*", "decode*", "translate*", "read", "help", "helped", "so important"]],
     "answers": ["Because it unlocked hieroglyphs. Carved in 196 BC, the slab carries a single decree written "
                 "three ways, in hieroglyphs, in Demotic (an everyday Egyptian script) and in ancient Greek, "
                 "and since scholars could still read the Greek, it worked like an answer key. Jean-François "
                 "Champollion used it to crack the hieroglyphic system in 1822, opening up some 3,000 years of "
                 "Egyptian records. French soldiers came across it in 1799, and the British Museum has "
                 "displayed it since 1802."]},
    # "I'd like to learn more about the Rosetta Stone", "What is the Rosetta Stone?" (not the language app)
    {"id": "school.history.rosetta_stone_more",
     "any": ["the rosetta stone"],
     "also": [["learn more", "more about", "more information", "more info", "find out more", "read more",
               "read about", "where can i", "tell me about", "what is", "what was", "books", "book",
               "documentary", "documentaries", "see it", "where is"]],
     "not": ["app", "apps", "software", "program", "subscription", "language", "languages", "spanish", "french",
             "italian", "german", "lessons", "course", "fluent", "duolingo", "babbel", "why", "important",
             "importance", "significance", "significant"],
     "answers": ["The Rosetta Stone is a stone slab from 196 BC carrying one decree in hieroglyphs, Demotic and "
                 "ancient Greek, which let Jean-François Champollion decipher hieroglyphs in 1822. It's on display "
                 "in the British Museum in London, whose website has a free page and short videos about it, and "
                 "The Keys of Egypt by Lesley and Roy Adkins tells the story of the race to read it."]},
    {"id": "school.history.hieroglyphs",
     "any": ["hieroglyph", "hieroglyphs", "hieroglyphic", "hieroglyphics"],
     "not": ["rosetta"],
     "answers": ["They combined sound signs and picture signs. Out of roughly 700 to 1,000 symbols, some "
                 "spelled one, two or three consonants (vowels weren't written), others stood for a whole word, "
                 "and a silent picture at the end of a word hinted at its meaning. Lines could run in either "
                 "direction or top to bottom: the animals and people face the start of the line, so you read "
                 "toward their faces. Scribes trained for years to carve them in stone and paint them on "
                 "papyrus."]},
    {"id": "school.history.mummies",
     "any": ["mummy", "mummies", "mummified", "mummify", "mummification", "embalm", "embalmed", "embalming"],
     "also": [["egypt", "egyptian", "egyptians", "ancient", "pharaoh*", "museum", "tomb", "tombs", "wrapped",
               "wrap", "bandage*", "linen", "preserve*", "afterlife", "king tut", "tutankhamun", "how did they",
               "how were", "why did they"]],
     "not": ["my mummy", "mummy and daddy", "yummy mummy", "costume", "halloween"],
     "answers": ["The whole process took around 70 days. First the embalmers hooked the brain out through the "
                 "nose, then opened the body to remove the lungs, liver, stomach and intestines, which went "
                 "into canopic jars; the heart usually stayed, since Egyptians thought it would be weighed in "
                 "the afterlife. Next the body lay covered in natron, a natural salt, for about 40 days until "
                 "it dried out, and finally it was wound in layer after layer of linen with protective amulets "
                 "tucked inside, all to keep a body ready for the soul to come back to."]},
    {"id": "school.history.egypt_food",
     "any": ["eat", "ate", "eating", "food", "foods", "diet", "meals", "drink", "drank"],
     "also": [["ancient egypt", "ancient egyptian", "ancient egyptians", "pharaoh", "pharaohs"]],
     "not": ["restaurant*", "today", "modern", "cairo"],
     "answers": ["Bread and beer, both from emmer wheat and barley, fed everyone, rich or poor, alongside "
                 "onions, garlic, leeks, lentils, chickpeas, cucumbers and lettuce. People also ate Nile fish, "
                 "ducks and geese, and sweet things like figs, dates, melons and honey, while beef was a luxury "
                 "for the wealthy and for feast days. Even the pyramid builders got part of their wages as "
                 "rations of bread and beer."]},
    {"id": "school.history.egypt_inventions",
     "any": ["invent", "invented", "inventions", "invention", "came up with", "gave us", "achievement*",
             "contribution*", "contribute", "known for", "famous for"],
     "also": [["ancient egypt", "ancient egyptian", "ancient egyptians", "egyptians"]],
     "not": ["sumer*", "mesopotamia*", "greek*", "greece", "roman*", "rome", "china", "chinese", "tell me about"],
     "answers": ["Quite a lot of everyday things: papyrus (a paper made from pressed river reeds), black ink, a "
                 "365-day calendar, early sailboats, and impressive medicine, including surgery and setting "
                 "broken bones. They also had toothpaste, eye makeup, wooden door locks and wigs, and they used "
                 "geometry to re-mark field boundaries after each flood washed them away. Their biggest feat is "
                 "still the pyramids, raised with ramps, copper tools and huge organized work gangs."]},
    {"id": "school.history.famous_pharaohs",
     "any": ["pharaoh", "pharaohs"],
     "also": [["famous", "most famous", "important", "greatest", "best known", "well known", "who was", "who were",
               "first", "last", "female", "woman", "women", "queen", "name", "names", "list", "powerful",
               "longest"]],
     "answers": ["Tutankhamun is the most famous name today, though mostly for his treasure-packed tomb, found "
                 "almost intact in 1922; he died at around 19. Others stand out for what they did: Narmer "
                 "(Menes) united Egypt around 3100 BC and is usually counted as the first, Khufu raised the "
                 "Great Pyramid of Giza, Hatshepsut ruled as one of the few female pharaohs, Ramses II reigned "
                 "66 years and built Abu Simbel, and Cleopatra VII was the last, until Rome took over in 30 BC."]},
    {"id": "school.history.king_tut",
     "any": ["king tut*", "tutankhamun", "tutankhamen", "tutankhamun's", "tut's tomb"],
     "answers": ["Tutankhamun came to the throne at about 9 and died around 19, roughly 1323 BC, so his fame "
                 "comes from his tomb rather than his reign. In November 1922 the archaeologist Howard Carter "
                 "uncovered it in the Valley of the Kings, nearly untouched by tomb robbers, with over 5,000 "
                 "objects inside. The solid-gold death mask is the star piece, and it now sits in the Grand "
                 "Egyptian Museum outside Cairo."]},
    {"id": "school.history.sphinx",
     "any": ["sphinx"],
     "not": ["cat", "cats", "kitten*", "breed*", "hairless"],
     "answers": ["It's a colossal limestone figure with a lion's body and a human head, carved directly from "
                 "the rock of the Giza plateau around 2500 BC, about 73 m (240 ft) long and 20 m (66 ft) tall. "
                 "Most Egyptologists believe the face is that of the pharaoh Khafre, whose pyramid sits just "
                 "behind it, so it has kept watch there for roughly 4,500 years. The nose went missing many "
                 "centuries ago."]},
    {"id": "school.history.egypt_span",
     "any": ["end", "ended", "fall", "fell", "collapse*", "decline", "how long did", "last", "lasted"],
     "also": [["ancient egypt", "ancient egyptian", "egyptian empire", "pharaohs", "egyptian civilization"]],
     "not": ["pyramid*", "mummy", "mummies"],
     "answers": ["About 3,000 years, from roughly 3100 BC, when Upper and Lower Egypt were united, to 30 BC. In "
                 "its last thousand years it was worn down by civil wars, droughts and invasions by Assyrians "
                 "and Persians; Alexander the Great conquered it in 332 BC, the Greek Ptolemy family ruled "
                 "after him, and when Cleopatra VII died in 30 BC, Rome made Egypt a province."]},
    # ---- how we know ----
    {"id": "school.history.dating_finds",
     "any": ["how old", "age of", "date", "dated", "dating", "carbon dat*", "radiocarbon"],
     "also": [["artifact", "artifacts", "artefact", "artefacts", "archaeolog*", "ruins", "relic", "relics",
               "pottery", "ancient tools", "stone tools", "remains", "excavat*", "dig site", "old bones"],
              ["how do", "how does", "how can", "how did", "figure out", "work out", "know", "tell", "find out",
               "determine", "measure", "work"]],
     "not": ["my house", "dating app*", "date night", "first date", "up to date", "due date", "expiration",
             "best before"],
     "answers": ["It depends on the material. Anything that was once alive, such as bone, wood, charcoal, seeds "
                 "or cloth, can be radiocarbon dated: living things absorb carbon-14, and after death it decays "
                 "at a known, steady rate, so the amount remaining works like a clock for ages up to roughly "
                 "fifty thousand years. Past that range, scientists date the volcanic ash layers above and "
                 "below a find, and simple layer order helps too, since deeper is usually older. Tree rings, "
                 "coins and pottery styles pin dates down more closely."]},
    # ---- what other civilizations gave us ----
    {"id": "school.history.roman_inventions",
     "any": ["invent", "invented", "inventions", "invention", "came up with", "gave us", "give us", "known for",
             "famous for", "achievement*", "contribution*", "contribute", "legacy"],
     "also": [["roman", "romans", "ancient rome"]],
     "not": ["roman numeral*", "romance", "rom com", "catholic"],
     "answers": ["Mostly brilliant engineering: concrete tough enough to stand for 2,000 years, arches and "
                 "domes on a giant scale, aqueducts bringing fresh water into cities, and some 400,000 km of "
                 "roads. Romans also left us public baths and sewers, the 365-day Julian calendar (July and "
                 "August honor Julius and Augustus Caesar), legal ideas many countries still use, and Latin, "
                 "which grew into Spanish, French, Italian and Portuguese and fills English with words."]},
    {"id": "school.history.chinese_inventions",
     "any": ["invent", "invented", "inventions", "invention", "came up with", "achievement*", "contribution*",
             "ancient china known", "ancient chinese known", "ancient china famous", "ancient chinese famous",
             "ancient chinese give", "ancient china give", "ancient chinese gave"],
     "also": [["ancient china", "ancient chinese", "china", "chinese"]],
     "not": ["made in china", "chinese food", "restaurant*", "takeout", "takeaway", "chinese new year", "zodiac",
             "today", "company", "companies", "phone*", "app", "apps"],
     "answers": ["China is famous for four great inventions: paper (improved by the court official Cai Lun "
                 "around 105 AD), the magnetic compass, gunpowder and printing, first with carved wooden blocks "
                 "and then with movable type from about 1040. Silk, porcelain, the wheelbarrow, kites, an early "
                 "earthquake detector and the habit of drinking tea also came from China, and the Great Wall is "
                 "its best-known building."]},
    {"id": "school.history.greek_contributions",
     "any": ["invent", "invented", "inventions", "invention", "came up with", "gave us", "give us", "known for",
             "famous for", "achievement*", "contribution*", "contribute", "legacy"],
     "also": [["ancient greece", "ancient greek", "ancient greeks", "greeks"]],
     "not": ["yogurt", "food", "salad", "island*", "vacation", "restaurant*", "mythology", "myth", "myths",
             "gods", "god", "goddess*"],
     "answers": ["Democracy, for one: Athens began governing by citizen vote around 508 BC. The Greeks also "
                 "started the Olympic Games (776 BC), invented theater with its comedies and tragedies, and "
                 "produced philosophers like Socrates, Plato and Aristotle. Mathematicians such as Pythagoras, "
                 "Euclid and Archimedes built the basics of geometry and physics, Hippocrates is called the "
                 "father of medicine, and columned temples like the Parthenon still influence buildings today."]},
]
