"""Who invented it, and when: the inventions grade-school history asks about most, with the
shared credit in a few words where the usual story is a myth (the light bulb, the telephone).
A full works-to-makers table is task #136; these cover the classic asks until it lands."""

_WHO = ["invent", "invented", "inventor", "inventors", "invention", "who made", "who created", "who came up",
        "came up with", "who built", "who discovered", "who developed", "credit", "credited", "who first",
        "who made the first"]

ENTRIES = [
    {"id": "school.inventors.light_bulb",
     "any": ["light bulb", "light bulbs", "lightbulb", "lightbulbs", "electric light", "incandescent"],
     "also": [_WHO + ["edison", "myth", "really", "actually"]],
     "not": ["replace", "replacing", "change", "changing", "flicker*", "buy", "brightness", "lumens", "led bulb*",
             "smart bulb*", "socket", "fixture", "energy saving", "save energy", "moment"],
     "answers": ["Partly a myth. Humphry Davy, Joseph Swan and others made glowing electric lights decades "
                 "before, but theirs burned out quickly or cost too much. In 1879 Thomas Edison's lab made a "
                 "bulb with a carbon filament that kept glowing for over 13 hours, then built the power "
                 "stations to light whole streets, which is why he gets the credit. Swan reached a similar "
                 "bulb in England at about the same time, and the two later went into business together."]},
    {"id": "school.inventors.telephone",
     "any": ["telephone", "telephones", "phone", "phones"],
     "also": [_WHO + ["first phone call", "first telephone", "first call"]],
     "not": ["cell", "cellphone*", "mobile", "smartphone*", "iphone*", "android", "my phone", "new phone",
             "phone number", "first phone for", "first phone at", "kid's first", "child's first"],
     "answers": ["Alexander Graham Bell is credited with inventing the telephone: he won the patent in March "
                 "1876 and days later made the first call to his assistant, saying 'Mr. Watson, come here, I "
                 "want to see you.' Elisha Gray filed papers for a similar design on the day Bell filed his, and the Italian "
                 "inventor Antonio Meucci had built a talking telegraph years earlier, so who deserves the "
                 "credit is still debated."]},
    {"id": "school.inventors.printing_press",
     "any": ["printing press", "printing presses", "movable type", "gutenberg"],
     "not": ["project gutenberg", "ebook*", "e-book*", "kindle", "printer", "3d print*"],
     "answers": ["Johannes Gutenberg built the printing press around 1440 in Mainz, Germany, combining movable "
                 "metal letters, oil-based ink and a screw press like the ones used for wine; his famous Bible "
                 "came out around 1455. Books suddenly became quick and cheap to make, so ideas spread across "
                 "Europe and helped spark the Renaissance, the Reformation and modern science. China had "
                 "movable type centuries earlier, from Bi Sheng around 1040."]},
    {"id": "school.inventors.wheel",
     "any": ["the wheel", "wheel", "wheels"],
     "also": [_WHO + ["when was", "how old"]],
     "not": ["car", "cars", "bike", "bikes", "bicycle*", "steering", "ferris", "spinning wheel", "color wheel",
             "colour wheel", "wheelchair*", "tire", "tires", "tyre*", "alignment", "skateboard*", "pottery wheel",
             "potter's wheel", "hamster", "truck*", "fortune", "suitcase*", "luggage", "cart", "stroller"],
     "answers": ["The wheel was invented around 3500 BC in Mesopotamia (now Iraq), and its first job was "
                 "probably as a potter's wheel for shaping clay rather than for travel. Wheels on carts came "
                 "within a few centuries, made from solid planks of wood, and lighter spoked wheels for "
                 "chariots followed around 2000 BC. No one knows who invented it, since it happened before "
                 "people kept written records."]},
    {"id": "school.inventors.steam_engine",
     "any": ["steam engine", "steam engines", "steam power"],
     "also": [_WHO + ["when", "james watt"]],
     "not": ["train set", "model", "toy"],
     "answers": ["Thomas Newcomen built the first practical steam engine in 1712 to pump water out of mines, "
                 "and James Watt made it far more efficient from the 1760s by adding a separate condenser. "
                 "Watt's engines went on to power factories, steam trains and ships, driving the Industrial "
                 "Revolution, and the watt, the unit of power, is named after him."]},
    {"id": "school.inventors.paper",
     "any": ["paper"],
     "also": [["invent", "invented", "inventor", "invention", "who made the first", "first paper",
               "who created", "came up with", "origin", "when was"]],
     "not": ["toilet paper", "paper towel*", "wrapping paper", "paper plane*", "paper airplane*", "term paper",
             "research paper", "newspaper", "paperwork", "my paper", "a paper", "sandpaper", "wallpaper",
             "paper money", "paper straw*", "paper bag*", "rock paper"],
     "answers": ["Paper was invented in China: an official named Cai Lun is credited with improving it around "
                 "105 AD, pulping tree bark, hemp, old rags and fishing nets into thin sheets, though rougher "
                 "paper existed a few centuries before. Papermaking spread along the Silk Road to the Islamic "
                 "world in the 700s and reached Europe around 1100. Before that, people wrote on papyrus, "
                 "parchment, clay, bamboo and silk."]},
    {"id": "school.inventors.writing",
     "any": ["writing invented", "invented writing", "invention of writing", "first writing", "earliest writing",
             "oldest writing", "history of writing", "writing begin", "writing began", "writing start",
             "writing started", "origin of writing", "origins of writing", "when was writing", "when did writing",
             "who invented writing", "first written", "first alphabet", "oldest alphabet", "earliest alphabet",
             "who invented the alphabet", "origin of the alphabet", "alphabet come from", "alphabet invented",
             "written language", "writing system", "writing systems"],
     "not": ["hieroglyph", "hieroglyphs", "hieroglyphic", "hieroglyphics", "my kid's writing", "handwriting"],
     "answers": ["Writing was invented about 5,200 years ago, around 3200 BC, by the Sumerians of Mesopotamia, "
                 "who pressed wedge-shaped cuneiform marks into clay tablets, at first to keep track of grain "
                 "and animals. Egyptian hieroglyphs appeared at almost the same time, and writing was invented "
                 "separately in China and in Mesoamerica. The first alphabet came later, around 1800 BC, and "
                 "it's the distant ancestor of the letters we use today."]},
]
