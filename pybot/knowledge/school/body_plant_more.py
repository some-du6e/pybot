"""More aspects of the body, health, nutrition and plants school topics (task #797, batch 2).

Body and health: foods for the immune system, whitening strips, soft or hard toothbrushes, yellow teeth,
breaths per day, cold air and breathing, stronger lungs, why muscles grow, stomach acid, the appendix,
the burn of spicy food, beans and gas, saliva, sitting all day. Nutrition: too much protein, complete
proteins and amino acids, protein powder, bento, miso soup, wasabi, whether Japanese food is healthy,
fruit at night, dried fruit. Plants: where plants store food, misting, brown leaf tips, fertilizing
houseplants, talking to plants, overwatering, sand, animals spreading seeds, seeds that need fire.
Answer first, one everyday detail, two to four sentences.
"""

_PETS = ["dog", "dogs", "dog's", "puppy", "puppies", "puppy's", "cat", "cats", "cat's", "kitten", "kittens",
         "pet", "pets"]

_HOUSEPLANTS = ["houseplant", "houseplants", "house plant", "house plants", "indoor plant", "indoor plants",
                "potted plant", "potted plants", "snake plant", "snake plants", "pothos", "succulent", "succulents",
                "cactus", "cacti", "zz plant", "peace lily", "peace lilies", "monstera", "fiddle leaf fig",
                "spider plant", "spider plants", "orchid", "orchids", "fern", "ferns", "aloe", "aloe vera",
                "jade plant", "rubber plant", "philodendron", "calathea", "money tree", "bonsai", "african violet",
                "african violets", "dracaena", "peperomia", "hoya", "anthurium"]

_PLANTISH = _HOUSEPLANTS + ["plant", "plants", "plant's", "seedling", "seedlings", "herbs", "flowers"]

_WHY = ["why", "how come", "what makes", "what causes", "reason"]


def _appendix(turn, ctx):
    words = set(turn.text.split())
    if not words.isdisjoint(("appendicitis", "burst", "pain", "hurts", "symptoms", "signs", "removed", "surgery",
                             "inflamed", "ruptured")):
        return ("Appendicitis usually starts as pain around the belly button that moves to the lower right side "
                "over a few hours and gets worse when you move, cough or press there, often with fever, nausea and "
                "no appetite. It's an emergency, since an inflamed appendix can burst, so go to the ER or call a "
                "doctor right away if that pain shows up.")
    return ("The appendix is a small, finger-shaped pouch off the large intestine, and for a long time it was "
            "thought to be useless. Scientists now think it keeps a reserve of helpful gut bacteria that can "
            "restock your gut after an illness like a bad stomach bug, and it holds immune tissue too. You can "
            "live perfectly well without it, which is why it's simply removed when it gets inflamed.")


def _amino(turn, ctx):
    words = set(turn.text.split())
    if "amino" in words and words.isdisjoint(("complete", "incomplete")):
        return ("Amino acids are the building blocks of protein: your body strings about 20 kinds together in "
                "different orders to make muscle, enzymes, hormones and more. Nine of them are essential, meaning "
                "your body can't make them, so they have to come from food, which is what a complete protein like "
                "eggs, meat, fish, dairy, soy or quinoa provides.")
    return ("A complete protein has all nine essential amino acids, the ones your body can't make on its own. "
            "Meat, fish, eggs, dairy, soy, quinoa and buckwheat are complete; most other plant proteins run low "
            "on one or two, but eating a mix over the day, like rice with beans or hummus with pita, covers "
            "them all.")


def _bento(turn, ctx):
    words = set(turn.text.split())
    if not words.isdisjoint(("ideas", "idea", "pack", "packing", "make", "making", "kid", "kids", "fill",
                             "put in")):
        return ("Fill about half the box with rice or noodles, a quarter with protein such as teriyaki chicken, "
                "salmon, a rolled omelet, edamame or tofu, and the rest with colorful sides like cherry tomatoes, "
                "broccoli, cucumber, fruit and a few pickles. Pack everything snugly so it doesn't shift, let hot "
                "food cool before closing the lid, and use silicone cups or lettuce leaves to keep wet things "
                "apart.")
    return ("A bento is a Japanese boxed meal for one: usually rice, a main like grilled salmon, karaage fried "
            "chicken or a rolled omelet, and small sides such as pickles, cooked vegetables and fruit, packed "
            "snugly in compartments. The idea is balance and variety, about half grain and the rest protein and "
            "vegetables, and in Japan people make them at home for school or work and buy them everywhere from "
            "train stations to convenience stores.")


def _sand(turn, ctx):
    words = set(turn.text.split())
    if not words.isdisjoint(("what", "which")):
        return ("Plants that like sandy, fast-draining soil include lavender, rosemary, thyme, sage, cacti and "
                "succulents, yarrow, coneflowers, black-eyed Susans and ornamental grasses, plus carrots, radishes, "
                "potatoes and watermelons in the vegetable patch. Mixing compost into sandy beds every year helps "
                "them hold water and nutrients for everything else.")
    return ("Some can. Pure sand drains so fast and holds so few nutrients that most plants struggle, but beach "
            "grasses, cacti, succulents, lavender, rosemary and many wildflowers are built for it. For a garden on "
            "sandy ground, mix in plenty of compost every year so the sand holds water and nutrients, and water "
            "little and often.")


ENTRIES = [
    {"id": "school.health.immune_foods",
     "any": ["foods", "food", "eat", "eating", "diet", "fruits", "vegetables", "drinks"],
     "also": [["immune system", "immunity", "immune"],
              ["boost", "boosts", "boosting", "help", "helps", "strengthen", "strengthens", "support", "supports",
               "good for", "best", "improve", "build up", "stronger"]],
     "not": _PETS + ["baby", "babies", "newborn", "infant", "autoimmune"],
     "weight": 0.05,
     "answers": ["No single food supercharges it, but several help it run well: citrus, kiwi, strawberries and red "
                 "peppers for vitamin C; yogurt, kefir and other fermented foods for healthy gut bacteria; nuts, "
                 "seeds and beans for zinc and vitamin E; and oily fish, eggs and mushrooms for vitamin D. A varied "
                 "diet with plenty of fruit and vegetables, plus enough sleep, does more than any supplement."]},
    {"id": "school.health.whitening_strips",
     "any": ["whitening strips", "whitening strip", "teeth whitening", "whiten my teeth", "whiten teeth",
             "whitening toothpaste", "whitestrips", "bleach my teeth", "bleaching teeth", "teeth bleaching",
             "whitening my teeth", "whitening kit", "whitening kits"],
     "also": [["bad", "safe", "harm", "harmful", "damage", "ruin", "hurt", "enamel", "sensitive", "sensitivity",
               "okay", "ok", "work", "worth", "how often", "should i", "dangerous"]],
     "not": _PETS,
     "weight": 0.05,
     "answers": ["Used as directed, whitening strips from a reputable brand are safe: the peroxide lightens stains "
                 "without stripping enamel. The common side effects are sensitive teeth and sore gums for a day or "
                 "two, so don't leave strips on longer than the box says and take breaks between courses. Skip "
                 "them if you have cavities or gum problems, and note that crowns and fillings won't whiten."]},
    {"id": "school.health.toothbrush_soft_hard",
     "any": ["soft or hard", "hard or soft", "soft toothbrush", "hard toothbrush", "medium toothbrush",
             "soft bristles", "hard bristles", "medium bristles", "firm bristles", "soft bristle", "hard bristle",
             "medium or soft", "soft or medium", "medium or hard", "hard or medium"],
     "also": [["toothbrush", "toothbrushes", "brush", "bristles", "bristle", "teeth"]],
     "not": _PETS + ["hair", "hairbrush", "paint"],
     "weight": 0.1,
     "answers": ["Soft. Dentists recommend soft bristles for almost everyone, since they clear plaque just as well "
                 "over two minutes, while hard or medium bristles can wear down enamel and push your gums back over "
                 "time. Let the bristles do the work with gentle circles rather than scrubbing, and swap the brush "
                 "out every 3 to 4 months."]},
    {"id": "school.health.yellow_teeth",
     "any": ["yellow", "yellowing", "turning yellow", "stained", "stains", "discolored", "discoloured",
             "brown stains", "not white", "so yellow"],
     "also": [["teeth", "tooth"]],
     "not": _PETS + ["baby", "toddler", "whitening strips", "whitening strip", "safe", "bad for"],
     "weight": 0.1,
     "answers": ["Two things usually cause it. Stains build up on the surface from coffee, tea, red wine, cola and "
                 "smoking, and as you get older the enamel thins so the yellower layer underneath, the dentin, shows "
                 "through. Brushing twice a day with fluoride toothpaste, rinsing with water after dark drinks and a "
                 "professional cleaning remove most surface stains, and whitening strips or a dentist's whitening "
                 "can lighten what's left."]},
    {"id": "school.body.breaths_per_day",
     "any": ["how many breaths", "how many times do we breathe", "how many times do you breathe",
             "how many times a day do we breathe", "breaths a day", "breaths per day", "breaths per minute",
             "breaths a minute", "breathing rate", "how often do we breathe", "how much do we breathe",
             "how many times does a person breathe"],
     "not": _PETS,
     "weight": 0.1,
     "answers": ["A resting adult takes about 12 to 20 breaths a minute, which adds up to roughly 17,000 to 29,000 "
                 "breaths a day, and many more when you exercise. Children breathe faster, and a newborn takes about "
                 "30 to 60 breaths a minute. Each relaxed breath moves about half a liter of air, so you breathe in "
                 "around 10,000 liters a day."]},
    {"id": "school.body.cold_air_breathing",
     "any": ["cold air", "cold weather", "in the cold", "winter air", "freezing air", "cold outside",
             "when it is cold", "in winter", "freezing weather", "cold days", "cold day"],
     "also": [["breathe", "breathing", "lungs", "lung", "chest", "airways", "throat"],
              ["hard", "harder", "burn", "burns", "burning", "hurt", "hurts", "painful", "tight", "difficult",
               "short of breath", "cough", "coughing", "sting", "stings", "why"]],
     "not": _PETS + ["see my breath", "see your breath", "see our breath", "visible", "fog", "foggy", "steam",
                     "baby", "babies", "newborn"],
     "weight": 0.1,
     "answers": ["Cold air is also very dry, and your airways have to warm and moisten every breath, which irritates "
                 "them and can make them tighten, so breathing feels harder and your chest or throat can burn, "
                 "especially when you breathe fast through your mouth while running. Breathing through your nose and "
                 "pulling a scarf or buff over your mouth warms the air first; if you wheeze or cough a lot in the "
                 "cold, ask a doctor about exercise-induced asthma."]},
    {"id": "school.body.stronger_lungs",
     "any": ["stronger lungs", "lungs stronger", "strengthen my lungs", "strengthen your lungs", "strengthen lungs",
             "strengthen the lungs", "improve my lung", "improve lung", "improve my lungs", "lungs healthy",
             "healthy lungs", "lung health", "increase lung capacity", "increase my lung capacity",
             "expand my lungs", "better lungs", "lungs better"],
     "not": _PETS + ["smoke", "smoking", "smoker", "vape", "vaping", "covid", "pneumonia"],
     "weight": 0.1,
     "answers": ["You can't grow bigger lungs, but you can make your breathing muscles and heart stronger so each "
                 "breath goes further. Regular cardio like brisk walking, running, cycling or swimming is the best "
                 "training, and breathing exercises such as slow belly breathing or breathing out through pursed "
                 "lips work the diaphragm. Not smoking and avoiding smoky or polluted air protect what you have."]},
    {"id": "school.body.muscle_growth",
     "any": ["get bigger", "grow bigger", "muscles grow", "muscle grow", "muscles bigger", "bigger muscles",
             "muscle growth", "muscles get big", "muscles get larger", "muscles grow back", "muscle grows",
             "make muscles grow", "makes muscles grow"],
     "also": [["muscle", "muscles"], _WHY + ["how do muscles", "how does muscle", "what happens", "science"]],
     "not": _PETS + ["how do i", "how can i", "how should i", "tips", "best way", "plan", "program", "routine",
                     "diet", "eat", "protein", "supplement", "supplements", "women", "teen", "teenager", "kid",
                     "calves", "glutes", "arms", "legs", "chest"],
     "weight": 0.15,
     "answers": ["Lifting heavy things strains your muscle fibers and causes tiny bits of damage. While you rest over "
                 "the next day or two, your body repairs them and adds extra protein, so each fiber gets thicker and "
                 "stronger, ready for the next load. That's why muscles grow between workouts rather than during "
                 "them, and why steady gains need enough protein, sleep and gradually heavier weights."]},
    {"id": "school.body.stomach_acid",
     "any": ["stomach acid", "gastric acid", "acid in your stomach", "acid in my stomach", "acid in the stomach",
             "hydrochloric acid", "stomach acids"],
     "not": _PETS + ["reflux", "heartburn", "too much", "burn", "burning", "medicine", "tums", "antacid",
                     "antacids", "throat", "chest", "pregnan", "pregnant", "pregnancy", "low stomach acid"],
     "weight": 0.1,
     "answers": ["Stomach acid, mostly hydrochloric acid, has two main jobs: it kills most of the germs that come in "
                 "with your food, and it switches on an enzyme called pepsin that starts breaking down protein. It's "
                 "strong, around pH 1.5 to 3.5, so the stomach protects itself with a thick layer of mucus and "
                 "replaces its lining every few days."]},
    {"id": "school.body.appendix",
     "any": ["appendix", "appendixes", "appendices", "appendicitis"],
     "not": _PETS + ["book", "books", "report", "reports", "essay", "essays", "paper", "papers", "thesis", "document",
                     "documents", "resume", "dissertation", "apa", "mla", "format*", "citation*", "cite", "chapter*",
                     "manuscript", "textbook*", "proposal*", "slides", "presentation*", "table of contents"],
     "weight": 0.1,
     "answers": [_appendix]},
    {"id": "school.body.spicy_burn",
     "any": ["spicy", "spicy food", "hot peppers", "chili", "chilli", "chilies", "chillies", "jalapeno",
             "jalapenos", "hot sauce", "capsaicin", "peppers", "hot pepper", "chili peppers"],
     "also": [["burn", "burns", "burning", "hot", "hurt", "hurts", "sting", "stings", "pain", "sweat", "sweating",
               "runny nose", "cry", "tears", "hiccups", "mouth", "tongue", "lips"],
              _WHY],
     "not": _PETS + ["stomach", "diarrhea", "poop", "heartburn", "reflux", "kid", "kids", "baby", "grow",
                     "growing", "plant", "plants", "recipe", "cook", "cooking", "make it less", "too spicy",
                     "tone down", "fix", "hands", "eyes", "skin", "like spicy", "love spicy", "crave",
                     "craving", "cravings"],
     "weight": 0.1,
     "answers": ["Chili peppers contain capsaicin, which switches on the same pain sensors in your mouth that detect "
                 "real heat, so your brain gets a burning signal even though nothing is hot; that's also why you "
                 "sweat and your nose runs. Capsaicin dissolves in fat, not water, so milk, yogurt or a bite of "
                 "bread or rice cools the burn far better than a glass of water."]},
    {"id": "school.body.beans_gas",
     "any": ["beans", "bean", "lentils", "chickpeas", "legumes", "baked beans", "black beans"],
     "also": [["gas", "gassy", "fart", "farts", "farting", "flatulence", "bloat", "bloated", "bloating", "toot"],
              _WHY + ["how do i", "how to", "how can i", "stop", "less", "reduce", "prevent", "avoid"]],
     "not": _PETS + ["baby", "babies", "toddler"],
     "weight": 0.15,
     "answers": ["Beans are full of sugars called oligosaccharides that your small intestine can't break down, so "
                 "they reach your large intestine whole, where gut bacteria ferment them and make gas. Soaking dried "
                 "beans overnight and tossing the water, rinsing canned ones, and adding beans to your meals "
                 "gradually so your gut adjusts all cut down the gas a lot."]},
    {"id": "school.body.saliva",
     "any": ["saliva", "spit", "drool", "salivate", "salivating"],
     "also": [["what does", "what do", "why do we", "why do i", "job", "purpose", "for", "function", "how much",
               "what is", "make", "makes", "why does"]],
     "not": _PETS + ["baby", "babies", "teething", "spit up", "spitting up", "sleep", "sleeping", "pillow",
                     "spit roast", "spit out", "spitting", "spits", "llama", "llamas", "camel", "test", "dna",
                     "covid"],
     "weight": 0.1,
     "answers": ["Saliva starts digestion: it wets food so you can chew and swallow it, and its enzyme amylase begins "
                 "breaking starch into sugar, which is why bread tastes sweeter the longer you chew. It also washes "
                 "away food bits, neutralizes the acids that cause cavities and carries germ-fighting proteins. Your "
                 "mouth makes somewhere between half a liter and a liter and a half of it every day."]},
    {"id": "school.body.sitting_all_day",
     "any": ["sitting all day", "sit all day", "sitting too much", "sit too much", "sitting for long",
             "sitting for hours", "sit for hours", "sedentary", "desk all day", "too much sitting",
             "sitting down all day", "sit down all day", "sitting most of the day", "on my butt all day"],
     "also": [["bad", "harmful", "unhealthy", "dangerous", "affect", "affects", "health", "healthy", "body",
               "really", "risk", "risks", "damage", "do to"]],
     "not": _PETS + ["back pain", "stretch", "stretches", "stretching", "chair", "posture", "hips", "lower back",
                     "neck", "desk exercises", "standing desk", "kid", "kids", "child", "teen", "car", "flight"],
     "weight": 0.1,
     "answers": ["Yes, long stretches of sitting take a toll: they raise the odds of heart disease, type 2 "
                 "diabetes and weight gain, and they stiffen your hips and back, even if you work out later. The fix "
                 "is breaking it up: stand or walk for a few minutes every 30 to 60 minutes, take calls on your feet, "
                 "and aim for about 150 minutes of brisk activity a week."]},
    {"id": "school.nutrition.too_much_protein",
     "any": ["too much protein", "excess protein", "protein overload", "high protein diet", "high protein diets",
             "lots of protein", "a lot of protein", "much protein is too much", "too much protein powder"],
     "also": [["bad", "harmful", "dangerous", "safe", "kidneys", "kidney", "unhealthy", "risk", "risks",
               "side effects", "too much", "can you", "is there", "healthy", "okay", "ok", "hurt"]],
     "not": _PETS + ["kid", "kids", "child", "toddler", "baby", "pregnan", "pregnant"],
     "weight": 0.1,
     "answers": ["For most healthy people, up to about 2 grams of protein per kilogram of body weight a day is safe, "
                 "well above the 0.8 grams most adults need. Going much higher for a long time can crowd out "
                 "fiber-rich foods, and it's a real concern if you have kidney disease, so check with your doctor "
                 "then. Spreading 20 to 30 grams across each meal from varied foods works best."]},
    {"id": "school.nutrition.complete_protein",
     "any": ["complete protein", "complete proteins", "incomplete protein", "incomplete proteins",
             "essential amino acids", "amino acids", "amino acid"],
     "not": _PETS + ["supplement", "supplements", "bcaa", "bcaas", "powder"],
     "weight": 0.1,
     "answers": [_amino]},
    {"id": "school.nutrition.protein_powder",
     "any": ["protein powder", "protein powders", "protein shake", "protein shakes", "whey protein", "whey"],
     "also": [["need", "necessary", "worth", "do i need", "really", "required", "have to", "worth it",
               "do you need", "essential", "pointless", "waste"]],
     "not": _PETS + ["recipe", "flavor", "brand", "brands", "buy", "cheapest", "kids", "child", "teen", "teenager",
                     "baby", "pregnan", "pregnant"],
     "weight": 0.1,
     "answers": ["Usually not. Most people get enough protein from food like eggs, dairy, meat, fish, beans and tofu, "
                 "and a powder is just a convenient extra. It's handy if you struggle to hit your needs, train hard, "
                 "eat plant-based or want a quick snack after a workout; if you buy one, pick a brand with "
                 "third-party testing such as NSF Certified for Sport, since supplements aren't tightly "
                 "regulated."]},
    {"id": "school.nutrition.bento",
     "any": ["bento", "bento box", "bento boxes", "bentos"],
     "not": _PETS + ["best bento box", "brand", "brands", "buy", "leak", "leaks", "dishwasher"],
     "weight": 0.1,
     "answers": [_bento]},
    {"id": "school.nutrition.miso_soup",
     "any": ["miso soup", "miso"],
     "also": [["made of", "made from", "what is", "in it", "ingredients", "what is in", "how is", "healthy",
               "good for", "what goes in"]],
     "not": _PETS + ["recipe", "how to make", "how do i make", "how do you make", "paste substitute",
                     "substitute"],
     "weight": 0.1,
     "answers": ["Miso soup is a broth called dashi, made from kelp (kombu) and smoked, dried bonito flakes, with miso "
                 "paste stirred in at the end. Miso itself is a salty, savory fermented soybean paste, and the soup "
                 "usually holds cubes of soft tofu, wakame seaweed and sliced green onion. It's light and full of "
                 "umami, though fairly high in salt."]},
    {"id": "school.nutrition.wasabi",
     "any": ["wasabi"],
     "also": [["made of", "made from", "what is", "real", "fake", "plant", "root", "why is", "hot", "spicy", "nose",
               "from", "actually"]],
     "not": _PETS + ["peas", "chips", "recipe"],
     "weight": 0.1,
     "answers": ["Real wasabi is grated from the thick stem of the wasabi plant, a relative of horseradish and mustard "
                 "that grows in cool mountain streams in Japan. It's hard to grow and pricey, so most wasabi outside "
                 "Japan, including the tubes at most sushi bars, is horseradish mixed with mustard and green food "
                 "coloring. Its heat comes from vapors that rush up your nose rather than a burn on the tongue like "
                 "chili."]},
    {"id": "school.nutrition.japanese_healthy",
     "any": ["japanese food", "japanese diet", "japanese cuisine", "japanese meals", "japanese cooking", "washoku",
             "japanese meal", "japanese dishes"],
     "also": [["healthy", "healthier", "good for you", "nutritious", "healthiest", "unhealthy", "health"]],
     "not": _PETS + ["restaurant", "restaurants", "near me", "recipe", "recipes"],
     "weight": 0.15,
     "answers": ["Mostly, yes: a traditional Japanese meal of fish, rice, miso soup, vegetables, tofu and seaweed is "
                 "low in saturated fat and sugar and comes in modest portions, which is part of why Japan has one of "
                 "the world's longest life expectancies. The catch is salt from soy sauce, miso and pickles, and fried "
                 "or rich dishes like tempura, tonkatsu and creamy ramen are treats rather than everyday food."]},
    {"id": "school.nutrition.fruit_at_night",
     "any": ["fruit at night", "fruit before bed", "fruit late at night", "fruit in the evening",
             "fruit after dinner", "fruit before sleep", "fruit before bedtime", "fruits at night",
             "fruits before bed", "fruit at bedtime", "fruit late"],
     "not": _PETS + ["baby", "toddler"],
     "weight": 0.15,
     "answers": ["Yes, eating fruit at night is fine: your body handles its sugar the same way at any hour, and the "
                 "idea that it turns to fat or ferments in your stomach is a myth. Fruit makes a better late snack "
                 "than chips or sweets, and cherries, kiwis and bananas may even help you sleep. If you get "
                 "heartburn, skip acidic fruit like oranges and pineapple right before bed."]},
    {"id": "school.nutrition.dried_fruit",
     "any": ["dried fruit", "dried fruits", "raisins", "dried mango", "dried apricots", "prunes", "dried cranberries",
             "craisins", "dried figs"],
     "also": [["healthy", "good for you", "bad", "unhealthy", "sugar", "as healthy", "nutritious", "better",
               "healthier", "fattening", "good snack", "worse"]],
     "not": _PETS + ["dog", "baby", "toddler", "recipe", "bake", "baking"],
     "weight": 0.1,
     "answers": ["In small amounts, yes: dried fruit keeps most of the fiber, potassium and iron of fresh fruit, and "
                 "prunes and apricots are especially good. Drying removes the water, though, so the sugar and "
                 "calories are packed into a much smaller bite: a quarter cup of raisins has about as much sugar as a "
                 "cup of grapes. Stick to a small handful and pick kinds with no added sugar."]},
    {"id": "school.plants.food_storage",
     "any": ["store its food", "store food", "stores food", "stores its food", "store their food", "store energy",
             "stores energy", "food storage", "keep its food", "save food", "saves food", "store extra food",
             "store sugar", "stores sugar", "store starch", "stores starch"],
     "also": [["plant", "plants", "tree", "trees", "seed", "seeds", "potato", "potatoes", "carrot", "carrots"]],
     "not": _PETS + ["harvest", "fridge", "freezer", "pantry", "container", "containers", "jars", "canning",
                     "kitchen", "leftovers", "plant based", "power plant"],
     "weight": 0.1,
     "answers": ["Plants store spare food as starch, mostly in their roots, stems, seeds and fruit. Carrots and beets "
                 "keep it in swollen roots, potatoes in underground stems called tubers, onions in their layered bulb "
                 "leaves, and seeds like beans, corn and wheat pack it in as a lunchbox for the baby plant. That "
                 "stored starch is exactly what makes these parts such good food for us."]},
    {"id": "school.plants.misting",
     "any": ["mist", "misting", "mister", "spray bottle", "spray my plants", "spray the leaves", "spritz",
             "spritzing", "mist them", "mist my"],
     "also": [_PLANTISH + ["leaves"]],
     "not": _PETS + ["face", "hair", "skin", "bug spray", "pest", "pests", "insecticide", "neem", "fungus",
                     "outdoor", "garden", "lawn"],
     "weight": 0.1,
     "answers": ["Misting is mostly a feel-good ritual: the water evaporates within minutes, so it barely raises "
                 "humidity, and wet leaves in a cool, still room can encourage fungal spots. Plants that really want "
                 "humidity, like ferns, calatheas and orchids, do better with a pebble tray of water under the pot, "
                 "grouped together, near a humidifier or in a bright bathroom, and succulents and cacti should never "
                 "be misted."]},
    {"id": "school.plants.brown_tips",
     "any": ["brown tips", "tips turning brown", "tips are brown", "tips brown", "brown edges", "edges turning brown",
             "crispy tips", "crispy edges", "brown leaf tips", "leaf tips", "tips of the leaves", "tips of my",
             "tips of its leaves", "brown and crispy", "tips are turning brown", "edges are turning brown",
             "edges are brown", "tips keep going brown", "tips going brown", "tips keep turning brown",
             "tips turn brown", "brown at the tips", "brown on the tips", "brown on the edges", "brown at the edges",
             "edges going brown", "edges turn brown"],
     "also": [_PLANTISH + ["leaf", "leaves"]],
     "not": _PETS + ["lawn", "grass", "tree", "trees", "fall", "autumn", "hair", "christmas tree", "fingers",
                     "nails"],
     "weight": 0.1,
     "answers": ["Brown, crispy tips usually mean the leaf edges dry out before water reaches them. The usual causes "
                 "are dry air, letting the soil dry out too far between waterings, and salts or fluoride building up "
                 "from tap water or too much fertilizer. Water deeply when the top inch of soil is dry, flush the pot "
                 "with plenty of water every few months, try filtered or rainwater for sensitive plants like spider "
                 "plants and calatheas, and snip the brown tips off with clean scissors."]},
    {"id": "school.plants.fertilizer",
     "any": ["fertilizer", "fertilizers", "fertilise", "fertilize", "fertilizing", "fertiliser", "plant food",
             "feed my plants", "feeding my plants", "feed houseplants", "feed my houseplants"],
     "also": [_HOUSEPLANTS + ["indoor"],
              ["need", "needs", "should i", "how often", "do i", "when", "how much", "necessary", "do they",
               "is it"]],
     "not": _PETS + ["lawn", "grass", "garden", "vegetable", "vegetables", "tomato", "tomatoes", "outdoor",
                     "outdoors", "yard", "compost"],
     "weight": 0.1,
     "answers": ["Yes, but only a little: potting soil runs out of nutrients after a few months, so feed houseplants "
                 "with a balanced liquid fertilizer at half strength about once a month in spring and summer, while "
                 "they're growing. Skip it in fall and winter, never feed a bone-dry or freshly repotted plant, and "
                 "remember that too much fertilizer burns roots faster than too little starves them."]},
    {"id": "school.plants.talking_music",
     "any": ["talk to plants", "talking to plants", "talk to my plants", "talking to my plants", "sing to plants",
             "singing to plants", "music to plants", "music for plants", "play music", "playing music",
             "talk to them", "talking to them", "sing to my plants", "plants like music", "plants hear"],
     "also": [["plant", "plants", "houseplants", "grow", "growth", "garden", "flowers"]],
     "not": _PETS + ["baby", "babies", "kid", "kids", "party", "band", "concert"],
     "weight": 0.1,
     "answers": ["There's a little evidence for it: plants respond to vibrations, and a few small studies found "
                 "slightly faster growth with recorded voices or music, but the results are weak and inconsistent. "
                 "What probably helps most is the habit that comes with it, since someone who chats to their plants "
                 "every day also notices when they're dry, droopy or need more light. So keep talking, and keep "
                 "checking the soil."]},
    {"id": "school.plants.overwatering",
     "any": ["overwater", "overwatered", "overwatering", "over water", "over watered", "over watering",
             "too much water", "watered too much", "water too much", "watering too much"],
     "also": [_PLANTISH],
     "not": _PETS + ["lawn", "grass", "fish", "drink", "drinking", "hydration", "kidney", "body", "baby",
                     "aquarium"],
     "weight": 0.1,
     "answers": ["Too much water fills the air pockets in the soil, so the roots can't breathe and start to rot. The "
                 "plant then wilts even though the soil is wet, its lower leaves turn yellow and soft, and the soil "
                 "may smell sour or grow mold and fungus gnats. To save it, stop watering and let the soil dry out, "
                 "and if the roots are brown and mushy, trim them off and repot in fresh, dry mix in a pot with a "
                 "drainage hole."]},
    {"id": "school.plants.sand",
     "any": ["in sand", "sandy soil", "in sandy", "pure sand", "sand only", "beach sand"],
     "also": [["plant", "plants", "grow", "grows", "growing", "garden", "vegetables", "flowers"]],
     "not": _PETS + ["sandbox", "sandpaper", "sand dollar", "sandcastle", "kitty litter", "cat litter", "concrete",
                     "patio", "pavers", "aquarium", "fish tank"],
     "weight": 0.1,
     "answers": [_sand]},
    {"id": "school.plants.animals_spread_seeds",
     "any": ["spread seeds", "spread the seeds", "spreads seeds", "spreading seeds", "spread seed", "carry seeds",
             "carries seeds", "disperse seeds", "seed dispersal", "plant trees", "plant seeds", "bury nuts",
             "buries nuts", "burying nuts", "bury acorns", "buries acorns", "help seeds", "move seeds"],
     "also": [["bird", "birds", "animal", "animals", "squirrel", "squirrels", "ants", "jays", "mammals", "bats",
               "deer", "monkeys"]],
     "not": ["feeder", "bird feeder", "birdseed", "bird seed", "feed the birds", "my garden", "keep birds",
             "stop birds", "eating my seeds", "lawn", "dog", "dogs", "cat", "cats"],
     "weight": 0.1,
     "answers": ["Birds and other animals are some of the best seed carriers. They eat berries and fruit and drop the "
                 "seeds in their droppings, often far away and with a bit of fertilizer included; squirrels and jays "
                 "bury nuts and acorns to eat later and forget some, which sprout; and burrs hitch rides on fur. Some "
                 "seeds even sprout better after passing through a bird's gut."]},
    {"id": "school.plants.fire_seeds",
     "any": ["fire", "fires", "wildfire", "wildfires", "burn", "burned", "burning", "smoke", "heat of a fire"],
     "also": [["seed", "seeds", "pine cone", "pine cones", "pinecones", "cones", "sprout", "germinate"],
              ["need", "needs", "why", "how", "help", "open", "only"]],
     "not": _PETS + ["campfire", "fire pit", "firepit", "roast", "roasted", "toast", "cook", "fireplace",
                     "sunburn", "logs", "seed oil", "seed oils", "chia", "flax", "sesame", "eat"],
     "weight": 0.1,
     "answers": ["Some plants in fire-prone places, like lodgepole and jack pines, banksias and many chaparral shrubs, "
                 "keep their seeds sealed in resin-glued cones or hard coats that only open in the heat of a fire, a "
                 "trick called serotiny; others sprout when chemicals from smoke soak into the soil. The timing is "
                 "clever: a fire clears away competing plants and leaves ash full of nutrients and plenty of "
                 "sunlight, so the seedlings get a fresh start."]},
]
