"""Light and color asks the basics miss: how light travels, examples of transparent, translucent and
opaque things, how we see, the Moon's light, white light, when you see a rainbow and its colors,
seeing in the dark, natural vs artificial light, light hitting a mirror or water, opposites on the
color wheel, why an object looks the color it does, mixing all colors and the primaries of light.
sound_light_basics.py has shadows, a bent straw, sunsets, light speed and mirrors; the glossary
defines reflection, refraction, prism, rainbow, lens and the three material words."""

import re

_LOOK_NOT = ["sky", "sea", "ocean", "water", "sunset*", "sunrise", "sun", "moon", "eye", "eyes", "skin", "face",
             "poop", "stool", "urine", "pee", "tongue", "lips", "baby", "blood", "vein", "veins", "hair", "nail*",
             "teeth", "photo*", "picture*", "screen", "tv", "camera", "planet", "mars", "wear", "outfit",
             "paint", "dye", "rash", "bruise*", "mucus", "snot", "phlegm", "throat", "gum", "gums", "cheeks",
             "nose", "wound", "cut", "scar", "pimple*", "mole", "tattoo*", "my"]

# (color, example sentence) for "Why does a red apple look red?"
_LOOKS = [
    ("red", "A ripe tomato soaks up the blue and green parts of sunlight and bounces back mostly red."),
    ("green", "A green shirt's dye absorbs red and blue light and reflects the green."),
    ("blue", "Blue paint or dye absorbs the reds and yellows and sends back mostly blue."),
    ("yellow", "A banana's skin reflects red and green light, which our eyes see together as yellow, and absorbs "
               "the blue."),
    ("orange", "An orange's peel reflects red and yellow light and absorbs the blue and green."),
    ("purple", "A purple flower reflects red and blue light and absorbs most of the green in between."),
    ("white", "White things reflect all the colors equally, which is also why they stay cooler in the sun."),
    ("black", "Black things absorb nearly all the colors, so almost no light comes back, which is also why they "
              "heat up in the sun."),
]

# Opposites on the painter's color wheel.
_OPPOSITE = {"red": "green", "green": "red", "blue": "orange", "orange": "blue", "yellow": "purple",
             "purple": "yellow", "violet": "yellow"}
_COLOR_RX = re.compile(r"\b(" + "|".join(_OPPOSITE) + r")\b")
_PAIRS = ("Opposite colors are called complementary: red and green, blue and orange, yellow and purple. Side by "
          "side they make each other look brighter, and mixed they make a dull brown.")


def _looks():
    out = []
    for color, example in _LOOKS:
        out.append({"id": "school.light.looks_" + color,
                    "any": ["look %s" % color, "looks %s" % color, "appear %s" % color, "appears %s" % color,
                            "seem %s" % color, "seems %s" % color, "%s in color" % color],
                    "also": [["why", "what makes", "how come", "reason"]],
                    "not": _LOOK_NOT + (["leaf", "leaves", "grass", "plant", "plants", "tree", "trees"]
                                        if color == "green" else []),
                    "answers": ["Something looks %s because it reflects %s light into your eyes and absorbs the "
                                "other colors in white light. %s" % (color, color, example)]})
    return out


_DECOR_TIP = (" In a room, let one be the main color and use the other as a small accent, like navy walls with "
              "orange or copper cushions.")


def _opposite(turn, ctx):
    """Lead with the asked color's partner. The color is read from the text, because the senses view
    blanks the word after "the opposite of" (a word question), so a trigger can't name it."""
    words = set(turn.text.split())
    tip = _DECOR_TIP if not words.isdisjoint(("paint", "painting", "room", "bedroom", "decorating", "walls")) else ""
    m = _COLOR_RX.search(turn.text)
    if not m:
        return ("Complementary colors are the pairs that face each other across the color wheel: red and green, "
                "blue and orange, yellow and purple. Side by side they make each other look brighter and bolder, "
                "and mixed together they make a dull brown." + tip)
    color = m.group(1)
    return "The opposite of %s on the color wheel is %s. %s%s" % (color, _OPPOSITE[color], _PAIRS, tip)


ENTRIES = _looks() + [
    {"id": "school.colors.opposite_on_wheel",
     "any": ["opposite of", "opposite to", "opposite color", "opposite colour", "opposite colors", "opposite colours",
             "is opposite", "opposite each other", "across from", "complement of", "complement to", "complementary color",
             "complementary colour", "complementary colors", "complementary colours"],
     "also": [["color wheel", "colour wheel", "color", "colour", "colors", "colours"]],
     "not": ["wear", "outfit", "clothes", "shirt", "dress", "pants", "jeans", "shoes", "tie", "suit", "hair",
             "go with", "goes with", "match", "matches", "eyes", "makeup", "sofa", "couch", "rug"],
     "weight": 0.1,
     "answers": [_opposite]},
    {"id": "school.light.what_called",
     "any": ["frosted glass", "frosted window", "frosted windows", "frosted bathroom", "wax paper", "tissue paper",
             "lets light in but", "lets light through but", "let light in but", "let light through but",
             "lets some light", "let some light", "some light through"],
     "also": [["called", "word for", "name for", "kind of material", "type of material", "what is it",
               "what do you call", "why", "how come", "what makes"],
              ["light", "see through", "see-through", "transparent", "translucent", "opaque", "blurry", "blur"]],
     "not": ["clean*", "replace", "install*", "privacy film", "buy", "cost"],
     "answers": ["It's called translucent. The rough surface of frosted glass bends light every which way as it "
                 "passes, so the room still gets daylight but anything behind it is just a blur. Clear glass is "
                 "transparent, and a wooden door, which blocks light completely, is opaque."]},
    {"id": "school.light.sky_blue",
     "any": ["sky blue", "sky is blue", "sky look blue", "sky looks blue", "sky so blue", "sky appear blue",
             "sky appears blue", "sky turn blue", "sky blue during the day", "blue color of the sky",
             "blue colour of the sky", "sky blue in the day"],
     "also": [["why", "how come", "what makes", "explain", "reason", "simple", "cause", "causes"]],
     "not": ["paint", "wall", "walls", "room", "dress", "shirt", "car", "eyes", "song", "hex", "rgb", "mars",
             "sunset*", "sunrise*", "night", "red", "orange", "pink", "gray", "grey", "cloudy", "storm", "dye",
             "nail*", "outfit", "wear"],
     "answers": ["Sunlight looks white but is really a mix of all the colors. As it passes through the air, the tiny "
                 "gas molecules bounce blue light around far more than red or yellow, so blue light comes at us "
                 "from every direction and the whole sky looks blue. At sunset the light crosses so much air that "
                 "most of the blue is scattered away, leaving reds and oranges."]},
    {"id": "school.light.mars_sky",
     "any": ["sky on mars", "mars sky", "martian sky", "sky of mars", "sky color on mars", "sky colour on mars",
             "sky look like on mars", "sunset on mars", "sunsets on mars", "mars sunset", "mars sunsets"],
     "answers": ["On Mars the daytime sky is a hazy butterscotch or pinkish tan, because fine reddish dust floating "
                 "in its thin air scatters the sunlight. Sunsets there are the opposite of ours: the sky around the "
                 "setting Sun glows blue."]},
    {"id": "school.light.shadow_length",
     "any": ["shadow", "shadows"],
     "also": [["long", "longer", "longest", "short", "shorter", "shortest", "tiny", "small", "smaller", "big",
               "bigger", "size", "length", "grow", "grows", "shrink", "shrinks", "stretch*"],
              ["why", "how come", "what makes", "explain", "change", "changes"]],
     "not": ["eye*", "dark circles", "makeup", "eyeshadow", "puppet*", "game", "movie", "film", "anime", "boxing",
             "job shadow*", "shadowing", "shadow work", "shadow ban*", "x ray", "lung", "doctor"],
     "weight": 0.05,
     "answers": ["It's all about how high the Sun is. Around midday the Sun is high, almost straight above you, so "
                 "its light comes down steeply and your shadow is short. In the morning and evening the Sun is low, "
                 "its light hits you from the side at a slant, and your shadow stretches out long."]},
    {"id": "school.light.how_travels",
     "any": ["light travel", "light travels", "light move", "light moves", "light waves travel", "light get from",
             "light reach us", "light reach earth", "light get to earth", "light spread", "light spreads",
             "light waves move", "how light travels"],
     "also": [["how", "what", "explain", "describe", "in what"]],
     "not": ["fast", "faster", "fastest", "speed", "quick", "quickly", "how long", "far", "per second", "year",
             "years", "mph", "sound"],
     "answers": ["Light travels in straight lines, as waves, and it doesn't need anything to travel through, so it "
                 "can cross empty space from the Sun to Earth. It's the fastest thing there is, about 300,000 "
                 "kilometers per second, and it only changes direction when it reflects off something or bends "
                 "passing into glass or water."]},
    {"id": "school.light.transparent_examples",
     "any": ["transparent"],
     "also": [["example", "examples", "some", "list", "name", "things", "objects", "materials", "items"]],
     "not": ["difference", "compare", "versus", "vs", "translucent", "opaque", "government", "honest*",
             "transparency", "boss", "company", "pricing", "relationship"],
     "answers": ["Transparent materials let almost all light through, so you can see clearly through them: clear "
                 "glass, clean water, air, plastic wrap, a clear plastic bottle and the lenses in glasses."]},
    {"id": "school.light.translucent_examples",
     "any": ["translucent"],
     "also": [["example", "examples", "some", "list", "name", "things", "objects", "materials", "items"]],
     "not": ["difference", "compare", "versus", "vs", "transparent", "opaque", "skin"],
     "answers": ["Translucent materials let some light through but scatter it, so things behind them look blurry: "
                 "frosted glass, wax paper, tissue paper, thin curtains, a lampshade, a plastic milk jug and a "
                 "leaf held up to the sun."]},
    {"id": "school.light.opaque_examples",
     "any": ["opaque"],
     "also": [["example", "examples", "some", "list", "name", "things", "objects", "materials", "items"]],
     "not": ["difference", "compare", "versus", "vs", "transparent", "translucent", "tights", "stockings",
             "leggings", "paint"],
     "answers": ["Opaque materials block light completely, so you can't see through them and they cast dark "
                 "shadows: wood, metal, stone, brick, cardboard, thick fabric, a book and your own body."]},
    {"id": "school.light.how_we_see",
     "any": ["how do we see", "how do our eyes see", "how do eyes see", "how do we see things", "how can we see",
             "why can we see", "how does seeing work", "how do you see things", "how do humans see",
             "how do people see", "how does sight work", "how does vision work", "how do we see objects"],
     "not": ["color", "colors", "colour", "colours", "dark", "night", "glasses", "far", "underwater", "dog", "dogs",
             "cat", "cats", "animal*", "3d", "stars", "moon", "sky", "doctor", "blind*"],
     "answers": ["We see things when light bounces off them and enters our eyes. The lens at the front of the eye "
                 "focuses that light onto the retina at the back, where millions of light-sensitive cells turn it "
                 "into signals that the optic nerve carries to the brain, which builds the picture."]},
    {"id": "school.light.moon_reflects",
     "any": ["moon a source of light", "moon a light source", "moon make its own light", "moon give off light",
             "moon produce light", "moon have its own light", "moon makes its own light", "moon gives off light",
             "moon produces light", "moon shine", "moon shines", "moon glow", "moon glows", "moonlight come from",
             "moonlight comes from", "moon so bright", "moon light up", "moon create light", "moon emit light"],
     "not": ["tonight", "phase*", "full moon tonight", "werewolf", "song", "movie", "dog", "dogs", "sleep"],
     "answers": ["No, the Moon doesn't make its own light. It shines because its gray, rocky surface reflects "
                 "sunlight, like a dim mirror, and the part of it the Sun is lighting changes as it orbits us, "
                 "which gives us the Moon's phases."]},
    {"id": "school.light.white_light",
     "any": ["white light", "sunlight made of", "light made of", "colors in sunlight", "colours in sunlight",
             "colors in white light", "colours in white light", "is sunlight white", "split light",
             "splits light", "split white light", "splits white light", "split sunlight", "splits sunlight",
             "separate light into", "separates light into", "break light into", "breaks light into"],
     "not": ["bulb*", "led", "lamp*", "photo*", "camera", "sleep", "screen*", "room", "paint", "warm white",
             "daylight bulb*", "teeth", "flash*", "phone"],
     "answers": ["White light, like sunlight, is a mix of all the colors of the rainbow: red, orange, yellow, "
                 "green, blue, indigo and violet. A prism or raindrops bend each color by a slightly different "
                 "amount and spread them out into a rainbow, as Isaac Newton showed in the 1660s."]},
    {"id": "school.light.rainbow_when",
     "any": ["see a rainbow", "see rainbows", "rainbow appear", "rainbows appear", "rainbow appears",
             "get a rainbow", "find a rainbow", "rainbow show up", "rainbows show up", "spot a rainbow",
             "rainbow form", "rainbows form", "rainbow happen", "rainbows happen", "chance of a rainbow"],
     "also": [["when", "where", "what time", "how can", "what conditions", "which direction", "best time",
               "how do i", "how do you", "what weather"]],
     "not": ["flag", "pride", "cake", "trout", "bridge", "road", "loom", "song", "diet", "baby", "unicorn",
             "glasses", "double rainbow"],
     "answers": ["You see a rainbow when the Sun is behind you and rain or mist is in front of you, often just "
                 "after a shower when the sun comes out. It works best when the Sun is low, in the morning or late "
                 "afternoon, and you can make your own with a garden hose on a sunny day."]},
    {"id": "school.light.rainbow_colors",
     "any": ["colors in a rainbow", "colours in a rainbow", "colors of the rainbow", "colours of the rainbow",
             "colors are in a rainbow", "colours are in a rainbow", "colors does a rainbow have",
             "colours does a rainbow have", "colors in the rainbow", "colours in the rainbow", "colors of a rainbow",
             "colours of a rainbow", "colors are in the rainbow", "colours are in the rainbow", "rainbow colors",
             "rainbow colours", "order of the rainbow", "rainbow order", "order of colors in a rainbow",
             "colors does the rainbow have", "colours does the rainbow have"],
     "not": ["flag", "pride", "cake", "paint my", "outfit", "wear", "hair", "dress", "party", "decor*", "room",
             "bracelet", "song", "loom", "clothes", "shirt"],
     "answers": ["A rainbow has seven colors, in this order from the outside in: red, orange, yellow, green, blue, "
                 "indigo and violet. The name ROYGBIV is an easy way to remember them, though really the colors "
                 "blend smoothly into each other."]},
    {"id": "school.light.dark_vision",
     "any": ["see in the dark", "see in darkness", "see in total darkness", "see when it is dark", "see at night",
             "see when the lights are off", "see without light", "see in pitch black", "see in complete darkness"],
     "also": [["why", "how come", "can we", "can people", "can humans", "can you", "reason", "can not", "cannot",
               "unable"]],
     "not": ["cat", "cats", "dog", "dogs", "owl*", "bat", "bats", "animal*", "carrot*", "glasses", "goggles",
             "camera", "driving", "drive", "vitamin", "doctor", "night vision", "blind*", "fish", "snake*",
             "mosquito*", "insect*", "bug*", "spider*", "deer", "rabbit*", "mice", "mouse", "rat", "rats"],
     "answers": ["We can't see in total darkness because seeing works by light bouncing off things into our eyes, "
                 "and with no light there's nothing to bounce. In dim light our pupils widen and the eye's rod "
                 "cells take over, which is why we see shapes but hardly any color at night."]},
    {"id": "school.light.natural_artificial",
     "any": ["natural and artificial light", "natural light and artificial light", "artificial and natural light",
             "artificial light and natural light", "natural vs artificial light", "natural versus artificial light",
             "natural light vs artificial light", "natural and artificial light sources",
             "natural and artificial sources of light", "natural light sources", "artificial light sources",
             "natural sources of light", "artificial sources of light", "natural and man made light"],
     "not": ["plant*", "photo*", "camera", "sleep", "baby", "room", "office", "eyes", "vitamin d", "skin"],
     "answers": ["Natural light comes from things that make light on their own in nature, like the Sun, other stars, "
                 "lightning, fire and fireflies. Artificial light is made by people, like light bulbs, candles, "
                 "flashlights and screens. The Sun is by far the brightest source we have."]},
    {"id": "school.light.mirror_reflection",
     "any": ["light hits", "light hit", "light strikes", "light shines on", "light bounces", "light bounce",
             "light bouncing", "light reflects", "light reflect", "light is reflected"],
     "also": [["mirror", "mirrors", "shiny", "smooth surface", "smooth surfaces", "polished"]],
     "not": ["water", "glass", "lens", "window", "prism", "sound", "car", "driving", "photo*", "camera"],
     "answers": ["When light hits a mirror, it bounces off at the same angle it came in, which is called "
                 "reflection. A mirror is so smooth and shiny that the light bounces back in an orderly way and "
                 "makes a clear image, while rough surfaces like paper scatter light in all directions."]},
    {"id": "school.light.hits_object",
     "any": ["light hits", "light hit", "light strikes", "light shines on", "light falls on", "light meets"],
     "also": [["object", "objects", "something", "things", "surface", "surfaces", "material", "materials", "wall",
               "walls", "black", "white", "paper", "wood"]],
     "not": ["mirror", "mirrors", "shiny", "water", "glass", "lens", "window", "prism", "sound", "car", "driving",
             "photo*", "camera", "eye", "eyes", "plant", "plants", "leaf", "leaves", "solar panel*"],
     "answers": ["When light hits an object it can bounce off (reflection), pass through (transmission) or be soaked "
                 "up (absorption), and most things do a mix. Mirrors and white surfaces reflect most of it, clear "
                 "glass lets most through, and black things absorb most of it and warm up."]},
    {"id": "school.light.into_water_glass",
     "any": ["light hits water", "light enters water", "light goes into water", "light passes into water",
             "light goes through water", "light passes through water", "light travels through water",
             "light hits glass", "light goes through glass", "light passes through glass", "light enters glass",
             "light travels through glass", "light passes through a lens", "light goes through a lens",
             "light hits a window", "light goes from air to water", "light moves from air into water"],
     "not": ["fish tank", "aquarium", "pool light*", "photo*", "camera"],
     "answers": ["When light passes from air into water or glass it slows down and bends, which is called "
                 "refraction, and a little bounces off the surface too. That bending is why a straw looks broken "
                 "in a glass of water, why pools look shallower than they are, and how the lenses in glasses "
                 "focus light."]},
    {"id": "school.colors.mix_all",
     "any": ["mix all the colors", "mix all colors", "mixing all the colors", "mix all the colours",
             "mix all colours", "mixing all colors", "mixing all colours", "all the colors mixed", "all colors mixed",
             "all the colours mixed", "combine all the colors", "combine all colors", "combine all the colours",
             "all colors together", "all the colors together", "all the colours together", "every color mixed",
             "mix every color", "mix every colour", "all colors combined", "all the colors combined"],
     "not": ["hair", "dye", "laundry", "wash*", "clothes"],
     "answers": ["It depends what you're mixing. Mix all the colors of light and you get white, which is what "
                 "sunlight is. Mix all the colors of paint and you get a muddy dark brown or nearly black, "
                 "because each paint absorbs more of the light."]},
    {"id": "school.colors.primaries_light",
     "any": ["primary colors of light", "primary colours of light", "light primary colors", "light primary colours",
             "primary colors for light", "primary colours for light", "primary colors of a screen",
             "primary colors on a screen", "primary colors of a tv", "primary light colors",
             "additive primary colors", "additive primaries", "primary colors in light", "primary colours in light"],
     "answers": ["The primary colors of light are red, green and blue, the RGB of every TV and phone screen. Red and "
                 "green light make yellow, green and blue make cyan, red and blue make magenta, and all three "
                 "together make white."]},
]
