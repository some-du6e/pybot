"""Small fact tables for grade-school asks that come in many forms (task #267): how long a wild
or farm animal lives ("How long do owls live?", "What's the lifespan of an elephant?"), which
foods are rich in a nutrient ("What foods are high in vitamin D?"), and the life cycle of a named
plant ("What is the life cycle of a sunflower?"). Pets keep their own lifespan entries in
pybot/knowledge/pets/, and iron, calcium, fiber, protein and B12 have their own food entries.
Plus a few single facts the flat val subjects missed: Earth's core, breathing in space, why
breakfast matters, why listening matters and famous sculptors. Answer first, one to three
sentences."""

# (names as they appear in a message, the lifespan answer)
_LIFESPANS = [
    (("spider", "spiders"), "Most spiders live about one to two years, though some, like tarantulas, can live 20 years "
                            "or more, and females usually outlive males."),
    (("fly", "flies", "house fly", "house flies", "housefly", "houseflies"),
     "A house fly lives only about two to four weeks, but in that time a female can lay around 500 eggs."),
    (("mosquito", "mosquitoes", "mosquitos"),
     "Adult mosquitoes live about two weeks to a month; females outlive males, and some survive the winter by "
     "hibernating in sheltered spots."),
    (("ladybug", "ladybugs", "ladybird", "ladybirds"),
     "Ladybugs usually live about a year, some up to two or three, and many spend the winter huddled together in "
     "groups."),
    (("snail", "snails"), "Garden snails live about two to five years in the wild, and pet snails can reach 10 to 15."),
    (("earthworm", "earthworms", "worm", "worms"),
     "Earthworms can live four to eight years, though most in the wild are eaten or dry out within a year or two."),
    (("ant", "ants"), "Worker ants usually live a few weeks to a few months, but queens can live for years: some black "
                      "garden ant queens have lived 28 years in captivity."),
    (("bee", "bees", "honeybee", "honeybees", "honey bee", "honey bees", "bumblebee", "bumblebees"),
     "A worker honeybee lives about five to six weeks in summer, worn out by foraging, or four to six months over "
     "winter, while the queen can live two to five years. Bumblebee workers live only a few weeks."),
    (("frog", "frogs"), "Most frogs live about 2 to 10 years in the wild, depending on the species: small tree frogs "
                        "often just a few years and bullfrogs around 8 to 10, while some live 15 to 20 years in "
                        "captivity."),
    (("toad", "toads"), "Toads usually live about 5 to 10 years in the wild, and common toads have reached 40 in "
                        "captivity."),
    (("owl", "owls"), "Small owls like barn owls usually live just 2 to 5 years in the wild, while larger ones like "
                      "great horned owls often reach 10 to 15, and owls in zoos can live 25 years or more."),
    (("eagle", "eagles", "bald eagle", "bald eagles"),
     "Bald eagles live about 20 to 30 years in the wild and up to 50 in captivity."),
    (("hummingbird", "hummingbirds"), "Most hummingbirds live about three to five years, though some have been "
                                      "recorded at over 10."),
    (("crow", "crows", "raven", "ravens"), "American crows usually live about 7 to 8 years in the wild, and some reach "
                                           "15 to 20; ravens can live even longer."),
    (("robin", "robins"), "American robins live only about two years on average, though a few reach 13."),
    (("pigeon", "pigeons"), "City pigeons usually live about three to five years, but well-kept pet and racing pigeons "
                            "can reach 15 or more."),
    (("duck", "ducks", "mallard", "mallards"), "Wild ducks like mallards can live 5 to 10 years, though many die young, "
                                               "and domestic ducks live about 8 to 12."),
    (("seagull", "seagulls", "gull", "gulls"), "Gulls can live 10 to 20 years, and some herring gulls have passed 30."),
    (("penguin", "penguins"), "Most penguins live about 15 to 20 years in the wild, and some reach 30 or more."),
    (("chicken", "chickens", "hen", "hens"), "Chickens live about five to eight years, sometimes 10 or more as pets, "
                                             "though hens lay the most eggs in their first two or three years."),
    (("cow", "cows", "cattle"), "Cows can live about 15 to 20 years, though dairy and beef cattle are usually kept only "
                                "four to six."),
    (("pig", "pigs"), "Pigs can live about 15 to 20 years, though farm pigs are usually sold for meat at about six "
                      "months."),
    (("sheep", "lamb", "lambs"), "Sheep usually live about 10 to 12 years."),
    (("goat", "goats"), "Goats usually live about 12 to 15 years, and some pet goats reach 18 or more."),
    (("deer",), "White-tailed deer usually live only about two to five years in the wild because of hunting, predators "
                "and cars, though they can reach 15 to 20 where they're protected."),
    (("squirrel", "squirrels"), "Wild tree squirrels usually live only about two to six years, since many die young to "
                                "predators and cars, but they can reach 10 or more, and up to 20 in captivity."),
    (("bat", "bats"), "Bats live surprisingly long for their size: many species reach 10 to 20 years, and one Siberian "
                      "bat was recorded at 41."),
    (("fox", "foxes"), "Red foxes usually live only about two to five years in the wild, though they can reach 10 to 14 "
                       "in captivity."),
    (("wolf", "wolves"), "Wolves live about six to eight years in the wild and up to 15 or more in captivity."),
    (("bear", "bears", "grizzly", "grizzlies", "black bear", "black bears", "polar bear", "polar bears"),
     "Black bears and grizzlies can live 20 to 25 years in the wild, though many die sooner, and polar bears about 15 "
     "to 25."),
    (("lion", "lions"), "Lions live about 10 to 14 years in the wild, males usually less than females, and up to 20 or "
                        "more in zoos."),
    (("tiger", "tigers"), "Tigers live about 10 to 15 years in the wild and up to 20 or more in zoos."),
    (("elephant", "elephants"), "Elephants live about 60 to 70 years in the wild, roughly as long as people."),
    (("giraffe", "giraffes"), "Giraffes live about 20 to 25 years in the wild."),
    (("gorilla", "gorillas"), "Gorillas live about 35 to 40 years in the wild and over 50 in zoos."),
    (("chimpanzee", "chimpanzees", "chimp", "chimps"), "Chimpanzees live about 30 to 40 years in the wild and up to 60 "
                                                       "in captivity."),
    (("monkey", "monkeys"), "It depends on the kind: small monkeys like marmosets live about 10 to 15 years, while "
                            "larger ones like baboons and capuchins can reach 30 to 45."),
    (("dolphin", "dolphins"), "Bottlenose dolphins live about 40 to 50 years in the wild, females a little longer than "
                              "males."),
    (("whale", "whales", "blue whale", "blue whales", "humpback", "humpbacks"),
     "Most large whales live 50 to 90 years: humpbacks about 50 and blue whales 80 to 90, while the bowhead whale can "
     "live over 200 years, longer than any other mammal."),
    (("shark", "sharks", "great white", "great whites"),
     "It depends on the species: many sharks live 20 to 30 years and great whites about 70, while the Greenland shark "
     "may live 250 to 500 years, the longest of any animal with a backbone."),
    (("octopus", "octopuses", "octopi"), "Most octopuses live only one to two years, and the giant Pacific octopus three "
                                         "to five; females die soon after their eggs hatch."),
    (("jellyfish",), "Most jellyfish live only a few months to a year as adults, but one tiny species, Turritopsis "
                     "dohrnii, can turn back into a young polyp and may never die of old age."),
    (("kangaroo", "kangaroos"), "Kangaroos live about 6 to 8 years in the wild, and red kangaroos can reach 20 or more "
                                "in zoos."),
    (("koala", "koalas"), "Koalas live about 10 to 13 years in the wild, females a little longer than males."),
    (("panda", "pandas", "giant panda", "giant pandas"), "Giant pandas live about 15 to 20 years in the wild and up to "
                                                         "30 or more in zoos."),
    (("zebra", "zebras"), "Zebras live about 20 to 25 years in the wild and up to 40 in zoos."),
    (("hippo", "hippos", "hippopotamus", "hippopotamuses"), "Hippos live about 40 to 50 years in the wild, sometimes "
                                                            "longer in zoos."),
    (("rhino", "rhinos", "rhinoceros", "rhinoceroses"), "Rhinos live about 35 to 50 years, depending on the species."),
    (("camel", "camels"), "Camels live about 40 to 50 years."),
    (("cheetah", "cheetahs"), "Cheetahs live about 10 to 12 years in the wild and up to 17 to 20 in zoos."),
    (("leopard", "leopards"), "Leopards live about 12 to 17 years in the wild and over 20 in zoos."),
    (("sea turtle", "sea turtles"), "Sea turtles often live 50 years or more: they take 20 to 30 years just to grow up, "
                                    "and some may pass 80."),
    (("flamingo", "flamingos", "flamingoes"), "Flamingos live about 20 to 30 years in the wild, and some in zoos have "
                                              "passed 60."),
    (("crocodile", "crocodiles", "alligator", "alligators"),
     "Crocodiles and alligators often live 30 to 50 years in the wild and can pass 70 in captivity."),
]
_ANIMAL_WORDS = sorted({w for names, _ in _LIFESPANS for w in names})

# (names, which foods have it) for nutrients without their own entry
_NUTRIENTS = [
    (("vitamin d",), "Oily fish like salmon, trout, sardines and mackerel are the best food sources, followed by egg "
                     "yolks, mushrooms grown under UV light, and fortified milk, plant milks, orange juice and cereals. "
                     "Food alone rarely gives enough, so sunlight on your skin does most of the work, and many doctors "
                     "suggest a 10 to 25 microgram (400 to 1,000 IU) supplement in winter."),
    (("vitamin c",), "Bell peppers (especially red), oranges and other citrus, kiwis, strawberries, broccoli, Brussels "
                     "sprouts, papaya, tomatoes and potatoes are all good sources; one red pepper or two kiwis covers a "
                     "whole day's need of about 75 to 90 mg. Heat breaks vitamin C down, so raw or lightly steamed "
                     "vegetables keep the most."),
    (("vitamin a", "beta carotene", "beta-carotene"),
     "Orange and dark green foods are full of it: sweet potatoes, carrots, pumpkin, butternut squash, spinach, kale, "
     "cantaloupe, mangoes and apricots give beta-carotene, which the body turns into vitamin A, while liver, eggs, "
     "milk, cheese and oily fish have it ready-made. One sweet potato covers more than a day's need."),
    (("vitamin e",), "Nuts and seeds lead the list, especially sunflower seeds, almonds and hazelnuts, followed by wheat "
                     "germ, sunflower and safflower oils, peanut butter, spinach, broccoli, avocado and kiwi. A small "
                     "handful of almonds gives about half a day's need."),
    (("vitamin k",), "Leafy greens are packed with it: kale, spinach, collards, Swiss chard, broccoli, Brussels sprouts "
                     "and lettuce, plus peas, soybeans and smaller amounts in eggs, cheese and meat. If you take a "
                     "blood thinner like warfarin, keep your vitamin K intake steady rather than avoiding it."),
    (("folate", "folic acid"), "Leafy greens like spinach and asparagus, beans, lentils, chickpeas, peas, broccoli, "
                               "Brussels sprouts, avocado, oranges and fortified bread and cereals are good sources. "
                               "Anyone who could become pregnant is advised to take a 400 microgram folic acid "
                               "supplement too, since it helps prevent birth defects."),
    (("potassium",), "Potatoes and sweet potatoes with the skin, beans and lentils, bananas, avocados, spinach and other "
                     "leafy greens, tomatoes, dried apricots, yogurt, salmon and coconut water are all rich in it. "
                     "Adults need about 2,600 to 3,400 mg a day, and a baked potato has over 900 mg, more than twice a "
                     "banana's."),
    (("magnesium",), "Pumpkin seeds, almonds, cashews, spinach and other leafy greens, black beans, edamame, whole grains "
                     "like oats and brown rice, avocados, dark chocolate and bananas are all good sources. Adults need "
                     "about 310 to 420 mg a day, and a small handful of almonds gives about 80 mg."),
    (("zinc",), "Oysters have by far the most, followed by beef, pork, chicken, crab and lobster; plant sources include "
                "beans, chickpeas, lentils, pumpkin seeds, cashews, oats and whole grains, plus dairy. Adults need about "
                "8 to 11 mg a day, which a normal mixed diet covers."),
    (("omega 3", "omega-3", "omega 3s", "omega-3s", "omega threes", "fish oil"),
     "Oily fish are the richest source: salmon, mackerel, sardines, herring, trout and anchovies, about two servings "
     "a week. Walnuts, chia seeds, ground flaxseed, hemp seeds, soybeans and canola oil give a plant omega-3 (ALA) that "
     "the body only partly converts, so vegetarians often add an algae-based supplement."),
    (("antioxidant", "antioxidants"), "Berries, dark leafy greens, beans, nuts, dark chocolate, green tea, coffee, red "
                                      "cabbage, beets, and spices like turmeric and cinnamon are rich in antioxidants. "
                                      "A range of colorful fruits and vegetables every day gives the widest mix and "
                                      "works better than supplements."),
    (("electrolytes", "electrolyte"), "Bananas, potatoes, avocados and coconut water give potassium, dairy and leafy "
                                      "greens give calcium and magnesium, and salty foods like soup, crackers and "
                                      "pickles give sodium. For most people normal meals and water replace them, and "
                                      "sports drinks only help after long, sweaty exercise."),
]
_NUTRIENT_WORDS = sorted({w for names, _ in _NUTRIENTS for w in names})

# (names, extra sentence) for named plants; the shared life cycle comes first
_PLANTS = [
    (("sunflower", "sunflowers"), "A sunflower does all of this in one season, about 80 to 120 days, and its big flower "
                                  "head turns to follow the Sun while it's young."),
    (("bean", "beans", "bean plant", "bean plants"), "A bean plant does it in about two to three months: it sprouts in "
                                                     "a week, flowers in about six, and its pods are the fruit."),
    (("tomato", "tomatoes", "tomato plant", "tomato plants"), "A tomato plant does it in one warm season, about three to "
                                                              "four months, and the tomatoes are its fruit."),
    (("pea", "peas", "pea plant", "pea plants"), "A pea plant does it in about two months in cool weather, and the pods "
                                                 "are its fruit."),
    (("corn", "corn plant", "maize"), "Corn takes about two to four months: wind carries pollen from the tassels at the "
                                      "top to the silks below, and each silk becomes one kernel."),
    (("pumpkin", "pumpkins"), "A pumpkin vine takes about three to four months, and each pumpkin is a fruit full of "
                              "seeds."),
    (("apple tree", "apple trees"), "An apple tree takes years: it grows for 2 to 10 years before it flowers, then "
                                    "blooms every spring, bees pollinate it, and the apples ripen by fall."),
    (("oak", "oak tree", "oak trees"), "An oak takes 20 years or more before it makes its first acorns, its seeds, and "
                                       "can live for centuries."),
    (("tree", "trees"), "A tree takes years to flower for the first time, then repeats the flowering and seeding every "
                        "year of its long life."),
    (("flower", "flowers", "flowering plant", "flowering plants", "rose", "roses", "tulip", "tulips", "daisy",
      "daisies"), ""),
]
_PLANT_WORDS = sorted({w for names, _ in _PLANTS for w in names})


def _first_row(turn, rows):
    padded = " " + turn.text.replace("?", " ") + " "
    best = None
    for names, text in rows:
        for name in names:
            at = padded.find(" " + name + " ")
            if at >= 0 and (best is None or len(name) > len(best[1])):
                best = (text, name)
    return best


def _lifespan(turn, ctx):
    row = _first_row(turn, _LIFESPANS)
    return row[0] if row else ""


def _nutrient_foods(turn, ctx):
    row = _first_row(turn, _NUTRIENTS)
    return row[0] if row else ""


def _plant_cycle(turn, ctx):
    row = _first_row(turn, _PLANTS)
    if not row:
        return ""
    base = ("It goes from seed to seed: the seed germinates and sends a root down and a shoot up, the seedling grows "
            "leaves that make food from sunlight, the grown plant flowers, and once its flowers are pollinated, "
            "usually by insects or the wind, they form fruit with new seeds inside, which spread to grow new plants.")
    return base + (" " + row[0] if row[0] else "")


ENTRIES = [
    {"id": "school.animals.lifespan",
     "any": ["how long do", "how long does a", "how long does an", "how long does the", "lifespan", "life span",
             "life expectancy", "how old can", "how old do", "how many years do", "how long can"],
     "also": [_ANIMAL_WORDS,
              ["live", "lives", "lifespan", "life span", "life expectancy", "get", "survive in the wild"]],
     "not": ["dog", "dogs", "cat", "cats", "hamster*", "rabbit*", "guinea pig*", "parrot*", "goldfish", "betta",
             "horse", "horses", "tortoise*", "pet", "pets", "without", "underwater", "hold", "breath",
             "in the fridge", "outside the water", "out of water", "after", "eggs", "egg", "milk", "meat", "battery",
             "flight", "fly to", "web"],
     "answers": [_lifespan],
     "ask": ""},
    {"id": "school.nutrition.nutrient_foods",
     "any": _NUTRIENT_WORDS,
     "also": [["foods", "food", "sources", "source", "high in", "rich in", "full of", "get more", "eat for", "contain",
               "have a lot", "fruits", "vegetables", "where do i get", "where can i get", "how can i get",
               "best way to get", "natural"]],
     "not": ["dog", "cat", "pet", "deficiency symptoms", "side effects", "overdose", "too much", "how much",
             "supplement brand", "best supplement"],
     "answers": [_nutrient_foods],
     "ask": ""},
    {"id": "school.life.plant_cycle_named",
     "any": ["life cycle of a", "life cycle of an", "life cycle of the", "life cycle of", "lifecycle of a",
             "lifecycle of"],
     "also": [_PLANT_WORDS],
     "not": ["butterfly", "frog", "chicken", "insect*", "human*", "product", "software", "star"],
     "answers": [_plant_cycle],
     "ask": ""},
    {"id": "school.earth.core",
     "any": ["earth's core", "core of the earth", "center of the earth", "centre of the earth", "earth's center",
             "inner core", "outer core", "earth core", "middle of the earth"],
     "also": [["made of", "what is", "how hot", "temperature", "what's in", "consist", "like", "what makes"]],
     "not": ["journey", "movie", "book", "travel to"],
     "answers": ["Mostly iron, with some nickel: the outer core, starting about 2,900 km down, is liquid metal whose "
                 "swirling makes Earth's magnetic field, while the inner core is a solid ball about 2,400 km across, "
                 "kept solid by enormous pressure even though it's around 5,000 to 6,000 °C, about as hot as the "
                 "surface of the Sun."],
     "ask": ""},
    {"id": "school.space.breathe_in_space",
     "any": ["breathe in space", "breathe in outer space", "no air in space", "air in space", "oxygen in space",
             "space have air", "space have oxygen", "breathe on the moon", "breathe on mars", "breathing in space",
             "no oxygen in space"],
     "answers": ["Space is an almost perfect vacuum with virtually no air, so there's no oxygen to breathe and no air "
                 "pressure to keep the water in your body from boiling away. Without a suit you'd pass out in about "
                 "15 seconds, which is why astronauts carry pressurized oxygen in their space suits and live in "
                 "sealed, air-filled stations."],
     "ask": ""},
    {"id": "school.nutrition.breakfast_why",
     "any": ["breakfast important", "importance of breakfast", "need breakfast", "skip breakfast", "skipping breakfast",
             "most important meal", "eat breakfast", "eating breakfast", "breakfast really"],
     "also": [["why", "important", "bad", "should i", "really", "need", "okay", "ok", "matter", "healthy"]],
     "not": ["ideas", "recipe*", "what should i eat", "what to eat", "quick", "easy", "kids", "toddler", "in bed",
             "restaurant", "hotel"],
     "answers": ["Breakfast refuels you after the overnight fast, so a good one with protein and fiber, like eggs, "
                 "yogurt or oatmeal with fruit, gives steady energy and helps kids concentrate at school. It isn't "
                 "magic, though: adults who skip it aren't automatically less healthy, so what matters most is what "
                 "you eat over the whole day, and not arriving at lunch starving."],
     "ask": ""},
    {"id": "school.communication.listening_why",
     "any": ["listening important", "importance of listening", "listening matter", "listening matters",
             "listening skills important", "listening is important", "why is listening", "why listen",
             "why is it important to listen", "value of listening"],
     "answers": ["Because communication only works if the message lands: listening well shows respect, helps you "
                 "understand what people actually mean instead of what you assume, and heads off misunderstandings "
                 "and arguments. People are also far more willing to hear your side once they feel heard, which is "
                 "why good listeners make better friends, leaders and teammates."],
     "ask": ""},
    {"id": "school.arts.famous_sculptors",
     "any": ["famous sculptor", "famous sculptors", "great sculptors", "well known sculptor", "well known sculptors",
             "famous sculpture", "famous sculptures", "best sculptors", "greatest sculptors", "sculptors i should know"],
     "not": ["who made", "who sculpted", "who carved"],
     "answers": ["Michelangelo is the most famous, for his marble David and the Pietà; other big names are Donatello, "
                 "Bernini, Auguste Rodin (The Thinker), Camille Claudel, Alberto Giacometti, Henry Moore, Barbara "
                 "Hepworth and Louise Bourgeois, known for her giant spider Maman."],
     "ask": ""},
]
