"""Hats and bags beyond buying them: finding your size when every hat feels tight, storing or packing a
hat so it keeps its shape, reshaping a crushed or dented one, and storing handbags. A fedora here is the
hat, not the Linux one: every entry needs a hat or bag word, and the size entry keeps "headache" (a tight
hat) that the older fashion.aspect.hat_size entry rules out.
"""

from ._shared import has_phrase

HATS = ["hat", "hats", "hat's", "fedora", "fedoras", "cap", "caps", "beanie", "beanies", "beret", "berets",
        "panama", "panamas", "trilby", "trilbies", "bucket hat", "bucket hats", "baseball cap", "baseball caps",
        "cowboy hat", "cowboy hats", "sun hat", "sun hats", "straw hat", "straw hats", "boater", "felt hat",
        "felt hats", "wide brim", "wide brimmed", "brim", "snapback", "snapbacks", "flat cap", "newsboy",
        "bowler", "stetson", "stetsons", "porkpie"]
NOT_HAT = ["baby*", "newborn*", "infant*", "toddler*", "child*", "kid*", "son", "son's", "daughter*", "helmet*",
           "dog*", "cat", "cats", "linux", "install*", "ubuntu", "knee cap*", "kneecap*", "ice cap*", "bottle cap*",
           "cap and gown", "salary cap", "market cap", "caps lock", "hard hat*", "lens cap*", "tooth", "teeth",
           "dental", "tire*", "tyre*", "valve*", "pen", "pens", "graduation"]

_SIZE = ("Wrap a soft tape measure around your head where the hat sits, about a finger's width above your "
         "eyebrows and ears, snug but not tight; that number in centimeters is your hat size. Roughly, 55 to 56 cm "
         "is a small, 57 cm a medium (US 7 1/8), 58 to 59 cm a large and 60 cm or more an XL. Between sizes, go up "
         "and add foam sizing tape behind the sweatband, and a felt hat that's only a little tight can be eased "
         "with steam and a hat stretcher.")

_STORE = ("Rest it upside down on its crown, or on a hat stand or head form, never flat on the brim, which makes "
          "the brim warp. Stuff the crown with acid-free tissue, keep it in a hat box or on a shelf away from heat, "
          "sun and damp, and pick it up by the brim rather than pinching the crown, which cracks felt and straw "
          "over time.")
_PACK = ("Stuff the crown with socks or soft clothes, set the hat crown-down in the middle of your suitcase and "
         "pack clothes snugly around the brim so nothing presses on it, or simply wear it on the plane. A hat box "
         "or a hard hat case is worth it for a good felt or straw hat.")


def _store(turn, ctx):
    if has_phrase(turn, ["pack", "packing", "suitcase", "luggage", "carry on", "travel", "traveling", "travelling",
                         "trip", "flight", "fly", "flying", "plane"]):
        return _PACK
    return _STORE


_RESHAPE = ("Hold the dented or bent part over steam from a kettle or a clothes steamer for a few seconds until "
            "it softens, giving felt a little longer and straw only a light pass or a mist of water, then push it "
            "back into shape with your hands. Stuff the crown with tissue or set the hat on a bowl and let it dry "
            "overnight; a hat shop or milliner can reblock one that's badly crushed.")

_BAG_STORE = ("Stuff each bag with acid-free tissue or a small pillow so it holds its shape, fasten the clasps and "
              "store it upright on a shelf in its dust bag or a cotton pillowcase, not plastic, which traps "
              "moisture. Don't hang bags by their handles or straps, which stretches them, don't stack them, and "
              "keep leather out of direct sun.")

BAGS = ["handbag", "handbags", "purse", "purses", "tote", "totes", "tote bag", "tote bags", "clutch", "clutches",
        "crossbody", "crossbody bag", "shoulder bag", "shoulder bags", "leather bag", "leather bags",
        "designer bag", "designer bags", "my bags", "these bags", "satchel", "satchels", "hobo bag", "bucket bag",
        "bag collection"]

ENTRIES = [
    {"id": "fashion.hat.size_tight",
     "any": ["too small", "too tight", "too snug", "tight", "tighter", "squeez*", "headache*", "my size",
             "right size", "find my size", "what size", "my hat size", "measure", "measure my head", "sizing",
             "never fit", "does not fit", "do not fit", "fit my head", "big head", "large head", "small head"],
     "also": [HATS],
     "not": NOT_HAT + ["shoe*", "boot*", "jeans", "pants", "ring", "rings", "bra", "bras", "shirt*"],
     "ask": "",
     "answers": [_SIZE]},

    {"id": "fashion.hat.store",
     "any": ["store", "stored", "storing", "storage", "keep its shape", "keeps its shape", "keep their shape",
             "keeps their shape", "hold its shape", "holds its shape", "keep the shape", "hat box", "hat boxes",
             "hat stand", "pack it", "pack them", "pack my hat", "pack a hat", "packing my hat", "packing a hat",
             "travel with a hat", "travel with my hat", "without crushing", "without squashing",
             "without it getting crushed", "in my suitcase", "in a suitcase"],
     "also": [HATS],
     # "What hat should I pack?" picks a hat; this entry is about keeping one in shape.
     "not": NOT_HAT + ["what hat", "which hat", "what kind of hat", "what type of hat", "best hat", "hat to pack",
                       "hats to pack", "what hats", "which hats"],
     "ask": "",
     "answers": [_store]},

    {"id": "fashion.hat.reshape",
     "any": ["squash*", "crush*", "squish*", "dent", "dents", "dented", "bent", "misshapen", "lost its shape",
             "out of shape", "reshap*", "flatten*", "crumpl*", "warp*", "wavy", "floppy", "fix the brim",
             "lost their shape", "bent out of shape"],
     "also": [HATS],
     "not": NOT_HAT,
     "ask": "",
     "answers": [_RESHAPE]},

    {"id": "fashion.bag.store",
     "any": ["store", "stored", "storing", "storage", "keep their shape", "keeps their shape", "keep its shape",
             "keeps its shape", "lose their shape", "losing their shape", "lost their shape", "lose its shape",
             "losing its shape", "lost its shape", "out of shape", "sag*", "slouch*", "collaps*", "closet",
             "shelf", "shelves", "dust bag*"],
     "also": [BAGS],
     "not": ["sleeping bag*", "tea bag*", "plastic bag*", "grocery bag*", "garbage", "trash", "paper bag*",
             "freezer", "ziploc*", "bean bag*", "punching bag*", "golf bag*", "diaper bag*", "luggage",
             "suitcase*", "skin", "eye*", "breast*", "clutch pedal", "clutch plate", "car", "manual"],
     "weight": 0.05,
     "ask": "",
     "answers": [_BAG_STORE]},
]
