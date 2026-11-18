"""Where to buy or find the things where.py has no row for, asked as a first message or after an
answer about the thing (task #751): small home gym gear, patio furniture, pet gear, brushes of every
kind, seashells and other natural craft materials, cleaning brands, and tutorials or patterns for a
hobby ("Where can I find patterns for beginners?" after knitting).

Answers name the item the user asked about, and the brush and tutorial answers read the earlier
user messages to tell a pet brush from a makeup brush, or knitting patterns from sewing ones.
"""

import re

from .where import NOT_LOCAL, WHERE

# "Where would I get a foam roller?": where.py lists the can/should/do forms only.
WHERE_ANY = WHERE + ["where would i buy", "where would i get", "where would i find", "where could i buy",
                     "where could i get", "where could i find", "where do i find", "where do you buy",
                     "where do you get", "where can you buy", "where can you get", "where can you find",
                     "where does one buy", "where is the best place to buy", "where are good places to buy"]

_PET = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "rabbit",
        "rabbits", "bunny", "guinea pig", "guinea pigs", "hamster", "hamsters"]


def _said(turn, ctx):
    """The message and the earlier user messages, newest first: what the ask is about."""
    return " ".join([turn.text or ""] + [(u or "").lower() for u, _ in reversed((ctx.history or [])[-3:])])


def _plural(item):
    if item.endswith(("ss", "sh", "ch", "x")):
        return item + "es"
    if item.endswith("s"):
        return item
    return item + "s"


def _naming(names, template):
    """An answer that names the item asked about: the first of `names` found in the message."""
    rx = re.compile(r"\b(" + "|".join(sorted((re.escape(n) for n in names), key=len, reverse=True)) + r")\b")

    def answer(turn, ctx):
        m = rx.search(turn.text or "") or rx.search(_said(turn, ctx))
        return template.format(item=_plural(m.group(1)) if m else names[0])
    return answer


def _row(id_, things, answer, also=(), extra_not=()):
    # The id names the item's own area ("fitness.where.gym_gear"), so the follow-up layer takes it after
    # an answer from that area (memory/followup.py).
    groups = [things] + [list(g) for g in also]
    return {"id": id_, "any": WHERE_ANY, "also": groups,
            "not": NOT_LOCAL + list(extra_not), "weight": 0.15, "answers": [answer], "ask": ""}


_GYM = ["foam roller", "yoga mat", "exercise mat", "workout mat", "resistance band", "resistance bands",
        "dumbbell", "dumbbells", "kettlebell", "kettlebells", "jump rope", "skipping rope", "massage gun",
        "exercise ball", "stability ball", "balance ball", "pull up bar", "chin up bar", "ankle weights",
        "yoga block", "yoga blocks", "yoga strap", "free weights", "weight bench", "medicine ball", "ab roller",
        "ab wheel", "foam rollers", "yoga mats", "massage ball", "lacrosse ball", "weight plates"]

_PATIO = ["outdoor furniture", "patio furniture", "garden furniture", "wicker furniture", "rattan furniture",
          "patio set", "patio sets", "patio chairs", "patio table", "deck furniture", "porch furniture",
          "lawn chairs", "adirondack chairs", "outdoor cushions", "patio umbrella", "outdoor rug", "hammock",
          "outdoor sofa", "outdoor sectional", "bistro set", "wicker chairs", "outdoor chairs", "outdoor table"]

_PET_ONLY = ["leash", "leashes", "harness", "harnesses", "litter box", "litter boxes", "scratching post",
             "scratching posts", "nail clippers", "nail trimmer", "deshedding tool", "furminator", "slicker brush",
             "flea comb", "poop bags", "puppy pads", "pee pads", "puzzle feeder", "chew toys", "dog shampoo",
             "pet gate", "dog gate", "pet carrier", "dog crate", "cat carrier", "dog harness", "dog leash"]

_PET_IF = ["crate", "crates", "carrier", "carriers", "collar", "collars", "food bowl", "bowls", "water fountain",
           "shampoo", "toys", "bed", "gate", "treats"]

_PET_GEAR = ("Petco and PetSmart stock {item} you can see in person (and staff can help with sizing), Chewy and "
             "Amazon have the widest choice delivered, and Walmart and Target carry cheaper basics. Check the size "
             "or weight range on the label so it fits your pet.")


def _brush(turn, ctx):
    said = _said(turn, ctx)
    if re.search(r"\b(?:dog|dogs|puppy|puppies|cat|cats|kitten|kittens|pet|pets|fur|coat|shed\w*|groom\w*|"
                 r"rabbit|bunny|horse)\b", said):
        return ("Petco and PetSmart carry grooming brushes you can feel in person, and Chewy and Amazon have the "
                "biggest range, from slicker brushes to undercoat rakes and FURminator-style deshedding tools. Pick "
                "the brush for the coat: a slicker for long fur, a bristle or rubber brush for short coats.")
    if re.search(r"\b(?:makeup|make up|foundation|blush|eyeshadow|concealer|powder|contour)\b", said):
        return ("Sephora and Ulta have the widest choice of makeup brushes, from Real Techniques and e.l.f. at drugstore "
                "prices to Morphe and Sigma, and Target, Walmart and Amazon carry the budget sets. A few good brushes "
                "beat a big cheap set: foundation, powder, blending and an angled brush cover most looks.")
    if re.search(r"\b(?:paint\w*|watercolou?r\w*|acrylic\w*|oils?|canvas\w*|art|artist)\b", said):
        return ("Michaels and Hobby Lobby carry paint brushes for every medium, Blick Art Materials has the best "
                "artist-grade range, and Amazon sells good beginner sets. Synthetic brushes suit acrylics, soft round "
                "ones watercolor, and stiff bristle brushes oils.")
    if re.search(r"\b(?:hair|hairbrush|curly|detangl\w*|blow ?dry\w*)\b", said):
        return ("Drugstores, Target, Walmart, Ulta and Sephora all sell hairbrushes: a wide-tooth comb or detangling "
                "brush like the Wet Brush for wet or curly hair, a paddle brush for long straight hair, and a round "
                "brush for blow-drying volume.")
    return ("It depends on the brush: Petco, PetSmart or Chewy for pet grooming brushes, Sephora or Ulta for makeup "
            "brushes, Michaels or Blick for paint brushes, and any drugstore, Target or Amazon for hairbrushes.")


def _shells(turn, ctx):
    if re.search(r"\b(?:sea ?shells?|shells|sand dollars?|starfish)\b", _said(turn, ctx)):
        return ("Craft stores like Michaels and Hobby Lobby sell bags of seashells, and Etsy and Amazon have bulk "
                "mixes by size and type. You can also collect your own on a beach where it's allowed; leave any "
                "with a live animal inside, and soak finds in diluted bleach to clean them.")
    return ("Michaels and Hobby Lobby sell pine cones, dried flowers and driftwood for crafts, and Etsy and Amazon "
            "have them in bulk. Or gather your own on a walk, then bake pine cones at about 200 F (93 C) for half an "
            "hour to dry them and kill any bugs.")


_CLEANERS = ["seventh generation", "mrs meyer", "mrs meyers", "mrs meyer's", "meyers", "meyer's", "ecover", "branch basics", "blueland",
             "dr bronner", "dr bronners", "honest company", "method brand", "method soap", "method cleaner",
             "method products", "grove collaborative", "puracy", "attitude brand", "biokleen"]


# ---- tutorials and patterns for a hobby
_FIND = WHERE_ANY + ["where to find", "where can i learn", "where do i learn", "where should i learn", "any good websites",
                     "any websites", "good websites", "best websites", "good sites", "best sites", "any good resources",
                     "good resources", "best resources", "any resources", "where can i see", "where can i watch",
                     "where can i look", "where do i look", "where should i look", "where is a good place",
                     "where are some good"]

_TUTORIALS = ["tutorial", "tutorials", "pattern", "patterns", "inspiration", "project ideas", "ideas for projects",
              "how to videos", "video tutorials", "step by step guides", "free patterns", "beginner projects",
              "plans for"]

# The craft must be named, in the message or an earlier one: "tutorials" alone could be for Excel.
_CRAFTS = ["knit", "knitting", "crochet*", "yarn", "amigurumi", "sew", "sewing", "quilt*", "embroider*",
           "cross stitch*", "needlepoint", "woodwork*", "carpentry", "wood carving", "whittl*", "draw", "drawing",
           "sketch*", "painting", "paint", "watercolor*", "watercolour*", "acrylic*", "origami", "upcycl*",
           "repurpos*", "diy", "craft", "crafts", "crafting", "scrapbook*", "candle making", "jewelry making",
           "beading", "macrame", "pottery", "ceramics", "calligraphy", "hand lettering", "felting", "soap making",
           "card making", "papercraft*", "weaving", "furniture flip*", "refinish*"]

_HOBBIES = [
    (r"\b(?:knit\w*|crochet\w*|yarn|amigurumi)\b",
     "Ravelry is the place for knitting and crochet patterns: filter by free and by difficulty and thousands of "
     "beginner patterns come up. YouTube channels like VeryPink Knits and Bella Coco show each stitch slowly, and "
     "yarn brands like Lion Brand post free patterns too."),
    (r"\b(?:sew\w*|quilt\w*|embroider\w*|cross stitch\w*)\b",
     "Simplicity, McCall's and Butterick sell paper sewing patterns at fabric and craft stores, Mood Fabrics and "
     "many indie designers post free ones online, and YouTube has step-by-step videos for every beginner project. "
     "For quilting, Missouri Star Quilt Company's tutorials are a favorite."),
    (r"\b(?:woodwork\w*|carpentry|wood ?carv\w*|whittl\w*|build furniture)\b",
     "For woodworking, Steve Ramsey's Woodworking for Mere Mortals on YouTube is made for beginners, Ana White's "
     "site has hundreds of free furniture plans, and Instructables has step-by-step builds. Makerspaces and Home "
     "Depot workshops let you learn the tools hands-on."),
    (r"\b(?:draw\w*|sketch\w*|paint\w*|watercolou?r\w*|acrylic\w*|illustrat\w*)\b",
     "YouTube is full of free beginner lessons: Proko for drawing, The Mind of Watercolor for watercolor, and Bob "
     "Ross episodes for oil painting. Domestika and Skillshare have cheap structured courses, Pinterest is great "
     "for inspiration, and art stores and libraries often run classes."),
    (r"\b(?:origami|paper fold\w*|paper crafts?)\b",
     "Jo Nakashima's YouTube channel walks you through each fold, and Origami Resource Center and "
     "origami-instructions.com have free diagrams sorted by difficulty. Start with a crane, a jumping frog or a "
     "simple box."),
    (r"\b(?:upcycl\w*|repurpos\w*|diy|furniture flip\w*|refinish\w*|crafts?|crafting|scrapbook\w*|candle making|"
     r"jewelry making|beading|macrame)\b",
     "Pinterest is the best place to browse ideas, YouTube has step-by-step videos for furniture flips and craft "
     "projects, and Instructables has thousands of free projects with photos for every step. Craft blogs and "
     "Reddit communities like r/upcycling are full of before-and-after inspiration."),
]

_HOBBY_RX = [(re.compile(rx), text) for rx, text in _HOBBIES]

_ANY_HOBBY = ("YouTube has free step-by-step tutorials for almost any hobby, Pinterest is the best place for project "
              "ideas and free patterns, and Instructables covers DIY builds. For a structured course, try Skillshare "
              "or Domestika, and check your library for books and free classes.")


def _tutorials(turn, ctx):
    # The message first ("tutorials for woodworking"), then the earlier user messages, newest first.
    for text in [turn.text or ""] + [(u or "").lower() for u, _ in reversed((ctx.history or [])[-3:])]:
        for rx, answer in _HOBBY_RX:
            if rx.search(text):
                return answer
    return _ANY_HOBBY


# Patterns and plans that are not a craft's, and painting that is decorating.
_NOT_TUTORIAL = ["weather", "sleep pattern", "sleep patterns", "sleeping pattern", "sleeping patterns", "migration",
                 "math", "maths", "number pattern", "number patterns", "traffic", "behavior", "behaviour", "speech",
                 "spending", "breathing", "climate", "lesson plan", "lesson plans", "meal plan", "meal plans",
                 "workout", "recipe", "recipes", "makeup", "hair", "nails", "floor plan", "floor plans",
                 "business plan", "wedding", "outfit", "outfits", "wall", "walls", "house", "ceiling", "fence",
                 "deck", "cabinets", "car", "nursery", "bedroom", "living room", "kitchen", "bathroom", "excel",
                 "photoshop", "software", "coding", "programming", "website"]


ENTRIES = [
    _row("fitness.where.gym_gear", _GYM,
         _naming(_GYM, "Sporting goods stores like Dick's, Academy and Decathlon carry {item}, and Target, Walmart and "
                       "Amazon have inexpensive basic ones. Shopping in store lets you check the feel and weight "
                       "first, and Facebook Marketplace is full of barely used home gym gear.")),
    _row("home.where.patio_furniture", _PATIO,
         "For outdoor furniture, Home Depot, Lowe's, Walmart and Costco cover the budget end, IKEA, Target and "
         "Wayfair have stylish sets, and Frontgate, Pottery Barn or West Elm sell sturdier all-weather pieces. "
         "End-of-season sales in late summer and fall bring the best prices."),
    _row("pets.where.gear", _PET_ONLY, _naming(_PET_ONLY, _PET_GEAR)),
    _row("pets.where.gear_ambiguous", _PET_IF, _naming(_PET_IF, _PET_GEAR), also=[_PET],
         extra_not=["baby", "toddler", "kids", "children", "christmas", "tree", "makeup", "hair", "shoe", "shoes"]),
    _row("shopping.where_more.brushes", ["brush", "brushes", "hairbrush", "hairbrushes"], _brush,
         extra_not=["toothbrush", "toothbrushes", "tooth brush", "electric toothbrush", "paint roller", "grill",
                    "toilet", "bottle", "dish", "scrub", "wire", "chimney", "pastry", "basting"]),
    _row("hobbies.where.natural_crafts", ["seashells", "sea shells", "seashell", "sand dollars", "starfish", "pine cones",
                            "pinecones", "driftwood", "dried flowers"], _shells),
    _row("home.where.cleaning_brands", _CLEANERS,
         "Seventh Generation, Method and Mrs. Meyer's are sold at most grocery stores and at Target, Walmart, "
         "Costco and drugstores, and Amazon and Grove Collaborative deliver them. Blueland and Branch Basics sell "
         "mostly through their own websites, often as refills."),
    {"id": "hobbies.where.tutorials",
     "any": _TUTORIALS,
     "also": [_FIND, _CRAFTS],
     "not": _NOT_TUTORIAL,
     "weight": 0.15,
     "answers": [_tutorials],
     "ask": ""},
]
