"""Word lists and helpers shared by the fashion knowledge files (no ENTRIES here, so the
knowledge module skips this file).

WEAR is an `also` group: the message is about clothes or what to wear. Occasion entries
(occasions.py) need it, so "I'm going to a funeral, how do I comfort my friend?" stays out.

DECOR is a `not` list for color and styling asks: "what colors go with navy walls?" is a home
question, not an outfit one.

color_of(turn) finds the color a message is about ("navy blue" -> "navy"), and
garment_color(turn, garments) the color written just before a garment ("a black suit" -> "black").
"""

import re

WEAR = ["wear", "wearing", "wore", "dress", "dressed", "dressing", "dress code", "attire", "outfit", "outfits",
        "clothes", "clothing", "suit", "suits", "tux", "tuxedo", "gown", "heels", "shoes", "jeans", "shorts",
        "sneakers", "jacket", "blazer", "skirt", "what to put on", "look appropriate", "dress up", "dressy",
        "underdressed", "overdressed"]

DECOR = ["wall", "walls", "paint*", "room", "rooms", "living room", "bedroom", "kitchen", "bathroom", "couch",
         "sofa", "furniture", "curtain*", "rug", "rugs", "cabinet*", "decor", "decorat*", "interior*", "house",
         "logo", "website", "web design", "graphic*", "poster*", "flyer*", "painting", "canvas", "cake",
         "frosting", "flowers", "bouquet", "car", "nail polish", "hair color", "hair dye", "dye my hair",
         "lipstick", "eyeshadow", "tile*", "countertop*", "floor*", "wedding colors", "wedding theme",
         "color scheme for my", "party theme"]

# Checked in order, so longer names come before the words inside them.
_COLORS = [
    ("navy", ["navy blue", "navy", "dark blue", "midnight blue"]),
    ("charcoal", ["charcoal gray", "charcoal grey", "charcoal", "dark gray", "dark grey"]),
    ("gray", ["light gray", "light grey", "gray", "grey", "silver"]),
    ("black", ["black"]),
    ("brown", ["dark brown", "brown", "chocolate", "cognac"]),
    ("tan", ["tan", "camel", "beige", "khaki", "khakis", "taupe"]),
    ("white", ["off white", "white", "cream", "ivory"]),
    ("green", ["olive green", "olive", "army green", "sage", "emerald", "forest green", "green", "mint"]),
    ("burgundy", ["burgundy", "maroon", "wine red", "wine colored", "oxblood"]),
    ("red", ["red", "scarlet"]),
    ("pink", ["hot pink", "pink", "blush", "fuchsia"]),
    ("yellow", ["mustard", "yellow"]),
    ("purple", ["purple", "lavender", "lilac", "violet", "plum"]),
    ("orange", ["orange", "rust", "terracotta", "coral", "peach"]),
    ("blue", ["light blue", "sky blue", "baby blue", "royal blue", "cobalt", "blue"]),
]
_NAME = {}
for _canon, _names in _COLORS:
    for _n in _names:
        _NAME[_n] = _canon
_ALTS = "|".join(re.escape(n) for n in sorted(_NAME, key=lambda n: (-len(n), n)))
_ANY_COLOR = re.compile(r"(?:^| )(" + _ALTS + r")(?= |$|\?)")


def color_of(turn):
    """The first color named in the message, as its canonical name, or ""."""
    m = _ANY_COLOR.search(turn.text)
    return _NAME[m.group(1)] if m else ""


def colors_in(turn):
    """Every color named in the message, canonical, in order, without repeats."""
    out = []
    for m in _ANY_COLOR.finditer(turn.text):
        c = _NAME[m.group(1)]
        if c not in out:
            out.append(c)
    return out


_GARMENT_RX = {}


def garment_color(turn, garments):
    """The color written just before one of the garments ("a navy blue suit" -> "navy"), or ""."""
    key = tuple(garments)
    rx = _GARMENT_RX.get(key)
    if rx is None:
        rx = re.compile(r"(?:^| )(" + _ALTS + r")(?: colou?red)? (?:[a-z]+ )?(?:" +
                        "|".join(re.escape(g) for g in garments) + r")(?= |$|\?)")
        _GARMENT_RX[key] = rx
    m = rx.search(turn.text)
    return _NAME[m.group(1)] if m else ""


def has(turn, words):
    """True when any of the single words appears in the message."""
    return bool(turn.wordset & frozenset(words))


def has_phrase(turn, phrases):
    """True when any of the phrases appears as whole words in the message."""
    return any((" " + p + " ") in turn.padded for p in phrases)
