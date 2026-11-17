"""Cat and dog food asks with a specific angle: grain-free, raw, homemade, switching foods, reading
the label, ingredients to avoid, organic and natural, fresh delivery, eco-friendly food,
supplements, picky eaters, sensitive stomachs, weight-control food for cats, food allergies in dogs,
vegan diets, and when a kitten moves to adult food. Without these, each got pet_species' generic
cat food cell (0.70) or the pets.food fallback row (AAFCO plus brands), and fresh dog food delivery
got grocery delivery services.

Each answer has a cat, a dog and a generic wording, picked by the species the message names
(`by_species`; both or neither gets the generic one), so "pet food" with no species still gets
an answer. Entries need a cat, dog or pet word and veto other kept animals (OTHER_PETS), so "pet
food for my hamster" is left to pet_species. Weights put them just above pet_species' cat food
cell; a more specific diet named in the message (raw, grain-free, picky) vetoes the general
switching and label entries."""

import re

from .words import CAT, CAT_MORE, DOG, NOT_DOG, OTHER_PETS, PET


def _rx(phrases):
    """Whole-word regex for knowledge-style phrases (a trailing * matches any ending)."""
    parts = [re.escape(p[:-1]) + r"[a-z0-9']*" if p.endswith("*") else re.escape(p) for p in phrases]
    return re.compile(r"(?:^| )(?:" + "|".join(parts) + r")(?= |$)")


_CAT_RX = _rx(CAT + CAT_MORE)
_DOG_RX = _rx(DOG)


def species(turn):
    """"cat" or "dog" when the message names only that one, else "pet"."""
    cat, dog = _CAT_RX.search(turn.text), _DOG_RX.search(turn.text)
    if cat and not dog:
        return "cat"
    if dog and not cat:
        return "dog"
    return "pet"


def by_species(cat, dog, pet):
    """An answer function that says `cat`, `dog` or `pet` for the species the message names."""
    texts = {"cat": cat, "dog": dog, "pet": pet}

    def answer(turn, ctx):
        return texts[species(turn)]
    return answer


# Who eats it: a cat or dog word, or "pet".
EATERS = PET + CAT_MORE
NOT_EATERS = NOT_DOG + OTHER_PETS
# The message is about food.
FOOD = ["food", "foods", "diet", "diets", "kibble", "feed", "feeding", "fed", "meal", "meals", "nutrition", "eat",
        "eats", "eating", "canned", "wet food", "dry food", "brand", "brands", "formula*", "recipe*"]
# Diets with their own entry: when one is named, it answers instead of the general entries.
_DIETS = ["raw", "grain free", "grainfree", "homemade", "home made", "home cooked", "vegan", "vegetarian",
          "plant based", "picky", "fussy", "finicky"]

ENTRIES = [
    # "What types of dog food are there?" wants the forms of food, not brands (the pets.food row).
    {"id": "pets.food.types",
     "any": ["types of", "kinds of", "different types", "different kinds", "forms of", "varieties of", "sorts of",
             "categories of", "food types", "food kinds"],
     "also": [EATERS, ["food", "foods", "diet", "diets"]],
     "not": NOT_EATERS + ["human food*", "people food*", "toxic", "poisonous", "dangerous", "avoid", "allerg*",
                          "treat", "treats", "toys", "bowl*", "brand*", "best", "how much", "how often"],
     "answers": [by_species(
         cat="The main types of commercial cat food are dry kibble, wet food in cans or pouches, semi-moist food, "
             "and fresh, freeze-dried or raw diets, plus special formulas like grain-free, limited-ingredient, "
             "hairball, urinary and prescription vet diets. Wet food helps cats get enough water, dry is cheaper and "
             "easier to leave out, and either way look for a 'complete and balanced' AAFCO statement.",
         dog="The main types of commercial dog food are dry kibble, wet or canned food, semi-moist food, and fresh, "
             "freeze-dried or raw diets, plus special formulas like grain-free, limited-ingredient, weight-control "
             "and prescription vet diets. Dry is the cheapest and easiest to store, wet has more moisture and "
             "flavor, and whichever you choose, look for a 'complete and balanced' AAFCO statement.",
         pet="The main types of commercial pet food are dry kibble, wet or canned food, semi-moist food, and fresh, "
             "freeze-dried or raw diets, plus special formulas like grain-free, limited-ingredient, weight-control "
             "and prescription vet diets. Dry is cheapest and keeps longest, wet adds moisture and flavor, and "
             "whichever you pick, look for a 'complete and balanced' AAFCO statement.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.food.grain_free",
     "any": ["grain free", "grainfree", "no grain", "no grains", "without grain*", "grain inclusive", "with grains",
             "grains"],
     "also": [EATERS],
     "not": NOT_EATERS,
     "answers": [by_species(
         cat=("Grain-free isn't healthier for most cats: grain allergies are rare, and many grain-free foods just "
              "swap in potatoes or peas. What matters for a cat, a strict carnivore, is plenty of animal protein, so "
              "pick a complete and balanced food with a named meat first, like Purina Pro Plan, Hill's or Royal "
              "Canin, and add wet food for moisture."),
         dog=("Grain-free isn't better for most dogs: true grain allergies are rare, and the FDA has been looking into "
              "a possible link between some grain-free diets, heavy in peas and lentils, and a heart disease called "
              "DCM. Unless your vet suggests otherwise, a complete food with grains from a well-known brand that "
              "employs veterinary nutritionists is the safer pick."),
         pet=("Grain-free isn't healthier for most pets: true grain allergies are rare, and the FDA has looked into a "
              "possible link between some grain-free dog foods, heavy in peas and lentils, and a heart disease called "
              "DCM. A complete and balanced food with a named meat first, from a brand that employs veterinary "
              "nutritionists, is the safer pick unless your vet says otherwise."))],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.food.raw",
     "any": ["raw food*", "raw diet*", "raw feed*", "raw fed", "feed raw", "feeding raw", "fed raw", "raw meal*",
             "go raw", "going raw", "switch to raw", "switching to raw", "raw dog food", "raw cat food", "raw pet food",
             "barf diet", "freeze dried raw", "raw or kibble", "raw vs", "raw versus", "raw meat diet*"],
     "also": [EATERS],
     "not": NOT_EATERS,
     "answers": [by_species(
         cat=("Raw diets carry real risks for cats: raw meat often has Salmonella, Listeria or E. coli that can make "
              "your cat and your family sick, and homemade raw recipes often fall short on taurine and calcium, "
              "which cats can't do without. Most vets prefer a complete cooked wet food; if you go raw, choose a "
              "complete commercial one like Primal or Stella & Chewy's and wash bowls and hands after every meal."),
         dog=("Raw diets can be risky: raw meat often carries Salmonella, Listeria and E. coli that can make dogs and "
              "the people around them sick, and homemade raw meals are easy to get unbalanced, so the FDA and most "
              "vets advise against them. If you want fresh food, a gently cooked one like The Farmer's Dog is safer; "
              "if you go raw, pick a complete commercial food like Stella & Chewy's and keep strict kitchen hygiene."),
         pet=("Raw diets can be risky: raw meat often carries Salmonella, Listeria and E. coli that can make pets and "
              "people sick, and homemade raw meals are easy to get unbalanced, so the FDA and most vets advise "
              "against them. If you go ahead, pick a complete commercial raw food like Primal or Stella & Chewy's, "
              "and wash bowls, counters and hands after every meal."))],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.food.switch",
     "any": ["switch*", "transition*", "new food", "different food", "new brand", "different brand", "change food",
             "change foods", "changing food", "changing foods", "change his food", "change her food",
             "change their food", "change the food", "changing his food", "changing her food", "changing their food",
             "change of food", "changing brands", "change brands", "mix the old", "mixing the old", "old food"],
     "also": [EATERS, FOOD],
     "not": NOT_EATERS + _DIETS + ["adult food", "adult dog food", "adult cat food", "to adult", "senior food",
                                   "when should i switch", "when to switch", "when do i switch", "what age",
                                   "switch vets", "switching vets", "change vets", "new vet", "litter*"],
     "answers": [by_species(
         cat=("Switch your cat's food slowly, over 10 to 14 days: start with about a quarter new food mixed into the "
              "old, then half and half, then three quarters, then all new. Cats can refuse a sudden change, and one "
              "that stops eating for more than a day or two needs a vet, so go slower if she leaves food or gets an "
              "upset stomach."),
         dog=("Switch your dog's food gradually over 7 to 10 days: about 25% new food mixed into the old for the first "
              "two or three days, then half and half, then 75% new, then all new. Go slower if you see loose stool or "
              "vomiting, since a sudden change is the most common cause of an upset stomach."),
         pet=("Switch foods gradually over 7 to 10 days: about 25% new food mixed into the old for the first two or "
              "three days, then half and half, then 75% new, then all new. Go slower if you see loose stool or "
              "vomiting, and give cats up to two weeks, since they often refuse a sudden change."))],
     "ask": "What food are you switching from?",
     "weight": 0.05},
    {"id": "pets.food.homemade",
     "any": ["homemade", "home made", "home cooked", "home cook*", "cook for", "cooking for", "make his food",
             "make her food", "make their food", "make my own", "making my own", "make food", "making food",
             "make dog food", "make cat food", "making dog food", "making cat food", "own food", "diy"],
     "also": [EATERS, FOOD + ["cook", "cooking", "cooked"]],
     "not": NOT_EATERS + ["raw", "treat", "treats", "biscuit*", "cookie*", "cake*", "birthday", "toy*", "for me",
                          "for myself", "for my family", "for the family", "for my kids"],
     "answers": [by_species(
         cat=("Homemade cat food is hard to get right: cats need exact amounts of taurine, calcium and vitamin A, and "
              "most online recipes miss them, which can lead to heart and eye problems. If you want to cook, use a "
              "recipe from a board-certified veterinary nutritionist (Balance IT or PetDiets) with its supplement; "
              "otherwise a complete wet food is the safer choice."),
         dog=("Homemade dog food can work, but a UC Davis study found almost all published recipes were short on at "
              "least one nutrient, usually calcium, zinc or vitamins. Use a recipe from a board-certified veterinary "
              "nutritionist (Balance IT or PetDiets offer them) with the supplement it calls for; a typical base is "
              "cooked lean meat, rice or sweet potato and vegetables, with no onion, garlic, grapes or xylitol."),
         pet=("Homemade pet food can work, but most published recipes fall short on calcium, vitamins or, for cats, "
              "taurine, so use one from a board-certified veterinary nutritionist (Balance IT or PetDiets) with the "
              "supplement it calls for. Keep onion, garlic, grapes, chocolate and xylitol out, and switch over a "
              "week or so."))],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.food.label",
     "any": ["label*", "ingredient list*", "ingredients list*", "read the ingredients", "guaranteed analysis", "aafco",
             "what to look for", "what should i look for", "look for in", "good quality", "high quality",
             "quality"],
     "also": [EATERS, FOOD],
     "not": NOT_EATERS + _DIETS + ["avoid", "bad", "harmful", "worst", "toy*", "litter*", "bowl*", "treat*", "senior"],
     "answers": [by_species(
         cat=("Start with the AAFCO statement: it should say the food is complete and balanced for your cat's life "
              "stage. Ingredients are listed by weight, so look for a named meat like chicken or salmon first, and "
              "read the name: \"Chicken Cat Food\" must be 95% chicken (not counting water), \"Chicken Dinner\" only "
              "25%, \"with Chicken\" 3%, and \"Chicken Flavor\" just enough to taste."),
         dog=("Start with the AAFCO statement: it should say the food is complete and balanced for your dog's life "
              "stage. Ingredients are listed by weight, so look for a named meat like chicken or lamb first, and read "
              "the name: \"Chicken Dog Food\" must be 95% chicken (not counting water), \"Chicken Dinner\" only 25%, "
              "\"with Chicken\" 3%, and \"Chicken Flavor\" just enough to taste."),
         pet=("Start with the AAFCO statement: it should say the food is complete and balanced for your pet's life "
              "stage. Ingredients are listed by weight, so look for a named meat first, and read the name: \"Chicken "
              "Dog Food\" must be 95% chicken (not counting water), \"Chicken Dinner\" only 25%, \"with Chicken\" 3%, "
              "and \"Chicken Flavor\" just enough to taste."))],
     "ask": "",
     "weight": 0.05},
    # "What are the best ingredients?": what a good food contains (the label entry says how to read one,
    # the next entry what to avoid).
    {"id": "pets.food.good_ingredients",
     "any": ["best ingredients", "good ingredients", "healthy ingredients", "ingredients to look for",
             "important ingredients", "key ingredients", "what ingredients", "which ingredients", "main ingredients",
             "ingredients should", "nutrients", "nutritional needs"],
     "also": [EATERS, FOOD + ["ingredients", "nutrients"]],
     "not": NOT_EATERS + _DIETS + ["avoid", "bad", "harmful", "worst", "toxic", "toy*", "litter*", "treat*",
                                   "shampoo*"],
     "answers": [by_species(
         cat=("A good cat food lists a named animal protein first, like chicken, turkey or salmon, since cats are "
              "strict carnivores, with added taurine, a named fat such as chicken fat or fish oil, and few carbs. Look "
              "for the AAFCO \"complete and balanced\" statement, and add wet food for the water cats need."),
         dog=("A good dog food lists a named animal protein first, like chicken, beef, salmon or lamb, plus a named "
              "fat such as chicken fat or fish oil for omega-3s, and digestible carbs like rice, oats or sweet potato. "
              "Look for the AAFCO \"complete and balanced\" statement, and skip vague \"meat\" sources, artificial "
              "colors and added sugar."),
         pet=("The best pet foods list a named animal protein first, like chicken, turkey, salmon or lamb, plus a named "
              "fat such as chicken fat or fish oil for omega-3s, with added vitamins and minerals (and taurine for "
              "cats). Look for the AAFCO \"complete and balanced\" statement for your pet's life stage, and skip vague "
              "\"meat\" sources, artificial colors and added sugar."))],
     "ask": "Is it for a dog or a cat, and how old are they?",
     "weight": 0.05},
    {"id": "pets.food.avoid_ingredients",
     "any": ["ingredient*", "additive*", "preservative*", "filler*", "by product*", "byproduct*"],
     "also": [EATERS, ["avoid", "bad", "harmful", "worst", "unhealthy", "steer clear", "stay away", "look out for",
                       "watch out for", "red flag*", "skip", "questionable", "controversial", "should not"]],
     "not": NOT_EATERS + ["toxic", "poison*", "dangerous", "toy*", "shampoo*", "litter*", "treat*"],
     "answers": [by_species(
         cat=("Skip cat foods without an AAFCO complete-and-balanced statement, unnamed sources like \"meat meal\" or "
              "\"animal fat\", artificial colors such as Red 40, the preservatives BHA, BHT and ethoxyquin, and added "
              "sugar. By-products and grains aren't automatically bad; a named meat first, plenty of protein and a "
              "reputable brand matter more."),
         dog=("Skip dog foods without an AAFCO complete-and-balanced statement, unnamed sources like \"meat meal\" or "
              "\"animal fat\", artificial colors such as Red 40 and Yellow 5, the preservatives BHA, BHT and "
              "ethoxyquin, and added sugar or corn syrup. By-products and corn aren't automatically bad; a named meat "
              "first and a reputable brand matter more."),
         pet=("Skip foods without an AAFCO complete-and-balanced statement, unnamed sources like \"meat meal\" or "
              "\"animal fat\", artificial colors such as Red 40 and Yellow 5, the preservatives BHA, BHT and "
              "ethoxyquin, and added sugar or corn syrup. By-products and grains aren't automatically bad; a named "
              "meat first and a reputable brand matter more."))],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.food.organic_natural",
     "any": ["organic", "natural", "all natural", "holistic", "human grade", "non gmo"],
     "also": [EATERS, FOOD],
     "not": NOT_EATERS + ["flea*", "tick*", "remed*", "shampoo*", "groom*", "toy*", "supplement*", "treat*", "litter*",
                          "natural habitat", "in the wild", "naturally", "natural instinct*", "natural diet"],
     "answers": [by_species(
         cat=("Organic cat food has to meet USDA organic rules, with the green seal on the label, while \"natural\" "
              "only means no artificial colors, flavors or preservatives. Castor & Pollux Organix and Tender & True "
              "make organic lines, and Wellness, Blue Buffalo and Instinct are popular natural brands, but neither "
              "label guarantees better nutrition: a complete-and-balanced statement and a named meat first matter "
              "more."),
         dog=("Organic dog food has to meet USDA organic rules, with the green seal on the bag, while \"natural\" only "
              "means no artificial colors, flavors or preservatives. Castor & Pollux Organix and Tender & True make "
              "organic lines, and Blue Buffalo, Wellness and Merrick are popular natural brands, but neither label "
              "guarantees better nutrition: a complete-and-balanced statement and a named meat first matter more."),
         pet=("Organic pet food has to meet USDA organic rules, with the green seal on the bag, while \"natural\" only "
              "means no artificial colors, flavors or preservatives. Castor & Pollux Organix and Tender & True make "
              "organic lines, and Blue Buffalo and Wellness are popular natural brands, but neither label guarantees "
              "better nutrition: a complete-and-balanced statement and a named meat first matter more."))],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.food.fresh_delivery",
     "any": ["fresh dog food", "fresh cat food", "fresh pet food", "fresh food delivery", "food delivery",
             "food subscription*", "subscription*", "delivery service*", "farmer's dog", "farmers dog", "ollie",
             "nom nom", "fresh cooked", "gently cooked", "fresh food diet", "delivered"],
     "also": [EATERS, FOOD],
     "not": NOT_EATERS + ["toy*", "litter*", "box", "boxes", "treat*"],
     "answers": [by_species(
         cat=("Fresh cat food services like Smalls and Nom Nom ship gently cooked, vet-formulated meals portioned for "
              "your cat, chilled or frozen. They cost a lot more than canned food, so many owners mix a little into "
              "the usual wet food; switch over a week or two, since cats are wary of new food."),
         dog=("Popular fresh dog food services are The Farmer's Dog, Ollie, Nom Nom and JustFoodForDogs: they ship "
              "gently cooked, vet-formulated meals portioned to your dog's weight, chilled or frozen. They cost "
              "several times as much as kibble, so some owners use a little as a topper, and switch over a week or "
              "so to avoid an upset stomach."),
         pet=("Popular fresh pet food services are The Farmer's Dog, Ollie and Nom Nom for dogs, and Smalls and Nom Nom "
              "for cats: they ship gently cooked, vet-formulated meals portioned to your pet, chilled or frozen. They "
              "cost several times as much as kibble, so some owners use a little as a topper."))],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.food.eco",
     "any": ["eco friendly", "sustainable", "sustainably", "environment*", "planet", "carbon footprint", "go green",
             "greener", "ethical*", "insect protein", "insect based", "bug based", "cricket protein", "cricket based"],
     "also": [EATERS, FOOD],
     "not": NOT_EATERS + ["groom*", "shampoo*", "toy*", "litter*", "poop bag*", "bed*", "brush*", "collar*",
                          "leash*"],
     "answers": [by_species(
         cat=("For greener cat food, look for brands with traceable, humanely raised meat and sustainably caught fish, "
              "like Open Farm, and buy cans or large bags you can recycle; aluminum and steel cans recycle easily. "
              "Cats must eat meat, so skip plant-based food, and measuring portions cuts waste and keeps her trim."),
         dog=("Eco-friendly dog foods include insect-protein brands like Jiminy's and Yora, Open Farm with traceable, "
              "humanely raised meat and sustainable fish, and plant-based Wild Earth. Buying the biggest bag you'll "
              "finish while it's fresh and recycling bags through TerraCycle cut packaging waste."),
         pet=("Eco-friendly pet foods include insect-protein brands like Jiminy's and Yora for dogs, and Open Farm, "
              "with traceable, humanely raised meat and sustainable fish, for dogs and cats. Buy the biggest bag "
              "you'll finish while it's fresh, recycle cans and bags, and skip plant-based food for cats, who must "
              "eat meat."))],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.food.supplements",
     "any": ["supplement*", "vitamin*", "multivitamin*", "fish oil", "omega 3*", "omega*", "salmon oil",
             "probiotic*"],
     "also": [EATERS],
     "not": NOT_EATERS + ["joint*", "arthritis", "hip*", "stiff*", "limp*", "calming", "anxiety", "anxious", "stress*",
                          "hairball*", "urinary", "flea*", "tick*", "toxic", "poison*", "ate", "swallowed", "my vitamin*",
                          "my supplement*", "for me", "for myself"],
     "answers": [by_species(
         cat=("Cats on a complete and balanced food rarely need a multivitamin. The extras with the best support are "
              "fish oil (omega-3s) for skin, coat and joints and probiotics like Purina FortiFlora for digestion, and "
              "your vet may suggest a joint supplement for an older cat. Check doses with your vet, and never give "
              "human vitamins, which can contain too much vitamin D or iron."),
         dog=("Most dogs on a complete and balanced food don't need a multivitamin. The supplements with the best "
              "support are fish oil (omega-3s) for skin, coat and joints, glucosamine and chondroitin like Dasuquin "
              "for older or stiff dogs, and probiotics like Purina FortiFlora for digestion. Ask your vet for the "
              "dose, and never give human vitamins, which can contain xylitol or too much vitamin D or iron."),
         pet=("Pets on a complete and balanced food rarely need a multivitamin. The supplements with the best support "
              "are fish oil (omega-3s) for skin, coat and joints, glucosamine for older dogs, and probiotics like "
              "Purina FortiFlora for digestion. Ask your vet for the dose, and never give human vitamins, which can "
              "contain xylitol or too much vitamin D or iron."))],
     "ask": "What are you hoping a supplement will help with?",
     "weight": 0.15},
    {"id": "pets.food.picky",
     "any": ["picky", "pickier", "pickiest", "fussy", "fussier", "fussiest", "finicky", "choosy", "turns his nose up", "turns her nose up", "turn his nose up",
             "turn her nose up", "turns up his nose", "turns up her nose", "bored of his food", "bored of her food",
             "bored of their food", "bored of the food", "bored with his food", "bored with her food",
             "bored with their food", "bored with the food", "bored of kibble", "bored with kibble", "bored of eating",
             "only eats treats", "only eat treats", "only wants treats", "will only eat", "only eats wet",
             "only eat wet"],
     "also": [EATERS],
     # "picky" about something else: "picky about her litter", "picky about who he plays with".
     "not": NOT_EATERS + ["toy*", "litter*", "groom*", "play*", "bed", "beds", "sleep*", "potty", "pee*"],
     "answers": [by_species(
         cat=("Picky cats often eat better when wet food is fresh and warmed to body temperature, served in a wide, "
              "shallow dish in a quiet spot away from the litter box. Try a different texture, like pate instead of "
              "chunks in gravy, feed set meals rather than leaving food out, and add a spoon of tuna water or a "
              "topper. A cat that eats nothing for a day or two needs a vet."),
         dog=("For a picky dog, offer meals at set times and pick the bowl up after 15 to 20 minutes, cut back treats "
              "and table scraps, and make the food more tempting with warm water, a spoon of wet food or plain cooked "
              "chicken. Most dogs come around within a few days; sudden appetite loss, weight loss or vomiting needs "
              "a vet."),
         pet=("For a picky eater, feed set meals and take the bowl away after 15 to 20 minutes, cut back treats and "
              "scraps, and make the food more tempting with warm water or a spoon of wet food; cats also like food "
              "warmed to body temperature in a wide, shallow dish. Sudden appetite loss, weight loss or vomiting "
              "needs a vet."))],
     "ask": "How long has the picky eating been going on?",
     "weight": 0.15},
    {"id": "pets.food.sensitive_stomach",
     "any": ["sensitive stomach*", "sensitive tummy", "sensitive tummies", "sensitive digestion", "sensitive system",
             "digestive issue*", "digestive problem*", "digestive health", "digestion", "stomach issue*",
             "stomach problem*", "tummy trouble*", "tummy issue*", "easily digestible", "easy to digest",
             "gentle on the stomach", "gentle on his stomach", "gentle on her stomach", "gassy", "flatulence",
             "loose stool*", "soft stool*", "sensitive skin and stomach"],
     "also": [EATERS, FOOD],
     # "How do we switch without tummy trouble?" is a switching ask.
     "not": NOT_EATERS + ["ate", "eaten", "swallowed", "blood*", "toxic", "poison*", "car", "car ride*",
                          "without tummy trouble*", "without stomach", "without digestive", "without upsetting",
                          "without an upset", "without causing"],
     "answers": [by_species(
         cat=("For a cat with a sensitive stomach, try a food made for it, like Purina Pro Plan Sensitive Skin & "
              "Stomach, Hill's Science Diet Sensitive Stomach & Skin or Royal Canin Digestive Care, and switch over 10 "
              "to 14 days. Smaller, more frequent meals and a slow feeder help cats that eat fast and throw up; "
              "vomiting more than once or twice a month is worth a vet visit."),
         dog=("For a sensitive stomach, try a food made for it, like Purina Pro Plan Sensitive Skin & Stomach "
              "(salmon and rice), Hill's Science Diet Sensitive Stomach & Skin or Royal Canin Digestive Care, and "
              "switch over 7 to 10 days. Smaller meals, few treats and no table scraps help, and a spoon of plain "
              "canned pumpkin can firm up loose stool. Ongoing vomiting or diarrhea needs a vet."),
         pet=("For a sensitive stomach, try a food made for it, like Purina Pro Plan Sensitive Skin & Stomach, Hill's "
              "Science Diet Sensitive Stomach & Skin or Royal Canin Digestive Care, and switch slowly over one to two "
              "weeks. Smaller meals and no table scraps help; ongoing vomiting or diarrhea needs a vet."))],
     "ask": "What food are they on now?",
     "weight": 0.05},
    {"id": "pets.cats.weight_food",
     "any": ["overweight", "fat", "chubby", "chonky", "obese", "lose weight", "losing weight", "weight loss",
             "weight control", "weight management", "too heavy", "gaining weight", "gained weight",
             "putting on weight", "diet food", "light food", "slim down"],
     "also": [CAT + CAT_MORE, FOOD],
     "not": DOG + NOT_EATERS + ["my weight", "i am overweight", "i want to lose", "i need to lose", "for me",
                                "underweight", "too thin", "skinny", "gain weight", "fat content"],
     "answers": ["For an overweight cat, feed measured meals for her target weight, not her current one, with more "
                 "wet food, which has fewer calories per bite and fills her up. Weight-control formulas like Hill's "
                 "Science Diet Perfect Weight or Purina Pro Plan Weight Management help, and puzzle feeders slow her "
                 "down. Aim for about 1% of body weight a week, since crash diets can damage a cat's liver."],
     "ask": "How much does she weigh now?",
     "weight": 0.05},
    {"id": "pets.dogs.food_allergy",
     "any": ["allerg*", "hypoallergenic", "intoleran*", "elimination diet*", "novel protein*", "limited ingredient*",
             "hydrolyzed", "hydrolysed"],
     "also": [DOG, FOOD],
     "not": NOT_EATERS + CAT + ["pollen", "seasonal", "grass", "flea*", "my allerg*", "i am allergic", "allergic to dog*",
                                "allergic to my dog", "allergic to pet*", "hypoallergenic dog*", "hypoallergenic breed*",
                                "breed*", "shed*", "son is allergic", "daughter is allergic", "wife is allergic",
                                "husband is allergic"],
     "answers": ["For a dog with a food allergy, ask your vet about an 8 to 12-week elimination trial with a "
                 "hydrolyzed prescription diet like Hill's z/d or Purina Pro Plan HA, or a limited-ingredient food "
                 "with a protein your dog has never had, such as duck, venison or salmon. Beef, dairy, chicken and "
                 "wheat are the usual triggers, and treats have to follow the same rules during the trial."],
     "ask": "What symptoms has your dog had?",
     "weight": 0.0},
    {"id": "pets.food.vegan",
     "any": ["vegan", "vegetarian", "plant based", "meat free", "meatless", "no meat", "without meat"],
     "also": [EATERS],
     "not": NOT_EATERS + ["cheese", "toy*", "leather", "collar*"],
     "answers": [by_species(
         cat=("Cats can't be vegan or vegetarian: they're obligate carnivores and need nutrients found naturally only "
              "in animal tissue, like taurine, vitamin A and arachidonic acid, so a meat-free diet can cause heart "
              "disease and blindness. Choose a complete cat food with a named meat first."),
         dog=("Dogs can live on a vegetarian or vegan diet, since they're omnivores, but only if it's complete and "
              "balanced, which is hard to do at home. Choose a commercial formula with an AAFCO complete-and-balanced "
              "statement, such as Wild Earth or v-dog, switch over a week or so, and keep up yearly vet checks."),
         pet=("Dogs can live on a complete and balanced vegan diet such as Wild Earth or v-dog, since they're "
              "omnivores, but cats can't: they're obligate carnivores and need taurine, vitamin A and arachidonic "
              "acid from meat, so a meat-free diet can cause heart disease and blindness."))],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.cats.adult_food_switch",
     "any": ["adult food", "adult cat food", "switch to adult", "switching to adult", "stop kitten food",
             "off kitten food", "kitten food until", "stop feeding kitten food", "change to adult", "move to adult",
             "eat kitten food", "kitten food", "kitten formula"],
     "also": [CAT + CAT_MORE, ["when", "what age", "how long", "until", "how old", "stop", "switch*", "change*", "move",
                               "still"]],
     "not": DOG + NOT_EATERS + ["brand*", "best kitten food", "good kitten food"],
     "answers": ["Switch a kitten to adult food at about 12 months, or closer to 18 months for big, slow-growing breeds "
                 "like Maine Coons. Spayed or neutered kittens need fewer calories, so ask your vet whether to switch a "
                 "little sooner. Make the change over 7 to 10 days, mixing a bit more adult food into the kitten food "
                 "each day."],
     "ask": "",
     "weight": 0.05},
]
