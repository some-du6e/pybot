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
                            "%s mean in" % key, "color %s means" % key, "%s signify" % key],
                    "not": _LOOK_NOT + ["rose", "roses", "flower*", "dream*", "aura*", "chakra*", "belt",
                                        "karate", "judo", "taekwondo", "card", "tide", "sky", "moon", "alert",
                                        "zone", "line", "party", "team", "state", "states", "wine"],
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
]
