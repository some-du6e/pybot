"""How much jewelry and how many accessories to wear at once, and gold or silver for a given outfit color.

Which accessories lift an outfit is the fashion.accessories_general topic; mixing metals is fashion.style.metals.
"""


def _metal(turn, ctx):
    if turn.has_any(("black",)):
        return ("Either one works with black, so let the event decide: gold looks warm and dressy for a wedding or a "
                "party, and silver looks cool and sleek. Stick to one metal and keep it fine, like studs and a slim "
                "chain, so the dress does the talking.")
    return ("Gold flatters warm colors like red, cream, olive, brown and emerald, and silver suits cool ones like navy, "
            "gray, blue, purple and white. When the outfit could go either way, match the metal on your bag or shoes, "
            "or follow your skin: gold for warm undertones, silver for cool.")


ENTRIES = [
    # "Gold or silver with my navy dress?" picks one; "Can I mix them?" stays fashion.style.metals.
    {"id": "fashion.accessories.metal_by_color",
     "any": ["gold or silver", "silver or gold"],
     "also": [["jewelry", "jewellery", "earrings", "necklace", "necklaces", "bracelet", "bracelets", "rings", "ring",
               "watch", "accessories", "chain", "pendant"],
              ["dress", "outfit", "top", "suit", "gown", "jumpsuit", "black", "navy", "red", "white", "green", "blue",
               "gray", "grey", "pink", "purple", "cream", "beige", "brown", "emerald", "burgundy", "yellow"]],
     "not": ["mix", "mixing", "mixed", "combine", "combining", "together", "both", "price", "prices", "invest",
             "investing", "stock", "coin", "coins", "bullion", "ounce", "medal", "medals", "olympic", "skin tone",
             "undertone", "undertones"],
     "answers": [_metal],
     "ask": ""},
    {"id": "fashion.accessories.how_many",
     "any": ["how many accessories", "too many accessories", "how much jewelry", "how much jewellery",
             "too much jewelry", "too much jewellery", "how many pieces of jewelry",
             "over accessorize", "over accessorizing", "overaccessorize", "overaccessorizing", "overdo it",
             "overdoing it", "overdo the jewelry", "overdo my accessories", "too many rings", "too many necklaces",
             "how many rings", "how many necklaces", "how many bracelets"],
     "also": [["accessories", "accessory", "jewelry", "jewellery", "rings", "necklaces", "necklace", "bracelets",
               "earrings", "accessorize", "accessorizing", "outfit", "wear"]],
     "not": ["pack", "packing", "suitcase", "carry on", "sell", "selling", "insurance", "clean", "cleaning"],
     "answers": ["Three to five pieces in all is a good rule, counting earrings, necklace, bracelets, rings, a watch and "
                 "a statement bag or belt. Choose one focal piece, like bold earrings or a chunky necklace, and keep "
                 "the rest simple. Coco Chanel's tip still works: before you leave, look in the mirror and take one "
                 "thing off."],
     "ask": ""},
]
