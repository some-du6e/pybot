"""Fashion asks about fit and gear that other areas used to take: watch case size for a wrist, spotting a
fake designer bag, measuring for a hat (a fedora is not the Linux one here), renting a tux (not an
apartment lease), waterproofing boots (not winter car prep), running shoes versus cross-trainers, socks
with loafers, and getting creases out of a suit while away from home.
"""

from ._shared import has_phrase

_WATCH_SMALL = ("For a wrist under about 6.5 inches (16.5 cm), a 34 to 38 mm case usually looks best, and the "
                "lug-to-lug length should stay inside the width of your wrist, roughly 40 to 46 mm. Thin cases, "
                "small crowns and a strap or bracelet that tapers keep the watch from swamping you.")
_WATCH_LARGE = ("For a wrist over about 7.5 inches (19 cm), a 40 to 44 mm case looks in proportion, as long as the "
                "lugs still sit inside the edges of your wrist; a wider strap or a solid bracelet balances the size.")
_WATCH_ANY = ("Most people suit a 36 to 42 mm case: about 34 to 38 mm for wrists under 6.5 inches (16.5 cm), 38 to "
              "40 mm for average ones and 40 to 44 mm above 7.5 inches. Check the lug-to-lug length too: the lugs "
              "shouldn't hang past the edges of your wrist.")


def _watch(turn, ctx):
    if has_phrase(turn, ["small", "thin", "skinny", "tiny", "slim", "petite", "narrow", "smaller"]):
        return _WATCH_SMALL
    if has_phrase(turn, ["big", "large", "thick", "wide", "larger", "bigger"]):
        return _WATCH_LARGE
    return _WATCH_ANY


_BOOTS_SUEDE = ("Brush them clean, then give suede or nubuck two light, even coats of a protector spray from about "
                "15 cm away, letting each dry for a few hours; never use wax on them. Reapply about once a month in "
                "winter and brush the nap back up after wearing.")
_BOOTS_SALT = ("Wipe salt marks off with a cloth dipped in one part white vinegar to two parts water, follow with "
               "plain water, let the boots dry slowly away from heaters, then condition the leather.")
_BOOTS_LEATHER = ("Clean and dry them, then work a wax-based protector like Sno-Seal or a beeswax dressing into the "
                  "leather, especially the seams and the line where the sole meets the upper, and let it soak in "
                  "overnight. Reapply every few weeks in wet or snowy weather, and dry wet boots slowly away from "
                  "heaters.")


def _boots(turn, ctx):
    if has_phrase(turn, ["salt", "salt stains", "salt marks", "salty"]):
        return _BOOTS_SALT
    if has_phrase(turn, ["suede", "nubuck", "uggs", "ugg", "sheepskin"]):
        return _BOOTS_SUEDE
    return _BOOTS_LEATHER


_BOOT_WORDS = ["boot", "boots", "shoes", "sneakers", "loafers", "leather", "suede", "nubuck", "uggs", "ugg",
               "timberland*", "chelsea", "doc martens", "dr martens", "work boots", "hiking boots"]

ENTRIES = [
    {"id": "fashion.aspect.watch_size",
     "any": ["small wrist*", "thin wrist*", "skinny wrist*", "tiny wrist*", "slim wrist*", "narrow wrist*",
             "big wrist*", "large wrist*", "thick wrist*", "wide wrist*", "case size", "watch size", "what size watch",
             "size of watch", "size watch", "wrist size", "lug to lug"],
     "also": [["watch", "watches", "wristwatch*", "case", "mm", "dial", "lug to lug"]],
     "not": ["watch tv", "watching", "watch a movie", "watch movies", "band size", "strap size", "ring size",
             "bracelet size", "carpal", "sprain*", "broke*", "fracture*", "pain"],
     "weight": 0.1,
     "answers": [_watch]},

    {"id": "fashion.aspect.fake_bag",
     "any": ["fake", "fakes", "counterfeit*", "replica*", "knockoff*", "knock off*", "real or fake", "authentic",
             "authenticity", "authenticate*", "genuine", "legit", "the real thing"],
     "also": [["bag", "bags", "handbag*", "purse*", "designer bag*", "louis vuitton", "lv", "chanel", "gucci",
               "hermes", "prada", "dior", "coach", "michael kors", "kate spade", "goyard", "fendi", "ysl",
               "saint laurent", "birkin", "neverfull", "tote", "clutch", "crossbody"]],
     "not": ["news", "review*", "website", "email", "text", "money", "bill", "bills", "check", "account",
             "profile", "followers", "phone", "airpods", "charger", "sneakers", "shoes", "jordans", "yeezy*",
             "watch", "rolex", "jewelry", "jewellery", "diamond*", "gold", "perfume", "makeup", "tea bag*",
             "punching bag", "sleeping bag", "smile", "friend*", "tan", "flowers", "plant*", "tree"],
     "weight": 0.1,
     "answers": ["Check the details against photos from the brand's own site: real designer bags have small, even, "
                 "straight stitching, heavy hardware with crisp engraving, an exact logo and font, and a date code or "
                 "serial tag in the right place. Buy through resellers that authenticate, like The RealReal, "
                 "Vestiaire Collective or Fashionphile, or pay for a service like Entrupy, and treat a price far "
                 "below market as the biggest red flag."]},

    {"id": "fashion.aspect.hat_size",
     "any": ["hat size", "hat sizes", "head size", "measure my head", "measure your head", "measuring my head",
             "head measurement", "head circumference", "what size hat", "size hat", "size of hat", "hat fit*",
             "hat too big", "hat too small", "hat is too big", "hat is too small", "hats are too big",
             "hats are too small", "hats never fit", "fit my head", "big head", "small head"],
     "also": [["hat", "hats", "fedora*", "cap", "caps", "beanie*", "beret*", "panama", "trilby", "bucket hat*",
               "baseball cap*", "cowboy hat*", "fitted", "boater", "sun hat*", "measure", "size", "sizes"]],
     "not": ["baby*", "newborn*", "infant*", "toddler*", "child*", "kid*", "son", "son's", "daughter*", "doctor",
             "pediatrician", "helmet*", "headache*", "skull", "dog*", "cat", "cat's", "linux", "install*", "ubuntu"],
     "weight": 0.15,
     "answers": ["Wrap a soft tape measure around your head where the hat will sit, about a finger's width above "
                 "your eyebrows and ears, and read it in centimeters or inches. Match that to the brand's chart (57 "
                 "cm is about a US 7 1/8, usually a medium), and if you're between sizes, go up and add a foam "
                 "sizing strip inside the band."]},

    {"id": "fashion.aspect.rent_tux",
     "any": ["rent a tux", "renting a tux", "rent a tuxedo", "renting a tuxedo", "tux rental*", "tuxedo rental*",
             "rental tux", "rented tux", "rent or buy", "buy or rent", "rent one", "renting one", "rent",
             "renting", "rental", "rentals"],
     "also": [["tux", "tuxes", "tuxedo", "tuxedos", "black tie", "dinner jacket", "suit", "suits"]],
     "not": ["apartment", "flat", "house", "home", "car", "lease", "landlord", "room", "venue", "hall", "tenant",
             "deposit", "mortgage", "roommate*", "office", "storage"],
     "weight": 0.15,
     "answers": ["Renting makes sense if you'll wear it once or twice a year: it usually costs $100 to $250, against "
                 "$400 or more to buy one that fits well. Reserve four to six weeks ahead, get measured in the shop, "
                 "and pick it up a few days early so there's time to fix the fit. If you go to black-tie events "
                 "often, owning a classic black tux pays for itself in three or four wears."]},

    {"id": "fashion.aspect.waterproof_boots",
     "any": ["waterproof", "waterproofing", "waterproofed", "weatherproof*", "water resistant", "water repellent",
             "protect them from rain", "protect them from snow", "protect them from the rain", "salt stain*",
             "salt marks", "winterize", "winterise", "winter proof", "winterproof"],
     "also": [_BOOT_WORDS],
     "not": ["phone", "watch", "camera", "jacket", "coat", "tent", "deck", "basement", "roof", "car", "mascara",
             "makeup", "dog", "speaker", "case", "sofa", "couch", "fence", "wood", "concrete", "patio", "garage",
             "driveway", "windshield", "tires", "tyres", "buy", "buying", "recommend*", "which brand*",
             "best brand*"],
     "weight": 0.2,
     "answers": [_boots]},

    {"id": "fashion.aspect.running_vs_training",
     "any": ["cross training shoe*", "cross trainer", "cross trainers", "training shoe*", "gym shoe*",
             "lifting shoe*", "weightlifting shoe*", "trainers for the gym"],
     "also": [["running shoe*", "running", "run", "runs", "jog*", "difference", "differ", "vs", "versus",
               "instead", "same thing", "same", "both"]],
     "not": ["dog*", "kid*", "child*", "toddler*", "toilet", "potty", "smell*", "wash*", "clean*"],
     "weight": 0.1,
     "answers": ["Running shoes are built for straight-ahead motion, with thick, soft cushioning and a raised heel; "
                 "cross-trainers are flatter and firmer with a wider base, so they stay stable for side-to-side "
                 "moves, lifting and classes. Use running shoes for runs and cross-trainers in the gym, since more "
                 "than a mile or two in flat trainers is hard on your legs."]},

    {"id": "fashion.aspect.loafer_socks",
     "any": ["sockless", "no show socks", "no show sock", "without socks", "no socks", "bare ankles", "socks",
             "sock"],
     "also": [["loafer", "loafers", "penny loafers", "boat shoes", "driving shoes", "drivers", "espadrilles",
               "moccasin*", "mules"]],
     "not": ["kid*", "baby*", "toddler*", "dog*", "smell*", "stink*", "sweaty feet", "blister*", "wash*"],
     "weight": 0.15,
     "answers": ["Loafers look sharpest sockless, or with no-show socks so you keep the bare-ankle look without the "
                 "sweat, especially with chinos, shorts or cropped trousers in warm weather. With a suit, wool "
                 "trousers or in cold weather, wear thin dress socks that match your trousers."]},

    {"id": "fashion.aspect.creases_away",
     "any": ["wrinkled", "wrinkles", "wrinkly", "creased", "creases", "crumpled", "crinkled", "get the creases out",
             "get the wrinkles out"],
     "also": [["suit", "suits", "blazer", "shirt", "shirts", "dress", "trousers", "pants", "jacket", "tux",
               "tuxedo", "gown", "skirt"],
              ["hotel", "suitcase", "luggage", "travel", "traveling", "travelling", "trip", "no iron",
               "without an iron", "without iron", "no steamer", "shower", "unpack*", "out of my bag",
               "out of the bag", "airbnb", "away from home"]],
     "not": ["how to pack", "how do i pack", "how should i pack", "pack a", "pack my", "packing", "fold*", "roll*",
             "prevent", "avoid", "keep from", "so it does not", "so they do not", "without wrinkling", "skin",
             "face", "forehead", "eyes", "botox", "cream", "dog*", "cat", "cat's", "bed", "sheets"],
     "weight": 0.15,
     "answers": ["Hang it on the bathroom door and run a hot shower with the door shut for 15 to 20 minutes, then "
                 "smooth the creases with your hands and let it air out before you wear it. For stubborn ones, use "
                 "the iron on low with a towel between it and the fabric, or ask the front desk, since many hotels "
                 "lend steamers or offer same-day pressing."]},
]
