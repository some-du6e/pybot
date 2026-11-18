"""Fruit and sweet corn by aspect, for modules/cook_items.py (layout in that module's docstring): how to
pick a ripe one, ripen, store, freeze or tell it has gone bad. "How do I know when a mango is ready?"
reads as a doneness ask, so each row's `done` cell gives the ripeness answer when the message talks about
ripe, ready, good or sweet fruit. Avocado, bananas, berries, tomatoes and apples are in items_produce.py."""

from .items_produce import GARDEN

# A doneness ask about fruit asks whether it is ripe ("how do I know when a melon is ready to eat?").
READY = r"ready|ripe|good|sweet|juicy|eat"
# "Pick a ripe pineapple at the store" names the store aspect first, but it asks how to choose one.
CHOOSE = (r"(pick|picking|choose|choosing|select\w*|find|buy|buying|tell) ~(ripe|good|sweet|best|perfect)"
          r"|(at|in|from) the (grocery )?(store|supermarket|shop)")
# Words a fruit ask may use beyond the aspect ("so they last", "at the farmers market").
WORDS = ("last lasts longer market markets farmers grocery store supermarket shop shopping buy buying bought pick "
         "picking choose choosing select tell ripe ripen ripening sweet juicy ready whole cut sliced")

_WATERMELON_RIPE = ("Look for a creamy yellow field spot on the underside, where it rested on the ground (white or "
                    "pale green means it was picked early), a dull rather than shiny rind, and a melon that feels "
                    "heavy for its size. A ripe one gives a deep, hollow sound when you knock on it, and brown "
                    "webbing scars on the skin usually mean extra sweetness.")
_MELON_RIPE = ("Smell the stem end: a ripe cantaloupe smells sweet and musky there and gives slightly when pressed, "
               "and its netting is raised with beige, not green, skin underneath. A ripe honeydew has creamy yellow, "
               "slightly waxy skin and a faint sweet smell. Both should feel heavy for their size; a hard melon with "
               "no smell was picked too early.")
_PINEAPPLE_RIPE = ("Pick one that smells sweet at the base, feels heavy for its size, gives very slightly when "
                   "squeezed and has golden-yellow color spreading up from the bottom, with fresh green leaves. Skip "
                   "any with soft spots, a fermented smell or dry brown leaves. Pineapples don't get sweeter after "
                   "picking, so buy one that's ready and eat it within a few days.")
_MANGO_RIPE = ("Go by feel and smell, not color: a ripe mango gives slightly when you squeeze it gently, like a ripe "
               "peach or avocado, and smells fruity at the stem end. Red skin doesn't mean ripe, since color depends "
               "on the variety. A hard mango ripens in a paper bag on the counter in 2 to 7 days, faster with a "
               "banana in the bag.")
_PEACH_RIPE = ("A ripe peach smells sweet, gives slightly near the stem when you press gently, and has a golden or "
               "cream background color with no green; the red blush comes from sun, not ripeness. Firm ones ripen "
               "on the counter in a paper bag, stem side down, in 1 to 3 days. Nectarines work the same way.")
_PEAR_RIPE = ("Check the neck: press gently near the stem, and if it gives slightly, the pear is ripe. Pears ripen "
              "from the inside out after picking, so buy them firm and leave them on the counter for 2 to 5 days, in "
              "a paper bag with a banana to speed it up, then refrigerate them once ripe.")
_KIWI_RIPE = ("A ripe kiwi gives slightly when pressed, like a peach, and smells sweet. A rock-hard one needs a few "
              "days on the counter, or a day or two in a paper bag with an apple or banana; skip mushy or wrinkled "
              "ones. Once ripe, kiwis keep 1 to 2 weeks in the fridge.")
_CITRUS_RIPE = ("Pick citrus that feels heavy for its size, which means juicy, with firm, smooth, fairly thin skin and "
                "a bright, even color. Skip fruit that's soft, spongy or wrinkled, or has puffy skin pulling away "
                "from the flesh. Citrus doesn't ripen after picking, so what you buy is as sweet as it will get.")
_CHERRY_RIPE = ("Pick cherries that are plump, firm and glossy, with deep color for their variety (dark red to "
                "nearly black for sweet cherries like Bing, golden with a red blush for Rainier) and green, "
                "flexible stems still attached. Skip soft, wrinkled or split ones; cherries don't ripen after "
                "picking, so taste one if the store lets you.")
_GRAPE_RIPE = ("Choose grapes that are plump and firmly attached to green, flexible stems, with no wrinkling, soft "
               "spots or browning where they meet the stem. The dusty white bloom on the skin is natural and a sign "
               "they were handled gently. Grapes don't ripen after picking, so taste one if you can.")
_CORN_RIPE = ("Look for bright green husks that hug the ear tightly, golden-brown silk that's slightly sticky "
              "rather than dry or black, and plump kernels you can feel through the husk from end to end. Feel "
              "instead of peeling the husk back, which dries the ear out, and cook it within a day or two, since "
              "the sugar turns to starch quickly.")

ITEMS = [
    {"id": "watermelon", "keys": "watermelon watermelons", "dish": True,
     "words": WORDS,
     "names": [r"watermelons?"],
     "not": [r"watermelon (seeds?|plants?|vines?|juice|sugar|crawl)"] + GARDEN,
     "ripe": _WATERMELON_RIPE,
     "done": [(READY, _WATERMELON_RIPE)],
     "store": [(CHOOSE, _WATERMELON_RIPE),
               ("", "Keep a whole watermelon at room temperature for up to a week, or in the fridge for two to three "
                    "weeks; it won't ripen further once picked. After cutting, wrap the cut face or cube it into a sealed "
                    "container, refrigerate it and eat it within 3 to 5 days.")],
     "keeps": "Cut watermelon keeps 3 to 5 days in a sealed container in the fridge, and a whole one about a week "
              "at room temperature or two to three weeks refrigerated. Toss it if the flesh turns slimy or mushy or "
              "smells sour.",
     "freeze": "Yes, but for blending rather than eating fresh: freeze cubes in a single layer on a tray, then bag "
               "them for up to 8 to 12 months. Thawed watermelon turns mushy, so use the frozen cubes in smoothies "
               "and slushies or as ice cubes in drinks.",
     "bad": "A watermelon has gone bad if the flesh looks dark, mushy or slimy, it smells sour or fizzy, or the rind "
            "has soft spots or mold. Cut melon left out more than 2 hours, or kept in the fridge past about 5 days, "
            "is best thrown away."},

    {"id": "melon", "keys": "cantaloupe cantaloupes honeydew honeydews melon melons muskmelon muskmelons",
     "dish": True,
     "words": WORDS,
     "names": [r"cantaloupes?", r"honeydews?( melons?)?", r"(musk)?melons?"],
     "not": [r"melon (seeds?|plants?|vines?|baller|ballers)", r"bitter melon", r"winter melon"] + GARDEN,
     "ripe": _MELON_RIPE,
     "done": [(READY, _MELON_RIPE)],
     "store": [(CHOOSE, _MELON_RIPE),
               ("", "Leave a whole melon on the counter for a day or two to soften and grow more fragrant, then "
                    "refrigerate it once it smells sweet, for up to 5 days. Cut melon goes in a sealed container in the "
                    "fridge and keeps 3 to 5 days; scrub the rind before cutting, since it can carry bacteria onto the "
                    "flesh.")],
     "keeps": "Cut cantaloupe or honeydew keeps 3 to 5 days in a sealed container in the fridge, and a whole ripe "
              "melon about 5 days refrigerated. Don't leave cut melon out for more than 2 hours.",
     "freeze": "Yes: cube it, freeze the pieces on a tray, then bag them for up to a year. Thawed melon is soft, so "
               "it's best in smoothies, sorbet or chilled drinks.",
     "bad": "A melon has gone bad if it has soft, sunken or moldy spots, leaks juice, or smells sour or fermented "
            "instead of sweet. Cut melon that's slimy or has been in the fridge more than about 5 days should go."},

    {"id": "pineapple", "keys": "pineapple pineapples", "dish": True,
     "words": WORDS,
     "names": [r"pineapples?"],
     "not": [r"pineapple (juice|upside down|on pizza|pizza|plants?|tops?)", r"pineapple express"] + GARDEN,
     "ripe": _PINEAPPLE_RIPE,
     "done": [(READY, _PINEAPPLE_RIPE)],
     "store": [(CHOOSE, _PINEAPPLE_RIPE),
               ("", "Keep a whole pineapple on the counter for a day or two, or in the fridge for up to 5 days; it softens "
                    "but won't get sweeter. Once cut, keep the pieces in a sealed container in the fridge for 3 to 5 days, "
                    "or freeze them for smoothies for up to 6 months.")],
     "keeps": "A whole pineapple keeps 1 to 2 days on the counter or about 5 in the fridge, and cut pineapple 3 to 5 "
              "days in a sealed container in the fridge.",
     "freeze": "Yes. Cut it into chunks, freeze them on a tray, then bag them for up to 6 months; they go straight "
               "into smoothies or make a cold snack on a hot day.",
     "bad": "Toss a pineapple that smells fermented or vinegary, leaks juice, has soft, dark or moldy spots, or "
            "has flesh that's turned brown and mushy."},

    {"id": "mango", "keys": "mango mangos mangoes", "dish": True,
     "words": WORDS,
     "names": [r"mango(s|es)?"],
     "not": [r"mango (lassi|juice|smoothies?|salsa|sticky rice|trees?)"] + GARDEN,
     "ripe": _MANGO_RIPE,
     "done": [(READY, _MANGO_RIPE)],
     "store": [(CHOOSE, _MANGO_RIPE),
               ("", "Keep unripe mangoes on the counter until they give slightly, then refrigerate them whole for up to "
                    "5 days. Cut mango keeps 3 to 4 days in a sealed container in the fridge, and the cubes freeze well "
                    "for up to 6 months.")],
     "freeze": "Yes: peel and cube ripe mangoes, freeze the pieces on a tray, then bag them for up to 6 months. "
               "They go straight into smoothies, or blend them frozen with a little yogurt for a quick sorbet."},

    {"id": "peaches", "keys": "peach peaches nectarine nectarines", "dish": True,
     "words": WORDS,
     "names": [r"peach(es)?", r"nectarines?"],
     "not": [r"peach (cobbler|cobblers|pie|pies|crisp|crumble|tea|iced tea|schnapps|colou?r|emoji|fuzz|trees?)",
             r"peaches and cream"] + GARDEN,
     "ripe": _PEACH_RIPE,
     "done": [(READY, _PEACH_RIPE)],
     "store": [(CHOOSE, _PEACH_RIPE),
               ("", "Leave firm peaches on the counter, stem side down and not touching, until they soften and smell "
                    "sweet, then move them to the fridge, where they keep 3 to 5 more days. Chilling them before they're "
                    "ripe makes them dry and mealy.")],
     "freeze": "Yes: slice them (peeling is optional), toss the slices with a little lemon juice to stop browning, "
               "freeze them on a tray and bag them for up to a year. Use them straight from frozen in smoothies, "
               "cobblers and pies."},

    {"id": "pears", "keys": "pear pears", "dish": True,
     "words": WORDS,
     "names": [r"pears?"],
     "not": [r"pear shaped", r"body (type|shape)", r"prickly pears?", r"pear (trees?|cider)"] + GARDEN,
     "ripe": _PEAR_RIPE,
     "done": [(READY, _PEAR_RIPE)],
     "store": [(CHOOSE, _PEAR_RIPE),
               ("", "Ripen pears at room temperature, then keep them in the fridge, where ripe ones last 3 to 5 days. "
                    "They give off ethylene, so store them away from leafy greens, and a little lemon juice keeps cut "
                    "slices from browning.")]},

    {"id": "kiwi", "keys": "kiwi kiwis kiwifruit kiwifruits", "dish": True,
     "words": WORDS,
     "names": [r"kiwis?", r"kiwi ?fruits?"],
     "not": [r"new zealand\w*", r"kiwi (birds?|accent|slang)", r"birds?"] + GARDEN,
     "ripe": _KIWI_RIPE,
     "done": [(READY, _KIWI_RIPE)],
     "store": [(CHOOSE, _KIWI_RIPE),
               ("", "Ripen kiwis on the counter until they give slightly, then refrigerate them: ripe kiwis keep 1 to 2 "
                    "weeks in the fridge, and unripe ones last up to a month there if you're not ready to ripen them.")]},

    {"id": "citrus", "keys": "citrus orange oranges lemon lemons lime limes grapefruit grapefruits tangerine tangerines "
                             "clementine clementines mandarin mandarins",
     "dish": True,
     "words": WORDS,
     "names": [r"citrus( fruits?)?", r"lemons?", r"limes?", r"grapefruits?", r"(navel |blood )?oranges?",
               r"tangerines?", r"clementines?", r"mandarins?"],
     "not": [r"colou?rs?", r"paint\w*", r"shirts?", r"dress\w*", r"hair", r"lemon law", r"lime ?stone", r"limescale",
             r"lime (scale|plaster|mortar|wash)", r"lemon (cars?|bars?|curd|cake|tart|pie|meringue|water|juice)",
             r"lime (juice|pie)", r"key lime", r"orange (juice|chicken|county|peel|zest|liqueur|blossoms?)",
             r"oj", r"lemonade", r"limelight", r"mandarin (chinese|language)",
             r"chinese", r"trees?"] + GARDEN,
     "ripe": _CITRUS_RIPE,
     "done": [(READY, _CITRUS_RIPE)],
     "store": [(CHOOSE, _CITRUS_RIPE),
               ("", "Keep oranges, lemons and limes loose in the fridge crisper drawer, where they stay juicy for 3 to 4 "
                    "weeks, versus about a week on the counter. Wrapped cut citrus keeps a few days in the fridge, and "
                    "rolling a lemon on the counter before squeezing gives more juice.")]},

    {"id": "cherries", "keys": "cherry cherries", "dish": True,
     "words": WORDS,
     "names": [r"cherr(y|ies)"],
     "not": [r"cherry (tomato\w*|blossoms?|trees?|picking|pick\w*|pie|pies|red|coke)", r"cherry ?pick\w*",
             r"maraschino"] + GARDEN,
     "ripe": _CHERRY_RIPE,
     "done": [(READY, _CHERRY_RIPE)],
     "store": [(CHOOSE, _CHERRY_RIPE),
               ("", "Store cherries unwashed in the fridge, in a bag or container with the stems on, and they keep 5 to "
                    "7 days; rinse them just before eating, since moisture makes them split and mold.")],
     "freeze": "Yes: rinse, dry and pit them, freeze them in a single layer on a tray, then bag them for up to a "
               "year. They're great in smoothies, pies and cobblers, or as a frozen snack."},

    {"id": "grapes", "keys": "grape grapes", "dish": True,
     "words": WORDS,
     "names": [r"grapes?"],
     "not": [r"grape (juice|jelly|vines?|seed oil|tomato\w*|soda)", r"grapevines?", r"through the grapevine",
             r"wine"] + GARDEN,
     "ripe": _GRAPE_RIPE,
     "done": [(READY, _GRAPE_RIPE)],
     "store": [(CHOOSE, _GRAPE_RIPE),
               ("", "Keep grapes unwashed in the fridge, in their vented bag or an open bowl, and they stay fresh for 1 "
                    "to 2 weeks; wash them just before eating.")],
     "freeze": "Yes, and frozen grapes make a great snack: rinse and dry them well, pull them off the stems, freeze "
               "them on a tray and bag them for up to a year. Eat them straight from the freezer like little sorbet "
               "bites, or use them to chill drinks."},

    {"id": "sweet_corn", "keys": "corn",
     "words": WORDS,
     "names": [r"(sweet |fresh )?corn( on the cob)?", r"ears? of corn"],
     "not": [r"corn ?starch", r"corn ?meal", r"corn (syrup|flour|flakes|dogs?|bread|muffins?|chips|tortillas?|snakes?|"
             r"fields?|maze|oil|nuts)", r"candy corn", r"corned", r"feet|foot|toes?|callus\w*|bunions?"] + GARDEN,
     "ripe": _CORN_RIPE,
     "done": [(r"ripe|sweet|fresh|good", _CORN_RIPE)],
     "store": [(CHOOSE, _CORN_RIPE),
               ("", "Keep fresh corn in its husk in a plastic bag in the fridge and cook it within 1 to 3 days; the sugar "
                    "turns to starch quickly, so it's sweetest the day you buy it. Cooked corn keeps 3 to 5 days in the "
                    "fridge, and blanched kernels freeze for up to a year.")]},
]
