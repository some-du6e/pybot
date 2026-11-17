"""Cause texts for whole "why" phrases: "why do zebras have stripes", "why can't penguins fly",
"what makes cats purr". The glossary takes the words after "why do/does/is/are/can't" (or after
"what makes") as the name, so each row lists the phrases people type, without the article in front.
Leave out phrases a knowledge entry already answers (sky blue, grass green, leaves change color,
ocean salty, ice floats, stars twinkle, moon shines, bread rises, seasons).
"""

CAUSES = [
    {"term": "zebra stripes", "aka": ["zebras have stripes", "zebra have stripes", "zebras have black and white stripes",
                                      "zebras striped", "zebras so stripy", "zebras stripy"], "no_plural": True,
     "cause": "Zebra stripes seem to work mainly as fly protection: biting horseflies have trouble landing on a "
              "striped coat, so zebras get far fewer bites in places where flies spread disease. The stripes may "
              "also help keep them cool and confuse predators when a herd runs, and every zebra's pattern is "
              "unique, like a fingerprint."},
    {"term": "giraffe necks", "aka": ["giraffes have long necks", "giraffes have such long necks", "giraffe have a long neck",
                                      "giraffes have a long neck", "giraffes necks so long", "giraffe neck so long",
                                      "giraffes necks long", "giraffes so tall", "giraffe so tall"], "no_plural": True,
     "cause": "Giraffes have long necks mainly to reach leaves high in acacia trees that other grazing animals can't "
              "get to, which gives them food to themselves in the dry season. Males also swing their necks to fight "
              "over mates, and a giraffe's neck, up to about 2 meters long, has just seven bones, the same number "
              "as yours."},
    {"term": "camel humps", "aka": ["camels have humps", "camels have a hump", "camel have a hump", "camels have two humps",
                                    "camel hump", "camels humps"], "no_plural": True,
     "cause": "A camel's hump stores fat, not water: up to about 35 kg of it, which the camel can live off when food "
              "is scarce in the desert. Keeping its fat in one lump instead of all over the body also helps it stay "
              "cool, and camels go a week or more without drinking because they lose very little water."},
    {"term": "purring", "aka": ["purr", "cats purr", "cat purr", "my cat purr", "cats purring", "my cat purring",
                                "kittens purr"], "no_plural": True,
     "cause": "Cats purr by rapidly twitching the muscles of their voice box, 25 to 150 times a second, as they "
              "breathe in and out. They purr most when they're content, but also to calm themselves when they're "
              "stressed, hurt or giving birth, and mother cats and kittens purr to bond with each other."},
    {"term": "hibernation", "aka": ["hibernate", "bears hibernate", "animals hibernate", "bear hibernate",
                                    "some animals hibernate"], "no_plural": True,
     "cause": "Animals hibernate to survive winter, when food is scarce and it's too cold to find enough to eat. They "
              "fatten up in autumn, then drop their heart rate, breathing and body temperature way down so they "
              "burn very little energy; a hibernating ground squirrel's heart slows from about 200 beats a minute "
              "to under 10."},
    {"term": "bird migration", "aka": ["birds migrate", "birds fly south", "animals migrate", "some birds migrate",
                                       "geese fly south", "birds fly south for winter", "birds fly south for the winter",
                                       "birds migrate south"], "no_plural": True,
     "cause": "Birds migrate to follow food and good places to raise their young. In spring they fly north, where "
              "long summer days bring a burst of insects and plants and fewer predators, then head south before "
              "winter makes food scarce; the Arctic tern travels the farthest, about 70,000 km a year."},
    {"term": "tail wagging", "aka": ["dogs wag their tails", "dogs wag their tail", "dog wag its tail", "my dog wag his tail",
                                     "my dog wag her tail", "my dog wag its tail", "dogs wag tails", "dogs wag"],
     "no_plural": True,
     "cause": "Dogs wag their tails mostly to communicate. A loose, sweeping wag usually means a happy, friendly dog, "
              "a stiff, high, fast flick can mean it's alert or tense, and a low or tucked tail signals worry or "
              "fear, so read the whole body, not just the tail."},
    {"term": "firefly light", "aka": ["fireflies glow", "fireflies light up", "firefly glow", "fireflies flash",
                                      "fireflies blink", "lightning bugs glow", "lightning bugs light up",
                                      "fireflies glow at night"], "no_plural": True,
     "cause": "Fireflies glow because of a chemical reaction in their bellies: a substance called luciferin reacts "
              "with oxygen, helped by an enzyme called luciferase, and gives off light with almost no heat. Each "
              "species flashes its own pattern to find a mate, and the glow also warns predators that fireflies "
              "taste bad."},
    {"term": "snake shedding", "aka": ["snakes shed their skin", "snakes shed their skins", "snakes shed skin",
                                       "snakes shed", "snake shed its skin", "snake shed skin"], "no_plural": True,
     "cause": "Snakes shed their skin because the outer layer doesn't grow with them, so as they get bigger they "
              "wriggle out of the old one, often in one piece, and show a larger, fresh layer underneath. Young "
              "snakes shed every few weeks and adults a few times a year, which also gets rid of parasites."},
    {"term": "chameleon color change", "aka": ["chameleons change color", "chameleons change colour",
                                               "chameleons change colors", "chameleon change color",
                                               "chameleon change colors", "chameleon change colour"], "no_plural": True,
     "cause": "Chameleons change color mostly to communicate and control their temperature, not just to hide. Their "
              "skin holds layers of tiny crystals they can space out or pack together, which changes how light "
              "reflects, so a calm chameleon looks green, an excited one flashes bright colors and a cold one turns "
              "darker to soak up heat."},
    {"term": "salmon swim upstream", "aka": ["salmon go upstream", "salmon swim up river", "salmon swim upriver",
                                             "salmon swim up stream"], "no_plural": True,
     "cause": "Salmon swim upstream to lay their eggs in the same freshwater streams where they hatched, which they "
              "find by smell after years at sea. The cool gravel beds there are safer nurseries than the ocean, and "
              "most Pacific salmon die after spawning, so their bodies feed the stream their young grow up in."},
    {"term": "cat whiskers", "aka": ["cats have whiskers", "cat have whiskers", "my cat have whiskers", "cats whiskers"],
     "no_plural": True,
     "cause": "Cats use their whiskers as feelers: each one is packed with nerves at its root, so it picks up tiny "
              "touches and changes in air movement. Whiskers help a cat judge whether it can fit through a gap, sense "
              "things right in front of its face that it can't see well, and find its way in the dark."},
    {"term": "birdsong", "aka": ["birds sing", "birds chirp", "birds sing in the morning", "birds chirp in the morning",
                                 "birds sing so early", "birds sing at dawn", "birds tweet"], "no_plural": True,
     "cause": "Birds sing mainly to attract a mate and to warn rivals away from their territory, which is why the "
              "dawn chorus is loudest in spring. Usually it's the males singing, and many species learn their songs "
              "from adult birds as chicks, a bit like children learning to talk."},
    {"term": "wolves howl", "aka": ["wolf howl", "wolves howl at the moon", "wolves howl at night", "wolves howling"],
     "no_plural": True,
     "cause": "Wolves howl to talk to their pack over long distances: to gather the group before a hunt, to find each "
              "other when they're spread out, and to warn rival packs off their territory. A howl carries about 10 km "
              "in open country, and it has nothing to do with the moon; pointing their noses up just sends the "
              "sound farther."},
    {"term": "flamingo color", "aka": ["flamingos pink", "flamingos so pink", "flamingoes pink", "flamingo pink",
                                       "flamingos pink in color", "flamingos are pink"], "no_plural": True,
     "cause": "Flamingos are pink because of what they eat: algae and tiny shrimp full of reddish pigments called "
              "carotenoids, which build up in their feathers. Chicks hatch gray and turn pink over a couple of years, "
              "and a flamingo that stops getting that food slowly fades to white."},
    {"term": "penguins fly", "aka": ["penguins not fly", "penguin fly", "penguins can not fly"], "no_plural": True,
     "cause": "Penguins can't fly because their wings evolved into stiff, powerful flippers for swimming instead. "
              "Their heavy, solid bones help them dive, and their short wings can't lift their weight into the air, "
              "but underwater they fly along at up to about 35 km/h."},
    {"term": "falling leaves", "aka": ["leaves fall", "leaves to fall", "leaves fall in autumn", "leaves fall in the fall",
                                       "leaves fall off trees", "trees lose their leaves", "trees to lose their leaves",
                                       "trees drop their leaves", "leaves fall off", "leaves drop"], "no_plural": True,
     "cause": "Leaves fall in autumn because trees shed them to get through winter. Shorter days and cooler weather "
              "trigger a layer of cells to grow where each leaf stem meets the branch, cutting off its water until "
              "the leaf drops; losing leaves saves water and energy and keeps snow from breaking branches, while "
              "evergreens keep tough, waxy needles."},
    {"term": "popcorn popping", "aka": ["popcorn pop", "popcorn kernels pop", "popcorn explode", "corn pop",
                                        "kernels pop"], "no_plural": True,
     "cause": "Each popcorn kernel holds a tiny drop of water inside a hard, airtight shell. When you heat it to about "
              "180 C (355 F), the water turns to steam and builds up pressure until the shell bursts, and the soft "
              "starch inside puffs out and sets into the white, fluffy foam you eat."},
    {"term": "stale bread", "aka": ["bread go stale", "bread get stale", "bread goes stale", "bread stale",
                                    "bread gets stale", "bread go hard", "bread get hard"], "no_plural": True,
     "cause": "Bread goes stale mainly because the starch in it slowly recrystallizes and pushes out water, which "
              "makes the crumb firm and dry, not just because it dries out. It happens fastest in the fridge, so keep "
              "bread at room temperature for a couple of days or freeze it; a few minutes in a hot oven softens "
              "stale bread again."},
]
