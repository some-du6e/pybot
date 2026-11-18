"""Composting asks ("I'm interested in gardening and composting. <ask>?"): what to keep out, how
long it takes, turning, smells and pests, worm bins, composting indoors, bins, greens and browns,
using finished compost, and common "can I compost X?" items. How to start a pile is
pybot/knowledge/home/garden.py's home.garden.compost."""

_COMPOST = ["compost", "composting", "composted", "compost pile*", "compost bin*", "compost heap*", "composter*"]

ENTRIES = [
    {"id": "hobbies.compost.keep_out",
     "any": ["not put", "not compost", "not go in", "not belong", "not be composted", "not add", "should not",
             "never put", "never compost", "keep out", "avoid putting", "avoid adding", "what to avoid",
             "should i avoid", "can not compost", "can not go", "can not be composted", "not allowed",
             "bad for compost", "bad for my compost", "bad to compost", "things to avoid", "off limits",
             "stay out of"],
     "also": [_COMPOST],
     "answers": ["Keep out meat, fish, bones, dairy, oils and greasy food, which smell and draw rats; dog and cat "
                 "waste or used cat litter, which can carry parasites; diseased plants and weeds that have gone to "
                 "seed; glossy or plastic-coated paper; and coal or charcoal ash. Citrus peels and onions are fine "
                 "in a pile in small amounts, but not in a worm bin."]},
    {"id": "hobbies.compost.how_long",
     "any": ["how long", "how much time", "how quickly", "how fast", "how soon", "when will it be ready",
             "when is it ready", "is it ready", "be ready", "know when", "tell when", "tell if", "know if",
             "speed up", "faster", "quicker", "take to break down", "take to decompose"],
     "also": [_COMPOST],
     "not": ["compostable", "plastic*", "bioplastic*", "landfill*"],
     "answers": ["A hot pile with a good mix of greens and browns, kept damp and turned every week or two, can be "
                 "ready in 2 to 3 months; a cold pile you leave alone takes 6 to 12 months. It's done when it's dark, "
                 "crumbly and smells like forest soil, with no scraps you can recognize except bits of eggshell. "
                 "Chopping scraps small and turning often speeds it up."]},
    {"id": "hobbies.compost.turning",
     "any": ["turn it", "turn my compost", "turn the compost", "turn compost", "turning", "turn the pile",
             "turn my pile", "turn the heap", "turn my heap", "aerate", "aerating", "aeration", "stir it",
             "stirring", "mix it", "mix my compost", "mix the compost", "pitchfork"],
     "also": [_COMPOST],
     "not": ["turn into", "turning into", "turns into", "turn food", "turn scraps", "turn kitchen", "turning food",
             "turning scraps", "turning kitchen", "turn my food", "turn yard", "turning yard", "turn leaves"],
     "answers": ["Turn it every week or two: mixing in air keeps the microbes that break scraps down working and "
                 "stops the pile from smelling. Move the outside to the middle with a pitchfork, or give a tumbler a "
                 "few spins. If you never turn it you'll still get compost, it just takes 6 to 12 months instead of "
                 "2 or 3."]},
    {"id": "hobbies.compost.smell",
     "any": ["smell*", "stink*", "odor*", "odour*", "rotten", "ammonia", "slimy", "soggy", "too wet", "mushy",
             "sludge", "rotten eggs"],
     "also": [_COMPOST],
     "not": ["compostable"],
     "answers": ["A bad smell almost always means too many wet greens and not enough air. Mix in a few armfuls of dry "
                 "browns like shredded cardboard, dry leaves or straw, turn the pile to open it up, and bury fresh "
                 "scraps in the middle instead of leaving them on top. Ammonia means too much nitrogen, rotten eggs "
                 "means it's soggy and packed down; healthy compost smells like earth."]},
    {"id": "hobbies.compost.pests",
     "any": ["flies", "fruit flies", "gnats", "maggots", "larvae", "rats", "rat", "mice", "mouse", "rodents",
             "raccoon*", "critters", "animals", "pests", "bugs", "ants", "cockroach*", "roaches", "insects"],
     "also": [_COMPOST],
     "not": ["compostable", "manure", "chicken*"],
     "answers": ["Most bugs in compost, like worms, pill bugs, mites and black soldier fly larvae, are helpers that "
                 "break scraps down. To keep fruit flies, rats and raccoons away, bury new scraps under a layer of "
                 "browns or finished compost, skip meat, dairy, bread and oily food, and use a bin with a lid and "
                 "fine wire mesh under the base."]},
    {"id": "hobbies.compost.worms",
     "any": ["vermicompost*", "worm bin*", "worm compost*", "worm farm*", "worm composting", "composting worms",
             "compost worms", "red wigglers", "red worms", "wigglers", "worm castings"],
     "not": ["fishing", "bait"],
     "answers": ["Vermicomposting uses worms, usually red wigglers, to eat food scraps in a bin and turn them into "
                 "rich castings. Fill a ventilated plastic tub with damp shredded newspaper or cardboard, add about "
                 "500 g (1 lb) of red wigglers, and bury fruit and vegetable scraps under the bedding a little at a "
                 "time. Done right it doesn't smell and fits under a sink or on a balcony."]},
    {"id": "hobbies.compost.indoors",
     "any": ["indoors", "indoor", "inside", "apartment", "in my flat", "condo", "no yard", "no backyard",
             "no garden", "without a yard", "without a backyard", "without a garden", "do not have a yard",
             "do not have a garden", "do not have a backyard", "small space", "balcony", "countertop",
             "under the sink", "in my kitchen", "in the kitchen"],
     "also": [_COMPOST],
     "not": ["compostable"],
     "answers": ["You can compost without a yard: a worm bin under the sink or on a balcony turns fruit and "
                 "vegetable scraps into compost without smells, and a bokashi bucket ferments any food scraps, even meat and dairy, in about two "
                 "weeks so you can bury them later. Electric countertop composters such as the Lomi dry and grind "
                 "scraps overnight, and many cities collect food scraps or take them at farmers markets."]},
    {"id": "hobbies.compost.bins",
     "any": ["compost bin*", "compost tumbler*", "tumbler*", "composter*", "bins", "bin"],
     "also": [["what kind", "what type", "which", "best", "buy", "should i get", "do i need", "recommend*", "types",
               "kinds", "good", "choose", "pick", "worth it", "special", "options"],
              _COMPOST + ["tumbler*"]],
     "not": ["trash", "recycling", "garbage", "kitchen caddy", "scraps", "food waste", "kitchen waste",
             "what can i put in", "what goes in", "what should i put in", "what to put in"],
     "answers": ["You don't need anything fancy: an open pile or a plain plastic bin with a lid works. A compost "
                 "tumbler is the easiest for small yards, since it's sealed against pests and a few spins of the "
                 "handle mix it, so compost can be ready in 2 to 3 months. A three-bay pallet bin suits big gardens "
                 "with lots of leaves, and a worm bin or bokashi bucket fits apartments."]},
    # "What kind of food scraps are good for composting?", "What can I throw in my compost bin?"
    {"id": "hobbies.compost.what_goes_in",
     "any": ["scraps", "food waste", "kitchen waste", "peels", "what can i compost", "what can go in",
             "what goes in", "what should go in", "what can i put", "what should i put", "what to put",
             "what can i throw", "what do i put", "what foods", "what food", "which foods", "what kind of food",
             "what kinds of food", "good for compost*", "good to compost", "ok to compost", "okay to compost",
             "safe to compost"],
     "also": [_COMPOST],
     "not": ["not put", "not go", "not belong", "should not", "never", "avoid", "keep out", "bad for",
             "off limits", "compostable", "smell*", "stink*", "flies", "rats", "mice", "how long", "indoor*",
             "apartment", "worm*", "eggshell*", "coffee", "tea", "paper", "cardboard",
             # one item asked about has its own entry (hobbies.compost.meat_dairy)
             "meat", "fish", "bones", "chicken", "dairy", "cheese", "milk", "yogurt", "butter", "oil", "grease",
             "leftovers", "cooked food"],
     "answers": ["Most fruit and vegetable scraps can go in: peels, cores, tops and wilted greens, plus coffee "
                 "grounds and paper filters, tea leaves, crushed eggshells and nutshells. Chop big pieces small "
                 "so they break down faster, and cover each load with about twice as much dry browns like leaves "
                 "or shredded cardboard. Keep meat, fish, dairy and oily food out, since they smell and draw "
                 "pests."]},
    {"id": "hobbies.compost.greens_browns",
     "any": ["greens and browns", "browns and greens", "greens", "browns", "green material*", "brown material*",
             "green and brown", "brown and green", "carbon to nitrogen", "nitrogen", "carbon", "ratio"],
     "also": [_COMPOST],
     "answers": ["Greens are wet, nitrogen-rich materials: fruit and vegetable scraps, coffee grounds, tea leaves, "
                 "fresh grass clippings and plant trimmings. Browns are dry, carbon-rich ones: dry leaves, straw, "
                 "shredded cardboard, newspaper and wood chips. Aim for about two to three parts browns to one part "
                 "greens; too many greens make a pile slimy and smelly, too many browns make it slow."]},
    {"id": "hobbies.compost.using",
     "any": ["use my compost", "use the compost", "use finished compost", "use compost", "using compost", "use it",
             "do with my compost", "do with the compost", "do with finished compost", "do with it",
             "apply compost", "spread compost", "how much compost", "add compost", "adding compost",
             "put compost on", "compost on my garden", "compost as fertilizer", "compost as mulch"],
     "also": [_COMPOST],
     "not": ["compostable"],
     "answers": ["Spread 2 to 5 cm (1 to 2 inches) of finished compost over your beds in spring or fall and fork it "
                 "lightly into the top layer, or use it as mulch around plants. For pots, mix about one part compost "
                 "with three parts potting mix, and give hungry crops like tomatoes and squash an extra handful "
                 "mid-season. A thin layer raked over the lawn helps it too."]},
    {"id": "hobbies.compost.eggshells",
     "any": ["eggshell*", "egg shells", "egg shell"],
     "also": [_COMPOST],
     "answers": ["Yes, eggshells are good in compost: they add calcium and break down into the soil over time. Rinse "
                 "them so they don't draw pests, and crush them first, since whole shells take a long time to break "
                 "down."]},
    {"id": "hobbies.compost.coffee_tea",
     "any": ["coffee grounds", "coffee filters", "coffee", "tea bags", "teabags", "tea leaves", "tea"],
     "also": [_COMPOST],
     "not": ["compostable pods", "k cup*", "pods"],
     "answers": ["Yes, coffee grounds and paper filters are excellent greens, and worms love them. Loose tea leaves "
                 "and paper tea bags are fine too, but many bags contain plastic, so tear them open and compost just "
                 "the leaves if you're unsure. Mix grounds in with browns rather than dumping a thick layer."]},
    {"id": "hobbies.compost.paper",
     "any": ["cardboard", "paper", "newspaper*", "paper towel*", "napkins", "tissues", "egg carton*", "junk mail",
             "shredded paper", "pizza box*"],
     "also": [_COMPOST],
     "not": ["compostable"],
     "answers": ["Yes, plain cardboard, newspaper, paper towels, napkins and egg cartons are great browns that balance "
                 "wet kitchen scraps. Tear or shred them and soak dry cardboard, and leave out glossy magazines, "
                 "receipts, tape and anything with a plastic coating."]},
    {"id": "hobbies.compost.meat_dairy",
     "any": ["meat", "fish", "bones", "chicken", "dairy", "cheese", "milk", "yogurt", "butter", "cooking oil",
             "grease", "leftovers", "cooked food"],
     "also": [_COMPOST],
     "not": ["compostable", "chicken manure", "chickens", "fish emulsion", "fish fertilizer", "bone meal"],
     "answers": ["Keep meat, fish, bones, dairy and oily food out of a home compost pile: they rot and smell instead of "
                 "breaking down cleanly, and they attract rats, raccoons and flies. A bokashi bucket can ferment them "
                 "first, or use your city's food scrap collection if it takes them."]},
]
