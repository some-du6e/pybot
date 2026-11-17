"""Aquarium rows for the pet species table (pybot/modules/pet_species.py; no ENTRIES, so the
knowledge module skips this file): fish in general, goldfish, bettas, tropical community fish
and koi. "fish" needs a keeping cue (my fish, a tank, an aquarium), since fish as food is far
more common. Format in the module's docstring."""

SPECIES = [
    {"id": "fish", "cue": True,
     "keep": ["pond", "ponds"],
     "anti": ["cook", "cooked", "cooking", "grill", "grilled", "grilling", "bake", "baked", "baking", "fry", "fried",
              "frying", "eat", "eating", "recipe", "recipes", "dinner", "lunch", "meal", "meals", "fillet", "fillets",
              "salmon", "tuna", "omega", "mercury", "sushi", "seafood", "restaurant", "market", "fishing", "caught",
              "allergy", "allergies", "allergic", "taco", "tacos", "sauce", "oil", "sticks", "fingers", "chips"],
     "names": ["fish", "fishes", "pet fish", "aquarium fish", "fish tank", "fish tanks"],
     "not": ["fish oil", "fish sauce", "fish tacos", "fish taco", "fish and chips", "fish fillet", "fish fillets",
             "fish recipe", "fish recipes", "fish market", "fish stick", "fish sticks", "fish soup", "fish curry",
             "grilled fish", "fried fish", "baked fish", "cook fish", "cooking fish", "raw fish", "eat fish", "eating fish",
             "fish dish", "white fish", "oily fish", "fatty fish", "big fish", "fish out of water", "plenty of fish",
             "go fish", "fish allergy", "fish bones", "fish skin", "shell fish", "fish dinner", "fish pie", "fish cakes",
             "fish for dinner", "fish species"],
     "overview": ("The keys to healthy aquarium fish are a big enough tank with a filter, cycling it for 4 to 6 weeks "
                  "before adding fish, weekly partial water changes with dechlorinated water, and feeding only what they "
                  "eat in a couple of minutes. Pick fish that suit your tank size and each other."),
     "food": ("Feed a quality flake or pellet made for your kind of fish once or twice a day, only as much as they finish "
              "in about two minutes. Add frozen foods like bloodworms or brine shrimp a couple of times a week, and skip "
              "a day now and then."),
     "feeding": ("Feed most aquarium fish once or twice a day, only what they eat in about two minutes, and net out "
                 "leftovers. Overfeeding is the most common beginner mistake, since uneaten food fouls the water, and "
                 "healthy adult fish easily go a day or two without food."),
     "housing": ("Bigger tanks are easier: 20 gallons or more is a good beginner size, since the water stays stable. You "
                 "need a filter, a heater for tropical fish, a lid, gravel or sand, plants and hiding spots, and water "
                 "conditioner; cycle the tank for 4 to 6 weeks before adding fish."),
     "cleaning": ("Change 10 to 25% of the water every week with a gravel vacuum, using dechlorinated water at the same "
                  "temperature. Rinse the filter media in old tank water, not tap water, about once a month so the good "
                  "bacteria survive."),
     "illness": ("Signs a fish is sick include white spots (ich), clamped or ragged fins, gasping at the surface, hiding, "
                 "not eating, swimming sideways or upside down, cloudy eyes or a swollen belly. Test the water first, "
                 "since ammonia or nitrite spikes cause most illness, then treat the specific disease."),
     "health": ("Common aquarium fish problems are ich (white spots), fin rot, fungus, swim bladder trouble and ammonia "
                "poisoning, and almost all trace back to water quality. Test the water weekly, change it regularly and "
                "quarantine new fish for 2 to 4 weeks."),
     "temperature": ("Tropical fish need 75 to 80°F (24 to 27°C) with a heater, while goldfish and other coldwater fish do "
                     "best around 65 to 72°F (18 to 22°C) without one. Keep the temperature steady, since swings stress "
                     "fish."),
     "companionship": ("Choose fish that share the same water needs and temperament: peaceful community fish like tetras, "
                       "rasboras, corydoras and guppies get along, while bettas, many cichlids and some barbs can be "
                       "aggressive. Schooling fish need groups of 6 or more."),
     "lifespan": ("It varies a lot by species: guppies and tetras live about 2 to 5 years, bettas 3 to 5, and goldfish 10 "
                  "to 15 or more with good care."),
     "good_pet": ("Fish make great low-key pets: quiet, relaxing to watch and fine in small homes. They need a cycled tank "
                  "with a filter, weekly water changes and careful feeding, and a 20-gallon tank is far easier to keep "
                  "stable than a small bowl."),
     "kids": ("Fish are a good first pet for kids, who can help feed and watch them, while an adult handles water changes "
              "and testing. Pick hardy fish like platies, guppies or a betta in a heated tank of 5 gallons or more, never "
              "a bowl."),
     "breeds": ("Good beginner fish are guppies, platies, mollies, zebra danios, neon tetras, corydoras catfish and bettas, "
                "all hardy and peaceful in a properly cycled tank. Goldfish are hardy too but need a much bigger "
                "coldwater tank."),
     "left_alone": ("Healthy adult fish can go two or three days without food, so a long weekend is fine. For a week or "
                    "more, use an automatic feeder or have someone feed a small pinch every other day, and skip vacation "
                    "food blocks, which can foul the water."),
     "cost": ("A beginner 20-gallon setup costs about $150 to $300 for the tank, filter, heater, lighting and decor, then "
              "roughly $10 to $30 a month for food, water conditioner and electricity."),
     "supplies": ("For a fish tank you need the tank and a lid, a filter, a heater for tropical fish, a thermometer, gravel "
                  "or sand, plants and hiding spots, water conditioner, a test kit, a gravel vacuum and fish food."),
     "toys": ("Fish don't need toys, but they do need an interesting tank: live or silk plants, caves, driftwood and open "
              "swimming space. Rearranging the decor during a water change now and then keeps them curious."),
     "vet": ("Most fish problems are handled at home by testing and fixing the water, though some vets do see fish. A good "
             "local fish store can often diagnose a problem from a water test and a photo."),
     "sleep": ("Fish do rest, usually at night: they slow down, hover in place or tuck into plants, and some fade in "
               "color. Keep the tank light on a timer for about 8 to 10 hours a day so they get a steady day and night.")},

    {"id": "goldfish", "parent": "fish",
     "names": ["goldfish", "gold fish", "fancy goldfish", "comet goldfish", "oranda", "orandas", "ryukin"],
     "not": ["goldfish crackers", "goldfish cracker", "goldfish memory", "attention span of a goldfish"],
     "overview": ("Goldfish need far more room than a bowl: a filtered tank of at least 20 gallons for one fancy goldfish, "
                  "plus about 10 more per extra fish, while commons and comets eventually need a pond. Cycle the tank "
                  "first, change 25% of the water weekly, and they can live 10 to 15 years."),
     "food": ("Feed goldfish a sinking goldfish pellet or flake once or twice a day, only what they eat in about a "
              "minute, plus blanched peas, zucchini or bloodworms as treats. Sinking food helps fancy goldfish avoid "
              "gulping air, which can cause swim bladder trouble."),
     "feeding": ("Feed goldfish once or twice a day, only as much as they finish in about a minute; they always act "
                 "hungry, so it's easy to overfeed. Skipping one day a week helps their digestion."),
     "housing": ("Goldfish grow big and make a lot of waste, so skip the bowl: one fancy goldfish needs at least 20 "
                 "gallons, plus about 10 more for each extra fish, and common or comet goldfish need 40 gallons or a "
                 "pond. Use a strong filter; they don't need a heater."),
     "cleaning": ("Goldfish are messy, so change 25 to 50% of the water every week with a gravel vacuum and dechlorinated "
                  "water at the same temperature. Rinse the filter sponge in old tank water about once a month."),
     "lifespan": ("Goldfish often live 10 to 15 years, and some pass 20, in a big filtered tank or pond. The short lives "
                  "people expect come from small bowls and dirty water."),
     "temperature": ("Goldfish are coldwater fish and do well at about 65 to 72°F (18 to 22°C) without a heater; just "
                     "avoid sudden swings and keep the tank away from radiators and direct sun."),
     "companionship": ("Goldfish are social and do best with other goldfish of a similar type: keep fancies with fancies, "
                       "since fast commons outcompete them for food. Don't mix them with tropical fish, which need warmer "
                       "water."),
     "illness": ("Signs of a sick goldfish include white spots (ich), clamped fins, red streaks, floating or sinking "
                 "trouble, gasping at the surface or lying on the bottom. Test the water first, since ammonia and nitrite "
                 "spikes cause most problems, then do a partial water change."),
     "health": ("Goldfish commonly get swim bladder problems (floating or sinking), ich, fin rot and ammonia burns, almost "
                "always from small tanks, overfeeding or poor water. A big filtered tank, weekly water changes and "
                "sinking food prevent most of it."),
     "good_pet": ("Goldfish make good pets if you give them space: they're hardy, friendly and learn to recognize you, but "
                  "they grow big, are messy and need a filtered tank of 20 gallons or more, not a bowl. They can live 10 "
                  "to 15 years.")},

    {"id": "betta", "parent": "fish",
     "names": ["betta", "bettas", "betta fish", "beta fish", "siamese fighting fish", "fighting fish"],
     "overview": ("Bettas need a tank of at least 5 gallons with a heater set to about 78 to 80°F and a gentle filter, not "
                  "a bowl or a vase. Feed 2 to 4 betta pellets once or twice a day, change about 25% of the water weekly, "
                  "and expect 3 to 5 years."),
     "food": ("Bettas are carnivores, so feed a high-protein betta pellet, about 2 to 4 pellets once or twice a day, plus "
              "frozen bloodworms or brine shrimp a couple of times a week. Their stomach is about the size of their eye, "
              "so it's easy to overfeed."),
     "feeding": ("Feed a betta about 2 to 4 pellets once or twice a day, roughly what fits in the size of his eye, and "
                 "skip one day a week. Remove anything he doesn't eat within a couple of minutes."),
     "housing": ("A betta needs at least 5 gallons, with a heater keeping 78 to 80°F (25 to 27°C), a gentle filter, a lid "
                 "since they jump, and soft plants or a leaf hammock to rest on. Cups and bowls stress them and shorten "
                 "their lives."),
     "temperature": ("Bettas are tropical fish and need 78 to 80°F (25 to 27°C), so use an adjustable heater even in a warm "
                     "room. Cold water makes them sluggish and prone to disease."),
     "companionship": ("Male bettas must never share a tank with another male, since they fight, and they nip long-finned "
                       "fish like guppies. In 10 gallons or more, peaceful tank mates like snails, corydoras or ember "
                       "tetras often work."),
     "cleaning": ("In a filtered 5-gallon betta tank, change about 25% of the water weekly with dechlorinated water at the "
                  "same temperature and vacuum the gravel. Unfiltered tanks need far more frequent changes, one reason a "
                  "filter matters."),
     "lifespan": "Bettas usually live 3 to 5 years, sometimes longer, in a heated, filtered tank of 5 gallons or more.",
     "illness": ("Signs of a sick betta include ragged or shrinking fins (fin rot), white spots (ich), a gold dusting "
                 "(velvet), bulging eyes, lying on the bottom, clamped fins or not eating. Check the heater and water "
                 "first, then treat the specific problem."),
     "health": ("Common betta health problems are fin rot, ich, velvet, swim bladder trouble from overfeeding, and popeye, "
                "nearly always linked to cold or dirty water. A heated, filtered tank of 5 gallons or more and careful "
                "feeding prevent most of them."),
     "toys": ("Bettas like places to explore and rest: live or silk plants, a betta log or cave, a leaf hammock near the "
              "surface, and a floating ping-pong ball to push around. They dislike strong currents and sharp plastic "
              "plants."),
     "good_pet": ("Bettas make good beginner fish: colorful, curious and hardy, and they can learn to recognize you. They "
                  "need a heated, filtered tank of at least 5 gallons, and a male must live without another male."),
     "sleep": ("Bettas sleep at night and nap during the day, often resting on a leaf, a plant or the tank floor, and some "
               "lose a little color while they sleep. A leaf hammock near the surface gives them a favorite spot."),
     "not_eating": ("A betta that stops eating usually has water that's too cold or dirty, so check the heater (78 to 80°F) "
                    "and do a partial water change first. Bettas can go a few days without food, but if it lasts longer, "
                    "or he has fin damage or bloating, treat the illness.")},

    {"id": "tropical_fish", "parent": "fish",
     "names": ["tropical fish", "guppy", "guppies", "neon tetra", "neon tetras", "tetra", "tetras", "platy", "platies",
               "molly fish", "mollies", "swordtail", "swordtails", "zebra danio", "zebra danios", "danio", "danios",
               "corydoras", "cory catfish", "angelfish", "gourami", "gouramis", "rasbora", "rasboras", "pleco", "plecos",
               "cichlid", "cichlids", "community tank", "community fish"],
     "overview": ("A tropical community tank needs a heater keeping 75 to 80°F, a filter, a tank of at least 20 gallons for "
                  "most beginner fish, and 4 to 6 weeks of cycling before you add fish. Add fish a few at a time, keep "
                  "schooling species in groups of 6 or more, and change about 20% of the water weekly."),
     "housing": ("For tropical fish, start with a tank of at least 20 gallons, a heater set to about 76 to 78°F, a filter "
                 "rated for the tank, a lid and light, and plants and hiding spots. Cycle it for 4 to 6 weeks before "
                 "adding fish."),
     "companionship": ("Neon tetras, rasboras, corydoras and other schooling fish need groups of at least 6 or they get "
                       "stressed. Mix peaceful species of similar size, and keep fin nippers like tiger barbs away from "
                       "long-finned guppies and angelfish."),
     "lifespan": ("Most tropical community fish live 2 to 5 years: guppies about 2, neon tetras up to 5 or more, and "
                  "angelfish and plecos often 10 or longer."),
     "food": ("Most community fish do well on a quality tropical flake or micro-pellet once or twice a day, only what they "
              "eat in about two minutes, with frozen bloodworms or brine shrimp as a treat and sinking wafers for bottom "
              "feeders like corydoras."),
     "temperature": ("Most tropical community fish need 75 to 80°F (24 to 27°C), so use an adjustable heater with a "
                     "thermometer and keep the temperature steady.")},

    {"id": "koi", "parent": "fish",
     "names": ["koi", "koi fish", "koi pond", "koi ponds"],
     "overview": ("Koi need a pond, not a tank: at least 1,000 gallons and 3 feet deep for a few fish, with strong "
                  "filtration, aeration and shade. Feed koi pellets in warm weather, cut back as the water cools, and "
                  "expect them to live 25 to 35 years or more."),
     "food": ("Feed koi a floating koi pellet once or twice a day in warm weather, what they eat in about five minutes, "
              "switching to a wheat germ food below about 60°F and stopping altogether below about 50°F, when they "
              "can't digest it."),
     "lifespan": "Koi commonly live 25 to 35 years, and some live far longer, in a large, clean, well-filtered pond.",
     "housing": ("Koi need a pond of at least 1,000 gallons, about 3 feet deep so they can escape heat, cold and "
                 "predators, with a strong filter, aeration, some shade and netting against herons."),
     "temperature": ("Koi handle cold well if the pond is deep enough not to freeze solid: keep a hole open in any ice with "
                     "a de-icer or aerator, and stop feeding when the water drops below about 50°F.")},
]
