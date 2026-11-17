"""Shoppers and store windows: copying a look seen on a mannequin for less, and why mannequins are dressed
head to toe. Designing a window and why windows change are shopping.retail.window_displays (mall.py).
"""

_CHEAP = ["cheap", "cheaply", "cheaper", "budget", "for less", "without spending", "afford", "affordable",
          "less money", "inexpensive", "on a budget", "save money", "dupe", "dupes", "knock off", "knockoff"]

ENTRIES = [
    {"id": "shopping.retail.copy_the_look",
     "any": ["recreate", "re create", "copy", "copying", "get the look", "get that look", "replicate", "dupe",
             "dupes", "knock off", "knockoff", "lookalike", "look alike", "same look", "similar look"],
     "also": [["mannequin", "mannequins", "store window", "store windows", "shop window", "shop windows",
               "window display", "window displays", "outfit", "outfits", "look", "looks"], _CHEAP],
     "not": ["my store", "my shop", "my boutique", "my window", "makeup", "hair", "nails", "room", "bedroom",
             "living room", "kitchen", "house", "decor", "website", "logo"],
     "answers": ["Take a picture and break the look into its parts: the main piece, the colors and the shape. Search "
                 "the photo with Google Lens or Pinterest for look-alikes, then check secondhand apps like ThredUp or "
                 "Vinted and budget chains like Old Navy or Primark. Buy the standout piece first and build the rest "
                 "from your closet."],
     "ask": ""},
    {"id": "shopping.retail.mannequin_outfits",
     "any": ["mannequin", "mannequins", "store window", "store windows", "shop window", "shop windows",
             "window display", "window displays"],
     "also": [["why", "head to toe", "full outfit", "full outfits", "complete outfit", "complete outfits",
               "whole outfit", "whole outfits", "entire outfit", "entire outfits", "styled", "style them",
               "dressed", "dress them"],
              ["mannequin", "mannequins", "head to toe", "full outfit", "full outfits", "complete outfit",
               "complete outfits", "whole outfit", "whole outfits", "entire outfit", "entire outfits"]],
     "not": _CHEAP + ["recreate", "copy", "copying", "my store", "my shop", "my boutique", "how do i", "how can i",
                      "how to", "thin", "skinny", "body", "bodies", "size", "sizes", "creepy", "scary"],
     "answers": ["It's cross-selling: a mannequin in the jacket, top, jeans, belt and shoes shows how it all goes "
                 "together, so someone who likes the look often leaves with three or four pieces, not just the "
                 "jacket. Full styling also gets accessories noticed and sums up the store's style at a glance."],
     "ask": ""},
]
