"""Home decor, paint colors, kitchens, bathrooms, gardens and houseplants: what is popular lately."""

_ROOMS = ["room", "rooms", "living room*", "bedroom*", "kitchen*", "bathroom*", "dining room*", "wall",
          "walls", "home", "house", "interior*", "decor*", "cabinet*", "front door*", "exterior*",
          "nursery", "office", "apartment*", "condo"]

TRENDS = [
    {"id": "home.decor", "rank": 1,
     "any": ["decor*", "interior*", "furniture", "decorating", "home design*", "house design*", "living room*",
             "bedroom*", "dining room*", "home styling", "room design*", "sofa*", "couch*", "rug*",
             "home trend*", "design trend*", "apartment decor", "redecorat*", "accent wall*", "wallpaper",
             "shiplap", "farmhouse", "boho", "mid century", "open concept", "open plan", "gallery wall*",
             "carpet*", "lighting", "home"],
     "not": ["kitchen*", "bathroom*", "garden*", "yard", "backyard", "paint color*", "paint colour*",
             "home workout*", "home gym*", "home fitness", "at home workout*", "home schooling",
             "homeschool*", "home buying", "home prices", "home loan*", "stay at home", "work from home",
             "home office setup", "home remed*", "christmas", "holiday decor*", "halloween"],
     "answer": "Lately home decor has gone warm and cozy: earthy colors like sage, terracotta and warm "
               "white, natural wood and rattan, curvy sofas and boucle chairs, vintage and secondhand "
               "finds, and lots of plants and soft lamp lighting. Swapping cool gray accents for warmer "
               "pillows and throws is an easy update.",
     "howto": "Keep the big, expensive pieces like sofas, floors and counters neutral, and bring in trends "
              "with things that are easy to swap, like pillows, throws, lamps, paint and art. Pick one or "
              "two trends you really like, such as warm wood or a sage accent wall, rather than redoing "
              "the whole room.",
     "still": [
         {"any": ["gray", "grey", "greige"],
          "answer": "Cool gray has faded lately in favor of warmer neutrals like creamy white, beige, greige "
                    "and earthy greens. If your walls or sofa are gray, warm them up with wood tones, brass "
                    "and textured fabrics instead of starting over."},
         {"any": ["farmhouse", "shiplap", "barn door*", "rustic"],
          "answer": "Heavy modern farmhouse, with lots of shiplap and barn doors, has faded a bit lately, "
                    "replaced by a warmer 'modern organic' look: natural wood, plaster or limewash walls, "
                    "vintage pieces and earthy colors. You can keep farmhouse pieces and soften them with "
                    "warm textiles."},
         {"any": ["boho", "bohemian", "macrame"],
          "answer": "Boho has evolved rather than disappeared: lately it's more pared back, with rattan, "
                    "linen and wood in calmer earth tones instead of lots of macrame and clutter."},
         {"any": ["mid century", "midcentury", "mid century modern"],
          "answer": "Yes, mid-century modern is still popular, especially walnut furniture, tapered legs and "
                    "vintage lighting mixed with softer, curvier pieces. It suits today's warm, earthy "
                    "colors well."},
         {"any": ["open concept", "open plan", "open floor plan*"],
          "answer": "Open-concept layouts are still common, but lately many people prefer 'broken plan' "
                    "spaces, with partial walls, shelving or glass dividers that give rooms more privacy "
                    "and quiet."},
         {"any": ["accent wall*", "feature wall*"],
          "answer": "Accent walls are back in a new way lately: limewash and plaster finishes, wallpaper, or "
                    "'color drenching' a whole room in one shade, trim and ceiling included. A single bold "
                    "wall still works behind a bed or sofa."},
         {"any": ["wallpaper"],
          "answer": "Yes, wallpaper is back in style lately, especially botanical and floral prints, "
                    "grasscloth and textured papers, and peel-and-stick versions renters can use. It works "
                    "best on one feature wall, in a powder room or on a ceiling."},
         {"any": ["carpet*", "wall to wall"],
          "answer": "Wall-to-wall carpet is mostly out lately except in bedrooms, where soft low-pile "
                    "neutrals are still common. Wood or wood-look floors with big washable rugs are the "
                    "more popular choice now."},
         {"any": ["gallery wall*"],
          "answer": "Yes, gallery walls are still popular lately, especially mixed vintage frames and art "
                    "hung close together. Lay the frames out on the floor first to plan the spacing."},
     ]},
    {"id": "home.paint_colors", "rank": 2,
     "any": ["paint*", "wall color*", "wall colour*", "color*", "colour*"], "also": [_ROOMS],
     "not": ["nail polish", "hair*", "car", "cars", "face paint*", "painting class*", "kitchen*"],
     "answer": "Lately the big paint colors are warm whites and creams, soft greige, sage and olive green, "
               "earthy terracotta, and moody deep shades like navy, forest green and chocolate brown for "
               "accent walls or cabinets. Warm neutrals have replaced the cool grays that were everywhere "
               "a few years ago."},
    {"id": "home.kitchen", "rank": 2,
     "any": ["kitchen*", "countertop*", "counter top*", "backsplash*", "kitchen cabinet*"],
     "not": ["kitchen gadget*", "kitchen tool*", "kitchen appliance*", "kitchen utensil*", "kitchen scale*",
             "kitchen knife", "kitchen knives", "cookware", "air fryer*"],
     "answer": "Lately kitchens are going warmer: wood cabinets or painted ones in green, navy or cream, "
               "quartz and marble-look counters, brass or black hardware, handmade-look zellige tiles, "
               "open shelving, and big islands with seating. New hardware and lighting are the cheapest "
               "way to update an older kitchen.",
     "still": [
         {"any": ["white kitchen*", "all white", "white cabinet*"],
          "answer": "All-white kitchens are still a classic, but lately people add warmth with wood cabinets "
                    "or islands, green or navy lower cabinets, and brass hardware. White uppers with a wood "
                    "or colored island is a good middle ground."},
         {"any": ["granite"],
          "answer": "Granite is less popular than it was, since quartz and marble-look counters have taken "
                    "over lately for their even look and easy care. Honed or leathered granite in a soft "
                    "color can still look current."},
         {"any": ["subway tile*"],
          "answer": "Subway tile is still a safe classic, but lately people lay it vertically or stacked, or "
                    "choose handmade-look zellige tiles or a slab backsplash for a more current feel."},
         {"any": ["stainless*"],
          "answer": "Stainless steel appliances are still the standard, though panel-ready appliances hidden "
                    "behind cabinet doors and colored ranges have become popular in higher-end kitchens "
                    "lately."},
     ]},
    {"id": "home.kitchen_gadgets", "rank": 3,
     "any": ["kitchen gadget*", "kitchen tool*", "kitchen appliance*", "appliance*", "cookware",
             "kitchen gizmo*"],
     "answer": "Lately the most popular kitchen gadgets are air fryers (now often with two baskets or a "
               "window), multicookers like the Instant Pot or Ninja, high-speed blenders, home espresso "
               "machines, and nonstick ceramic pans. An air fryer is the one most people end up using "
               "every day."},
    {"id": "home.bathroom", "rank": 2, "any": ["bathroom*", "shower*", "vanity", "vanities", "powder room*"],
     "not": ["baby shower*", "bridal shower*", "meteor shower*", "shower gift*", "shower theme*",
             "shower game*"],
     "answer": "Lately bathrooms are going warm and spa-like: walk-in showers with glass panels, wood or "
               "fluted vanities, zellige and patterned tiles, brushed brass or matte black fixtures, and "
               "soft colors like sage, terracotta and warm white. A new mirror, lighting and hardware give "
               "the most impact for the money."},
    {"id": "home.garden", "rank": 2,
     "any": ["garden*", "landscap*", "yard", "backyard", "patio*", "outdoor space*", "lawn*", "balcony",
             "deck"],
     "not": ["olive garden", "garden party", "kindergarten", "vegetable garden pests"],
     "answer": "Lately the big garden trends are native plants and pollinator gardens, swapping lawn for "
               "wildflowers or clover, raised beds for vegetables and herbs, low-water planting, and cozy "
               "outdoor rooms with string lights and fire pits. Native plants are the easy win, since they "
               "need less water and attract bees and butterflies."},
    {"id": "home.houseplants", "rank": 3,
     "any": ["houseplant*", "house plant*", "indoor plant*", "plants", "plant"],
     "not": ["power plant*", "plant based", "plant-based", "plant protein", "plant milk", "manufacturing plant*"],
     "answer": "Lately the most popular houseplants are pothos, monstera, snake plants, ZZ plants and fiddle "
               "leaf figs, with hoyas, string of pearls and rare variegated plants big among collectors. "
               "Pothos and snake plants are the easiest to keep alive."},
    {"id": "home.holiday_decor", "rank": 2,
     "any": ["christmas decor*", "holiday decor*", "christmas tree*", "christmas decoration*",
             "holiday decoration*", "christmas", "halloween decor*", "fall decor*", "autumn decor*"],
     "not": ["gift*", "present*", "movie*", "song*", "music", "film*"],
     "answer": "Lately holiday decor is natural and a bit nostalgic: real or flocked trees with vintage-style "
               "ornaments, velvet bows, dried orange slices and fresh greenery garlands, warm white lights, "
               "and pops of red and pink. Bows on the tree and the wreath are the easiest way to look "
               "current."},
]
