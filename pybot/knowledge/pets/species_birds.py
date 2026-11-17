"""Bird rows for the pet species table (pybot/modules/pet_species.py; no ENTRIES, so the knowledge
module skips this file): pet birds in general, budgies, cockatiels, larger parrots, canaries,
finches and lovebirds, plus backyard chickens. "bird" and "chicken" need a keeping cue, since
wild birds and chicken dinners are far more common. Format in the module's docstring."""

SPECIES = [
    {"id": "bird", "cue": True,
     "anti": ["feeder", "feeders", "birdwatching", "binoculars", "migrate", "migration", "migrating", "wild", "garden",
              "yard", "backyard", "window", "hunting", "flu", "nest", "nests"],
     "names": ["bird", "birds", "pet bird", "pet birds", "birdie"],
     "not": ["early bird", "bird watching", "birdwatching", "bird feeder", "bird feeders", "bird seed for the garden",
             "wild bird", "wild birds", "birds eye", "bird's eye", "angry birds", "two birds", "bird flu"],
     "overview": ("Pet birds need a cage wide enough to fly or flap in, a pellet-based diet with fresh veggies, a few "
                  "hours out of the cage every day, toys to chew and forage, and an avian vet. Most are flock animals "
                  "that need daily company, and many live 10 to 30 years or more."),
     "food": ("Most pet birds do best on a pellet-based diet, about 60 to 70% of what they eat (Harrison's, Roudybush or "
              "Zupreem), plus fresh veggies every day and a little fruit. Seed-only diets lead to obesity and vitamin "
              "deficiencies, so keep seeds as treats."),
     "treats": ("Most pet birds enjoy small pieces of apple (no seeds), banana, berries, melon, grapes, carrot, broccoli, "
                "leafy greens and plain cooked rice or pasta as treats. Never give avocado, chocolate, caffeine, "
                "alcohol, onion, garlic, salty snacks or fruit pits."),
     "toxic": ("Avocado is deadly to most pet birds, and so are chocolate, caffeine, alcohol, onions, garlic, salty "
               "snacks and fruit pits or apple seeds. Fumes from nonstick (Teflon) pans, aerosols and scented candles "
               "can kill a bird too, so keep the cage away from the kitchen."),
     "housing": ("Get the biggest cage you can, wider than it is tall, with bar spacing that fits your bird (about half "
                 "an inch for budgies, three quarters to one inch for larger parrots), perches of different widths and "
                 "toys. Put it in a lively room, away from the kitchen, drafts and direct sun."),
     "illness": ("Birds hide illness, so watch for feathers fluffed up for long stretches, sitting on the cage floor, "
                 "tail bobbing as it breathes, discharge from the eyes or nostrils, changes in droppings, eating less or "
                 "sleeping more. See an avian vet promptly, since sick birds go downhill fast."),
     "vet": ("Pet birds should see an avian vet for a check-up soon after you get them and then once a year; most need "
             "no vaccines. Find an avian or exotics vet before an emergency, since many vets don't treat birds."),
     "lifespan": ("It depends on the species: budgies live about 5 to 10 years, cockatiels 15 to 20, conures 20 to 30, and "
                  "large parrots like African greys and macaws 40 to 80."),
     "companionship": ("Most pet birds are flock animals and need a few hours of social time every day, with you or with "
                       "a bird of their own kind. Budgies, lovebirds and finches often do best in pairs if you're out a "
                       "lot."),
     "toys": ("Birds need toys to chew, shred and forage: wood blocks, paper and cardboard shreddables, foraging toys with "
              "treats hidden inside, swings, ladders and bells. Rotate them weekly so they stay interesting."),
     "grooming": ("Most birds keep themselves clean but love a shallow bath dish or a gentle misting a few times a week. "
                  "Nails may need a trim every month or two, and wing clipping is a choice to discuss with an avian vet."),
     "kids": ("Budgies and cockatiels are the best birds for kids: small, gentle and easy to tame, though they need daily "
              "attention. Large parrots are loud, can bite hard and live for decades, so they suit experienced adults."),
     "good_pet": ("Birds make great pets if you have time every day: they're social and smart, and need daily attention, "
                  "a big cage, fresh food and toys. Budgies and cockatiels are good first birds, while large parrots are "
                  "a commitment of decades."),
     "sleep": ("Most pet birds need 10 to 12 hours of sleep a night in a quiet, dark room, and covering the cage helps. "
               "Too little sleep can make them cranky and lead to feather plucking."),
     "temperature": ("Pet birds are comfortable at roughly 65 to 80°F (18 to 27°C); keep them out of drafts and direct sun "
                     "and away from heaters, air conditioning vents and the kitchen."),
     "cleaning": ("Change food and water daily, replace the cage liner every day or two, and scrub perches, dishes and "
                  "the cage weekly with hot soapy water or diluted vinegar. Avoid harsh chemical cleaners and sprays "
                  "near birds."),
     "noise": ("Birds call most at dawn and dusk, and one that screams all day is usually bored or wants attention. Give "
               "more time out of the cage and foraging toys, and reward quiet moments with attention rather than "
               "answering the screams."),
     "training": ("Start with 'step up' and target training using a favorite treat like millet or a sunflower seed, in "
                  "short daily sessions. Never grab a bird; let it come to you, and keep sessions calm and positive."),
     "breeds": ("The most popular pet birds are budgies (parakeets), cockatiels, lovebirds, canaries, finches, conures and "
                "African grey parrots. Budgies and cockatiels are friendly and easy for beginners, while finches and "
                "canaries are better to watch than to handle."),
     "cost": ("A small bird like a budgie costs about $200 to $400 a year for food, toys and supplies, while a large "
              "parrot can run $1,000 or more, plus avian vet visits. A good cage costs anywhere from $100 to over $1,000 "
              "depending on size."),
     "left_alone": ("Don't leave a pet bird alone for more than about a day: it needs fresh food and water daily, and "
                    "social birds get stressed. For trips, have a bird sitter visit every day or board it with an avian "
                    "vet."),
     "supplies": ("For a bird you need a roomy cage with perches of different widths, food and water dishes, a "
                  "pellet-based diet, a cuttlebone or mineral block for small birds, toys, a bath dish and a cage cover.")},

    {"id": "budgie", "parent": "bird",
     "names": ["budgie", "budgies", "budgerigar", "budgerigars", "parakeet", "parakeets", "budgy"],
     "overview": ("Budgies are friendly, chatty little parrots that need a cage at least 18 inches wide, a pellet and "
                  "veggie diet with a little seed, toys, time out of the cage every day, and a buddy or lots of company. "
                  "They live about 5 to 10 years, sometimes up to 15."),
     "food": ("Feed budgies a mix of good pellets and a little seed, plus fresh veggies like leafy greens, broccoli, "
              "carrot and bell pepper every day. Millet spray is a treat, and a cuttlebone provides calcium."),
     "housing": ("A single budgie needs a cage at least 18 inches wide, and 30 inches or more for a pair, with bar spacing "
                 "of about half an inch, several perches of different widths and a few toys. Wider beats taller, since "
                 "they fly side to side."),
     "lifespan": ("Budgies usually live 5 to 10 years, and well-cared-for ones can reach 15. A pellet-and-veggie diet "
                  "instead of seed alone, plus daily exercise, makes a big difference."),
     "companionship": ("Budgies are flock birds and do best in pairs, especially if you're out during the day. A single "
                       "budgie can thrive with plenty of daily attention, and it often bonds more closely with you and "
                       "talks more."),
     "training": ("Tame a budgie by letting it settle for a week, then sitting by the cage and offering millet from your "
                  "hand. Once it eats from your hand, invite it to step onto your finger. Males usually talk more, and "
                  "repeating words in short daily sessions helps them learn."),
     "illness": ("Signs a budgie is sick include feathers fluffed up for long periods, sitting on the cage floor, tail "
                 "bobbing, discharge from the nostrils, changes in droppings, eating less or sleeping a lot. Budgies hide "
                 "illness, so see an avian vet quickly."),
     "toys": ("Budgies love swings, ladders, bells, shreddable paper toys and foraging toys with millet tucked inside. "
              "Rotate toys weekly and give daily time out of the cage in a bird-safe room."),
     "kids": ("Budgies are one of the best birds for kids: small, gentle and easy to tame with patience. Kids need to "
              "move calmly, and an adult should oversee feeding and cleaning."),
     "good_pet": ("Budgies make great first birds: cheerful, social, small and inexpensive, and many learn to talk. They "
                  "need daily attention, a roomy cage and a varied diet, and they live 5 to 10 years."),
     "grooming": ("Budgies keep themselves clean; offer a shallow bath dish or a gentle misting a few times a week. Their "
                  "nails may need a trim every few months if perches of different textures don't wear them down."),
     "cost": ("A budgie costs about $200 to $400 a year for food, toys and cage supplies, plus avian vet visits, and a good "
              "cage costs $60 to $150."),
     "noise": ("Budgies chatter and sing for much of the day, which is a sign of a happy bird, and they're among the "
               "quieter parrots. Constant screeching usually means boredom or loneliness.")},

    {"id": "cockatiel", "parent": "bird",
     "names": ["cockatiel", "cockatiels", "tiel", "tiels"],
     "overview": ("Cockatiels are gentle, affectionate birds that need a cage at least 20 by 20 inches, a pellet-based diet "
                  "with fresh veggies, a few hours out of the cage daily and plenty of attention. They whistle more than "
                  "they talk and live about 15 to 20 years."),
     "lifespan": ("Cockatiels usually live 15 to 20 years, and some reach 25 or more. A pellet-based diet, daily exercise "
                  "and yearly avian vet check-ups help."),
     "food": ("Feed cockatiels a pellet-based diet, about 70% of what they eat, plus fresh veggies like leafy greens, "
              "broccoli, carrot and squash daily, with seeds and millet as treats. Avoid avocado, chocolate and salty "
              "snacks."),
     "housing": ("A cockatiel needs a cage at least 20 inches wide, 20 deep and 24 tall, with bar spacing of about half to "
                 "three quarters of an inch, several perches, toys and room to spread its wings. Keep it in a lively room "
                 "away from the kitchen."),
     "training": ("Cockatiels tame easily with patience: offer millet from your hand, then teach step-up. They love "
                  "learning whistled tunes, and males often pick up a few words; short daily sessions work best."),
     "sleep": ("Cockatiels need 10 to 12 hours of sleep and can have 'night frights', thrashing in the dark after a "
               "noise; a small night-light near the cage helps."),
     "companionship": ("Cockatiels are social and need a few hours of interaction a day. A pair keeps each other company, "
                       "while a single cockatiel bonds closely with you."),
     "grooming": ("Cockatiels make a fine feather dust, so mist them or offer a bath a few times a week, and trim their "
                  "nails every month or two."),
     "good_pet": ("Cockatiels are one of the best pet birds: gentle, affectionate, quieter than most parrots, and they "
                  "whistle and sometimes talk. They need daily attention and live 15 to 20 years."),
     "kids": ("Cockatiels are great with gentle kids: they're calm, love head scratches and rarely bite hard. Younger "
              "children should hold them only with an adult around."),
     "noise": ("Cockatiels whistle and call, most at dawn and dusk or when they want company, but they're quieter than "
               "larger parrots. Loud contact calls when you leave the room are normal flock behavior.")},

    {"id": "parrot", "parent": "bird",
     "names": ["parrot", "parrots", "african grey", "african greys", "african gray", "african grays", "macaw", "macaws",
               "cockatoo", "cockatoos", "amazon parrot", "amazon parrots", "conure", "conures", "eclectus",
               "quaker parrot", "quaker parrots", "caique", "caiques"],
     "overview": ("Parrots are smart, social and loud, and they need a big cage, a pellet-based diet with fresh veggies, "
                  "several hours of interaction every day and lots of chew and foraging toys. Larger parrots live 40 to "
                  "80 years, so they're a lifelong commitment."),
     "lifespan": ("Parrots live a long time: conures about 20 to 30 years, African greys 40 to 60, and macaws and "
                  "cockatoos 50 to 80. Many outlive their owners, so plan for who would take them."),
     "food": ("Feed a pellet-based diet, about 60 to 70% of what they eat, with fresh veggies daily and some fruit, and "
              "use nuts and seeds as treats. Avoid avocado, chocolate, caffeine, alcohol, salty food and fruit pits."),
     "housing": ("A large parrot needs a big cage, at least 3 feet wide for an African grey and larger for macaws, with "
                 "bar spacing to match (about three quarters to one and a half inches), plus a play stand outside it."),
     "training": ("Parrots learn best with target training and positive reinforcement in short daily sessions with "
                  "favorite treats. African greys and Amazons are the best talkers; say words in context and repeat "
                  "them often."),
     "toys": ("Parrots need lots of destructible toys: wood, cardboard, paper and foraging toys with treats hidden "
              "inside. Rotate them weekly, since boredom leads to screaming and feather plucking."),
     "noise": ("Parrots are naturally loud, especially at dawn and dusk, and screaming beyond that is usually boredom or "
               "a bid for attention. Give foraging toys and time out of the cage, and reward quiet behavior instead of "
               "reacting to screams."),
     "good_pet": ("Parrots can be amazing companions but are demanding: they need hours of attention every day, are loud "
                  "and messy, and can live 40 to 80 years. They suit experienced owners who are home a lot."),
     "health": ("Common parrot health problems are feather plucking, often from boredom or stress, vitamin A deficiency "
                "from seed diets, obesity and respiratory infections. A pellet-based diet, plenty of enrichment and "
                "yearly avian vet checks help."),
     "kids": ("Large parrots aren't ideal for young kids: they can bite hard, are loud and need consistent handling. A "
              "budgie or cockatiel is a better first bird for a family."),
     "cost": ("Large parrots are expensive: $1,000 to $3,000 or more to buy, $500 to $1,500 for a cage, and roughly $1,000 "
              "a year for food, toys and avian vet care."),
     "companionship": ("Parrots are flock animals that need several hours of social time every day; a parrot left alone "
                       "all day often starts screaming or plucking. A second bird helps, but doesn't replace time with "
                       "you.")},

    {"id": "canary", "parent": "bird",
     "names": ["canary", "canaries"],
     "not": ["canary islands", "canary island", "canary in a coal mine", "canary in the coal mine", "canary yellow",
             "canary wharf"],
     "overview": ("Canaries are songbirds to enjoy rather than handle: give them a long flight cage, a canary seed mix or "
                  "pellets with fresh greens, and a bath dish. Males sing, especially in spring, and they live about 10 "
                  "years."),
     "lifespan": "Canaries usually live about 10 years, and sometimes up to 15 with good care.",
     "noise": ("Male canaries sing, mostly in spring and when they're healthy and content, while females chirp but rarely "
               "sing. A canary that stops singing may be molting, stressed or unwell."),
     "companionship": ("Canaries are happy living alone, and a single male often sings more; two males in one cage can "
                       "fight."),
     "housing": ("Canaries need a long flight cage, at least 24 inches long, so they can fly from end to end, with perches "
                 "at each end, bar spacing under half an inch and a bath dish."),
     "food": ("Feed a canary seed mix or canary pellets plus fresh greens, broccoli and carrot daily, with egg food "
              "during the molt and a cuttlebone for calcium."),
     "training": "Canaries prefer not to be handled; they're happiest as songbirds you enjoy watching and hearing."},

    {"id": "finch", "parent": "bird",
     "names": ["finch", "finches", "zebra finch", "zebra finches", "society finch", "society finches", "gouldian finch",
               "gouldian finches"],
     "not": ["atticus finch"],
     "overview": ("Finches are flock birds best kept in pairs or small groups in a long flight cage, and they're for "
                  "watching rather than handling. Feed a finch seed mix or pellets with fresh greens, give them a bath "
                  "dish, and expect about 5 to 10 years."),
     "companionship": "Finches should live in pairs or small groups, never alone, since they're very social with each other.",
     "lifespan": "Finches usually live 5 to 10 years; zebra finches average around 5 to 7.",
     "housing": ("A pair of finches needs a long flight cage, at least 30 inches long, with bar spacing of about a quarter "
                 "to three eighths of an inch, so they can fly rather than just hop."),
     "training": "Finches don't enjoy being handled; they're happiest flying and chattering with each other."},

    {"id": "lovebird", "parent": "bird",
     "names": ["lovebird", "lovebirds"],
     "lifespan": "Lovebirds usually live 10 to 15 years, and some reach 20.",
     "companionship": ("Despite the name, lovebirds don't need a partner to be healthy, but a single lovebird needs lots of "
                       "daily attention. A pair bonds mainly with each other, so they're less hands-on with you.")},

    {"id": "chicken", "cue": True,
     "keep": ["coop", "coops", "flock", "hens", "rooster", "roosters", "laying", "layer", "brooder", "backyard", "lay",
              "lays"],
     "anti": ["cook", "cooked", "cooking", "grill", "grilled", "grilling", "bake", "baked", "baking", "fry", "fried",
              "frying", "roast", "roasted", "boil", "boiled", "recipe", "recipes", "dinner", "lunch", "meal", "meals",
              "fridge", "freezer", "thaw", "marinate", "marinade", "breast", "breasts", "thighs", "wings", "nuggets",
              "meat", "sandwich", "salad", "soup", "broth", "stock", "restaurant", "takeout", "menu", "dish", "sauce",
              "seasoning", "oven", "pan", "crispy", "spicy", "grocery", "groceries"],
     "names": ["chicken", "chickens", "backyard chickens", "hen", "hens", "rooster", "roosters", "pullet", "pullets",
               "bantam", "bantams"],
     "not": ["chicken breast", "chicken breasts", "chicken thighs", "chicken wings", "fried chicken", "chicken soup",
             "chicken salad", "roast chicken", "rotisserie chicken", "chicken recipe", "chicken recipes", "chicken pox",
             "chicken nuggets", "chicken tenders", "chicken stock", "chicken broth", "chicken curry", "grilled chicken",
             "baked chicken", "chicken dinner", "chicken dish", "chicken sandwich", "chicken breast", "cook chicken",
             "cooking chicken", "raw chicken", "hen party", "hen do", "hen night", "spring chicken", "chicken out",
             "chickened out", "play chicken", "chicken and egg", "chicken or the egg", "chicken marinade",
             "chicken parmesan", "chicken pasta", "chicken stir fry", "chicken tikka", "chicken alfredo", "chicken meal",
             "chicken meat", "chicken jerky", "chicken liver", "chicken necks"],
     "overview": ("Backyard chickens need a predator-proof coop with about 4 square feet per bird inside and 10 in the run, "
                  "roost bars and nest boxes, layer feed with oyster shell, and fresh water every day. Keep at least "
                  "three, since they're flock animals, and check local rules on hens and roosters first."),
     "food": ("Feed laying hens a complete layer feed with about 16% protein, roughly a quarter pound per bird a day, with "
              "oyster shell on the side for strong eggshells and grit if they don't free-range. Treats like greens, "
              "scratch grains and mealworms should stay under 10% of the diet."),
     "treats": ("Chickens love leafy greens, pumpkin, berries, watermelon, cooked rice, mealworms and scratch grains, but "
                "keep treats under 10% of the diet so they still eat their layer feed. Avoid avocado, raw dry beans, "
                "chocolate, moldy food and salty scraps."),
     "toxic": ("Don't feed chickens avocado skin or pits, raw or dried beans, chocolate, green potato peels, moldy or "
               "rotten food, or salty and sugary scraps. Keep them away from foxglove, yew, nightshade and daffodils."),
     "housing": ("Plan on about 4 square feet per chicken inside the coop and 10 per bird in the run, with roost bars (8 "
                 "to 12 inches of perch per bird), one nest box per 3 or 4 hens, good ventilation, and hardware cloth "
                 "rather than chicken wire to keep out predators."),
     "eggs": ("A good laying hen produces about 250 to 300 eggs a year, roughly five or six a week, in her first two "
              "years, and laying slows in winter and as she ages. Hens don't need a rooster to lay; you only need one "
              "for fertilized eggs."),
     "companionship": ("Chickens are flock animals, so keep at least three; a lone chicken gets stressed. Quarantine new "
                       "birds for a couple of weeks, then add them gradually with a see-but-don't-touch pen for about a "
                       "week."),
     "lifespan": ("Backyard chickens usually live 5 to 10 years, though most hens lay well for only the first two or "
                  "three."),
     "illness": ("Signs a chicken is sick include a hunched posture, fluffed feathers, lethargy, not eating, a pale comb, "
                 "diarrhea, sneezing or wheezing, and hiding away from the flock. Separate a sick bird and call a vet who "
                 "treats poultry."),
     "health": ("Common backyard chicken problems are mites and lice, respiratory infections, egg binding, bumblefoot and "
                "worms. Check for mites monthly, keep the coop clean and dry, and quarantine new birds."),
     "cleaning": ("Scoop droppings from the coop every few days and do a full clean with fresh pine shavings or straw "
                  "about once a month, or use the deep litter method. A dry, well-ventilated coop prevents ammonia "
                  "buildup and disease."),
     "temperature": ("Chickens handle cold well in a dry, draft-free, well-ventilated coop, and most don't need a heat "
                     "lamp, which is a fire risk. In summer, give them shade, plenty of cool water and frozen treats."),
     "kids": ("Chickens are great with kids: friendly breeds like Buff Orpingtons and Silkies enjoy being held, and "
              "collecting eggs teaches responsibility. Kids should wash their hands after handling them, since chickens "
              "can carry salmonella."),
     "breeds": ("Popular backyard breeds are Buff Orpingtons (friendly and cold-hardy), Rhode Island Reds and Australorps "
                "(great layers), Plymouth Rocks, Leghorns (top layers but flighty) and Silkies (fluffy, gentle and great "
                "with kids)."),
     "cost": ("Backyard chickens cost roughly $15 to $30 per bird a year in feed, plus bedding and oyster shell, while a "
              "coop runs $300 to $2,000 or more depending on size and whether you build it yourself."),
     "good_pet": ("Chickens make great backyard pets: they lay eggs, eat bugs and scraps, and many breeds are friendly. "
                  "They need a secure coop, daily care and protection from predators, and they live 5 to 10 years, so "
                  "check local rules first."),
     "noise": ("Hens are fairly quiet apart from a loud egg song after laying, while roosters crow at dawn and on and off "
               "all day, which is why many towns ban them."),
     "left_alone": ("Chickens can manage a weekend with plenty of feed, water and a secure coop with an automatic door, but "
                    "someone should check on them daily to collect eggs and make sure they're safe."),
     "supplies": ("For backyard chickens you need a coop with roost bars and nest boxes, a secure run, a feeder and a "
                  "waterer, layer feed, oyster shell, grit, and bedding such as pine shavings or straw."),
     "vet": ("Backyard chickens don't usually need routine vet visits, but find a poultry vet before an emergency, and buy "
             "chicks vaccinated against Marek's disease at the hatchery.")},

    {"id": "chick", "parent": "chicken", "cue": True,
     "keep": ["coop", "brooder", "hens", "flock", "hatch", "hatched", "hatching", "incubator", "heat lamp"],
     "anti": ["flick", "movie", "movies", "date", "dating", "girl", "girls"],
     "names": ["chick", "chicks", "baby chick", "baby chicks", "baby chickens"],
     "not": ["chick flick", "chick flicks", "chick peas", "chickpeas", "chick lit"],
     "overview": ("Baby chicks need a brooder (a big tub or box) with pine shavings, a heat lamp or heat plate keeping one "
                  "side about 95°F the first week and 5 degrees cooler each week after, chick starter feed and a chick "
                  "waterer. They can move to the coop at about 6 to 8 weeks once fully feathered."),
     "food": ("Feed chicks a chick starter crumble (18 to 20% protein) from day one until about 16 to 18 weeks, then switch "
              "to layer feed. Use a shallow chick waterer, and add grit if you give them any treats."),
     "housing": ("Raise chicks in a brooder, such as a large plastic tub or stock tank, with pine shavings (not cedar), a "
                 "heat source at one end so they can move away from it, a chick feeder and waterer, and about half a "
                 "square foot per chick, more as they grow."),
     "temperature": ("Keep one side of the brooder about 95°F (35°C) in the first week, then lower it by 5 degrees each "
                     "week until they're feathered at about 6 weeks. Chicks huddled under the heat are cold, while chicks "
                     "spread far away are too hot."),
     "supplies": ("For baby chicks you need a brooder, pine shavings, a heat plate or heat lamp, a thermometer, chick "
                  "starter feed, a chick feeder and a shallow waterer.")},
]
