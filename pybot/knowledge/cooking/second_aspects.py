"""Second aspects of everyday cooking topics (task #772): the cause or the timing behind a method people
already ask about (poached eggs that fall apart, soggy roast vegetables, buttercream melting in the heat,
tough pot roast), care and replacement of kitchen gear (knives in the dishwasher, how often to sharpen,
scratched non-stick pans, cutting boards), make-ahead bakes and party quantities, pot roast in a slow or
pressure cooker, simmering and freezing soup, gluten-free binders, cooking show casting, and quick
dinners from a rotisserie chicken or a can of tomatoes.

Each entry needs the aspect words and the dish or tool, so the general method entries in techniques.py,
oven.py, baking.py and equipment.py keep the plain how-to asks.
"""

from ._shared import NOT_FOOD_FOR, is_yesno

EGGS = ["egg", "eggs"]
POACH = ["poach", "poached", "poaching"]
ROAST = ["roast", "roasted", "roasting", "oven roast", "oven roasted", "sheet pan", "in the oven"]
VEG = ["vegetable", "vegetables", "veggie", "veggies", "broccoli", "cauliflower", "carrot", "carrots",
       "brussels sprouts", "potato", "potatoes", "sweet potato", "sweet potatoes", "squash", "butternut squash",
       "zucchini", "courgette", "courgettes", "asparagus", "green beans", "bell pepper", "bell peppers", "peppers",
       "onion", "onions", "parsnip", "parsnips", "beet", "beets", "beetroot", "mushroom", "mushrooms", "eggplant",
       "aubergine", "cherry tomatoes", "root vegetables"]
MEATS = ["chicken", "turkey", "beef", "pork", "lamb", "ham", "duck", "salmon", "fish", "meat", "prime rib",
         "brisket", "tenderloin"]
FROSTING = ["buttercream", "butter cream", "frosting", "icing"]
GRILL = ["grill", "grills", "grilling", "grilled", "bbq", "barbecue", "barbecuing", "grate", "grates",
         "grill grates", "cookout"]
KNIFE = ["knife", "knives", "chef's knife", "chef knife", "blade", "blades"]
NONSTICK = ["non stick", "nonstick", "teflon"]
PAN = ["pan", "pans", "skillet", "skillets", "frying pan", "frying pans", "cookware", "pot", "pots", "wok"]
BOARD = ["cutting board", "cutting boards", "chopping board", "chopping boards"]
NOT_SURFACES = ["countertop", "countertops", "counter", "counters", "island", "floor", "floors", "deck",
                "furniture", "table", "tables", "fence", "cabinet", "cabinets", "skirting"]
SHOWS = ["masterchef", "master chef", "bake off", "baking show", "great british baking show", "hell's kitchen",
         "hells kitchen", "top chef", "chopped", "nailed it", "cooking show", "cooking shows", "cooking competition",
         "cooking competitions", "baking competition", "baking competitions", "cupcake wars", "iron chef",
         "kitchen nightmares", "cooking reality show", "food network show"]
GLUTEN = ["gluten free", "without gluten", "no gluten", "celiac", "coeliac", "gluten intolerance",
          "gluten intolerant"]


def _poach_ahead(turn, ctx):
    lead = "Yes, restaurants do it all the time. " if is_yesno(turn) else ""
    return lead + ("Poach the eggs for about 2 1/2 to 3 minutes, slightly underdone, then slide them straight into a "
                   "bowl of ice water and refrigerate them in the water for up to a day. To serve, warm them in "
                   "barely simmering water for 45 to 60 seconds and pat them dry. A wide, deep pan lets you poach 4 "
                   "to 6 at once.")


def _roast_crisp(turn, ctx):
    if turn.has_any(("soggy", "mushy", "limp", "steamed", "steam", "steaming", "watery", "wet", "not crispy",
                     "not crisp", "never crispy", "never crisp", "never get crispy")):
        lead = ("Soggy roast vegetables have steamed instead of roasted, usually because the pan was crowded, the "
                "oven wasn't hot enough or the pieces went in wet. ")
    else:
        lead = "Crisp edges come from dry heat and space. "
    tail = (" Parboil potatoes for 8 minutes and shake them in the colander to rough them up first."
            if turn.has_any(("potato", "potatoes")) and not turn.has_any(("sweet potato", "sweet potatoes")) else "")
    return lead + ("Pat the vegetables dry, toss them with just enough oil to coat, and spread them in a single layer "
                   "with space between, using two pans if needed. Roast at 425 F (220 C) on a preheated sheet pan, "
                   "uncovered, turning once halfway, and salt them right before they go in." + tail)


_ROAST_TIMES = [
    (("asparagus",), "Asparagus takes 10 to 15 minutes at 425 F (220 C), depending on how thick the spears are."),
    (("green beans",), "Green beans take 15 to 20 minutes at 425 F (220 C)."),
    (("broccoli",), "Broccoli florets take 15 to 20 minutes at 425 F (220 C), until the edges are browned and crisp."),
    (("cauliflower",), "Cauliflower florets take 20 to 30 minutes at 425 F (220 C), until golden at the edges."),
    (("brussels sprouts",), "Halved Brussels sprouts take 20 to 25 minutes at 425 F (220 C); lay them cut side down "
                            "for the best browning."),
    (("zucchini", "courgette", "courgettes"), "Zucchini cut in thick half-moons takes 15 to 20 minutes at 425 F "
                                               "(220 C)."),
    (("mushroom", "mushrooms"), "Mushrooms take 15 to 20 minutes at 425 F (220 C), until their juices cook off."),
    (("cherry tomatoes",), "Cherry tomatoes take 15 to 20 minutes at 400 F (200 C), until they blister and burst."),
    (("eggplant", "aubergine"), "Eggplant in 1-inch cubes takes 20 to 25 minutes at 425 F (220 C)."),
    (("bell pepper", "bell peppers", "peppers"), "Bell pepper strips take 20 to 25 minutes at 425 F (220 C)."),
    (("sweet potato", "sweet potatoes"), "Sweet potato in 1-inch cubes takes 25 to 30 minutes at 425 F (220 C)."),
    (("butternut squash", "squash"), "Butternut squash in 1-inch cubes takes 25 to 35 minutes at 425 F (220 C)."),
    (("carrot", "carrots"), "Carrots cut in 1-inch pieces or sticks take 25 to 30 minutes at 425 F (220 C)."),
    (("parsnip", "parsnips"), "Parsnips cut in sticks take 25 to 30 minutes at 425 F (220 C)."),
    (("onion", "onions"), "Onion wedges take 25 to 30 minutes at 425 F (220 C)."),
    (("potato", "potatoes"), "Potatoes in 1-inch cubes take 35 to 45 minutes at 425 F (220 C), and halved baby "
                             "potatoes about 30."),
    (("beet", "beets", "beetroot"), "Beets in 1-inch cubes take 35 to 45 minutes at 425 F (220 C), and whole beets "
                                    "wrapped in foil 45 to 60."),
]
_DONE = " Turn them once halfway; they're done when a knife slides in easily and the edges are browned."
_GROUPS = ("Group them by how long they take at 425 F (220 C): potatoes, carrots, beets and squash need 30 to 45 "
           "minutes, Brussels sprouts, cauliflower, onions and peppers about 20 to 30, and broccoli, asparagus, "
           "zucchini and green beans 15 to 20. Put the dense ones in first and add the quick ones partway through, "
           "or cut the dense vegetables smaller so everything finishes together.")


def _roast_time(turn, ctx):
    named = [line for words, line in _ROAST_TIMES if turn.has_any(words)]
    if turn.has_any(("sweet potato", "sweet potatoes")):
        named = [n for n in named if not n.startswith("Potatoes")]
    if turn.has_any(("together", "same pan", "same tray", "same sheet", "same time", "at once", "combine",
                     "combination", "combinations", "mix of", "mixed")) or len(named) > 2:
        return _GROUPS
    if named:
        return " ".join(named) + _DONE
    return ("At 425 F (220 C), quick vegetables like asparagus, broccoli, green beans and zucchini take 15 to 20 "
            "minutes, Brussels sprouts and cauliflower 20 to 30, and dense ones like potatoes, carrots, sweet "
            "potatoes and squash cut in 1-inch pieces 25 to 45." + _DONE)


def _cake_writing(turn, ctx):
    if turn.has_any(("what should i write", "what to write", "what can i write", "what do i write", "what should it say",
                     "what to say", "ideas", "idea", "suggestions", "suggest", "funny", "cute", "what message",
                     "what words")):
        return ("Keep it short so it fits and reads from across the table: \"Happy Birthday, Name!\" is the classic, "
                "or try a playful line like \"Officially fabulous at 30\", \"Cheers to you!\" or a family inside "
                "joke. Center it with space around the edges, and let number candles show the age.")
    return ("Chill the frosted cake for 20 minutes so the surface is firm, then pipe with a small round tip (a number "
            "2 or 3) or a zip-top bag with a tiny corner snipped off, using slightly stiff frosting or melted "
            "chocolate. Trace the letters lightly with a toothpick first, practice once on parchment, and squeeze "
            "steadily while holding the tip just above the surface.")


def _grill_clean(turn, ctx):
    if turn.has_any(("rust", "rusty", "rusted")):
        return ("Scrub the rust off with steel wool or a wire brush and a paste of baking soda and water, or soak the "
                "grates for an hour in equal parts vinegar and water first. Rinse, dry them completely, rub on a thin "
                "coat of cooking oil and heat the grill for 15 minutes to season them, then oil them after each cook "
                "to keep rust away.")
    return ("Clean the grates while they're hot: preheat the grill on high for 10 to 15 minutes to burn off residue, "
            "then scrub with a stiff grill brush or a ball of crumpled foil held in tongs, and wipe them with an "
            "oiled paper towel. For heavy buildup, soak the cooled grates for an hour in hot water with dish soap "
            "and 1/2 cup of baking soda, scrub, then rinse and dry them well so they don't rust.")


def _grill_stick(turn, ctx):
    if turn.has_any(("fish", "salmon", "fillet", "fillets", "tuna", "cod", "halibut", "shrimp")):
        return ("Fish sticks most, so start with very clean, very hot grates, oil the fish itself rather than the "
                "grates, and lay it skin side down. Leave it alone for 3 to 4 minutes: it releases on its own once a "
                "crust forms, so if it resists, give it another minute. A fish basket or a sheet of oiled foil helps "
                "with delicate fillets.")
    return ("Food sticks when the grates are dirty, not hot enough, or you flip too soon. Scrape the grates clean, "
            "preheat on high for 10 to 15 minutes, then wipe them with an oiled paper towel held in tongs and brush "
            "the food lightly with oil. Leave it alone until it lets go on its own, usually 3 to 4 minutes for "
            "burgers; if it sticks, give it another minute.")


def _nonstick_oven(turn, ctx):
    lead = "Usually yes, up to a point: " if is_yesno(turn) else ""
    return lead + ("most non-stick pans are oven-safe to somewhere between 350 and 500 F (175 to 260 C), so check "
                   "the stamp on the bottom or the maker's website. Plastic or silicone handles lower the limit, glass "
                   "lids often top out around 350 F (175 C), and keep the pan out from under the broiler, since "
                   "non-stick coatings start to break down above about 500 F (260 C).")


def _soy(turn, ctx):
    if turn.has_any(("tamari",)) and not turn.has_any(("soy sauce", "soya sauce")):
        return ("Usually, yes: most tamari is brewed with little or no wheat, but check that the label says gluten-free, "
                "since a few brands add some. Coconut aminos are another safe, slightly sweeter swap for soy sauce.")
    return ("Regular soy sauce isn't gluten-free: it's brewed from soybeans and wheat. Use tamari labeled "
            "gluten-free, a certified gluten-free soy sauce, or coconut aminos, which taste a little sweeter, and "
            "watch for soy sauce hidden in teriyaki, hoisin, marinades and takeout stir-fries.")


def _lentils(turn, ctx):
    if turn.has_any(("substitute", "instead", "swap", "replace")):
        return ("Brown and green lentils swap for each other freely. Red lentils break down into a soft puree, so use "
                "them only where that texture works, like dal or a thick soup, and cut the cooking time to 15 to 20 "
                "minutes. For a salad that keeps its shape, French green (Puy) or black beluga lentils are best.")
    return ("Red and yellow lentils are split and hulled, so they cook in 15 to 20 minutes and melt into a soft "
            "puree, perfect for dal and soups. Brown and green lentils hold their shape loosely and take 20 to 30 "
            "minutes, good for stews and veggie burgers. French green (Puy) and black beluga lentils stay firm and "
            "peppery after 25 to 30 minutes, the best choice for salads and sides.")


def _make_ahead(turn, ctx):
    if turn.has_any(("freeze", "freezing", "frozen", "freezer")):
        lead = "Yes, it freezes beautifully. " if is_yesno(turn) else ""
        return lead + ("Assemble it unbaked in a freezer-safe dish, wrap it well and freeze it for up to 3 months. "
                       "Thaw it overnight in the fridge and bake as usual plus about 15 minutes, or bake it from "
                       "frozen, covered, at 375 F (190 C) for about 1 1/2 hours, then uncovered for 15 minutes.")
    return ("You can assemble it up to 2 days ahead: cover it tightly and refrigerate it unbaked. Bake it straight "
            "from the fridge at 375 F (190 C), covered with foil for 45 to 50 minutes, then uncovered for 15 to 20, "
            "until it's bubbling and 165 F (74 C) in the center. Let it rest 15 minutes before cutting so the "
            "slices hold.")


def _quantities(turn, ctx):
    if turn.has_any(("pasta", "spaghetti", "noodles")):
        return ("Plan about 3 1/2 to 4 ounces (100 g) of dry pasta per person for a main course, or about 2 ounces "
                "(55 g) as a side. A 1-pound (450 g) box feeds about 4 as a main, and add a little extra for big "
                "eaters or a buffet.")
    if turn.has_any(("rice",)):
        return ("Plan about 1/2 cup (90 g) of uncooked rice per person for a main, or 1/4 to 1/3 cup as a side; "
                "it roughly triples as it cooks. For 10 people as a side, 3 cups of dry rice is plenty.")
    if turn.has_any(("salad",)):
        return ("Plan about 1 1/2 to 2 cups of loose salad greens (30 to 45 g) per person as a side, with roughly "
                "2 tablespoons of dressing each, and a bit more if salad is one of only a few dishes.")
    if turn.has_any(("appetizer", "appetizers", "finger food", "finger foods", "hors d'oeuvres", "canapes",
                     "snacks")):
        return ("Plan 4 to 6 bites per person if the appetizers come before a meal, and 10 to 12 per person if "
                "they're the whole meal. Five or six kinds is plenty, and make extra of the cheapest, like chips "
                "and dip, bread or veggies.")
    if turn.has_any(("meat", "chicken", "pork", "beef", "brisket", "ham", "pulled pork", "burgers")):
        return ("Plan about 1/2 pound (225 g) of boneless meat or chicken per person when it's the main, or 3/4 to "
                "1 pound (340 to 450 g) bone-in, and about 1/3 pound each when you serve two meats. Kids and light "
                "eaters need about half that.")
    return ("Plan about 1 to 1 1/2 pounds (450 to 700 g) of food per adult in total. That's roughly 1/2 pound "
            "(225 g) of meat or other protein if there's one main, about 1/2 cup each of two or three sides, a roll, "
            "and one or two desserts. Make a little extra of the cheap fillers, like bread, pasta and salad, since "
            "people take more at a buffet.")


def _pot_roast_appliance(turn, ctx):
    lead = "Yes. " if is_yesno(turn) else ""
    if turn.has_any(("instant pot", "pressure cooker", "pressure cook", "pressure cooking", "pressure cooked")):
        return lead + ("Brown a 3 to 4 pound (1.4 to 1.8 kg) chuck roast on the saute setting, add 1 cup (240 ml) of "
                       "broth, and cook on high pressure for 60 to 75 minutes, about 20 minutes per pound, then let "
                       "the pressure release naturally for 15 minutes. Add carrots and potatoes for a second 4-minute "
                       "cook so they don't turn to mush.")
    return lead + ("Brown the chuck roast in a hot pan first for flavor, then set it on onions, carrots and potatoes "
                   "with about 1 cup (240 ml) of broth and cook it on low for 8 to 10 hours or on high for 5 to 6, "
                   "until it pulls apart easily with a fork.")


def _soup_time(turn, ctx):
    if turn.has_any(("bone broth",)):
        return ("Simmer bone broth gently for a long time: about 8 to 12 hours for chicken bones and 12 to 24 for beef "
                "bones, topping up the water as needed. Roasting the bones first and adding a splash of vinegar give "
                "a deeper flavor and more gelatin.")
    if turn.has_any(("chicken", "turkey")):
        return ("With bone-in chicken pieces, simmer gently for about 1 1/2 hours, or about 1 hour with boneless "
                "breasts, until the meat pulls off easily; for a rich broth from a carcass or bones, give it 3 to 4 "
                "hours. Keep it at a bare simmer with the lid ajar, skim the foam early, and add noodles or rice "
                "only for the last 8 to 10 minutes.")
    if turn.has_any(("beef", "oxtail", "lamb")):
        return ("Beef soups need about 1 1/2 to 2 1/2 hours at a gentle simmer for stew meat to turn tender; add "
                "potatoes and carrots for the last 30 to 40 minutes so they keep their shape.")
    if turn.has_any(("bean", "beans", "split pea", "split peas", "lentil", "lentils")):
        return ("Lentil soups need about 25 to 40 minutes, and split pea or dried bean soups 1 to 2 hours at a gentle "
                "simmer, until the peas or beans are completely soft. Season with salt toward the end.")
    return ("Most vegetable soups need only 20 to 30 minutes at a gentle simmer once the liquid goes in, until the "
            "vegetables are tender. Bean and split pea soups take 1 to 2 hours, chicken soup about 1 1/2, and beef "
            "soups 1 1/2 to 2 1/2.")


def _soup_freeze(turn, ctx):
    if turn.has_any(("noodle", "noodles", "pasta", "rice", "orzo", "dumplings")):
        return ("Freeze it without the noodles or rice if you can: they keep soaking up broth and turn mushy when "
                "thawed. Freeze the soup on its own for up to 3 months, then cook fresh noodles while it reheats, or "
                "cook them separately and add them to each bowl.")
    if turn.has_any(("cream", "creamy", "milk", "dairy", "cheese", "chowder")):
        return ("Cream and milk can separate in the freezer, so freeze the soup before you add the dairy, then stir it "
                "in while you reheat. Already made? Freeze it anyway and whisk it well as it warms; most of the "
                "texture comes back.")
    lead = "Yes, most soups freeze well for 2 to 3 months. " if is_yesno(turn) else "Most soups freeze well for 2 to 3 months. "
    return lead + ("Cool it quickly, ladle it into airtight containers or flat freezer bags with an inch of headspace, "
                   "and label them. Thaw it overnight in the fridge or reheat it gently from frozen until steaming "
                   "hot. Potatoes can turn grainy, and noodles, rice and cream are best added when you reheat.")


def _egg_count(turn, ctx):
    if turn.has_any(("fewer eggs", "less eggs", "less egg", "one less egg", "one egg less", "fewer egg", "skip an egg",
                     "leave out an egg", "only one egg", "only have one egg", "only had one egg")):
        return ("One egg fewer gives a more tender but crumblier, flatter cake that may sink in the middle. Replace "
                "it with 3 tablespoons of milk, yogurt or applesauce to keep the batter's moisture, and expect a "
                "slightly denser crumb.")
    if turn.has_any(("extra egg", "more eggs", "an extra egg", "another egg", "one more egg", "too many eggs",
                     "extra eggs", "add an egg", "adding an egg", "extra yolk", "extra egg yolk", "extra yolks")):
        return ("An extra egg makes a cake richer and sturdier: the extra protein sets a tighter crumb, so it rises a "
                "little higher but can turn spongy, dense or eggy if you overdo it. An extra yolk instead adds "
                "richness and moisture without the rubbery texture, while an extra white makes it lighter but "
                "drier.")
    return ("Eggs bind the batter, trap air so it rises, add moisture and fat from the yolk, and set into the cake's "
            "structure as it bakes. That's why an eggless cake needs a stand-in like yogurt, applesauce or a flax "
            "egg, and why one egg too many makes it dense and spongy.")


def _protein_breakfast(turn, ctx):
    if turn.has_any(("no eggs", "without eggs", "not eggs", "is not eggs", "besides eggs", "other than eggs",
                     "except eggs", "hate eggs", "do not like eggs", "allergic to eggs", "egg free", "egg allergy",
                     "sick of eggs", "tired of eggs", "beyond eggs", "no egg", "without egg")):
        return ("Greek yogurt is the easy winner, with about 15 to 20 grams of protein per cup: top it with berries, "
                "nuts or granola. Cottage cheese on toast or with fruit, overnight oats made with milk and a scoop of "
                "protein powder or peanut butter, a tofu scramble, smoked salmon on a bagel, or a smoothie with milk, "
                "yogurt and peanut butter all give 20 grams or more.")
    return ("Eggs are the classic: two or three scrambled with cheese, or an omelet with spinach and ham, give about "
            "20 grams of protein. Greek yogurt with nuts and berries, cottage cheese with fruit, overnight oats made "
            "with milk and peanut butter, or a breakfast burrito with eggs, beans and cheese are quick ways to hit 20 "
            "to 30 grams.")


def _audition(turn, ctx):
    if turn.has_any(("bake off", "baking show", "great british baking show")):
        return ("Applications open on the Love Productions website, usually in the autumn before filming. After an "
                "online form you get a phone interview, then bring two of your bakes to an audition, bake on camera "
                "and meet the show's psychologist. You must be an amateur baker, 16 or older and living in the UK, "
                "with no professional training.")
    if turn.has_any(("top chef", "chopped", "iron chef", "hell's kitchen", "hells kitchen")):
        return ("Shows like Top Chef, Chopped and Hell's Kitchen cast working chefs: you apply online when the casting "
                "call opens, with your cooking experience, photos and a short video, and shortlisted chefs go "
                "through interviews, a cooking test and background checks. Restaurant experience is usually "
                "expected, and you must be free for several weeks of filming.")
    return ("You apply online when casting opens, usually months before filming: a long questionnaire plus photos of "
            "your dishes and often a short video. Shortlisted cooks are invited to a casting day to bring a finished "
            "dish for tasting, then interviews and background checks follow. MasterChef takes amateur home cooks "
            "aged 18 and up (8 to 13 for MasterChef Junior), and you need to be free for several weeks of filming.")


def _scripted(turn, ctx):
    if turn.has_any(("bake off", "baking show", "great british baking show")):
        return ("Bake Off is one of the most genuine: the bakers really bake against the clock, the technical "
                "recipes are deliberately sparse, and the judging is real. Each episode takes a whole weekend to film, "
                "so the time limits are real but the tent days are long, and editing shapes who seems to struggle.")
    return ("The cooking is real: contestants actually cook within the time limits and the judges really taste the "
            "food. But like most reality TV it's produced, so drama gets heightened through casting, editing and "
            "interviews, and a challenge may take far longer to film than it looks. Hell's Kitchen plays up the "
            "yelling most, though its dinner services are served to real guests.")


def _gf_crumbly(turn, ctx):
    if turn.has_any(("gritty", "sandy", "grainy")):
        return ("Gritty gluten-free bakes mean the rice flour hasn't absorbed enough liquid. Let the dough or batter "
                "rest for 30 minutes to an hour before baking, and choose a finely milled blend; a spoonful of extra "
                "liquid or an extra egg yolk helps too.")
    if turn.has_any(("spread", "spreads", "spreading", "flat")):
        return ("Gluten-free cookie dough spreads because nothing holds it together while the butter melts. Chill the "
                "dough for at least an hour, add 1/4 teaspoon of xanthan gum per cup of flour if your blend lacks it, "
                "and bake on a cool tray lined with parchment.")
    return ("Gluten-free flour has nothing to hold it together, so add a binder: about 1/4 teaspoon of xanthan gum per "
            "cup of flour for cookies (skip it if your blend already has it), plus an extra egg yolk for moisture. "
            "Let the dough rest in the fridge for 30 minutes so the flour hydrates, take them out while the centers "
            "still look a little soft, and let them firm up on the tray for 10 minutes before moving them.")


ENTRIES = [
    {"id": "cooking.aspect.poach_falls_apart",
     "any": ["fall apart", "falls apart", "falling apart", "fell apart", "break apart", "breaks apart",
             "breaking apart", "wispy", "stringy", "feathery", "spread", "spreads", "spreading", "spread out",
             "messy", "watery", "lose their shape", "lose shape", "loses its shape", "hold their shape",
             "hold together", "stay together", "keep their shape", "go everywhere", "goes everywhere",
             "disintegrate", "disintegrates", "fall to pieces"],
     "also": [POACH, EGGS],
     "not": NOT_FOOD_FOR,
     "answers": ["Usually the eggs aren't fresh enough: older eggs have thin, runny whites that drift off in wisps. "
                 "Crack each egg into a fine sieve for a few seconds to drain the watery part, keep the water at a "
                 "bare simmer rather than a boil, add a splash of vinegar, and slide the egg in gently from a small "
                 "cup. Cook it for 3 minutes and lift it out with a slotted spoon."]},
    {"id": "cooking.aspect.poach_time",
     "any": ["how long", "how many minutes", "minutes", "cooking time", "runny yolk", "runny yolks", "jammy",
             "soft yolk", "soft yolks", "firm yolk", "firm yolks", "set yolk", "hard yolk", "when are they done",
             "when is it done", "know when", "tell when", "done"],
     "also": [POACH, EGGS],
     "not": NOT_FOOD_FOR + ["fall apart", "falls apart", "falling apart", "wispy", "stringy", "ahead of time",
                            "in advance", "make ahead", "reheat", "microwave"],
     "answers": ["About 3 minutes in barely simmering water gives a set white with a runny yolk; go 4 minutes for a "
                 "jammy, just-set yolk and 5 to 6 for a firm one. The egg is ready when the white is opaque all over "
                 "and the yolk still jiggles as you lift it with a slotted spoon."]},
    {"id": "cooking.aspect.poach_ahead",
     "any": ["ahead of time", "in advance", "make ahead", "ahead", "the night before", "the day before",
             "for a crowd", "for a group", "for a party", "for a lot of people", "batch", "a dozen",
             "several at once", "at once", "at the same time", "reheat", "reheating", "keep warm", "keep them warm"],
     "also": [POACH, EGGS],
     "not": NOT_FOOD_FOR,
     "weight": 0.1,
     "answers": [_poach_ahead]},
    {"id": "cooking.aspect.roast_veg_crisp",
     "any": ["soggy", "mushy", "limp", "steamed", "steaming", "watery", "wet", "not crispy", "not crisp",
             "never crispy", "never crisp", "never get crispy", "crispy", "crispier", "crisp", "crunchy"],
     "also": [ROAST, VEG],
     "not": NOT_FOOD_FOR + MEATS + ["crackling", "air fryer", "fried", "frying", "chips", "fries"],
     "answers": [_roast_crisp]},
    {"id": "cooking.aspect.roast_veg_time",
     "any": ["how long", "how many minutes", "minutes", "cooking time", "roasting time", "how much time",
             "together", "same pan", "same tray", "same sheet", "same time", "at once", "combine", "combination",
             "combinations"],
     "also": [ROAST, VEG],
     "not": NOT_FOOD_FOR + MEATS + ["soggy", "mushy", "air fryer", "fridge", "last", "leftover", "leftovers",
                                    "reheat", "temperature", "what temperature", "how hot", "degrees"],
     "weight": 0.15,
     "answers": [_roast_time]},
    {"id": "cooking.aspect.frosting_heat",
     "any": ["melt", "melts", "melting", "melted", "slide", "slides", "sliding", "slid", "slip", "slipping",
             "droop", "drooping", "droopy", "sag", "sagging", "sweat", "sweating", "the heat", "in the heat",
             "summer heat", "heat wave", "heatwave", "hot day", "hot weather", "hot room", "hot kitchen", "too hot",
             "summer", "outdoor", "outdoors", "warm room", "warm cake", "still warm", "too warm", "warm weather",
             "warm day", "humid", "humidity", "in the sun", "direct sun", "sunny"],
     "also": [FROSTING],
     "not": NOT_FOOD_FOR + ["melted butter", "melt the butter", "melting the butter", "melted chocolate",
                            "melt the chocolate", "ice cream", "hot chocolate", "hot cross", "glass", "window",
                            "windows", "car", "skin", "glaze", "melt the frosting", "store bought"],
     "answers": ["Buttercream is mostly butter, which softens at about 75 F (24 C), so a cake that's still slightly "
                 "warm or a hot room makes it slump and slide. Frost only a completely cooled cake, chill it for 20 "
                 "to 30 minutes after frosting so it sets, and keep it in the fridge until shortly before serving, "
                 "out of direct sun. For a hot day or an outdoor party, swap half the butter for vegetable "
                 "shortening, or use Swiss meringue buttercream or chocolate ganache, which hold up much better."]},
    {"id": "cooking.aspect.cake_writing",
     "any": ["write", "writing", "written", "lettering", "letters", "message", "words", "a name", "her name",
             "his name", "their name", "name on", "names on", "pipe a name", "pipe words"],
     "also": [["cake", "cakes", "cupcake", "cupcakes"]],
     "not": NOT_FOOD_FOR + ["card", "cards", "poem", "speech", "caption", "instagram", "email", "text", "recipe book",
                            "cookbook", "blog", "review", "essay", "song", "letter to", "story", "menu", "invitation",
                            "invitations", "sign"],
     "weight": 0.15,
     "answers": [_cake_writing]},
    {"id": "cooking.aspect.grill_grates_clean",
     "any": ["grill grates", "grill grate", "grates", "grill", "grills", "bbq", "barbecue", "grill rack",
             "grill racks", "cooking grates"],
     "also": [["clean", "cleaning", "cleaned", "scrub", "scrubbing", "rust", "rusty", "rusted", "gunk", "gunky",
               "grease", "greasy", "burnt on", "burned on", "baked on", "build up", "buildup", "residue", "dirty",
               "grime", "grimy", "degrease"]],
     "not": NOT_FOOD_FOR + ["oven", "ovens", "stove", "stovetop", "fireplace", "grater", "grill pan", "george foreman",
                            "air fryer", "teeth", "engine", "shirt", "clothes", "clothing", "stain", "stains",
                            "carpet", "couch", "jeans", "fabric", "laundry", "patio", "deck", "hands"],
     "answers": [_grill_clean]},
    {"id": "cooking.aspect.grill_sticking",
     "any": ["stick", "sticks", "sticking", "stuck", "tear", "tears", "tearing", "ripping"],
     "also": [GRILL, ["burger", "burgers", "patty", "patties", "chicken", "fish", "salmon", "steak", "steaks", "meat",
                      "food", "kebab", "kebabs", "skewers", "shrimp", "vegetables", "veggies", "pork chops", "sausages",
                      "hot dogs", "tofu", "fillet", "fillets"]],
     "not": NOT_FOOD_FOR + ["stick to my diet", "stick to a diet", "stick to the budget", "chopsticks",
                            "stick of butter", "skewer sticks", "grill pan", "nonstick pan", "non stick pan"],
     "answers": [_grill_stick]},
    {"id": "cooking.aspect.knife_dishwasher",
     "any": ["dishwasher", "dish washer", "dishwashers", "dishwasher safe"],
     "also": [KNIFE],
     "not": ["load", "loading", "unload", "unloading", "pocket knife", "butter knife", "butter knives"],
     "answers": [lambda turn, ctx: ("Better not, at least for good kitchen knives: " if is_yesno(turn) else
                                    "Keep good kitchen knives out of it: ") + (
         "the heat, harsh detergent and knocking against other dishes dull and chip the edge, and they crack wooden "
         "handles, even on knives sold as dishwasher safe. Wash them by hand with warm soapy water right after use, "
         "dry them straight away, and store them in a block, on a magnetic strip or in blade guards.")]},
    {"id": "cooking.aspect.knife_sharpen_often",
     "any": ["how often", "how frequently", "how regularly", "how many times", "when should i", "when do i",
             "when to", "how do i know when", "how can i tell", "need sharpening", "needs sharpening",
             "need to be sharpened", "needs to be sharpened", "time to sharpen"],
     "also": [["sharpen", "sharpening", "sharpened", "hone", "honing", "honed", "sharpener", "whetstone", "dull",
               "blunt", "sharp"], KNIFE],
     "not": ["pencil", "pencils", "scissors", "mower", "lawn", "axe", "chainsaw", "skates", "pocket knife",
             "hunting knife"],
     "answers": ["Hone it with a steel every few uses, or each time you cook, to straighten the edge, and sharpen it "
                 "properly two to four times a year if you cook most days. When it slides off a tomato skin or tears "
                 "a sheet of paper instead of slicing it cleanly, it's time to sharpen."]},
    {"id": "cooking.aspect.nonstick_oven",
     "any": ["oven", "in the oven", "oven safe", "ovenproof", "oven proof", "broiler", "broil", "under the grill"],
     "also": [NONSTICK, PAN],
     "not": ["toaster oven", "microwave", "dishwasher"],
     "answers": [_nonstick_oven]},
    {"id": "cooking.aspect.nonstick_replace",
     "any": ["scratched", "scratch", "scratches", "scratching", "flaking", "flake", "flakes", "flaked", "peeling",
             "peel", "peels", "chipped", "chipping", "worn", "worn out", "wearing off", "coming off", "replace",
             "replacing", "throw out", "throw away", "toss", "get rid of", "how long do", "how long does",
             "how long should", "lifespan", "new one"],
     "also": [NONSTICK, PAN],
     "not": ["car", "phone", "screen", "oven", "dishwasher"],
     "answers": ["Once the coating is deeply scratched, flaking or peeling, or food sticks even with oil, it's time "
                 "for a new pan: small flakes aren't considered harmful if swallowed, but the pan has lost what made "
                 "it useful. With everyday use, most non-stick pans last about 3 to 5 years. Wooden or silicone "
                 "utensils, medium heat and hand washing help the next one last longer."]},
    {"id": "cooking.aspect.board_separate",
     "any": ["separate", "separate boards", "two cutting boards", "two boards", "two chopping boards", "same board",
             "same cutting board", "one board", "one cutting board", "different boards", "different cutting boards",
             "different chopping boards", "raw meat", "raw chicken", "raw fish", "cross contamination",
             "color coded", "colour coded"],
     "also": [BOARD + ["board", "boards"]],
     "not": NOT_SURFACES + ["types of", "what type", "which type", "what kind", "kinds of", "material", "materials"],
     "answers": ["Raw meat, poultry and fish can carry salmonella, E. coli and campylobacter, and juices left on a "
                 "board can spread them to foods you won't cook, like salad, fruit or bread. Keep one board, ideally "
                 "plastic so it can go in the dishwasher, just for raw meat and another for produce and ready-to-eat "
                 "food; color-coded boards make it foolproof. With only one board, cut the vegetables first and "
                 "scrub it in hot soapy water after the meat."]},
    {"id": "cooking.aspect.board_replace",
     "any": ["replace", "replacing", "replaced", "throw out", "throw away", "toss it", "get rid of", "how long do",
             "how long does", "how long should", "lifespan", "new one", "deep grooves", "grooves", "knife marks",
             "knife scars", "scratched", "scratches", "worn", "warped", "cracked", "split"],
     "also": [BOARD],
     "not": NOT_SURFACES,
     "answers": ["Replace a plastic board once it has deep knife grooves you can't scrub clean, since bacteria hide in "
                 "them; with daily use that's often every year or two, or sooner if it warps or stains. A wooden "
                 "board can last for decades: sand out deep cuts, oil it monthly, and retire it only if it cracks or "
                 "splits."]},
    {"id": "cooking.aspect.board_wood_clean",
     "any": ["clean", "cleaning", "sanitize", "sanitise", "sanitizing", "sanitising", "disinfect", "disinfecting",
             "wash", "washing", "care for", "take care of", "maintain", "maintaining", "oil", "oiling", "season",
             "seasoning", "smell", "smells", "smelly", "stain", "stains", "stained", "mold", "moldy", "mould"],
     "also": [["wooden", "wood", "bamboo", "maple", "walnut", "acacia", "teak", "olive wood"],
              BOARD + ["board", "boards", "butcher block"]],
     "not": NOT_SURFACES + ["surfboard", "skateboard", "snowboard", "keyboard", "dashboard", "cardboard", "clipboard",
                            "floorboards", "board game", "board games", "spoon", "spoons"],
     "answers": ["Scrub it with hot, soapy water right after use, rinse, dry it with a towel and stand it upright so "
                 "both sides air out; never soak it or put it in the dishwasher, which warps and cracks wood. After "
                 "raw meat, sanitize it with undiluted white vinegar or 1 tablespoon of bleach per gallon (4 liters) "
                 "of water, then rinse. Rub coarse salt with half a lemon over stains and smells, and oil it once a "
                 "month with food-grade mineral oil."]},
    {"id": "cooking.aspect.soy_sauce_gluten",
     "any": ["soy sauce", "soya sauce", "shoyu", "teriyaki", "tamari"],
     "also": [GLUTEN + ["gluten", "wheat"]],
     "answers": [_soy]},
    {"id": "cooking.aspect.lentil_types",
     "any": ["red lentils", "green lentils", "brown lentils", "black lentils", "yellow lentils", "french lentils",
             "puy lentils", "beluga lentils", "split lentils", "types of lentils", "kinds of lentils",
             "type of lentils", "kind of lentils", "lentil types", "varieties of lentils", "lentil varieties",
             "different lentils", "which lentils", "what lentils"],
     "also": [["difference", "differences", "different", "type", "types", "kind", "kinds", "variety", "varieties",
               "vs", "versus", "or", "compare", "which", "best", "better", "should i use", "should i buy",
               "substitute", "instead", "swap", "replace"]],
     "not": NOT_FOOD_FOR + ["grain", "grains", "rice", "quinoa", "bulgur", "couscous", "goes well", "go well",
                            "pair", "serve with", "side dish", "soak", "soaking", "protein", "calories", "iron"],
     "answers": [_lentils]},
    {"id": "cooking.aspect.lentil_soak",
     "any": ["soak", "soaking", "soaked", "presoak", "pre soak", "pre-soak"],
     "also": [["lentil", "lentils", "split peas", "split pea"]],
     "not": NOT_FOOD_FOR + ["chickpeas", "kidney beans", "black beans", "beans"],
     "weight": 0.15,
     "answers": [lambda turn, ctx: ("No, " if is_yesno(turn) else "") + (
         "lentils and split peas don't need soaking: just rinse them and pick out any grit or stones. Red lentils "
         "cook in 15 to 20 minutes and brown or green ones in 20 to 30; soaking only shaves off a few minutes and "
         "can make them mushy.")]},
    {"id": "cooking.aspect.pastry_blender",
     "any": ["pastry blender", "pastry blenders", "pastry cutter", "pastry cutters", "dough blender",
             "dough blenders"],
     "weight": 0.1,
     "answers": ["A pastry blender is a hand tool with a row of curved wires or blades on a handle. You press it "
                 "into cold butter and flour to cut the fat into pea-size pieces for pie crust, biscuits and scones, "
                 "without warming the butter with your hands. No pastry blender? Two knives, a fork, a few pulses in "
                 "a food processor, or frozen butter grated on a box grater work too."]},
    {"id": "cooking.aspect.steak_plating",
     "any": ["plate", "plating", "plated", "presentation", "present it", "presenting", "look fancy",
             "look fancier", "looks fancy", "look nice", "looks nice", "look elegant", "look impressive",
             "look like a restaurant", "restaurant style", "restaurant quality"],
     "also": [["steak", "steaks", "filet", "filet mignon", "ribeye", "rib eye", "sirloin", "strip steak"]],
     "not": NOT_FOOD_FOR + ["license plate", "hot plate", "side dish", "sides", "what to serve", "serve with",
                            "wine"],
     "weight": 0.1,
     "answers": ["Slice the steak against the grain into thick strips and fan them, slightly overlapping, against a "
                 "neat mound of mashed potatoes or a few roasted potatoes. Add one bright vegetable like asparagus or "
                 "green beans for color, spoon the sauce or a pat of herb butter beside or under the meat rather "
                 "than over it, and finish with flaky salt and a sprig of thyme on a warm white plate."]},
    {"id": "cooking.aspect.make_ahead_bake",
     "any": ["ahead", "ahead of time", "in advance", "make ahead", "how far ahead", "how early", "the night before",
             "the day before", "a day early", "day before", "prep ahead", "assemble ahead", "freeze", "freezing",
             "frozen", "freezer", "refrigerate", "overnight"],
     "also": [["lasagna", "lasagne", "lasagnas", "baked ziti", "enchiladas", "shepherd's pie", "shepherds pie",
               "cottage pie", "casserole", "casseroles", "moussaka", "pasta bake", "baked pasta"]],
     "not": NOT_FOOD_FOR + ["leftover", "leftovers", "how long does", "how long will", "last in the fridge",
                            "keep in the fridge", "store bought", "store-bought"],
     "weight": 0.1,
     "answers": [_make_ahead]},
    {"id": "cooking.aspect.party_quantities",
     "any": ["per person", "per guest", "per head", "each person", "each guest", "how much food", "how much meat",
             "how much chicken", "how much pasta", "how much rice", "how much salad", "how much should i make",
             "how much should i cook", "how much do i need", "how much to make", "how much to cook",
             "how many pounds", "how many appetizers", "enough food", "how much pulled pork"],
     "also": [["buffet", "party", "parties", "crowd", "guests", "people", "reunion", "potluck", "gathering", "event",
               "wedding", "graduation", "cookout", "picnic", "bbq", "barbecue", "dinner party", "family dinner",
               "big family", "open house", "shower"]],
     "not": NOT_FOOD_FOR + ["cost", "price", "budget", "calories", "protein", "drink", "drinks", "alcohol", "wine",
                            "beer", "ice", "cake", "pizza", "pizzas", "turkey", "ham", "tip", "tipping", "money",
                            "waste", "wasted", "world", "country", "average", "americans", "global", "a day"],
     "weight": 0.15,
     "answers": [_quantities]},
    {"id": "cooking.aspect.pot_roast_appliance",
     "any": ["instant pot", "pressure cooker", "pressure cook", "pressure cooking", "slow cooker", "slow cook",
             "slow cooking", "crock pot", "crockpot"],
     "also": [["pot roast", "pot roasts", "chuck roast", "beef roast", "chuck"]],
     "weight": 0.1,
     "answers": [_pot_roast_appliance]},
    {"id": "cooking.aspect.braise_tough",
     "any": ["tough", "chewy", "rubbery", "stringy", "not tender", "never tender", "will not shred",
             "does not shred", "not falling apart", "not fall apart", "hard and dry", "dry and tough"],
     "also": [["pot roast", "chuck roast", "pot roasts", "brisket", "short rib", "short ribs", "beef stew",
               "stew meat", "stew", "stews", "braise", "braised", "braising", "pulled pork", "pork shoulder",
               "carnitas", "goulash", "beef cheeks", "oxtail"]],
     "not": NOT_FOOD_FOR + ["grill", "grilled", "grilling"],
     "weight": 0.15,
     "answers": ["Tough braised meat almost always needs more time, not less: the collagen in chuck, brisket and "
                 "shoulder only melts into tender meat after hours at a gentle simmer. Put the lid back on and keep "
                 "it at a bare simmer, or in a 300 F (150 C) oven, for another 30 to 60 minutes, until a fork twists "
                 "in easily, around 200 F (93 C) inside. A hard boil, or a lean cut like round or sirloin, also "
                 "leaves it tough."]},
    {"id": "cooking.aspect.soup_simmer_time",
     "any": ["how long", "how many hours", "how many minutes", "cooking time", "simmer time", "simmering time"],
     "also": [["simmer", "simmering", "simmered", "cook", "cooking", "boil", "boiling", "make", "making", "take",
               "takes"],
              ["chicken soup", "chicken noodle soup", "chicken broth", "chicken stock", "bone broth",
               "homemade broth", "homemade stock", "broth", "stock", "soup", "soups"]],
     "not": NOT_FOOD_FOR + ["fridge", "refrigerator", "freezer", "freeze", "frozen", "last", "keep", "keeps",
                            "leftover", "leftovers", "good for", "store", "storing", "sit out", "reheat",
                            "slow cooker", "crock pot", "crockpot", "instant pot", "pressure cooker", "stock market",
                            "stocks", "in stock", "can", "canned", "stay out", "room temperature", "out overnight"],
     "answers": [_soup_time]},
    {"id": "cooking.aspect.soup_freeze",
     "any": ["freeze", "freezing", "freezer", "frozen", "freezable"],
     "also": [["soup", "soups", "chicken soup", "noodle soup", "broth", "chowder", "bisque", "stew", "stews",
               "chili"]],
     "not": NOT_FOOD_FOR + ["frozen vegetables", "frozen veggies", "frozen peas", "frozen corn", "frozen chicken",
                            "from frozen chicken", "freezing cold", "freezing outside", "brain freeze"],
     "weight": 0.1,
     "answers": [_soup_freeze]},
    {"id": "cooking.aspect.cake_egg_count",
     "any": ["extra egg", "more eggs", "an extra egg", "another egg", "one more egg", "too many eggs", "extra eggs",
             "add an egg", "adding an egg", "extra yolk", "extra egg yolk", "extra yolks", "fewer eggs", "less eggs",
             "one less egg", "what do eggs do", "what does egg do", "what does an egg do", "role of eggs",
             "purpose of eggs", "why do cakes need eggs", "why eggs", "eggs do in"],
     "also": [["cake", "cakes", "batter", "baking", "bake", "cupcakes", "brownies", "cookies", "muffins",
               "sponge"]],
     "not": NOT_FOOD_FOR + ["without eggs", "no eggs", "egg substitute", "replace eggs", "instead of eggs", "vegan",
                            "allergy", "allergic"],
     "answers": [_egg_count]},
    {"id": "cooking.aspect.rotisserie_dinner",
     "any": ["rotisserie chicken", "rotisserie", "store bought chicken", "store-bought chicken",
             "already cooked chicken", "precooked chicken", "pre cooked chicken", "leftover chicken",
             "leftover roast chicken", "cooked chicken", "shredded chicken"],
     "also": [["dinner", "dinners", "meal", "meals", "make", "recipe", "recipes", "ideas", "idea", "use", "lunch",
               "do with", "turn into", "turn it into", "what can i", "what should i", "cook"]],
     "not": NOT_FOOD_FOR + ["how long", "fridge", "last", "safe", "reheat", "reheating", "freeze", "calories",
                            "protein", "price", "cost", "costco"],
     "answers": ["Shred it and dinner takes 15 minutes: chicken tacos or quesadillas with salsa and cheese, a quick "
                 "fried rice with frozen peas and an egg, creamy pasta with spinach and Parmesan, BBQ chicken "
                 "sandwiches, or grain bowls with rice, avocado and lime. Simmer the carcass with an onion and a "
                 "carrot for an easy soup broth the next day."]},
    {"id": "cooking.aspect.pasta_canned_tomatoes",
     "any": ["canned tomatoes", "can of tomatoes", "tin of tomatoes", "tinned tomatoes", "crushed tomatoes",
             "diced tomatoes", "canned tomato", "can of crushed tomatoes", "tomato passata", "passata"],
     "also": [["pasta", "spaghetti", "penne", "noodles", "rigatoni", "linguine"]],
     "not": NOT_FOOD_FOR + ["store", "storing", "last", "fridge", "healthy", "bpa", "acid", "acidic"],
     "answers": ["Make a quick marinara: warm 3 tablespoons of olive oil with 2 sliced garlic cloves and a pinch of "
                 "chili flakes, add a 28-ounce (800 g) can of crushed tomatoes and a good pinch of salt, and simmer "
                 "it for 15 to 20 minutes while the pasta cooks. Toss the drained pasta in the sauce with a splash "
                 "of pasta water, then finish with Parmesan and torn basil if you have them."]},
    {"id": "cooking.aspect.protein_breakfast",
     "any": ["protein", "high protein", "high in protein", "protein packed", "more protein", "lots of protein",
             "enough protein"],
     "also": [["breakfast", "breakfasts", "in the morning", "brekkie"]],
     "not": NOT_FOOD_FOR + ["shake", "shakes", "powder brand", "bar", "bars", "cereal brand", "how much protein",
                            "grams of protein should"],
     "answers": [_protein_breakfast]},
    {"id": "cooking.aspect.show_audition",
     "any": ["audition", "auditions", "apply", "applying", "application", "get on", "be on", "go on",
             "become a contestant", "be a contestant", "contestant on", "casting", "compete on", "sign up",
             "try out", "tryout", "tryouts"],
     "also": [SHOWS],
     "not": ["watch", "watching", "stream", "streaming", "netflix", "hulu", "who won", "winner", "tonight",
             "what time", "channel", "airs", "airing", "on tv", "who are", "who is", "who was", "favorite",
             "favourite"],
     "answers": [_audition]},
    {"id": "cooking.aspect.show_scripted",
     "any": ["scripted", "staged", "fake", "rigged", "is it real", "actually real", "really real", "real or",
             "how real", "set up", "planned out", "producers"],
     "also": [SHOWS],
     "weight": 0.15,
     "answers": [_scripted]},
    {"id": "cooking.aspect.gf_crumbly",
     "any": ["crumbly", "crumble", "crumbling", "fall apart", "falls apart", "falling apart", "fell apart",
             "dry", "gritty", "sandy", "grainy", "spread", "spreads", "spreading", "flat", "hard", "dense", "gummy",
             "fall to pieces", "do not hold", "does not hold", "hold together"],
     "also": [GLUTEN, ["cookie", "cookies", "cake", "cakes", "bread", "muffins", "brownies", "baking", "baked",
                       "bakes", "dough", "batter", "crust", "pizza", "biscuits", "scones", "cupcakes"]],
     "not": NOT_FOOD_FOR,
     "weight": 0.1,
     "answers": [_gf_crumbly]},
    {"id": "cooking.aspect.xanthan",
     "any": ["xanthan", "xanthan gum", "guar gum", "psyllium", "psyllium husk"],
     "also": [["gluten free", "gluten", "baking", "bake", "flour", "recipe", "need", "what is", "do i need",
               "substitute", "instead", "use", "how much", "bread", "cookies", "cake"]],
     "not": NOT_FOOD_FOR + ["fiber supplement", "constipation", "metamucil", "laxative"],
     "weight": 0.2,
     "answers": ["Xanthan gum is a powder made by fermenting sugar with a bacterium, and in gluten-free baking it "
                 "stands in for gluten's stretch and glue, so bakes hold together instead of crumbling. Check your "
                 "flour first, since many 1-to-1 blends already contain it. If yours doesn't, use about 1/4 teaspoon "
                 "per cup of flour for cookies, 1/2 teaspoon for cakes and muffins, and 1 to 1 1/2 teaspoons for "
                 "bread and pizza dough; psyllium husk or ground chia work in its place."]},
]
