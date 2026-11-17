"""Brewing at home as a hobby: beer and wine (format in __init__.py). Coffee and tea brewing and
the Homebrew package manager are other senses, kept out by `not`."""

_NOT_BREW = ["coffee", "espresso", "tea", "kombucha", "mac", "macbook", "terminal", "install", "package manager",
             "nintendo", "switch", "console", "bring your own", "byob"]

HOBBIES = [
    {"id": "homebrewing",
     "names": ["homebrewing", "home brewing", "homebrew", "home brew", "homebrewed", "home brewed", "homebrewer", "homebrewers", "brewing beer",
               "brew beer", "brewing my own beer", "brew my own beer", "brewing your own beer", "brew your own beer",
               "make beer", "making beer", "make my own beer", "making my own beer", "make your own beer",
               "making your own beer", "beer brewing", "beer making", "homemade beer", "home made beer", "own beer"],
     "not": _NOT_BREW,
     "take": "Homebrewing is a fun, rewarding hobby: you learn a little science, make beers you can't buy in shops "
             "and share them with friends. Start with an extract kit, which skips the trickiest steps, and keep "
             "everything spotless.",
     "start": "Start with a beginner extract kit, like those from Northern Brewer or Brewer's Best: you boil malt "
              "extract with hops, cool it, add yeast and let it ferment for about two weeks, then bottle it with a "
              "little sugar for fizz. Sanitize everything that touches the cooled beer, since infection is the most "
              "common beginner mistake.",
     "supplies": "For a first batch you need a big stockpot, a fermenting bucket with an airlock, a no-rinse "
                 "sanitizer like Star San, a thermometer, a hydrometer, an auto-siphon, a bottle capper with caps and "
                 "about 50 bottles for 5 gallons. A starter equipment kit bundles most of it for about $100 to $150.",
     "first": "A good first beer is a pale ale, amber ale, brown ale or stout from an extract kit: ales ferment at room "
              "temperature and hide small mistakes, while lagers need weeks of cold, steady fermentation.",
     "hard": "Not really: if you can follow a recipe and keep things clean, your first extract batch will very likely "
             "turn out drinkable. All-grain brewing, temperature control and lagers take more skill, and most "
             "brewers move up to them gradually.",
     "cost": "A starter equipment kit costs about $100 to $150, and each 5-gallon batch (about 50 bottles) adds $30 "
             "to $50 in ingredients, so after a few batches your beer costs less than good craft beer.",
     "time": "Brew day takes about 3 to 4 hours, then the beer ferments for about two weeks and carbonates in the "
             "bottle for another two or three, so plan on about a month from brew day to your first pint.",
     "ask": "What style of beer would you like to brew first?"},
    {"id": "winemaking",
     "names": ["winemaking", "wine making", "making wine", "make wine", "make my own wine", "making my own wine",
               "make your own wine", "making your own wine", "homemade wine", "home made wine", "home winemaking",
               "make wine at home", "making wine at home", "fruit wine", "fruit wines", "wine kit", "wine kits", "own wine"],
     "not": ["cooking with wine", "cook with wine", "sauce", "vinegar", "glass of wine", "pair", "pairing",
             "bring your own", "byob"],
     "take": "Winemaking is a satisfying, patient hobby: a kit makes about 30 bottles for a fraction of shop prices, "
             "and fruit wines from berries or apples are fun to try too. Start with a good wine kit and follow its "
             "schedule exactly.",
     "start": "Start with a wine kit, like those from Winexpert or RJS: you mix the juice with water in a sanitized "
              "bucket, add the yeast and let it ferment for one to two weeks, move it to a glass carboy to clear, "
              "then bottle it after 4 to 8 weeks. Sanitize everything and keep it at a steady 18 to 24 C (65 to 75 F).",
     "supplies": "To make wine you need a food-grade fermenting bucket, a 6-gallon glass carboy with a bung and "
                 "airlock, a no-rinse sanitizer, a hydrometer, an auto-siphon, about 30 bottles with corks and a hand "
                 "corker. A starter equipment kit bundles most of it for about $100.",
     "hard": "Not very: a kit includes every ingredient and step-by-step instructions, so a first batch is mostly "
             "sanitizing, waiting and bottling. Wine from fresh grapes or fruit takes more judgment about sugar, "
             "acid and aging.",
     "cost": "Starter equipment costs about $100, and a wine kit $60 to $200 for 30 bottles, so homemade wine works "
             "out to about $2 to $7 a bottle once you have the gear.",
     "time": "A wine kit is ready to bottle in about 4 to 8 weeks, and whites are drinkable soon after; reds taste "
             "much better after another 3 to 6 months in the bottle. Wine from fresh fruit or grapes takes longer, "
             "often 6 months to a year before it's at its best.",
     "ask": "Are you thinking of a kit or fresh fruit?"},
]
