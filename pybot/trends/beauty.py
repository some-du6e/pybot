"""Hair, nails, makeup, skincare and fragrance: what has been popular lately."""

_NOT_PET = ["dog*", "cat", "cats", "puppy", "kitten*", "pet", "pets", "horse*", "shedding", "hair loss",
            "losing hair", "falling out", "thinning", "hair removal", "facial hair", "ingrown"]

TRENDS = [
    {"id": "beauty.hair", "rank": 2,
     "any": ["hair", "hairstyle*", "hair style*", "haircut*", "hair cut*", "hairdo*", "bangs", "fringe",
             "bob", "bobs", "lob", "updo*", "braids", "hair trend*"],
     "not": _NOT_PET + ["hair color*", "hair colour*", "hair dye*", "highlights", "balayage", "blonde",
                        "brunette", "dyed", "hair product*", "hair tool*", "hair dryer*", "straightener*",
                        # things worn in the hair are lists/fashion_items.py's fashion.hair_accessories
                        "hair accessor*", "hair clip*", "claw clip*", "headband*", "scrunchie*", "hair bow*",
                        "barrette*", "hair pin*"],
     "answer": "Lately the big haircuts are long face-framing layers, curtain bangs, the bob and the longer "
               "lob, and textured shags and wolf cuts, while men are going for textured crops, modern "
               "mullets and taper fades. Bring your stylist a photo, since the same name can mean very "
               "different cuts.",
     "still": [
         {"any": ["curtain bangs", "bangs", "fringe"],
          "answer": "Yes, curtain bangs are still popular lately, because they grow out gracefully and "
                    "frame almost any face shape. Ask for them long and blended into layers."},
         {"any": ["mullet*"],
          "answer": "The modern mullet is still around lately, mostly as a softer, textured version blended "
                    "into a shag or wolf cut rather than the dramatic 80s style."},
         {"any": ["bob", "bobs", "short hair", "pixie*"],
          "answer": "Yes, bobs are very much in style lately, from blunt chin-length cuts to longer lobs "
                    "and the French bob with bangs. They're one of the most requested cuts right now."},
     ]},
    {"id": "beauty.hair_color", "rank": 3,
     "any": ["hair color*", "hair colour*", "hair dye*", "highlights", "balayage", "blonde", "brunette",
             "redhead", "copper hair", "red hair", "dye my hair", "dyed hair", "hair colors"],
     "not": _NOT_PET,
     "answer": "Lately the big hair colors are rich 'expensive brunette' browns, soft buttery and honey "
               "blondes, copper and strawberry red, and low-maintenance balayage that grows out "
               "gracefully. Copper is the standout trend if you want something new that still looks "
               "natural."},
    {"id": "beauty.nails", "rank": 2,
     "colors": "Lately the big nail colors are milky and sheer pinks, soft nudes and glazed chrome, with deep "
               "burgundy, chocolate brown and cherry red in fall and winter and pastels like lilac, mint and "
               "butter yellow in spring. A sheer pink or milky white goes with everything.",
     "any": ["nail*", "manicure*", "mani", "manis", "pedicure*", "acrylics", "gel polish", "polish"],
     "not": ["nail gun", "hammer*", "screw*", "nail biting", "bite my nails", "biting", "fungus", "nailed",
             "nail it", "nails in", "toenail fungus", "ingrown", "furniture polish", "shoe polish"],
     "answer": "Lately the big nail looks are glazed chrome finishes, milky and sheer neutrals, short almond "
               "shapes, French tips with a twist like colored or micro tips, and soft 'aura' gradients, "
               "with deep burgundy in fall and pastels in spring. A sheer pink or milky white goes with "
               "everything."},
    {"id": "beauty.makeup", "rank": 2,
     "colors": "Lately the big lip shades are rosy and peachy nudes, my-lips-but-better pinks, brown-toned "
               "berries and cherry red, often glossy or as a lip oil with a brown liner, while eyes stick to "
               "soft browns, bronze and champagne shimmer. A sheer berry or rosy nude suits almost everyone.",
     "any": ["makeup", "make up", "lipstick*", "lip gloss*", "lip color*", "lip oil*", "eyeshadow*",
             "blush", "mascara", "eyeliner", "cosmetics", "beauty", "brows", "eyebrow*", "concealer",
             "bronzer", "contour*"],
     "not": ["make up for", "make up my mind", "make up with", "makeup exam*", "make up an", "make up a",
             "beauty sleep"],
     "answer": "Lately makeup has gone fresh and glowy: skin tints and light coverage instead of heavy "
               "foundation, cream blush high on the cheeks, brushed-up brows, lip oils and glossy lips with "
               "a brown liner, and soft winged liner. The 'clean girl' look is about skin that looks like "
               "yours, just a bit better."},
    {"id": "beauty.skincare", "rank": 2,
     "any": ["skincare", "skin care", "skin routine*", "serum*", "moisturizer*", "moisturiser*",
             "sunscreen*", "spf", "retinol", "face mask*", "sheet mask*", "k beauty", "korean skincare"],
     "answer": "Lately skincare trends focus on a healthy skin barrier and simple routines: gentle cleansers, "
               "ceramide moisturizers, niacinamide and peptide serums, Korean skincare and sheet masks, and "
               "daily SPF, with 'skin cycling' for retinol. The trend worth keeping is daily sunscreen, "
               "which does more than anything else."},
    {"id": "beauty.fragrance", "rank": 2,
     "any": ["perfume*", "fragrance*", "cologne*", "scent*", "body mist*"],
     "not": ["candle*", "air freshener*", "diffuser*", "dog*", "detergent*", "laundry"],
     "answer": "Lately the big fragrances are warm gourmand scents with vanilla, pistachio or caramel, clean "
               "skin-like musks, and body mists from brands like Sol de Janeiro, and layering two scents "
               "together is popular too. Try a sample on your skin for a day before buying a full "
               "bottle."},
]
