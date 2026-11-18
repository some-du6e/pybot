"""Packing for a trip (task #201): rolling or folding, suits and dresses without wrinkles, how many
outfits, toiletries that won't leak, shoes, what goes in a carry-on or personal item, packing
cubes, carry-on only or a checked bag, packing for a baby, camping clothes and jewelry.

"I'm going on a trip soon and..." is one of the pool's commonest travel openers, and before
these entries every such packing ask got the same general packing tip (topics/travel.py). Place
packing asks ("What should I pack for Iceland?") stay with the destinations module's cells."""

import re

PACK = ["pack", "packing", "packed", "suitcase*", "luggage", "carry on", "carry ons", "bag", "bags", "backpack*",
        "trip", "trips", "travel*", "vacation*", "holiday*", "flight*", "fly", "flying"]

_SUIT = ("Fold a suit jacket inside out: tuck one shoulder into the other, fold it in half and lay it on top of "
         "everything, or use a garment folder. ")
_DRESS = ("Lay a dress flat on tissue paper or in a dry-cleaning bag, fold it as few times as you can along its "
          "seams and put it on top of everything, or carry it in a garment bag. ")
_REST = ("Pack shirts and trousers flat the same way, and when you arrive, hang everything in the bathroom while "
         "the shower runs hot; a small travel steamer handles the rest.")


# "Dress shirts" are shirts, not dresses: they get the shirt method before the dress branch.
_SHIRTS = re.compile(r"\b(?:dress|button down|button up|work|formal|collared|business) shirts?\b")
_SHIRT = ("Button each shirt all the way up, lay it face down, fold the sleeves back and fold it in thirds "
          "around a sheet of tissue paper or a stiff shirt board, or use a packing folder. Stack the shirts "
          "flat on top of everything with a rolled belt or socks inside each collar, and hang them up as soon "
          "as you arrive; steam from a hot shower or a quick pass with the hotel iron handles the rest.")

_ANY = ("Roll T-shirts and knits, which barely crease that way, and lay shirts, dresses and trousers flat on top "
        "with tissue paper or dry-cleaning bags between the layers. When you arrive, unpack right away and hang "
        "creased pieces in the bathroom while the shower runs hot; a small travel steamer handles the rest.")


def _wrinkles(turn, ctx):
    """A suit or a dress ask leads with that piece; any other clothes get the general method."""
    words = turn.wordset
    if words & {"suit", "suits", "blazer", "blazers", "jacket", "jackets", "tux", "tuxedo"}:
        return _SUIT + _REST
    if _SHIRTS.search(turn.text):
        return _SHIRT
    if words & {"dress", "dresses", "gown", "gowns", "skirt", "skirts"}:
        return _DRESS + _REST
    return _ANY


ENTRIES = [
    {"id": "travel.packing.roll_or_fold",
     "any": ["roll or fold", "fold or roll", "rolling or folding", "folding or rolling", "roll my clothes",
             "roll clothes", "rolling clothes", "rolling my clothes", "roll your clothes", "rolling your clothes"],
     "also": [PACK],
     "answers": ["Roll soft things like T-shirts, knits, leggings and pajamas: rolls fill gaps tightly and wrinkle "
                 "less. Fold stiffer pieces like dress shirts, blazers and trousers flat on top, and packing cubes "
                 "keep both kinds tidy and squeezed down."],
     "ask": ""},
    {"id": "travel.packing.wrinkles",
     "any": ["wrinkl*", "creas*", "from wrinkling", "without wrinkl*", "wrinkle free", "no wrinkles",
             "pack a suit", "pack my suit", "pack suits", "pack a blazer", "pack a dress", "pack my dress",
             "pack dresses", "pack dress shirts", "pack a dress shirt", "pack a tux*", "pack a gown"],
     "also": [PACK + ["garment bag*", "hotel"]],
     "not": ["skin", "face", "eyes", "forehead", "botox", "cream*", "aging", "retinol", "sheets", "bed",
             "wedding dress"],
     "answers": [_wrinkles],
     "ask": ""},
    {"id": "travel.packing.how_many_outfits",
     "any": ["how many outfits", "how many clothes", "how much clothing", "how many shirts", "how many tops",
             "how many pants", "how many changes of clothes", "how much should i pack", "how much to pack",
             "how many clothes should i bring", "how many outfits should i bring"],
     "also": [PACK + ["week*", "weekend", "days", "bring"]],
     "not": ["capsule wardrobe", "closet", "wardrobe", "school uniform*", "baby", "newborn", "hospital*"],
     "answers": ["For a week, pack about five or six tops, two or three bottoms, one dressier outfit, two pairs of "
                 "shoes (wear the bulkiest) and underwear for each day, or plan one quick wash. Stick to two or "
                 "three colors so everything mixes, and for longer trips pack for a week and do laundry."],
     "ask": ""},
    {"id": "travel.packing.toiletries_leak",
     "any": ["toiletr*", "shampoo*", "liquids", "bottles", "lotion*", "sunscreen", "conditioner*", "leak*",
             "spill*"],
     "also": [["leak", "leaks", "leaking", "leaky", "spill", "spills", "spilling", "explode", "exploding",
               "burst*", "mess"],
              PACK + ["plane", "airplane"]],
     "not": ["roof*", "pipe*", "faucet*", "toilet", "sink*", "car", "cars", "oil", "breast*", "diaper*", "pen",
             "pens", "battery", "batteries", "phone*", "data", "memory"],
     "answers": ["Fill travel bottles only three-quarters full, put a square of plastic wrap under each cap, and "
                 "seal them all in a zip-top bag, which also covers the 3.4 oz (100 ml) liquids rule for carry-ons. "
                 "Solid shampoo bars, toothpaste tablets and stick sunscreen skip both the leaks and the limit."],
     "ask": ""},
    {"id": "travel.packing.shoes",
     "any": ["pack shoes", "pack my shoes", "pack our shoes", "packing shoes", "pack sneakers", "pack heels",
             "pack boots", "shoes in a suitcase", "shoes in my suitcase", "shoes in my carry on",
             "shoes in my luggage", "how many shoes", "how many pairs of shoes"],
     "also": [PACK],
     "not": ["closet", "shoe rack", "organize my shoes", "store my shoes", "storing shoes"],
     "answers": ["Limit yourself to two or three pairs and wear the bulkiest on the plane. Pack the rest heel to toe "
                 "along the bottom of the suitcase by the wheels, each pair in a shower cap or bag to keep clothes "
                 "clean, and stuff socks or chargers inside to save space and hold their shape."],
     "ask": ""},
    {"id": "travel.packing.carry_on_essentials",
     "any": ["personal item", "in my carry on", "in my carry ons", "in my hand luggage", "carry on essentials",
             "in my backpack for the flight", "on the plane with me", "in case my luggage gets lost",
             "in case my bag gets lost", "in case they lose my luggage", "in case my suitcase gets lost",
             "in case my luggage is lost", "in case my checked bag"],
     "also": [["pack*", "bring", "put", "keep", "carry", "what should", "essentials", "need"]],
     "not": ["can i bring", "can i take", "can i pack", "can i put", "can i carry", "can you bring", "allowed",
             "is it ok to", "am i allowed", "size", "dimensions", "how big", "liquid*", "razor*", "knife",
             "knives", "scissors", "power bank*", "battery", "batteries", "medication*", "medicine*"],
     "answers": ["Keep anything you can't lose or will need in flight: passport and wallet, phone, charger and power "
                 "bank, medicines, glasses, headphones, an empty water bottle, snacks, a warm layer, and a change of "
                 "clothes and basic toiletries in case your checked bag is delayed. Jewelry, laptops and cameras "
                 "should never go in checked luggage."],
     "ask": ""},
    {"id": "travel.packing.cubes",
     "any": ["packing cube*", "compression cube*", "compression bag*", "vacuum bag*", "space saver bag*",
             "vacuum seal* bag*"],
     "not": ["food", "freezer", "sous vide", "storage closet", "comforter*", "duvet*", "winter clothes storage"],
     "answers": ["They're worth it for most trips: packing cubes keep outfits sorted so you're not digging through "
                 "your bag, and compression cubes squeeze soft clothes into less space, which helps on carry-on-only "
                 "trips. A set of three or four in different sizes is plenty; they don't stop wrinkles, so roll "
                 "soft clothes inside them."],
     "ask": ""},
    {"id": "travel.packing.carry_on_or_check",
     "any": ["check a bag or", "check my bag or", "check a suitcase or", "checked bag or", "checked luggage or",
             "check luggage or", "carry on or check", "carry on or a checked", "carry on or checked",
             "just a carry on", "only a carry on", "carry on only", "just bring a carry on", "carry on vs",
             "carry on versus", "worth checking a bag", "should i check a bag", "need to check a bag"],
     "not": ["size", "dimensions", "how big", "allowed", "fee", "fees", "cost", "costs", "how much"],
     "answers": ["Go carry-on only for trips up to a week or so if you can: no bag fees on most fares, no wait at the "
                 "carousel and nothing to lose on a tight connection. Check a bag for longer trips, bulky gear like "
                 "ski boots, full-size toiletries or gifts to bring home, and note that basic economy fares may "
                 "charge for a full-size carry-on."],
     "ask": ""},
    {"id": "travel.packing.luggage_picks",
     "any": ["suitcase", "suitcases", "luggage", "carry on bag*", "carry on suitcase*", "carry on luggage",
             "roller bag*", "rolling bag*", "travel backpack*", "checked bag*", "duffel*"],
     "also": [["new", "buy", "buying", "recommend*", "best", "good", "brand*", "which", "what kind", "type",
               "types", "need a", "looking for", "shopping for", "suggest*", "worth"]],
     "not": ["pack", "packing", "packed", "lost", "delayed", "damaged", "broken", "fee", "fees", "size", "sizes",
             "dimensions", "allowed", "liquid*", "weight limit", "overweight", "how much does", "airline",
             "airlines", "carousel", "claim", "tag*", "lock*", "check a bag", "check my bag", "or check",
             "or a checked", "or checked", "store", "storage", "closet"],
     "answers": ["Popular picks are Away, Monos and Samsonite for hard-shell spinners, Travelpro and Briggs & Riley "
                 "for tough softside bags with great warranties, and Osprey for travel backpacks. For a carry-on, "
                 "look for about 22 x 14 x 9 inches, four spinner wheels, a sturdy telescoping handle and a "
                 "lifetime or long warranty."],
     "ask": ""},
    {"id": "travel.packing.baby",
     "any": ["baby", "babies", "infant*", "toddler*", "newborn*", "one year old", "two year old"],
     "also": [["pack", "packing", "bring", "packing list", "diaper bag"],
              ["trip*", "travel*", "vacation*", "holiday*", "flight*", "fly", "flying", "road trip*", "plane",
               "airplane", "hotel*", "abroad"]],
     "not": ["hospital*", "birth", "delivery", "labor", "daycare", "shower", "registry", "nursery", "first aid kit"],
     "answers": ["Pack more diapers and wipes than you think, roughly one diaper an hour on travel days plus extras, "
                 "two spare outfits for the baby and a spare top for you, bottles or formula, a pacifier or bottle "
                 "for takeoff and landing, a light blanket and a few small toys. Many hotels lend cribs, and US "
                 "airlines check a stroller and car seat for free."],
     "ask": ""},
    {"id": "travel.packing.camping_clothes",
     "any": ["clothes", "clothing", "what to wear", "what should i wear", "outfits", "layers"],
     "also": [["camp", "camping", "campsite*", "campground*", "tent", "backpacking trip*"],
              ["pack", "packing", "bring", "wear", "need"]],
     "not": ["glamping", "festival*", "summer camp", "day camp", "camp counselor*", "boot camp"],
     "answers": ["Pack layers, not cotton: a moisture-wicking base layer, a fleece or wool midlayer, a waterproof "
                 "jacket, quick-dry pants or shorts, a warm hat and gloves for cold nights, wool socks (a pair a day "
                 "plus a spare), sturdy shoes and camp sandals. Keep one set of dry clothes just for sleeping."],
     "ask": ""},
    {"id": "travel.packing.jewelry",
     "any": ["jewelry", "jewellery", "necklace*", "earrings", "rings", "bracelets"],
     "also": [PACK],
     "not": ["buy", "buying", "shop*", "gift*", "clean*", "wear to", "match", "outfit*",
             "ear piercing*", "tarnish*"],
     "answers": ["Thread each necklace through a straw or wrap it in plastic wrap to stop tangles, push earrings "
                 "through a button or keep them in a pill organizer, and carry everything in a small hard case or "
                 "jewelry roll in your carry-on, never in checked luggage. Bring only a few pieces that go with "
                 "everything."],
     "ask": ""},
]
