"""How to feed a cat or dog, beyond which food to buy: a dog eating the cat's food, cat food for
dogs and dog food for cats, mixing wet and dry, free-feeding or set meals, meal times, always
hungry, storing food, the same food every day, and food for a health condition, a breed size, a
healthy coat, teeth, an active dog, a pregnant or nursing pet, a budget, an older pet, plus
"pet food" asks that name no species (brands, amounts). Without these, they got the pets.food
fallback row (AAFCO plus brands) or pet_species' generic cat food cell.

The generic pets.food.recommend sits below the brand cells and the examples food lists (about
0.52), so it answers only when they don't: "I'm looking for pet food. What's a good brand?" with no
species named."""

from .pet_food import EATERS, FOOD, NOT_EATERS, by_species, species
from .words import CAT, CAT_MORE, DOG

CATS = CAT + CAT_MORE
_ONLY_PET = ["pet", "pets", "pet's", "furry friend*", "fur baby", "fur babies"]

# Health conditions and the vet diets made for them, checked in this order.
_CONDITIONS = (
    (("kidney", "renal"),
     "For kidney disease, vets prescribe kidney diets with less phosphorus and moderate, high-quality protein, such as "
     "Hill's k/d, Royal Canin Renal and Purina Pro Plan NF, which can slow the disease and help your pet feel better. "
     "Wet versions add water, which helps, and switch slowly, since sick pets can refuse new food."),
    (("urinary", "crystals", "bladder stone", "bladder stones"),
     "For urinary crystals or stones, vets prescribe urinary diets like Hill's c/d Multicare, Royal Canin Urinary SO "
     "and Purina Pro Plan UR, which can dissolve some stones and keep new ones from forming. More water helps too, so "
     "add wet food and a fountain, and see the vet fast if a male cat strains to pee."),
    (("diabet",),
     "For diabetes, vets usually suggest a high-protein, low-carb food for cats, like Purina Pro Plan DM or Hill's "
     "m/d, and a high-fiber food for dogs, like Hill's w/d, fed in measured meals timed with insulin. Keep meals and "
     "treats consistent, and some diabetic cats even go into remission on the right diet."),
    (("pancreatitis",),
     "After pancreatitis, dogs need a low-fat food, such as Hill's i/d Low Fat, Royal Canin Gastrointestinal Low Fat "
     "or Purina Pro Plan EN Low Fat, in small, frequent meals, with no fatty treats or table scraps. Cats are different "
     "and often do best on an easily digestible food, so follow your vet's advice."),
    (("liver",),
     "For liver disease, vets often prescribe a liver diet like Hill's l/d, with moderate, high-quality protein and "
     "added antioxidants, fed in small, frequent meals. Never put a cat that has stopped eating on a diet, since "
     "fasting itself damages a cat's liver."),
    (("heart disease", "heart condition"),
     "For heart disease, vets often suggest a food lower in sodium with added omega-3s and taurine, such as Hill's "
     "h/d or Royal Canin Cardiac, and no salty treats. Keep your pet at a lean weight, and ask your vet before "
     "changing food, since some heart medications affect potassium."),
    (("hyperthyroid", "thyroid"),
     "Hyperthyroid cats can be managed with Hill's y/d, a low-iodine prescription food, but only if it's all she eats, "
     "with no treats or other food. Medication or radioiodine treatment are the other options, so talk to your vet "
     "about which suits her."),
)


def _condition(turn, ctx):
    text = turn.text
    for words, answer in _CONDITIONS:
        if any(w in text for w in words):
            return answer
    return ""


def _breed_size(turn, ctx):
    small = any(w in turn.text for w in ("small breed", "toy breed", "small dog", "little dog", "tiny dog"))
    if small:
        return ("Small-breed dogs burn energy fast, so they do best on calorie-dense food with small kibble, like Royal "
                "Canin Small Adult, Hill's Science Diet Small Paws or Purina Pro Plan Small Breed, in two or three "
                "meals a day. Tiny puppies may need four meals to keep their blood sugar steady.")
    return ("Large and giant breeds do best on a large-breed formula, like Purina Pro Plan Large Breed, Hill's Science "
            "Diet Large Breed or Royal Canin Maxi: for puppies it controls calcium and calories so bones grow slowly "
            "and soundly, and adult versions often add glucosamine for joints. Keep them lean, and split food into two "
            "meals to lower the risk of bloat.")


_RECOMMEND = {
    "dog": ("Good dog foods are complete and balanced for your dog's size and life stage, with an AAFCO statement "
            "and a named meat first. Vets most often recommend Purina Pro Plan, Hill's Science Diet and Royal "
            "Canin, which run feeding trials and employ veterinary nutritionists, and Iams and Purina ONE are solid "
            "budget picks."),
    "pet": ("Look for a complete and balanced food made for your pet's species and life stage, with an AAFCO "
            "statement and a named meat first. For dogs and cats, vets most often recommend Purina Pro Plan, Hill's "
            "Science Diet and Royal Canin, which run feeding trials and employ veterinary nutritionists, and Iams "
            "and Purina ONE are good budget picks."),
}


def _recommend(turn, ctx):
    """Steps aside ("") where pet_species answers: any cat food ask (cat food and brand cells), and a dog
    food ask that says "brand" (the dog brand cell). Its trigger words often match two or three at once,
    which would lift it over those cells."""
    kind = species(turn)
    if kind == "cat" or (kind == "dog" and "brand" in turn.text):
        return ""
    return _RECOMMEND[kind]


ENTRIES = [
    {"id": "pets.feeding.cat_food_for_dog",
     "any": ["cat food", "cat's food", "cats food", "the cat's bowl", "cat's bowl", "the cat bowl", "cat bowl"],
     "also": [DOG],
     "not": NOT_EATERS + ["brand*"],
     "answers": ["A bite of cat food won't hurt your dog, but it shouldn't become a habit: it's much richer in protein "
                 "and fat, which can cause an upset stomach, weight gain or even pancreatitis. Feed the cat up high on "
                 "a counter or cat tree, behind a baby gate, or with a microchip feeder like SureFeed, and pick up "
                 "her bowl between set meals."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.feeding.dog_food_for_cat",
     "any": ["dog food", "dog's food", "dogs food", "the dog's bowl", "dog's bowl", "the dog bowl", "dog bowl"],
     "also": [CATS],
     "not": NOT_EATERS + ["brand*"],
     "answers": ["A nibble of dog food won't hurt a cat, but it can't be her regular diet: dog food lacks enough "
                 "taurine, protein and vitamin A for cats, and a steady diet of it can cause heart and eye problems. "
                 "Feed the dog in a separate room or at set times and pick up his bowl, so she sticks to her own "
                 "food."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.feeding.mix_wet_dry",
     "any": ["mix wet and dry", "mixing wet and dry", "mix dry and wet", "mixing dry and wet", "wet and dry",
             "dry and wet", "both wet and dry", "combine wet and dry", "add wet food", "adding wet food",
             "topper*", "mix in wet"],
     "also": [EATERS],
     "not": NOT_EATERS + ["or dry", "or wet", "vs", "versus", "better", "which is", "difference"],
     "answers": [by_species(
         cat=("Yes, mixing wet and dry food works well for most cats: wet food adds water and protein, and dry is "
              "convenient for the rest of the day. Count both in her daily calories, so cut the dry portion when you "
              "add wet, and don't leave wet food out for more than about 4 hours."),
         dog=("Yes, mixing wet and dry food is fine and many dogs love it: a spoon of wet food or a topper makes "
              "kibble more tempting and adds moisture. Count both in his daily calories, so cut the kibble a little "
              "when you add wet, and refrigerate opened cans."),
         pet=("Yes, mixing wet and dry food is fine for cats and dogs: wet food adds water and flavor, and dry is "
              "convenient. Count both in the daily calories, so cut the dry portion when you add wet, and don't leave "
              "wet food out for more than about 4 hours."))],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.feeding.free_or_meals",
     "any": ["free feed*", "free choice", "leave food out", "leaving food out", "leave the food out", "leave dry food out",
             "food out all day", "graze", "grazing", "set meals", "scheduled meals", "meal feeding", "set mealtimes",
             "set meal times", "bowl full"],
     "also": [EATERS],
     "not": NOT_EATERS,
     "answers": [by_species(
         cat=("Set meals suit most cats better than free-feeding: two or three measured meals a day help prevent "
              "weight gain and let you notice right away if she stops eating. Free-feeding dry food works for some "
              "lean cats, but most overeat, and a timed feeder or puzzle feeder is a good middle ground."),
         dog=("Set meals are better for most dogs: two measured meals a day prevent overeating, make house training "
              "easier and show you right away if your dog's appetite changes. Put the bowl down for 15 to 20 minutes, "
              "then pick it up until the next meal."),
         pet=("Set meals suit most pets better than free-feeding: measured meals twice a day prevent weight gain and "
              "show you right away if your pet's appetite changes. Some lean cats do fine grazing on dry food, and a "
              "timed feeder is a good middle ground."))],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.feeding.meal_times",
     "any": ["what time", "time of day", "morning or evening", "morning or night", "before or after", "after a walk",
             "after walks", "before a walk", "before walks", "best time to feed", "when should i feed",
             "when to feed", "schedule", "routine"],
     "also": [EATERS, ["feed", "feeding", "fed", "meal", "meals", "eat", "breakfast", "dinner"]],
     "not": NOT_EATERS + ["how much", "how many cups", "potty", "walk schedule", "sleep*"],
     "answers": [by_species(
         cat=("Feed adult cats two or three measured meals a day at roughly the same times, such as morning and "
              "evening, since cats like routine; kittens need three or four. Many owners split the dry food over a "
              "timed feeder and give wet food at breakfast or dinner."),
         dog=("Most adult dogs do best on two meals about 8 to 12 hours apart, like breakfast and an early dinner, at "
              "the same times each day; puppies need three or four. Wait about an hour after a big meal before hard "
              "exercise, especially for deep-chested breeds prone to bloat."),
         pet=("Most adult dogs and cats do best on two measured meals a day at roughly the same times, like breakfast "
              "and an early dinner; puppies and kittens need three or four. Wait about an hour after a big meal before "
              "hard exercise for dogs."))],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.feeding.always_hungry",
     "any": ["always hungry", "constantly hungry", "always starving", "acts starving", "acts like he is starving",
             "acts like she is starving", "never full", "eats everything", "food obsessed", "obsessed with food",
             "insatiable", "hungry all the time", "begs for food", "begging for food", "begs constantly",
             "eating more than usual", "eats more than usual", "increased appetite"],
     "also": [EATERS],
     "not": NOT_EATERS,
     "answers": [by_species(
         cat=("Some cats are just food-driven, but a cat that's suddenly hungrier than usual, especially if she's "
              "losing weight, should see a vet, since hyperthyroidism, diabetes and worms are common causes. "
              "Otherwise feed measured meals, add more wet food, which fills her up for fewer calories, and use a "
              "puzzle feeder so meals last longer."),
         dog=("Some dogs, labs and beagles especially, are just very food-driven, but a sudden jump in appetite can "
              "mean worms, diabetes or Cushing's disease, so check with your vet, especially if he's losing weight or "
              "drinking more. Otherwise measure meals, use a slow feeder or puzzle toy, and add green beans for "
              "filling, low-calorie bulk."),
         pet=("Some pets are just food-driven, but a sudden jump in appetite can mean worms, diabetes or, in cats, an "
              "overactive thyroid, so check with your vet, especially with weight loss or extra thirst. Otherwise "
              "measure meals and use a puzzle feeder so meals last longer."))],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.food.storage",
     "any": ["store*", "storing", "storage", "keep fresh", "stay fresh", "go bad", "goes bad", "expire*", "shelf life",
             "sit out", "sits out", "left out", "leave out", "opened can*", "open can*", "opened bag", "open bag",
             "leftover*", "airtight", "refrigerat*", "fridge"],
     "also": [EATERS + ["kibble"], FOOD + ["kibble", "can", "cans"]],
     "not": NOT_EATERS + ["pet store*", "grocery store*", "store bought", "store brand*", "stores", "in store*",
                          "free feed*", "leave food out all day",
                          # "Which store has the best prices on dog food?": a shop, not keeping food fresh.
                          "which store", "what store", "best store", "cheapest store", "a store", "the store",
                          "store has", "store have", "store sells", "store sell", "store near*", "local store",
                          "online store", "favorite store", "big box store", "department store", "store price*"],
     "answers": ["Keep dry food in its original bag, rolled shut inside an airtight bin, somewhere cool and dry, and use "
                 "it within about six weeks of opening. Cover opened cans and refrigerate them for up to three days, "
                 "and throw out wet food left in the bowl after about 4 hours, sooner on hot days. Wash bowls "
                 "daily."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.feeding.same_food",
     "any": ["same food every day", "same food all the time", "same thing every day", "same food forever",
             "eat the same food", "eating the same food", "bored of the same", "variety", "rotate food*",
             "rotating food*", "rotate flavors", "rotate flavours", "different flavors", "different flavours"],
     "also": [EATERS],
     "not": NOT_EATERS + ["toy*"],
     "answers": ["Yes, it's fine: a complete and balanced food is made to be eaten every day, and dogs and cats don't "
                 "get bored of it the way people do. If you'd like variety, rotate flavors within the same brand or "
                 "add a spoon of wet food, switching gradually so you don't upset their stomach."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.food.condition",
     "any": ["kidney*", "renal", "urinary", "crystals", "bladder stone*", "diabet*", "pancreatitis", "liver",
             "heart disease", "heart condition", "hyperthyroid*", "thyroid"],
     "also": [EATERS, FOOD + ["vet diet*", "prescription"]],
     "not": NOT_EATERS + ["liver treat*", "chicken liver", "beef liver", "liver flavor*", "for me", "my kidneys",
                          "my diabetes", "i am diabetic", "i have diabetes"],
     "answers": [_condition],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.food.breed_size",
     "any": ["large breed", "big breed", "giant breed", "big dog", "big dogs", "large dog", "large dogs", "small breed",
             "toy breed", "small dog", "small dogs", "little dog", "tiny dog"],
     "also": [DOG + ["breed", "breeds"], FOOD],
     "not": NOT_EATERS + CATS,
     "answers": [_breed_size],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.food.coat",
     "any": ["shed*", "coat", "coats", "skin and coat", "shiny coat", "shinier", "dull coat", "dry skin", "flaky",
             "dandruff", "itchy skin"],
     "also": [EATERS, FOOD + ["fish oil", "omega*"]],
     "not": NOT_EATERS + ["winter coat", "rain coat", "raincoat", "coat for", "jacket*", "fleas", "flea"],
     "answers": ["No food stops normal shedding, but one rich in omega-3 and omega-6 fatty acids, like Purina Pro Plan "
                 "Sensitive Skin & Stomach or Hill's Science Diet Sensitive Skin, can cut excess shedding and help a "
                 "dull, flaky coat within a month or two; a fish oil supplement does the same. Brushing a few times a "
                 "week removes the most hair, and sudden bald patches or itching need a vet."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.food.dental",
     "any": ["teeth", "tooth", "dental", "tartar", "plaque", "breath"],
     "also": [EATERS, FOOD],
     "not": NOT_EATERS + ["teething", "baby teeth", "brush*", "toothpaste", "losing teeth", "lost a tooth",
                          "broken tooth", "chew toy*", "bad breath"],
     "answers": ["Dental foods with the VOHC seal, like Hill's Prescription Diet t/d or Hill's Science Diet Oral Care, "
                 "have big kibbles that scrub teeth as your pet chews, and VOHC-approved chews like Greenies help "
                 "too. Regular kibble alone doesn't clean teeth much, so brushing a few times a week with pet "
                 "toothpaste is still the best habit."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.food.high_protein",
     "any": ["high protein", "protein", "proteins", "high energy", "performance food", "sport food",
             "working dog food", "active dog food"],
     "also": [EATERS, FOOD],
     "not": NOT_EATERS + ["novel protein*", "hydrolyzed", "allerg*", "protein bar*", "protein powder*", "for me",
                          "my protein"],
     "answers": [by_species(
         cat=("Cats need plenty of protein, since they're strict carnivores: AAFCO's minimum is 26% on a dry-matter "
              "basis, and most good cat foods have more, with wet food often the highest. Look for named meats like "
              "chicken or salmon in the first ingredients, as in Purina Pro Plan, Wellness CORE or Tiki Cat."),
         dog=("Most healthy adult dogs do well on 18 to 25% protein (AAFCO's minimum is 18%), while active and working "
              "dogs thrive on 26 to 30%, like Purina Pro Plan Sport 30/20 or Eukanuba Premium Performance. Look for "
              "named meats first; more protein isn't better for less active or older dogs with kidney problems."),
         pet=("AAFCO's minimum protein is 18% for adult dogs and 26% for cats, on a dry-matter basis. Active dogs do "
              "well on 26 to 30%, like Purina Pro Plan Sport, and cats, as strict carnivores, need meat-rich food; "
              "look for named meats in the first ingredients."))],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.food.pregnant",
     "any": ["pregnant", "pregnancy", "nursing", "lactating", "expecting", "had kittens", "had puppies", "new mother",
             "new mom", "mama cat", "mom cat", "mother cat", "mother dog", "mama dog"],
     "also": [EATERS, FOOD],
     "not": NOT_EATERS + ["i am pregnant", "i am expecting", "my wife is", "we are expecting", "baby", "babies",
                          "toxoplasm*"],
     "answers": [by_species(
         cat=("Switch a pregnant cat to kitten food in the last few weeks of pregnancy and keep her on it until the "
              "kittens are weaned, at about 8 weeks: it has the extra calories, protein and calcium she needs. Let her "
              "eat as much as she wants while nursing, keep fresh water close by, and skip extra calcium "
              "supplements."),
         dog=("Switch a pregnant dog to a puppy food in the last three to four weeks of pregnancy and keep her on it "
              "until the puppies are weaned: it has the extra calories, protein and calcium she needs. Offer several "
              "smaller meals as her belly fills up, free-feed while she's nursing, and skip extra calcium "
              "supplements."),
         pet=("Switch a pregnant cat or dog to kitten or puppy food in the last few weeks of pregnancy and keep her on "
              "it until the babies are weaned: it has the extra calories, protein and calcium she needs. Let her eat "
              "freely while nursing, keep water close by, and skip extra calcium supplements."))],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.food.budget",
     "any": ["affordable", "cheap", "cheaper", "cheapest", "budget", "inexpensive", "low cost", "save money",
             "saving money", "cost less", "good value", "value", "bargain*", "too expensive", "so expensive",
             "costs a lot"],
     "also": [EATERS, FOOD],
     "not": NOT_EATERS + ["insurance", "vet bill*", "vet visit*", "toy*", "litter*"],
     "answers": [by_species(
         cat=("Good-value cat foods that are still complete and balanced include Purina ONE, Iams, Friskies and Purina "
              "Cat Chow, and store brands like Kirkland Signature are well regarded. Buying bigger bags or cases and "
              "measuring portions saves the most, since price matters less than an AAFCO statement and a named "
              "meat first."),
         dog=("Good-value dog foods that are still complete and balanced include Purina ONE, Iams, Diamond Naturals "
              "and Pedigree, and store brands like Kirkland Signature are well regarded. Buying the biggest bag "
              "you'll finish fresh and measuring portions saves the most, since price matters less than an AAFCO "
              "statement and a named meat first."),
         pet=("Good-value foods that are still complete and balanced include Purina ONE and Iams for dogs and cats, "
              "Diamond Naturals for dogs, and store brands like Kirkland Signature. Buying bigger bags and measuring "
              "portions saves the most, since price matters less than an AAFCO statement and a named meat first."))],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.food.older_pet",
     "any": ["senior", "older", "old", "aging", "ageing", "elderly", "geriatric"],
     "also": [_ONLY_PET, FOOD],
     "not": NOT_EATERS + DOG + CATS + ["years old", "how old", "old food", "older owner*", "senior citizen*",
                                       "for seniors", "for a senior"],
     "answers": ["Older pets usually do best on a senior formula with good-quality protein to keep muscle, fewer "
                 "calories if they're less active, and omega-3s and glucosamine for joints, like Hill's Science Diet "
                 "Adult 7+, Purina Pro Plan Senior or Royal Canin Aging. Pets with kidney or dental problems may need "
                 "a vet diet or softer food, so ask at their senior check-up."],
     "ask": "Is it for a dog or a cat?",
     "weight": 0.05},
    {"id": "pets.feeding.how_much",
     "any": ["how much", "how often", "how many times", "how many meals", "portion*", "times a day", "meals a day",
             "how many cups"],
     "also": [_ONLY_PET, ["feed", "feeding", "food", "eat", "meals", "meal"]],
     "not": NOT_EATERS + DOG + CATS + ["cost*", "money", "spend", "price*", "treat*"],
     "answers": ["Start with the feeding guide on the label for your pet's ideal weight, and split it into two meals a "
                 "day for most adult dogs and cats; puppies and kittens need three or four. Measure with a cup or "
                 "kitchen scale, count treats in the total (under 10%), and adjust if you can no longer feel the ribs "
                 "easily."],
     "ask": "Is it for a dog or a cat, and how old?",
     "weight": 0.05},
    # Below the brand cells (0.65 to 0.70) and the examples food lists (0.54 to 0.66): only "pet food"
    # with no species named, or a dog food ask none of them answers ("What dry food do you recommend?").
    {"id": "pets.food.recommend",
     "any": ["recommend*", "suggest*", "good brand*", "best brand*", "brand*", "best food", "healthiest",
             "best dog food", "best cat food", "best pet food", "good food", "good dog food", "good cat food",
             "good pet food", "options", "what food", "which food", "vets recommend", "vet recommended",
             "dry food", "wet food", "kibble"],
     "also": [EATERS, FOOD],
     "not": NOT_EATERS + ["treat*", "toy*", "litter*", "bowl*", "insurance", "storage", "store", "switch*",
                          "transition*", "allerg*"],
     "answers": [_recommend],
     "ask": "Is it for a dog or a cat, and how old?",
     "weight": -0.15},
]
