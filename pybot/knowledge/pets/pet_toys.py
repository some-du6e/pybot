"""Cat and dog toy asks with a specific angle: toys for dogs that destroy everything, which chews
are safe, toys and materials to avoid, DIY toys, interactive and puzzle toys, catnip, laser
pointers, and picking a scratching post or a cat tree. Without these, they got the one generic toy
list or the pets.toys fallback row, and "What materials should I avoid?" got the toxic foods.

Answers come in cat, dog and generic wordings (by_species in pet_food.py). Asks about a toy's
materials in general ("What are some safe materials for pet toys?") stay with the examples list
pets.toy_materials; these answer what to avoid."""

from .pet_food import EATERS, NOT_EATERS, by_species
from .words import CAT, CAT_MORE, DOG, NOT_DOG

TOY = ["toy", "toys", "chew toy*", "plush*", "squeak*", "stuffed animal*", "ball", "balls"]
# Chewing the house, not toys, is a behavior ask (pets.dogs.chewing).
_HOUSE = ["furniture", "couch", "sofa", "shoes", "door*", "carpet*", "rug", "rugs", "walls", "baseboard*", "cushion*",
          "pillow*", "blanket*", "bed", "beds", "crate", "kennel"]
# What a shopper asks: buying, choosing or recommending one.
SHOP = ["looking for", "shopping for", "recommend*", "suggest*", "best", "which", "what kind", "what type", "buy",
         "buying", "good", "should i get", "look for", "choose", "choosing", "pick", "size", "how tall", "worth it",
         "options", "ideas", "need"]

ENTRIES = [
    {"id": "pets.dogs.tough_toys",
     "any": ["destroy*", "tear apart", "tears apart", "tearing apart", "tears up", "tear up", "rip apart", "rips apart",
             "ripping apart", "rips up", "rip up", "chews through", "chewed through", "chew through", "indestructible",
             "tough", "toughest", "durable", "heavy chewer*", "power chewer*", "aggressive chewer*", "strong chewer*",
             "super chewer*", "big chewer*", "shred*", "long lasting", "do not last", "does not last", "never last*",
             "will not last", "last more than", "lasts more than"],
     "also": [DOG, TOY + ["chew", "chews", "chewer", "chewers"]],
     "not": NOT_DOG + CAT + CAT_MORE + _HOUSE + ["teething", "shoe"],
     "answers": ["For a dog that destroys toys, go for tough natural rubber: the black KONG Extreme, West Paw "
                 "Zogoflex toys (replaced once if your dog breaks one) and Goughnuts, plus Tuffy toys for dogs who "
                 "love soft ones. Pick a size bigger than your dog's mouth, take toys away once they start breaking "
                 "apart, and skip anything you can't dent with a thumbnail, like antlers and hooves, which can crack "
                 "teeth."],
     "ask": "What size is your dog?",
     "weight": 0.1},
    {"id": "pets.dogs.safe_chews",
     "any": ["chew toy*", "chews", "chew", "bully stick*", "rawhide*", "antler*", "nylabone*", "dental chew*",
             "chew treat*", "yak chew*", "pig ear*", "hoof", "hooves"],
     "also": [DOG, ["safe", "safest", "unsafe", "dangerous", "bad", "ok", "okay", "good", "best", "healthy",
                    "recommend*", "which", "what kind", "what type", "suggest*", "worth"]],
     "not": NOT_DOG + CAT + CAT_MORE + _HOUSE + ["teething", "destroy*", "eat poop", "eats poop", "paw*", "itch*",
                                                 "chew on me", "chews on me", "chewing on me", "my hands", "chewing gum",
                                                 "gum"],
     "answers": ["The safest chews are firm rubber toys like the KONG Classic, sized bigger than your dog's mouth, and "
                 "dental chews with the VOHC seal, like Greenies or Whimzees. Bully sticks are fine with supervision, "
                 "while rawhide can be a choking or blockage risk for dogs that gulp. Use the thumbnail test: if you "
                 "can't dent it, like antlers, hooves or cooked bones, it can crack a tooth."],
     "ask": "How hard a chewer is your dog?",
     "weight": 0.05},
    {"id": "pets.toys.avoid",
     "any": ["avoid", "dangerous", "unsafe", "not safe", "harmful", "toxic", "hazard*", "choking", "bad"],
     "also": [EATERS, ["toy", "toys"]],
     "not": NOT_EATERS + ["food*", "plant*", "eat", "eats", "eating", "ate", "treat*", "laser*", "catnip",
                          "bad behavior", "bad habit*", "bad breath", "not that bad"],
     "answers": [by_species(
         cat=("Avoid string, yarn, ribbon, tinsel, rubber bands and hair ties, which cats love to swallow and which can "
              "tangle in their intestines, plus toys with small glued-on eyes, bells or feathers that come loose. "
              "Feather wands and string toys are fine for supervised play, then put them away. Sturdy fabric mice, "
              "crinkle balls, ping-pong balls and cardboard or sisal scratchers are safer picks."),
         dog=("Avoid toys small enough to swallow, stuffing and squeakers your dog can rip out, rope toys if they shred "
              "and eat the strings, and anything too hard to dent with a thumbnail, like antlers, hooves and cooked "
              "bones, which can crack teeth. Throw toys out once they start breaking apart, and stick to natural "
              "rubber, food-grade silicone or tightly woven cotton."),
         pet=("Avoid toys small enough to swallow, loose parts like glued-on eyes and bells, string, ribbon and rubber "
              "bands, which cats especially love to swallow, and anything too hard to dent with a thumbnail, like "
              "antlers and cooked bones, which can crack dogs' teeth. Throw toys out once they start breaking apart, "
              "and stick to natural rubber, food-grade silicone or tightly woven cotton."))],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.toys.diy",
     "any": ["diy", "homemade", "home made", "make my own", "make a toy", "make toys", "make some toys",
             "make him a toy", "make her a toy", "do it yourself", "craft*", "make at home", "from household",
             "household items", "things around the house", "stuff around the house", "cheap toys", "free toys"],
     "also": [EATERS, ["toy", "toys", "puzzle*", "enrichment", "game*", "play"]],
     "not": NOT_EATERS + ["treat*", "food", "meal*", "diet*", "recipe*", "bed", "beds", "house for", "litter*"],
     "answers": [by_species(
         cat=("Easy DIY cat toys: a paper bag or a cardboard box with a few holes cut in it, a toilet paper roll with "
              "the ends folded in and a few treats inside, a crumpled ball of paper, or an old sock knotted around a "
              "pinch of catnip. Tie strips of fabric to a stick for a wand, and put string toys away after play so "
              "she can't swallow them."),
         dog=("Easy DIY dog toys: braid strips of an old T-shirt or fleece into a tug rope, hide treats under tennis "
              "balls in a muffin tin for a puzzle, knot fleece strips through a rubber sink mat for a snuffle mat, or "
              "freeze broth and kibble in a KONG. Supervise the first few sessions and toss anything that starts "
              "coming apart."),
         pet=("Easy DIY pet toys: for dogs, braid old T-shirt strips into a tug rope or hide treats under tennis balls "
              "in a muffin tin; for cats, a paper bag, a cardboard box with holes cut in it, or a toilet paper roll "
              "with treats inside. Supervise at first, and put string toys away after play."))],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.toys.interactive",
     "any": ["interactive", "puzzle*", "brain game*", "mental stimulation", "mentally stimulat*", "enrichment",
             "treat dispens*", "treat ball*", "snuffle mat*", "lick mat*", "smart toy*", "electronic toy*",
             "automatic toy*", "brain toy*", "food puzzle*", "puzzle feeder*"],
     "also": [EATERS, TOY + ["game", "games", "feeder", "feeders", "mat", "mats"]],
     "not": NOT_EATERS + ["jigsaw*", "crossword*", "for kids", "for my kids", "for children", "for my son",
                          "for my daughter", "diy", "homemade", "home made", "avoid", "dangerous", "unsafe"],
     "answers": [by_species(
         cat=("Good interactive toys for cats are wand toys like Da Bird or the Cat Dancer, puzzle feeders such as the "
              "Catit Senses Digger, treat balls that drop kibble as they roll, and ball-track toys. Two 10 to "
              "15-minute play sessions a day, ending with a catch and a treat, keep most indoor cats happy and "
              "fit."),
         dog=("Good interactive toys for dogs are treat puzzles like the Outward Hound Nina Ottosson Dog Tornado or "
              "Hide-A-Squirrel, a KONG stuffed with wet food and frozen, snuffle mats for sniffing out kibble, and "
              "wobbling treat balls like the Bob-A-Lot. Start on the easiest level so your dog doesn't give up, and "
              "rotate a few toys so they stay interesting."),
         pet=("Good interactive toys are treat puzzles like the Nina Ottosson Dog Tornado, a frozen stuffed KONG and "
              "snuffle mats for dogs, and wand toys like Da Bird plus puzzle feeders like the Catit Senses Digger for "
              "cats. Start on an easy level so your pet doesn't give up, and rotate toys so they stay interesting."))],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.toys.eco",
     "any": ["eco friendly", "eco", "sustainable", "sustainably", "environment*", "recycled", "recyclable",
             "biodegradable", "organic", "natural", "plastic free", "green"],
     "also": [EATERS, ["toy", "toys", "chew toy*", "products", "supplies", "accessories", "gear"]],
     "not": NOT_EATERS + ["groom*", "shampoo*", "brush*", "food*", "treat*", "litter*", "flea*", "tick*",
                          "green bean*"],
     "answers": [by_species(
         cat=("Eco-friendly cat toys include felted wool balls and mice, Yeowww! toys filled with organic catnip, "
              "cardboard scratchers, and wands made of bamboo with natural feathers. Look for untreated wood, hemp, "
              "organic cotton and natural rubber, and skip glitter, plastic glued-on parts and anything with string "
              "she could swallow."),
         dog=("Eco-friendly dog toys include West Paw's Zogoflex toys, which you can send back for recycling, Beco's "
              "natural rubber and recycled-plastic toys, P.L.A.Y. plush stuffed with recycled bottles, and hemp or "
              "organic cotton rope toys. Durable toys are greener too, since they last for years instead of weeks."),
         pet=("Popular eco-friendly pet products are West Paw's recyclable Zogoflex toys, Beco's natural rubber and "
              "recycled-plastic toys, P.L.A.Y. plush stuffed with recycled bottles, felted wool cat toys, compostable "
              "poop bags and beds with recycled fill. Look for hemp, organic cotton, natural rubber and untreated "
              "wood, and pick durable toys that last."))],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.cats.catnip",
     "any": ["catnip", "cat nip", "silvervine", "silver vine"],
     # A cat word or the herb itself: outranks pet_species' treats cell ("Is it ok to give my cat catnip?").
     "also": [CAT + CAT_MORE + ["catnip", "cat nip", "silvervine", "silver vine"]],
     "not": NOT_DOG + ["grow*", "plant*", "seed*", "seeds", "garden*", "tea", "mosquito*", "repellent", "herb garden"],
     "answers": ["Catnip is safe for cats: its oil, nepetalactone, triggers a harmless high of rolling, rubbing and "
                 "zoomies that lasts about 10 minutes, then they need half an hour or more before it works again. "
                 "About half to two thirds of cats react, a trait they inherit, and kittens under about six months "
                 "rarely do. Cats that ignore catnip often love silvervine instead."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.toys.laser",
     "any": ["laser*"],
     "also": [EATERS],
     "not": NOT_EATERS + ["therapy", "treatment", "surgery", "hair removal", "printer*", "cut*", "level", "tag"],
     "answers": [by_species(
         cat=("Laser pointers are fine in short sessions if you end on a real toy or treat she can catch, since "
              "chasing a light she never catches can leave a cat frustrated. Never shine it in her eyes, and keep "
              "wand toys in the rotation, which let her finish the hunt."),
         dog=("Use a laser pointer sparingly with dogs: chasing a light they can never catch makes some dogs, "
              "especially herding breeds, obsessed with lights and shadows. If you use one, end on a real toy or "
              "treat, never shine it in their eyes, and favor fetch, tug or a flirt pole."),
         pet=("Laser pointers are fine in short sessions if you end on a real toy or treat your pet can catch, since "
              "chasing a light they never catch frustrates some cats and can make dogs obsessed with lights and "
              "shadows. Never shine it in their eyes."))],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.cats.scratching_post",
     "any": ["scratching post*", "scratch post*", "scratcher*", "scratching pad*", "sisal post*"],
     "also": [CAT + CAT_MORE + ["scratching post*", "scratcher*"], SHOP],
     "not": NOT_EATERS + DOG + ["furniture", "sofa", "couch", "carpet*", "rug", "rugs", "curtain*", "chair*", "stop*",
                                "will not use", "does not use", "won't use", "ignores", "keeps scratching",
                                "best way"],
     "answers": ["Look for a scratching post at least 30 inches (75 cm) tall so your cat can stretch out fully, with a "
                 "heavy base that doesn't wobble and rough sisal rope or fabric; the SmartCat Ultimate Scratching "
                 "Post is a favorite. Many cats also like flat cardboard scratchers. Put it near where your cat "
                 "sleeps or by the furniture it scratches, and reward it with a treat for using it."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.cats.cat_tree",
     "any": ["cat tree*", "cat tower*", "cat condo*", "cat furniture", "climbing tower*", "cat shelves",
             "cat shelf", "cat perch*", "window perch*"],
     "also": [SHOP + ["worth", "need", "tall", "height"]],
     "not": NOT_EATERS + DOG + ["stop*", "scratching the", "scratches the", "best way", "fell", "fall*"],
     "answers": ["Pick a cat tree that doesn't wobble when your cat leaps onto it: a wide, heavy base, sisal-wrapped "
                 "posts and a perch or bed at the top, ideally by a window so it can watch birds. Trees taller than "
                 "about 5 feet are best anchored to the wall. Frisco and Go Pet Club are popular budget picks, and "
                 "wall shelves are a good option if floor space is tight."],
     "ask": "",
     "weight": 0.15},
]
