"""Clothes for babies and young children: what to buy for a baby, and shoes for a toddler.
Kids' brands, teen clothes and flower girl dresses are list rows (lists/fashion_items.py)."""

BABY = ["baby", "babies", "newborn", "newborns", "infant", "infants"]
CLOTHES = ["clothes", "clothing", "outfit", "outfits", "wardrobe", "onesies", "bodysuits", "sleepers"]

ENTRIES = [
    {"id": "fashion.kids.baby_clothes",
     "any": ["clothes for my baby", "clothes for a baby", "clothes for the baby", "baby clothes", "newborn clothes",
             "clothes for a newborn", "clothes for my newborn", "clothes does a newborn", "clothes does a baby",
             "clothes do babies", "clothes do newborns", "baby wardrobe", "infant clothes", "clothes for an infant",
             "baby outfits", "outfits for my baby", "clothes should i buy for", "clothes should i buy",
             "clothes do i need", "clothes will i need", "clothes to buy"],
     "also": [BABY, CLOTHES],
     "not": ["wash*", "stain*", "detergent*", "fold*", "organiz*", "storage", "donate", "sell*", "costume*",
             "doll*", "dog", "cat", "shower gift*", "gift*"],
     "answers": ["Start with soft cotton basics that are easy to change: about 7 to 10 bodysuits and as many sleepers "
                 "or footed pajamas, a few pairs of pants or leggings, socks, a hat, a cardigan or warm layer and a "
                 "sleep sack. Zip-up sleepers beat snaps at night, and buy mostly 0-3 and 3-6 month sizes, since "
                 "newborn sizes are outgrown in weeks."]},
    {"id": "fashion.kids.toddler_shoes",
     "any": ["toddler shoes", "shoes for my toddler", "shoes for a toddler", "toddler shoe", "first shoes",
             "first walking shoes", "baby shoes", "shoes for my baby", "shoes for my son", "shoes for my daughter",
             "kids shoes", "shoes for my kids", "shoes for kids"],
     "also": [["look for", "buy", "choose", "pick", "good", "best", "recommend*", "tips", "advice", "need",
               "should", "what kind", "which", "size", "fit"]],
     "not": ["soccer", "football", "cleats", "basketball", "running", "ballet", "tap", "dance", "smell*", "clean*",
             "wash*", "tie*", "laces"],
     "answers": ["Look for flexible, lightweight shoes with a wide toe box, a non-slip rubber sole and Velcro or a "
                 "strap so they go on easily, with about a thumb's width (1 cm) of room at the toes. Stride Rite, "
                 "See Kai Run, Pediped and the toddler lines from Nike and New Balance are favorites; check the fit "
                 "every couple of months, since little feet grow fast."]},
]
