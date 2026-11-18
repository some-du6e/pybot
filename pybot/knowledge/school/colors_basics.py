"""Grade-school color asks a definition can't answer: which two colors make purple, green,
orange, brown, pink or gray, whether black and white are colors, what a color stands for, and
how colors affect mood.

Primary, secondary, tertiary, complementary, warm and cool colors and the color wheel are
glossary terms; time_measure_basics.py holds the general "what do X and Y make" mixing answer;
color blindness is in the glossary (pybot/glossary/school_more.py)."""

_MIX = [
    ("purple", ["purple", "violet"],
     "Red and blue make purple. Mix in more blue for a cooler violet or more red for a warmer, reddish purple, and "
     "add white to get a soft lavender or lilac."),
    ("green", ["green"],
     "Blue and yellow make green. More yellow gives a bright lime green and more blue a deeper, cooler green, while "
     "a tiny touch of red or black darkens it toward olive or forest green."),
    ("orange", ["orange"],
     "Red and yellow make orange. More yellow makes a lighter, golden orange, more red a deeper burnt orange, and a "
     "little white turns it into peach."),
    ("brown", ["brown"],
     "Brown comes from mixing all three primary colors, red, yellow and blue, or a color with its opposite on the "
     "color wheel, like orange and blue or red and green. Add more red or yellow to warm it up, or a little black "
     "or blue to darken it."),
    ("pink", ["pink"],
     "Pink is red mixed with white. The more white you add, the paler the pink, and a dot of blue makes it cooler, "
     "closer to rose or magenta."),
    ("gray", ["gray", "grey"],
     "Black and white make gray: more white for a light gray, more black for charcoal. You can also mix a color "
     "with its opposite on the color wheel, like blue and orange, and lighten it with white for a warmer gray."),
]

_MEANING = [
    ("red", "Red usually stands for love, passion and energy, but also danger and warning, which is why stop signs "
            "and fire trucks are red. In China it means luck and happiness, so it's worn at weddings and New Year."),
    ("blue", "Blue usually stands for calm, trust and peace, like the sky and the sea, which is why so many banks "
             "and tech companies use it. It can also mean sadness, as in \"feeling blue.\""),
    ("green", "Green stands for nature, growth and health, and for go and safety, as in traffic lights. It's linked "
              "to money in the US and luck in Ireland, while \"green with envy\" means jealous."),
    ("yellow", "Yellow stands for happiness, sunshine and energy, and it grabs attention, which is why it's used for "
               "warning signs and school buses. It can also mean caution."),
    ("purple", "Purple has long stood for royalty, luxury and power, because purple dye was once so rare and costly "
               "that only kings and emperors could afford it. Today it also suggests creativity, mystery and "
               "wisdom."),
    ("white", "In many Western countries white stands for purity, peace and new beginnings, which is why brides "
              "often wear it and a white flag means surrender. In parts of East Asia, though, white is the color "
              "of mourning."),
    ("black", "Black stands for power, elegance and formality, as in a black-tie event, but also for mystery and, in "
              "many Western countries, mourning. In fashion it's seen as classic and timeless."),
    ("orange", "Orange stands for warmth, energy and enthusiasm, mixing red's excitement with yellow's cheer. It's "
               "linked to autumn and Halloween, and because it's easy to spot it's used for safety vests and "
               "traffic cones."),
    ("pink", "Pink stands for kindness, sweetness, romance and caring, and it's often linked to friendship and love. "
             "A pink ribbon is also a worldwide symbol of breast cancer awareness."),
]

# Clothes, rooms, hair and bodies: matching and decorating asks, not paint mixing or symbolism.
_LOOK_NOT = ["wear", "wearing", "outfit", "clothes", "shirt", "dress", "pants", "jeans", "jacket", "shoes", "tie",
             "suit", "match", "matches", "go with", "goes with", "hair", "dye", "room", "wall", "walls", "bedroom",
             "kitchen", "decor*", "car", "eyes", "eye", "skin", "rash", "poop", "stool", "urine", "pee", "tongue",
             "spot", "spots", "flag", "card", "cards", "belt", "light on", "led", "battery", "router", "phone",
             "screen", "dashboard", "logo", "brand*", "website", "nail*", "lipstick", "makeup", "tooth", "teeth"]


def _entries():
    out = []
    for key, names, answer in _MIX:
        any_ = []
        for n in names:
            any_ += ["make %s" % n, "makes %s" % n, "making %s" % n, "get %s" % n, "create %s" % n,
                     "mix to make %s" % n, "make the color %s" % n, "make the colour %s" % n, "make %s paint" % n,
                     "%s is made" % n, "colors make %s" % n, "colours make %s" % n, "make a %s" % n]
        out.append({"id": "school.colors.make_" + key, "any": any_,
                    "also": [["color", "colors", "colour", "colours", "paint", "paints", "mix", "mixing", "mixed",
                              "combine", "combining", "two", "which", "what", "how"]],
                    "not": _LOOK_NOT + ["light", "lights", "led", "screen", "rgb", "salad", "smoothie", "juice"],
                    "answers": [answer]})
    for key, answer in _MEANING:
        out.append({"id": "school.colors.meaning_" + key,
                    "any": ["color %s mean" % key, "colour %s mean" % key, "%s symbolize" % key,
                            "%s symbolise" % key, "%s represent" % key, "%s represents" % key, "%s stand for" % key,
                            "%s stands for" % key, "meaning of %s" % key, "meaning of the color %s" % key,
                            "meaning of the colour %s" % key, "%s color mean" % key, "%s colour mean" % key,
                            "symbolism of %s" % key, "%s symbolism" % key, "does %s mean" % key,
                            "%s mean in" % key, "color %s means" % key, "%s signify" % key]
                           # with an adverb or "associated with" in between: "What does green usually represent?",
                           # "Why is purple associated with royalty?". No bare "linked to red" (red meat, red wine).
                           + ["%s %s %s" % (key, adv, verb) for adv in ("usually", "often", "typically", "commonly",
                                                                        "traditionally", "generally")
                              for verb in ("represent", "represents", "symbolize", "symbolizes", "symbolise",
                                           "mean", "means", "stand for", "stands for", "signify")]
                           + ["%s associated with" % key, "%s linked to" % key, "%s linked with" % key,
                              "%s connected to" % key, "%s connected with" % key, "associate %s with" % key,
                              "associated with the color %s" % key, "associated with the colour %s" % key,
                              "linked to the color %s" % key, "linked with the color %s" % key,
                              "linked to the colour %s" % key, "%s evoke" % key, "%s evokes" % key,
                              "emotions does %s" % key, "feelings does %s" % key],
                    "not": _LOOK_NOT + ["rose", "roses", "flower*", "dream*", "aura*", "chakra*", "belt",
                                        "karate", "judo", "taekwondo", "card", "tide", "sky", "moon", "alert",
                                        "zone", "line", "party", "team", "state", "states", "wine", "meat", "fever",
                                        "mucus", "phlegm", "snot", "discharge", "tea", "rice", "pepper*",
                                        "onion*"],
                    "answers": [answer]})
    return out


ENTRIES = _entries() + [
    {"id": "school.colors.black_white",
     "any": ["is black a color", "is white a color", "is black a colour", "is white a colour", "black a color",
             "white a color", "black a colour", "white a colour", "black really a color", "white really a color",
             "black and white colors", "black and white count as colors", "black considered a color",
             "white considered a color", "are black and white colors", "are black and white colours"],
     "answers": ["It depends on whether you mean light or paint. In light, white is all the colors of the rainbow "
                 "mixed together and black is the absence of light, so neither is a color of the spectrum. In paint, "
                 "ink and crayons, though, black and white are real pigments you can see and mix, so artists treat "
                 "them as colors."]},
    {"id": "school.colors.mood",
     "any": ["colors affect", "colours affect", "color affect", "colour affect", "colors make us feel",
             "colors make you feel", "colours make us feel", "color psychology", "colour psychology",
             "psychology of color", "psychology of colour", "colors and mood", "colors and emotions",
             "color and mood", "color and emotion", "colors influence", "colors change our mood", "colors effect",
             "effect of colors", "effect of color", "colours and mood", "colours and emotions",
             "colors affect our mood", "colors affect mood", "colors affect emotions", "color affects"],
     "not": ["website", "logo", "brand*", "marketing", "food", "appetite", "eat", "dog", "dogs", "cat", "cats",
             "pet", "pets", "plant*", "sales", "advert*"],
     "answers": ["Colors can nudge how we feel. Warm colors like red, orange and yellow tend to feel energizing and "
                 "exciting, while cool colors like blue and green feel calm and relaxing, which is why bedrooms and "
                 "spas often use them. The effects are mild and vary with culture and personal memories, so a color "
                 "that soothes one person can bother another."]},

    {"id": "school.colors.how_many",
     "any": ["how many colors", "how many colours", "how many different colors", "how many different colours",
             "number of colors", "number of colours"],
     "also": [["there", "exist", "see", "eye", "eyes", "humans", "world", "can we"]],
     "not": ["rainbow", "paint", "flag", "crayon*", "box", "printer", "pokemon", "cube", "rubik*", "wear", "outfit",
             "room", "logo", "website"],
     "answers": ["The human eye can tell apart roughly a million different colors, all built from mixes of the red, "
                 "green and blue light our three kinds of cone cells pick up. Color names are much fewer: most "
                 "languages have about 11 basic ones, like red, blue, green and brown."]},
    {"id": "school.colors.sun_color",
     "any": ["color is the sun", "colour is the sun", "color of the sun", "colour of the sun", "sun really white",
             "sun white", "sun yellow", "sun really yellow", "sun look yellow", "sun appear yellow",
             "true color of the sun", "sun actually white", "sun actually yellow"],
     "not": ["drawing", "draw", "paint", "crayon*", "emoji", "flag"],
     "answers": ["The Sun is really white: it gives off all the colors of light mixed together, which is how astronauts "
                 "see it from space. It looks yellow from the ground because our air scatters away some of its blue "
                 "and violet light, and orange or red at sunrise and sunset, when its light passes through even more "
                 "air."]},
    {"id": "school.colors.ocean_blue",
     "any": ["ocean blue", "ocean is blue", "sea blue", "sea is blue", "oceans blue", "ocean look blue", "sea look blue",
             "color of the ocean", "colour of the ocean", "color of the sea", "colour of the sea", "water blue",
             "water look blue", "ocean so blue", "sea so blue", "oceans are blue", "lakes blue"],
     "also": [["why", "how come", "what makes", "reason", "what color", "what colour"]],
     "not": ["pool", "swimming pool", "toilet", "dye", "paint", "aquarium", "fish tank"],
     "answers": ["The ocean looks blue mostly because water absorbs red, orange and yellow light and lets blue light "
                 "travel deeper and scatter back to our eyes. Reflections of the sky add to it, which is why the sea looks "
                 "gray on cloudy days, while tiny plants and mud can tint coastal water green or brown."]},
    {"id": "school.colors.appetite",
     "any": ["colors make you hungry", "colors make people hungry", "colours make you hungry", "color makes you hungry",
             "colors increase appetite", "colors suppress appetite", "colors and appetite", "color and appetite",
             "colors affect appetite", "color affects appetite", "colors stimulate appetite", "make you hungry color",
             "colour makes you hungry", "color make you hungry", "colors make us hungry"],
     "answers": ["Red, orange and yellow are often said to boost appetite, because they feel warm and energetic and match "
                 "ripe, ready-to-eat foods, which is one reason so many fast-food brands use them. Blue is thought to do "
                 "the opposite, since few natural foods are blue. The effect is small, though, and varies from person "
                 "to person."]},
]
