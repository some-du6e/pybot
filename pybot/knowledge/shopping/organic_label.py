"""What the USDA organic seal and the organic label wording mean.

Whether organic is healthier or worth it is food.nutrition.organic, and which produce to buy
organic is in the food area.
"""

ENTRIES = [
    {"id": "shopping.organic.label",
     "any": ["label", "labels", "labeled", "labelled", "seal", "certified", "certification", "usda organic", "mean",
             "means", "meaning", "made with organic", "100% organic", "100 percent organic"],
     "also": [["organic"], ["label", "labels", "labeled", "labelled", "seal", "certified", "certification", "usda",
                            "mean", "means", "meaning", "made with organic", "100%", "100 percent", "sticker",
                            "stickers"]],
     "not": ["organic chemistry", "organic compound*", "organic matter", "organic growth", "organic traffic",
             "organic reach", "fertilizer for my", "compost", "shape*", "drawing*", "draw", "art", "artist*",
             "painting*", "design*", "architecture", "style", "search", "followers", "marketing", "chemistry",
             "molecule*", "carbon", "material*", "teacher"],
     "answers": ["The green USDA Organic seal means at least 95% of the ingredients were grown without synthetic "
                 "pesticides or fertilizers, GMOs or sewage sludge, and animals were raised without antibiotics or "
                 "growth hormones and with access to the outdoors, checked by a certifier. '100% organic' means all "
                 "of it, while 'made with organic ingredients' needs only 70% and can't use the seal."],
     "ask": ""},
]
