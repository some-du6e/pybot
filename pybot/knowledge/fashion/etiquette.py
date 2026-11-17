"""Style rules and clothing etiquette, each with a direct answer first: sneakers with a suit, hats
and sunglasses indoors, matching shoes and bags, men in pink or purple, tucking shirts in, rolling
sleeves and showing shirt cuffs.
"""

from ._shared import has, has_phrase

MEN = ["men", "man", "mens", "men's", "guy", "guys", "male", "boys", "husband", "boyfriend", "masculine", "manly"]


def _tuck(turn, ctx):
    if has_phrase(turn, ["french tuck", "half tuck", "front tuck"]):
        return ("For a French tuck, tuck just the front of your shirt or sweater into your waistband, a little off "
                "center, and leave the back and sides loose. It shows off a belt or high-waisted trousers and keeps a "
                "relaxed shape. What are you wearing it with?")
    if has(turn, ["stay", "stays", "staying", "keep", "untucked", "coming"]) or has_phrase(turn, ["how do i tuck",
                                                                                                 "how to tuck"]):
        return ("Use the military tuck: put the shirt on and tuck it in, then pinch the extra fabric at each side seam, "
                "fold it back flat toward your back and hold it while you fasten your trousers. A belt at the right "
                "notch, a shirt with long tails, or shirt stays clipped to your socks keep it in place all day. Do you wear "
                "a belt with it?")
    return ("Tuck in shirts with long, curved tails, like dress shirts and most button-downs, and anything you wear "
            "with a suit, a blazer or tailored trousers. Polos, tees and shirts with a short, straight hem can stay "
            "untucked if they end around the middle of your fly; longer than that, tuck them in. Is it a dress shirt "
            "or a casual one?")


ENTRIES = [
    {"id": "fashion.etiquette.sneakers_with_suit",
     "any": ["sneakers", "trainers", "tennis shoes", "white sneakers", "sneakers with a suit", "sneakers with suits",
             "trainers with a suit", "sneakers and a suit", "suit with sneakers", "suit and sneakers",
             "sneakers with my suit", "suits with sneakers"],
     "also": [["suit", "suits", "blazer", "sport coat", "tailoring", "tux", "tuxedo"]],
     "not": ["wedding", "interview*", "funeral", "clean*", "wash*", "brand*", "running", "gym"],
     "weight": 0.2,
     "answers": ["Yes, clean, minimal leather sneakers in white or black can look sharp with a slim, casual suit in "
                 "cotton, linen or a light wool, for smart casual events, creative offices or a relaxed party. Skip "
                 "them for business, formal or black tie events, and wear no-show socks with a slightly cropped "
                 "trouser. What color is the suit?"]},

    {"id": "fashion.etiquette.hat_indoors",
     "any": ["hat", "hats", "cap", "caps", "beanie*", "baseball cap*"],
     "also": [["indoors", "inside", "at the table", "at dinner", "in a restaurant", "in church", "in class",
                     "in the house", "in someone's house", "in a building", "in the office", "at work", "in a store",
                     "in school", "keep it on", "keep them on", "keep on", "take off", "taking off"]],
     "not": ["hard hat*", "bottle cap*", "hat trick", "chef*", "hair*", "lens cap*", "ice cap*", "knee cap*",
             "gas cap*", "salary cap*", "graduation", "cap and gown"],
     "answers": ["Traditional etiquette says men take hats off indoors, especially at the table, in someone's home, at "
                 "places of worship (unless heads are covered there) and during a national anthem. Today casual caps "
                 "are common in shops and offices, but take yours off at meals, formal events, funerals and "
                 "interviews."]},

    {"id": "fashion.etiquette.sunglasses_indoors",
     "any": ["sunglasses", "sunglass", "shades"],
     "also": [["indoors", "inside", "at the table", "at dinner", "in a restaurant", "in church", "in class",
                     "in the house", "in someone's house", "in a building", "in the office", "at work", "in a store",
                     "in school", "keep it on", "keep them on", "keep on", "take off", "taking off"] + ["at night", "keep sunglasses on", "wear sunglasses inside"]],
     "not": ["buy", "brand*", "popular", "best", "polarized", "uv", "case", "clean*", "scratch*", "prescription",
             "lamp*", "window*", "curtain*", "paint*", "color*", "drive", "driving", "car", "cycling", "biking"],
     "answers": ["Generally yes, it's seen as rude unless you have a reason like light sensitivity or a migraine, "
                 "because it hides your eyes and can seem unfriendly. Take them off when you go inside, especially "
                 "when you talk to someone, and hook them on your shirt or put them in a case."]},

    {"id": "fashion.etiquette.shoes_match_bag",
     "any": ["match", "matching", "matches", "matched", "coordinate", "same color"],
     "also": [["shoes", "heels", "sneakers", "boots", "flats", "pumps", "sandals"],
              ["bag", "bags", "purse", "purses", "handbag", "handbags", "clutch", "tote"]],
     "not": ["belt", "belts", "suitcase", "luggage", "gym bag", "trash bag*", "paper bag*", "shoe bag*"],
     "answers": ["They don't need to match anymore: an exact match can look dated or too formal. Coordinate instead, "
                 "keeping them in the same color family or level of dressiness, or let one be the pop of color while "
                 "the other stays neutral, like red shoes with a tan bag."]},

    {"id": "fashion.etiquette.men_pink",
     "any": ["pink", "purple", "lavender", "lilac", "pastel*"],
     "also": [MEN, ["wear", "wearing", "can", "okay", "ok", "acceptable", "masculine", "manly", "weird", "girly",
                    "feminine", "look good"]],
     "not": ["decor*", "room", "walls", "paint*", "hair", "nails", "car", "baby", "gender reveal", "cake",
             "breast cancer", "flamingo*", "eye", "eyes", "skin"],
     "weight": 0.1,
     "answers": ["Absolutely: pink and lavender are classic menswear colors, from a pale pink oxford shirt with a navy "
                 "or gray suit to a soft pink polo or salmon chinos in summer. Light shades suit most skin tones, and "
                 "they look sharpest with navy, gray, white, tan or denim. Is it for work or the weekend?"]},

    {"id": "fashion.etiquette.tuck",
     "any": ["tuck in", "tuck my shirt", "tuck your shirt", "tucked in", "tuck a shirt", "tuck shirts", "untucked",
             "french tuck", "half tuck", "front tuck", "shirt tucked", "tucking in", "tuck it in", "tuck or untuck",
             "tuck in my shirt", "tuck in a shirt"],
     "not": ["bed", "sheets", "kids", "child*", "baby", "toddler", "tuck everlasting", "tummy tuck*", "chin",
             "blanket*", "tail"],
     "answers": [_tuck]},

    {"id": "fashion.etiquette.roll_sleeves",
     "any": ["roll up my sleeves", "roll up sleeves", "roll my sleeves", "roll sleeves", "rolling sleeves",
             "rolling up sleeves", "roll up shirt sleeves", "roll up my shirt sleeves", "roll up your sleeves",
             "sleeves rolled", "master roll", "roll the sleeves", "cuff my sleeves", "fold my sleeves",
             "fold up my sleeves"],
     "not": ["get to work", "lets roll", "metaphor*", "work hard"],
     "answers": ["Unbutton the cuff and the small sleeve button, fold the cuff back once to its own width, then keep "
                 "folding at that width two or three times so it ends just below the elbow. For the neater master "
                 "roll, fold the sleeve inside out to just above the elbow, then fold the bottom up so only the edge "
                 "of the cuff shows. Is it a dress shirt or a casual one?"]},

    {"id": "fashion.etiquette.shirt_cuff",
     "any": ["shirt cuff*", "cuff show", "cuffs show", "show my cuff*", "show cuff", "show the cuff*", "cuff should show",
             "how much cuff", "how much shirt cuff", "cuff peek*"],
     "answers": ["About 1 to 1.5 cm (half an inch) of shirt cuff should show past your jacket sleeve when your arms "
                 "hang at your sides. If none shows, the shirt sleeves are too short or the jacket sleeves too long, "
                 "which a tailor can fix in minutes."]},
]
