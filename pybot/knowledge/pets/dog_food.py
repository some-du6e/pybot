"""Feeding dogs: how often and how much (puppy, adult), when to switch to adult food, which people
foods are safe ("Can dogs eat bananas?", "Is cheese bad for my dog?") and dog-proofing a home.
A food answer needs the food, a dog word and an eat/safe word, so "I made banana bread for my dog
walker" does not fire. Brand and "healthy options" lists are the examples module's
(pybot/knowledge/lists/family_pets.py); weight gain is the fallback's pets.weight topic."""

from .words import DOG, NOT_DOG, PUPPY

# The ask is whether the dog may eat it.
# Not "have" alone: "I have a dog and a vegetable patch" is how many messages open.
_EAT = ["eat", "eats", "eating", "ate", "eaten", "give", "giving", "feed", "feeding", "drink", "drinks", "share",
        "safe", "okay", "ok", "alright", "bad", "toxic", "poison*", "harmful", "dangerous", "allowed", "good for",
        "treat", "treats", "lick", "licked", "swallowed", "can dogs have", "can my dog have", "can a dog have",
        "can puppies have", "can my puppy have", "can a puppy have", "dogs have", "puppies have"]
_FEED = ["feed", "feeding", "fed", "eat", "eats", "meal", "meals", "food", "kibble"]
_AMOUNT = ["how often", "how many times", "how many meals", "how much", "times a day", "meals a day", "times per day",
           "feeding schedule", "feeding routine", "portion", "portions", "cups"]

ENTRIES = [
    {"id": "pets.dogs.puppy_feeding",
     "any": _AMOUNT,
     "also": [PUPPY, _FEED],
     "not": NOT_DOG,
     "answers": ["Feed a puppy three to four small meals a day until about 4 to 6 months, then cut to two or three, "
                 "and most dogs move to two meals a day by 6 to 12 months. Use a food made for puppies, or for "
                 "large-breed puppies if they'll be big, start with the amount on the bag for their expected adult "
                 "weight, and adjust so you can feel but not see their ribs."],
     "ask": "How old is your puppy?"},
    {"id": "pets.dogs.adult_feeding",
     "any": _AMOUNT,
     "also": [DOG, _FEED],
     "not": NOT_DOG + PUPPY,
     "answers": ["Most adult dogs do best on two meals a day, 8 to 12 hours apart. How much depends on their weight, "
                 "age and activity, so start with the feeding guide on the bag for your dog's ideal weight, measure "
                 "with a cup or scale, and adjust if they gain or lose. Count treats too and keep them under 10% of "
                 "daily calories."],
     "ask": "How much does your dog weigh?"},
    {"id": "pets.dogs.senior_food",
     "any": ["senior dog food", "senior food", "senior formula", "food for my senior", "food for my older",
             "food for an older", "food for a senior", "food for my old", "older dog food"],
     "also": [DOG + ["senior dog food", "older dog food"]],
     "not": NOT_DOG,
     "answers": ["Look for a complete senior formula with a named meat first, a little less fat and fewer calories if "
                 "your dog is slowing down, plenty of fiber, and joint support like glucosamine and omega-3s. Hill's "
                 "Science Diet Adult 7+, Purina Pro Plan Senior and Royal Canin Aging are well-tested picks. Dogs with "
                 "kidney or dental problems may need a vet diet or softer food, so ask at their senior check-up."],
     "ask": "How old is your dog, and any health issues?"},
    {"id": "pets.dogs.adult_food_switch",
     "any": ["switch to adult", "switching to adult", "adult food", "adult dog food", "change to adult",
             "move to adult", "stop puppy food", "off puppy food", "puppy food until", "stop feeding puppy food",
             "stay on puppy food", "eat puppy food"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Switch from puppy to adult food at about 12 months for most dogs, around 9 to 12 months for small "
                 "breeds, and 12 to 24 months for large and giant breeds, which keep growing longer. Make the change "
                 "over 7 to 10 days, mixing a little more of the new food into the old each day to avoid an upset "
                 "stomach."],
     "ask": "What breed is your puppy?"},
    {"id": "pets.dogs.food_chocolate",
     "any": ["chocolate", "cocoa", "brownie*", "coffee", "caffeine"],
     "also": [DOG, _EAT],
     "not": NOT_DOG + ["chocolate lab*", "chocolate brown", "chocolate colored", "chocolate coloured"],
     "answers": ["No, chocolate is toxic to dogs: it contains theobromine and caffeine, and dark and baking chocolate "
                 "are the most dangerous. Even a small amount can cause vomiting, a racing heart or seizures in a small "
                 "dog, so if yours ate some, call your vet or a pet poison helpline right away with their weight and "
                 "roughly how much they ate."],
     "ask": ""},
    {"id": "pets.dogs.food_grapes",
     "any": ["grape", "grapes", "raisin", "raisins", "sultana*", "currant*"],
     "also": [DOG, _EAT],
     "not": NOT_DOG,
     "answers": ["No, grapes and raisins can cause sudden kidney failure in dogs, even in small amounts, and there's no "
                 "known safe dose. If your dog ate any, call your vet right away, even if they seem fine, since early "
                 "treatment makes a big difference."],
     "ask": ""},
    {"id": "pets.dogs.food_onion",
     "any": ["onion", "onions", "garlic", "leek", "leeks", "chive", "chives", "shallot*"],
     "also": [DOG, _EAT],
     "not": NOT_DOG,
     "answers": ["No, onions, garlic, leeks and chives damage dogs' red blood cells, whether raw, cooked or powdered, "
                 "so skip foods seasoned with them, like gravy, stuffing and some baby foods. A big dose, or small "
                 "amounts over several days, can cause anemia, so call your vet if your dog ate a lot."],
     "ask": ""},
    {"id": "pets.dogs.food_xylitol",
     "any": ["xylitol", "sugar free", "birch sugar", "chewing gum", "gum"],
     "also": [DOG, _EAT],
     "not": NOT_DOG + ["peanut butter", "gums", "gum disease"],
     "answers": ["No: xylitol, the sweetener in sugar-free gum, candy, some peanut butters and toothpaste, causes a "
                 "dangerous drop in blood sugar and liver damage in dogs, even in tiny amounts. If your dog ate "
                 "something with xylitol, sometimes listed as birch sugar, call a vet immediately."],
     "ask": ""},
    {"id": "pets.dogs.food_peanut_butter",
     "any": ["peanut butter", "peanuts", "peanut"],
     "also": [DOG, _EAT],
     "not": NOT_DOG,
     "answers": ["Yes, plain peanut butter is a safe treat for most dogs in small amounts, as long as it doesn't contain "
                 "xylitol, sometimes called birch sugar, which is toxic to them. Unsalted kinds with no added sugar are "
                 "best, and a teaspoon or so in a Kong is plenty, since it's high in fat."],
     "ask": ""},
    {"id": "pets.dogs.food_nuts",
     "any": ["macadamia*", "almond", "almonds", "walnut*", "pecan*", "cashew*", "pistachio*", "nuts"],
     "also": [DOG, _EAT],
     "not": NOT_DOG + ["peanut*"],
     "answers": ["It's best to skip nuts: macadamias are toxic to dogs and can cause weakness and tremors, walnuts and "
                 "pecans can carry harmful molds, and almonds and other big nuts are hard to digest and can cause a "
                 "blockage. Plain, unsalted peanuts or xylitol-free peanut butter are the safe exception in small "
                 "amounts."],
     "ask": ""},
    {"id": "pets.dogs.food_dairy",
     "any": ["cheese", "milk", "dairy", "yogurt", "yoghurt", "ice cream", "cottage cheese"],
     "also": [DOG, _EAT],
     "not": NOT_DOG,
     "answers": ["In small amounts, yes: most dogs can have a bit of cheese or plain yogurt, and low-fat kinds like "
                 "mozzarella or cottage cheese are best. Many dogs are somewhat lactose intolerant, though, so milk, "
                 "ice cream or a lot of cheese can cause gas or diarrhea, and skip anything with garlic, onion, herbs "
                 "or xylitol."],
     "ask": ""},
    {"id": "pets.dogs.food_fruit",
     "any": ["fruit", "fruits", "apple", "apples", "banana", "bananas", "blueberr*", "strawberr*", "watermelon*",
             "melon", "cantaloupe", "pear", "pears", "mango*", "orange", "oranges", "pineapple*", "raspberr*",
             "peach", "peaches"],
     "also": [DOG, _EAT],
     "not": NOT_DOG + ["grape*", "raisin*", "orange coat", "orange fur"],
     "answers": ["Yes, most fruit is a healthy treat in small pieces: apples without the core and seeds, bananas, "
                 "blueberries, strawberries, seedless watermelon without the rind, pears, mango without the pit, and "
                 "a segment or two of orange. Grapes and raisins are the big exception, since they can cause kidney "
                 "failure, and keep fruit under 10% of daily calories because of the sugar."],
     "ask": ""},
    {"id": "pets.dogs.food_veg",
     "any": ["vegetable*", "veggie*", "carrot*", "green bean*", "broccoli", "cucumber*", "peas", "pumpkin",
             "sweet potato*", "potato*", "spinach", "zucchini", "celery", "lettuce", "tomato*", "corn"],
     "also": [DOG, _EAT],
     "not": NOT_DOG + ["onion*", "garlic", "corn dog*"],
     "answers": ["Yes: carrots, green beans, cucumber, peas, a little broccoli, and plain cooked pumpkin or sweet potato "
                 "all make healthy dog treats. Serve them plain, without butter, salt or seasoning, and cut them small. "
                 "Skip onions, garlic, leeks and chives, which are toxic, plus raw potato and the green parts of "
                 "tomato plants, and corn on the cob, whose cob can cause a blockage."],
     "ask": ""},
    {"id": "pets.dogs.food_bones",
     "any": ["bone", "bones", "chicken bone*", "rib bone*", "steak bone*", "cooked bone*", "raw bone*"],
     "also": [DOG, _EAT],
     "not": NOT_DOG,
     "answers": ["Cooked bones are a no, since they splinter and can crack teeth or tear the gut, and the same goes "
                 "for small bones like chicken wings or ribs. Some owners give large raw bones under supervision, but "
                 "many vets prefer safer dental chews or tough rubber toys like a Kong. If your dog swallowed a cooked "
                 "bone, watch for vomiting, straining or a sore belly and call your vet."],
     "ask": ""},
    {"id": "pets.dogs.food_eggs_meat",
     "any": ["egg", "eggs", "chicken", "turkey", "rice", "salmon", "tuna", "fish", "beef", "pork", "ham",
             "bacon", "meat", "steak"],
     "also": [DOG, _EAT],
     "not": NOT_DOG + ["bone*", "chicken wing*", "raw diet", "raw food", "raw meat", "kibble", "brand*", "dog food",
                       "food allerg*", "allerg*", "fish tank*", "aquarium*", "goldfish", "pet fish", "fish food",
                       "fish oil", "salmon oil"],
     "answers": ["Plain cooked chicken, turkey, lean beef, white rice, eggs and boneless salmon are all safe and good "
                 "protein for dogs, and chicken with rice is the classic bland meal for an upset stomach. Cook it "
                 "plain, without onion, garlic or heavy seasoning, and skip fatty meats like bacon and ham, which can "
                 "trigger pancreatitis, plus raw fish and any cooked bones."],
     "ask": ""},
    {"id": "pets.dogs.people_food",
     "any": ["human food*", "people food*", "table food", "our food", "my food", "leftovers", "scraps",
             "what can dogs eat", "what can my dog eat", "what can puppies eat", "foods are safe", "food is safe",
             "foods can dogs", "foods are toxic", "foods are bad", "foods are dangerous", "foods to avoid",
             "toxic foods", "toxic to dogs", "bad for dogs", "poisonous to dogs"],
     "also": [DOG],
     "not": NOT_DOG + ["dog food brand*", "kibble", "begs", "begging", "at the table"],
     "answers": ["Safe people foods in small amounts include plain cooked chicken, rice, carrots, green beans, pumpkin, "
                 "apples without seeds, blueberries and xylitol-free peanut butter. Never give chocolate, grapes or "
                 "raisins, onions, garlic, xylitol, macadamia nuts, alcohol or cooked bones. Keep extras under 10% of "
                 "daily calories, and skip anything fatty, salty or seasoned."],
     "ask": ""},
    {"id": "pets.dogs.dog_proofing",
     "any": ["dog proof*", "puppy proof*", "proof my home", "proof my house", "proof the house", "proof the home",
             "proof my apartment", "make my home safe", "make my house safe", "make my apartment safe",
             "home safe for", "house safe for", "apartment safe for", "hazards", "dangers in the home",
             "household dangers"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Get down to puppy height and clear anything they could chew or swallow: tuck away cords and chargers, "
                 "keep shoes, socks and kids' toys off the floor, and lock away medicines, cleaning products and the "
                 "trash. Keep chocolate, grapes, onions and sugar-free gum out of reach, block stairs and balconies "
                 "with gates, and check your houseplants against the ASPCA's toxic plant list."],
     "ask": "How old is your puppy?"},
]
