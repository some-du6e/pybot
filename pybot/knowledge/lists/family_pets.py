"""Family life and pets: traditions, celebrations, parenting, breeds, pet health and supplies."""

import re

_DOG = ["dog", "dogs", "puppy", "puppies", "pup", "pups"]
_CAT = ["cat", "cats", "kitten", "kittens", "kitty"]
_PET = _DOG + _CAT + ["pet", "pets"]
_ILL = ["ill", "illness*", "sick*", "disease*", "health*", "unwell", "pain", "hurt*", "wrong", "problem*",
        "issue*", "symptom*", "vet"]
_KIDS = ["kid", "kids", "child", "children", "toddler*", "son", "daughter", "teen*"]

# Traditional anniversary gifts: (theme, gift idea).
_ANNIVERSARY = {1: ("paper", "a framed print or a book of love letters"), 5: ("wood", "a carved keepsake"),
                10: ("tin", "a tin keepsake box"), 15: ("crystal", "crystal glasses"), 20: ("china", "a china set"),
                25: ("silver", "a silver frame or jewelry"), 30: ("pearl", "pearl earrings or a necklace"),
                35: ("coral", "coral jewelry"), 40: ("ruby", "ruby jewelry"), 45: ("sapphire", "a sapphire piece"),
                50: ("gold", "something gold, like a locket or watch"), 55: ("emerald", "emerald jewelry"),
                60: ("diamond", "diamond jewelry")}
_ORDINALS = {"first": 1, "fifth": 5, "tenth": 10, "fifteenth": 15, "twentieth": 20, "twenty fifth": 25,
             "thirtieth": 30, "thirty fifth": 35, "fortieth": 40, "forty fifth": 45, "fiftieth": 50,
             "fifty fifth": 55, "sixtieth": 60}
_ORDINAL_RX = re.compile(r"\b(?:(\d{1,2})(?:st|nd|rd|th)|(" + "|".join(sorted(_ORDINALS, key=len, reverse=True))
                         + r"))\b(?= (?:wedding )?anniversar)")
_ANNIVERSARY_IDEAS = ("a family dinner or party, renewing their vows, a weekend trip somewhere meaningful, and a "
                      "photo book or video of messages from friends and family")


def _anniversary(turn, ctx):
    m = _ORDINAL_RX.search(turn.text)
    years = (int(m.group(1)) if m.group(1) else _ORDINALS[m.group(2)]) if m else 0
    if years in _ANNIVERSARY:
        theme, gift = _ANNIVERSARY[years]
        return ("Congratulations, %d years is a wonderful milestone! Lovely ways to celebrate are %s. The "
                "traditional theme for year %d is %s, so %s makes a thoughtful gift." % (years, _ANNIVERSARY_IDEAS,
                                                                                         years, theme, gift))
    return ("Lovely ways to celebrate a big anniversary are %s, plus a gift tied to the traditional theme: "
            "silver for the 25th, pearl for the 30th, ruby for the 40th and gold for the 50th." % _ANNIVERSARY_IDEAS)


_ADOPTION_DOGS = ("Shelters are full of mixed breeds, which are often healthy, wonderful pets, plus many "
                  "Labrador mixes, pit bull-type dogs, Chihuahuas, beagles and German Shepherd mixes. For cats, "
                  "domestic shorthairs are the most common. If you want a particular breed, look for a "
                  "breed-specific rescue.")
_ADOPTION_CATS = ("Most shelter cats are domestic shorthairs, with some domestic medium and longhairs, in every "
                  "color from tabby and tuxedo to black, orange and calico. Purebreds are rare, though Siamese and "
                  "Maine Coon mixes turn up, and breed rescues exist for Siamese, Persians and Maine Coons. "
                  "Kittens go fast, while adult cats come with a known personality.")


def _adoption_breeds(turn, ctx):
    """Cats get the cat answer when the message names cats and no dogs."""
    words = turn.wordset
    if words & {"cat", "cats", "kitten", "kittens", "kitty", "kitties"} and not words & set(_DOG):
        return _ADOPTION_CATS
    return _ADOPTION_DOGS


LISTS = [
    # ---- family
    {"id": "family.pets",
     "any": ["family pet*", "pet", "pets", "animal*"],
     "also": [["family", "kids", "children", "child", "household"]],
     "not": ["farm", "zoo", "wild", "stuffed"],
     "answers": ["Popular family pets are dogs (Labradors, golden retrievers and beagles are great with kids), "
                 "cats, guinea pigs, rabbits, fish and budgies. Guinea pigs and fish are good low-cost starter "
                 "pets, while a dog needs the most time but gives the most back."]},
    {"id": "family.heirlooms",
     "any": ["heirloom*", "keepsake*", "things passed down", "items passed down"],
     "answers": ["Common family heirlooms are jewelry (wedding rings, watches, brooches), quilts and handmade "
                 "blankets, family Bibles and photo albums, furniture like a rocking chair or grandfather clock, "
                 "china and silverware, handwritten recipe books, letters and military medals."]},
    {"id": "family.holiday_traditions",
     "any": ["tradition*", "ritual*", "custom*"],
     "also": [["holiday*", "christmas", "thanksgiving", "hanukkah", "festive", "new year*", "easter"]],
     "not": ["culture", "country", "countries", "world"],
     "answers": ["Common family holiday traditions are decorating the tree together, a big shared meal, baking "
                 "cookies, opening one gift on Christmas Eve, matching pajamas, a favorite holiday movie, board "
                 "game nights, and volunteering or giving to people in need. Starting a small tradition of your "
                 "own, like a yearly ornament for each child, is lovely."]},
    {"id": "family.traditions",
     "any": ["family tradition*", "tradition*"],
     "also": [["family", "families", "kids", "children"]],
     "not": ["holiday*", "christmas", "thanksgiving", "hanukkah", "culture", "country", "countries"],
     "weight": -0.02,
     "answers": ["Fun family traditions include a weekly pizza or game night, Sunday pancakes, birthday "
                 "breakfasts in bed, a yearly camping trip or vacation spot, first-day-of-school photos, "
                 "holiday baking, and a family movie marathon. The best ones are simple enough to repeat every "
                 "year."]},
    {"id": "family.parenting_styles",
     "any": ["parenting style*", "parenting approach*", "styles of parenting", "types of parenting",
             "parenting method*", "parenting type*", "kinds of parenting", "parenting"],
     "not": ["tip*", "book*", "class*"],
     "answers": ["Psychologists describe four main parenting styles: authoritative (warm with clear, explained "
                 "rules, linked to the best outcomes), authoritarian (strict rules with little warmth), "
                 "permissive (warm but few limits) and uninvolved (little warmth or structure). Most experts "
                 "recommend aiming for authoritative: loving, consistent and fair."]},
    {"id": "family.anniversary",
     "any": ["anniversar*"],
     "answers": [_anniversary]},
    {"id": "family.graduation",
     "any": ["graduat*"],
     "answers": ["Congratulations to the graduate! Popular ways to celebrate are a party or open house with family and friends, a "
                 "dinner at their favorite restaurant, a trip, a photo shoot in cap and gown, and gifts like "
                 "money toward college, a laptop, or a memory book filled with notes from loved ones."]},
    {"id": "family.birthday_parties",
     "any": ["birthday*", "party idea*", "party theme*", "parties"],
     "also": [["birthday*", "party", "parties", "celebrat*", "theme*"]],
     "not": ["gift*", "present*", "cake*", "surprise"],
     "answers": ["Fun birthday ideas are a dinner with close friends at a favorite restaurant, a backyard barbecue "
                 "or garden party, a themed party (a favorite decade, movie or game), an experience like an escape "
                 "room, cooking class or concert, a weekend trip, or a cozy game night. For kids, a themed party "
                 "with a craft or a scavenger hunt is always a hit."]},
    {"id": "family.surprise_party",
     "any": ["party*", "celebration*", "idea*", "surprise*", "ways"],
     "also": [["surprise"]],
     # a Father's Day surprise is the day itself (family.celebrate.fathers_day), not a party
     "not": ["mother's day", "mothers day", "father's day", "fathers day", "mom's day", "dad's day"],
     "answers": ["Great surprise party ideas: gather close friends and family at a favorite restaurant or a "
                 "backyard dinner, decorate with photos from through the years, collect a video of messages from "
                 "people who can't come, pick a theme they love (a decade, a movie, a garden tea party), and have "
                 "someone they trust bring them along on a believable pretext."]},
    {"id": "family.kids_birthday",
     "any": ["birthday*", "party idea*", "party theme*", "parties", "party"],
     "also": [["kid", "kids", "child", "children", "son", "daughter", "toddler*", "year old", "boy", "girl"]],
     "not": ["gift*", "present*", "cake*", "surprise"],
     "answers": ["Fun kids' birthday ideas are a themed party (dinosaurs, superheroes, unicorns, space or Harry "
                 "Potter), a backyard treasure hunt, a pizza-making or cupcake-decorating party, a craft or slime "
                 "party, a trip to a trampoline park, bowling alley or swimming pool, and a movie sleepover for "
                 "older kids. Two hours is plenty for little ones."]},
    {"id": "family.activities",
     "any": ["family activit*", "activit*", "things to do", "thing to do", "fun ideas", "outings", "family fun",
             "ways to spend time", "family day*"],
     "also": [["family", "families", "kids", "children", "together"]],
     "not": ["school", "classroom", "holiday*", "christmas", "fall", "autumn", "winter", "snow", "halloween", "easter",
             "reunion*", "gathering*", "picnic*", "camping"],
     "answers": ["Fun family activities include board game nights, picnics and hikes, bike rides, movie nights "
                 "with popcorn, baking together, visiting a museum or zoo, camping in the backyard, and a big "
                 "puzzle or craft project. Taking turns choosing the activity keeps everyone excited."]},
    {"id": "family.kids_activities",
     "any": ["activit*", "things to do", "games", "fun things"],
     "also": [_KIDS],
     "not": ["school", "classroom", "family", "families", "sport*"],
     "answers": ["Fun activities for kids include arts and crafts, building a blanket fort, scavenger hunts, "
                 "baking, trips to the playground or library, bike rides, nature walks, LEGO, board games and "
                 "simple science experiments like a baking soda volcano."]},
    {"id": "family.communication_styles",
     "any": ["communication style*", "styles of communication", "ways of communicating", "ways siblings communicate"],
     "answers": ["The main communication styles are assertive (clear and respectful, the healthiest), passive "
                 "(avoiding conflict and not saying what you need), aggressive (blaming or shouting) and "
                 "passive-aggressive (indirect jabs and sulking). Siblings often show all four, and calm 'I "
                 "feel...' statements help everyone move toward assertive."]},
    {"id": "family.baby_essentials",
     "any": ["baby essential*", "newborn essential*", "baby item*", "baby gear", "baby supplies", "essentials",
             "things i need", "items"],
     "also": [["baby", "newborn", "infant"]],
     "answers": ["Newborn essentials are a safe crib or bassinet with a firm mattress, a rear-facing car seat, "
                 "diapers and wipes, a few onesies and sleep sacks, burp cloths, bottles or nursing supplies, "
                 "a stroller or baby carrier, and a baby thermometer. Babies outgrow clothes fast, so skip "
                 "buying lots of newborn sizes."]},
    {"id": "family.kids_chores",
     "any": ["chore*", "household task*", "household job*", "jobs around the house", "jobs at home"],
     "also": [_KIDS],
     "answers": ["Age-appropriate chores for kids: toddlers can put toys away and help feed a pet; ages 5 to 7 "
                 "can make their bed, set the table and sort laundry; ages 8 to 12 can load the dishwasher, "
                 "vacuum and help cook; teens can do their own laundry, mow the lawn and cook simple meals."]},
    # ---- pets
    {"id": "pets.dog_breeds",
     "any": ["dog breed*", "breed*", "type* of dog*", "kind* of dog*", "dogs"],
     "also": [_DOG],
     "not": ["small", "little", "apartment*", "large", "big", "hypoallergenic", "allerg*", "shed*", "adopt*",
             "shelter*", "rescue*", "food*", "toy*", "treat*", "health", "disease*", "illness*", "sign*"],
     "answers": ["Popular dog breeds include the Labrador Retriever, Golden Retriever, French Bulldog, German "
                 "Shepherd, Poodle, Beagle and Dachshund. Labs and Goldens are famously friendly with families, "
                 "and Poodles are a good pick if allergies are a concern."],
     "pick": "For a first family dog, a Labrador or Golden Retriever is the classic friendly choice."},
    {"id": "pets.small_dog_breeds",
     "any": ["dog breed*", "breed*", "dogs", "type* of dog*"],
     "also": [_DOG, ["small", "little", "apartment*", "tiny", "toy breed*"]],
     "answers": ["Popular small dog breeds are the French Bulldog, Cavalier King Charles Spaniel, Shih Tzu, "
                 "Pomeranian, Dachshund, Chihuahua, Yorkshire Terrier and Boston Terrier. Cavaliers and Shih "
                 "Tzus are calm and affectionate, which makes them great for apartments."],
     "pick": "For a calm apartment companion, a Cavalier King Charles Spaniel or Shih Tzu is a great pick."},
    {"id": "pets.large_dog_breeds",
     "any": ["dog breed*", "breed*", "dogs", "type* of dog*"],
     "also": [_DOG, ["large", "big", "giant"]],
     "answers": ["Popular large dog breeds are the Labrador Retriever, Golden Retriever, German Shepherd, "
                 "Bernese Mountain Dog, Great Dane, Newfoundland, Rottweiler and Siberian Husky. Labs, Goldens "
                 "and Bernese are known as gentle giants with families."]},
    {"id": "pets.hypoallergenic_dogs",
     "any": ["dog breed*", "breed*", "dogs", "type* of dog*"],
     "also": [_DOG, ["hypoallergenic", "allerg*", "do not shed", "shed*", "low shedding"]],
     "answers": ["Dogs often recommended for allergy sufferers are Poodles (toy, miniature or standard), Bichon "
                 "Frise, Maltese, Portuguese Water Dog, Schnauzers, Shih Tzu and Yorkshire Terrier, plus "
                 "poodle mixes like Labradoodles. No dog is fully allergen-free, so spend time with one before "
                 "committing."]},
    {"id": "pets.adoption_breeds",
     "any": ["breed*", "pets", "animals", "dogs", "cats"],
     "also": [["adopt*", "shelter*", "rescue*"]],
     "answers": [_adoption_breeds]},
    {"id": "pets.cat_breeds",
     "any": ["cat breed*", "breed*", "type* of cat*", "kind* of cat*", "cats"],
     "also": [_CAT],
     "not": ["adopt*", "shelter*", "rescue*", "food*", "toy*", "health", "disease*", "illness*", "sign*",
             "allergies", "diet*"],
     "answers": ["Popular cat breeds include the Maine Coon (big and gentle), Ragdoll (floppy and "
                 "affectionate), British Shorthair (calm), Siamese (talkative), Persian (long-haired and "
                 "laid-back), Bengal (energetic with a leopard-like coat) and Sphynx (hairless). Domestic "
                 "shorthairs from a shelter make great pets too."]},
    {"id": "pets.easy_pets",
     "any": ["pet", "pets", "animal*", "small pet*", "pocket pet*", "starter pet*"],
     "also": [["low maintenance", "easy", "easiest", "small", "beginner*", "first", "apartment*", "busy", "simple"]],
     "not": ["food*", "toy*", "dog*", "cat*"],
     "answers": ["Good low-maintenance pets are betta fish, leopard geckos, hamsters, guinea pigs, rabbits, "
                 "budgies and adult cats. Guinea pigs are friendly and rarely bite, which makes them great for "
                 "kids, while a betta fish is the easiest of all."],
     "pick": "If you want the easiest start, a betta fish or a pair of guinea pigs is hard to beat."},
    {"id": "pets.seniors",
     "any": ["pet", "pets", "animal*", "dog*", "cat*", "companion*"],
     "also": [["senior citizen*", "seniors", "elderly", "older people", "older adult*", "retire*", "grandparent*",
               "grandma", "grandpa"]],
     "answers": ["Good pets for seniors are adult cats, small calm dogs like Cavalier King Charles Spaniels or "
                 "Shih Tzus, older dogs from a shelter, birds like budgies or canaries, and fish. An adult or "
                 "senior animal is often best, since it's calmer and its personality is already known."]},
    {"id": "pets.exotic",
     "any": ["exotic pet*", "unusual pet*", "reptile*", "lizard*", "snake*"],
     "also": [["pet*", "own", "keep"]],
     "answers": ["Popular reptile and exotic pets are leopard geckos (the best beginner reptile), bearded "
                 "dragons, corn snakes, ball pythons, crested geckos, tortoises and axolotls. They need the "
                 "right tank, heat and lighting, so research the setup before you buy."]},
    {"id": "pets.fish",
     "any": ["fish"],
     "also": [["aquarium*", "tank*", "beginner*", "pet*", "easy", "bowl"]],
     "not": ["food", "cook*", "eat*", "recipe*", "dish*", "oil"],
     "answers": ["Good beginner fish are bettas, guppies, platies, mollies, zebra danios, neon tetras and "
                 "corydoras catfish. Goldfish are hardy but need a big tank, and cycling the tank for a few "
                 "weeks before adding fish matters more than anything."]},
    {"id": "pets.birds",
     "any": ["bird", "birds", "parrot*"],
     "also": [["pet*", "own", "keep", "cage*"]],
     "answers": ["Popular pet birds are budgies (parakeets), cockatiels, lovebirds, canaries, finches, conures "
                 "and African grey parrots. Budgies and cockatiels are friendly, easy to tame and good for "
                 "beginners; big parrots can live 50 years and need lots of attention."]},
    {"id": "pets.older_cat_health",
     "any": ["health issue*", "health problem*", "illness*", "disease*", "condition*", "problems", "issues"],
     "also": [_CAT, ["senior", "older", "old", "aging", "ageing", "elderly"]],
     "answers": ["Common health problems in older cats are kidney disease, hyperthyroidism, arthritis, dental "
                 "disease, diabetes and weight loss or obesity. Watch for drinking more, weight changes, "
                 "stiffness or bad breath, and book a senior checkup with blood work every 6 to 12 months."]},
    {"id": "pets.cat_illness_signs",
     "any": ["sign*", "symptom*", "health issue*", "health problem*", "illness*", "disease*"],
     "also": [_CAT, _ILL],
     "not": ["senior", "older", "aging", "elderly"],
     "weight": -0.01,
     "answers": ["Common signs of illness in cats are hiding more than usual, eating or drinking less (or "
                 "drinking much more), weight loss, vomiting or diarrhea, litter box changes, an unkempt coat, "
                 "lethargy and changes in breathing. Cats hide pain well, so any sudden change is worth a vet "
                 "call."]},
    {"id": "pets.dog_illness_signs",
     "any": ["sign*", "symptom*", "health issue*", "health problem*", "illness*", "disease*"],
     "also": [_DOG, _ILL],
     "not": ["food*", "diet*"],
     "weight": -0.01,
     "answers": ["Common signs of illness in dogs are low energy, eating less, vomiting or diarrhea, drinking "
                 "much more than usual, coughing, limping, itchy skin or ears, and changes in behavior. Common "
                 "problems include ear infections, skin allergies, dental disease, obesity and arthritis, and a "
                 "yearly checkup catches most early."]},
    {"id": "pets.cat_food",
     "any": ["food*", "diet*", "brand*", "option*", "meal*"],
     "also": [_CAT],
     # "options" alone: "I need someone to watch my cat on my trip. What are my options?" is not food.
     "not": ["toxic", "poison*", "dangerous", "can not eat", "should not eat", "bad for", "allerg*", "sensitiv*",
             "restriction*", "intoleran*", "hypoallergenic", "dog*", "puppy", "puppies", "trip", "trips", "travel*",
             "vacation*", "holiday*", "away", "sitter*", "sitting", "boarding", "watch my", "look after",
             "take care of", "litter*", "toy*", "insurance", "adopt*", "groom*"],
     "answers": ["Good cat food options are complete wet food (great for hydration), quality dry food that meets "
                 "AAFCO standards, or a mix of both, with a named meat like chicken, turkey or salmon first on "
                 "the label. Popular brands include Purina Pro Plan, Royal Canin, Hill's Science Diet, Wellness "
                 "and Tiki Cat; skip dog food, cow's milk, onions and garlic."]},
    {"id": "pets.cat_diets",
     "any": ["dietary restriction*", "food allerg*", "allerg*", "diet*", "food*", "special diet*", "sensitivit*"],
     "also": [_CAT, ["allerg*", "sensitiv*", "restriction*", "intoleran*", "special diet*", "hypoallergenic", "itchy"]],
     "not": ["toxic", "poison*", "dangerous", "can not eat", "should not eat", "bad for"],
     "answers": ["Common special diets for cats with food allergies are limited-ingredient diets built on one "
                 "novel protein (duck, rabbit or venison), hydrolyzed-protein prescription diets your vet can "
                 "prescribe, and hypoallergenic or grain-free formulas. The usual triggers are chicken, beef, fish "
                 "and dairy, so feed only the new food for 8 to 12 weeks to see if symptoms clear."]},
    {"id": "pets.dog_food",
     "any": ["food*", "diet*", "option*", "treat*", "snack*", "meal*", "brand*"],
     # Health words only: "What's the best food for my dog?" wants brands (pets.food.recommend), and this
     # list's people-food extras lost to it on val (+0.135 with "good" and "best" gone).
     "also": [_DOG, ["health*", "nutritious", "natural", "human food*"]],
     "not": ["toxic", "poison*", "dangerous", "can not eat", "should not eat", "bad for", "allerg*"],
     "answers": ["Healthy options for your dog are a complete food that meets AAFCO standards with a named meat "
                 "like chicken or salmon first on the label, plus dog-safe extras such as plain cooked chicken, "
                 "carrots, green beans, pumpkin, blueberries and apple slices without seeds. Never feed grapes, "
                 "onions, chocolate or xylitol."]},
    {"id": "pets.toxic_foods_dogs",
     "any": ["food*", "thing*", "plant*"],
     "also": [_DOG, ["toxic", "poison*", "dangerous", "can not eat", "should not eat", "bad for", "avoid", "unsafe"]],
     "answers": ["Foods that are toxic to dogs include chocolate, grapes and raisins, onions and garlic, xylitol "
                 "(a sweetener in sugar-free gum and some peanut butters), macadamia nuts, alcohol, caffeine "
                 "and cooked bones. Call your vet right away if your dog eats any of them."]},
    {"id": "pets.toxic_foods_cats",
     "any": ["food*", "thing*", "plant*", "flower*"],
     "also": [_CAT, ["toxic", "poison*", "dangerous", "can not eat", "should not eat", "bad for", "avoid", "unsafe"]],
     "answers": ["Things that are toxic to cats include lilies (even the pollen), onions and garlic, chocolate, "
                 "grapes and raisins, alcohol, caffeine, raw dough, and human medicines like acetaminophen. Keep "
                 "lilies out of the house entirely, and call a vet quickly if your cat eats something risky."]},
    {"id": "pets.toy_materials",
     "any": ["material*"],
     "also": [["toy*", "chew*"]],
     "answers": ["Safe materials for pet toys are natural rubber (like KONG toys), food-grade silicone, "
                 "untreated cotton rope, sisal for cat scratchers, felted wool, hemp and BPA-free nylon. Avoid "
                 "toys with small parts, loose strings or toxic dyes, and replace anything that starts breaking "
                 "apart."]},
    {"id": "pets.dog_toys",
     "any": ["toy*", "chew*"],
     "also": [_DOG],
     "not": ["material*"],
     "answers": ["Popular dog toys are KONG toys you can stuff with treats, rope tug toys, tennis balls, "
                 "squeaky plush toys, puzzle feeders, snuffle mats and durable chews like Nylabones. Puzzle toys "
                 "are great for tiring out a smart dog on rainy days."]},
    {"id": "pets.cat_toys",
     "any": ["toy*"],
     "also": [_CAT],
     "not": ["material*"],
     "answers": ["Cats love wand toys with feathers, crinkle balls, catnip mice, laser pointers (finish on a "
                 "real toy or treat), puzzle feeders, tunnels and scratching posts. Ten minutes of wand play "
                 "twice a day keeps an indoor cat happy and fit."]},
    {"id": "pets.toys_general",
     "any": ["pet toy*", "toy*"],
     "also": [["pet", "pets"]],
     "not": _DOG + _CAT + ["material*"],
     "answers": ["Popular pet toys are puzzle feeders and treat-dispensing toys, rope and rubber chew toys "
                 "like KONG, plush squeaky toys, balls for fetch, feather wands and catnip mice for cats, and "
                 "tunnels or chew blocks for rabbits and guinea pigs. Pick toys sized so they can't be "
                 "swallowed."]},
    {"id": "pets.grooming_products",
     "any": ["grooming product*", "grooming supplies", "grooming tool*", "shampoo*", "grooming item*", "brush*",
             "products"],
     "also": [_PET + ["grooming"]],
     "answers": ["Good grooming basics are a brush suited to the coat (slicker brush, de-shedding tool or "
                 "bristle brush), a gentle pet shampoo such as an oatmeal formula, nail clippers, ear cleaner "
                 "and a pet toothbrush with enzyme toothpaste. For eco-friendly picks, look for plant-based, "
                 "biodegradable shampoos and bamboo-handled brushes."]},
    {"id": "pets.eco_grooming",
     "any": ["grooming product*", "grooming supplies", "grooming tool*", "shampoo*", "grooming item*", "products",
             "brush*"],
     "also": [_PET + ["grooming"], ["eco*", "natural", "organic", "green", "sustainable", "biodegradable",
                                     "environment*", "plant based", "non toxic"]],
     "answers": ["Popular eco-friendly grooming picks are plant-based, biodegradable shampoos like Earthbath, "
                 "Burt's Bees for Pets and 4-Legger, bamboo-handled brushes and combs, compostable poop bags, and "
                 "refillable or bulk shampoo to cut plastic. Look for formulas free of sulfates, parabens and "
                 "artificial fragrance, which are gentler on sensitive skin too."]},
    {"id": "pets.puppy_supplies",
     "any": ["supplies", "essentials", "things i need", "things i will need", "items", "stuff", "checklist"],
     "also": [_DOG],
     "answers": ["Puppy essentials are a crate, a bed, food and water bowls, puppy food, a collar or harness "
                 "with an ID tag, a leash, chew toys, small training treats, poop bags, an enzyme cleaner for "
                 "accidents and a brush. Book a vet visit in the first week too."]},
    {"id": "pets.kitten_supplies",
     "any": ["supplies", "essentials", "things i need", "things i will need", "items", "stuff", "checklist"],
     "also": [_CAT],
     "answers": ["Kitten essentials are a litter box and unscented litter, kitten food, food and water bowls, a "
                 "carrier, a scratching post, a cozy bed, a few toys like a wand and balls, a brush and nail "
                 "clippers. Set up a quiet room for the first few days so the kitten can settle in."]},
    {"id": "pets.senior_pet_benefits",
     "any": ["benefit*", "advantage*", "pros", "reason*", "good thing*"],
     "also": [["senior", "older", "adult", "old"], _PET + ["adopt*"]],
     "answers": ["Senior pets are usually calm and already house-trained, their size and personality are "
                 "known, and they need less exercise and training than a puppy or kitten. You also give a home "
                 "to an animal that is often overlooked in shelters, and adoption fees are often lower."]},
    {"id": "pets.kids_benefits",
     "any": ["benefit*", "advantage*", "pros", "reason*", "good thing*"],
     "also": [_PET, _KIDS + ["family"]],
     "answers": ["Pets teach kids responsibility and empathy, get them moving and playing outside, and offer "
                 "comfort and companionship that can ease stress. Kids who grow up around pets may even have "
                 "fewer allergies, and caring for an animal builds routine and confidence."]},
    {"id": "pets.benefits",
     "any": ["benefit*", "advantage*", "pros", "good thing*"],
     "also": [_PET + ["adopt*"]],
     "not": ["senior", "older", "adult"] + _KIDS,
     "weight": -0.02,
     "answers": ["Owning a pet lowers stress and loneliness, gets you moving (dog owners walk far more), can "
                 "lower blood pressure, and adds routine and fun to your days. Adopting from a shelter also "
                 "saves a life and usually costs less than buying from a breeder."]},
    {"id": "family.wedding_themes",
     "any": ["wedding theme*", "wedding idea*", "theme*", "wedding decor*", "wedding style*"],
     "also": [["wedding*", "reception*"]],
     "answers": ["Popular wedding themes are rustic barn or farmhouse, boho with dried flowers and macrame, "
                 "classic black-tie elegance, garden or greenhouse, beach, vintage, minimalist modern, and "
                 "seasonal looks like a winter wonderland or an autumn harvest. Choosing a theme that suits your "
                 "venue makes the decor feel natural."]},
    {"id": "family.baby_names",
     "any": ["baby name*", "names for a baby", "names for my baby", "name*"],
     "also": [["baby", "babies", "newborn", "boy name*", "girl name*", "son", "daughter", "pregnant", "expecting"]],
     "not": ["dog*", "cat*", "pet*", "puppy", "kitten*"],
     "answers": ["Popular baby names in the US include Olivia, Emma, Charlotte, Amelia and Sophia for girls, and "
                 "Liam, Noah, Oliver, James and Elijah for boys. Classic names like Henry, Theodore, Eleanor and "
                 "Violet have been climbing too. Saying the full name out loud with your surname is a good "
                 "test."]},
    {"id": "pets.dog_names",
     "any": ["name*", "names for a dog", "dog name*", "puppy name*"],
     "also": [_DOG],
     "answers": ["Popular dog names are Luna, Bella, Daisy, Lucy and Bailey for girls, and Max, Charlie, Cooper, "
                 "Milo and Buddy for boys. Short names with one or two syllables, like Max or Luna, are easiest "
                 "for a dog to learn, and avoid names that sound like commands such as 'sit' or 'no'."]},
    {"id": "pets.cat_names",
     "any": ["name*", "cat name*", "kitten name*"],
     "also": [_CAT],
     "answers": ["Popular cat names are Luna, Bella, Lily, Nala and Cleo for girls, and Oliver, Leo, Milo, "
                 "Simba and Charlie for boys. Food names like Mochi, Pepper or Biscuit are fun too, and cats "
                 "respond best to names with a clear 'ee' sound."]},
    {"id": "pets.dog_tricks",
     "any": ["trick*", "command*", "cue*", "things to teach"],
     "also": [_DOG],
     "answers": ["Popular dog tricks to teach are sit, down, stay, shake or paw, spin, roll over, play dead, high "
                 "five, speak and 'leave it'. Teach one at a time in 5-minute sessions with small treats, and "
                 "always end on a success."]},
    {"id": "pets.cat_behaviors",
     "any": ["behavio*", "habit*", "body language", "signs", "things cats do"],
     "also": [_CAT],
     "not": ["ill*", "sick*", "disease*", "pain"],
     "answers": ["Common cat behaviors are kneading (a comforting habit from kittenhood), slow blinking (a sign "
                 "of trust), headbutting and rubbing to mark you with their scent, scratching to keep claws "
                 "healthy, chattering at birds, bringing you 'gifts', and night-time zoomies. A thrashing tail "
                 "usually means irritation."]},
    {"id": "pets.dog_behaviors",
     "any": ["behavio*", "habit*", "body language", "things dogs do"],
     "also": [_DOG],
     "not": ["ill*", "sick*", "disease*", "pain", "problem*", "aggress*", "bark*", "bite*", "biting"],
     "answers": ["Common dog behaviors are tail wagging (a loose, wide wag means happy), play bows with the front "
                 "end down, leaning on you for comfort, sniffing everything to read the news, circling before "
                 "lying down, digging, and the post-bath zoomies. A tucked tail or yawning and lip licking can "
                 "signal stress."]},
    {"id": "pets.happy_dog_signs",
     "any": ["sign*"],
     "also": [_DOG, ["happy", "content", "loves me", "likes me", "trusts me", "bond*", "relaxed"]],
     "answers": ["Signs of a happy dog are a loose, wiggly body, a relaxed open mouth, a tail wagging at a natural "
                 "height, play bows, soft eyes, a good appetite, and leaning on you or rolling over for belly "
                 "rubs. Following you around and settling calmly at home are good signs of a strong bond too."]},
    {"id": "pets.happy_cat_signs",
     "any": ["sign*"],
     "also": [_CAT, ["happy", "content", "loves me", "likes me", "trusts me", "bond*", "relaxed"]],
     "answers": ["Signs of a happy cat are slow blinks at you, purring, kneading, a tail held high with a little "
                 "curl at the tip, head bumps and cheek rubs, a healthy appetite, and sleeping where it can see "
                 "you. Showing you its belly is a big sign of trust, even if it doesn't want it rubbed."]},
    {"id": "pets.cat_litter",
     "any": ["litter*", "cat litter*", "kitty litter*"],
     "also": [["type*", "kind*", "best", "brand*", "popular", "good", "option*", "different"]],
     "answers": ["The main types of cat litter are clumping clay (the most popular and easiest to scoop), silica "
                 "crystals (great odor control), pine pellets, wheat, corn or walnut litters (natural and "
                 "biodegradable) and recycled paper (gentle after surgery). Most cats prefer fine, unscented "
                 "clumping litter."]},
    {"id": "pets.fish_tank_supplies",
     "any": ["supplies", "equipment", "essentials", "things i need", "what i need", "items", "setup"],
     "also": [["fish", "aquarium*", "fish tank*", "tank"]],
     "answers": ["For a fish tank you need the tank itself (20 gallons is an easy start), a filter, a heater for "
                 "tropical fish, a thermometer, a water conditioner to remove chlorine, gravel or sand, a light, a "
                 "test kit and fish food. Cycle the tank for a few weeks before adding fish."]},
    {"id": "pets.small_pet_supplies",
     "any": ["supplies", "essentials", "things i need", "what i need", "items", "setup", "checklist"],
     "also": [["hamster*", "guinea pig*", "rabbit*", "bunny", "bunnies", "gerbil*", "rat", "rats"]],
     "answers": ["Small pet essentials are a large cage or pen (bigger than pet shops suggest), paper-based bedding, "
                 "a hide house, a water bottle and heavy food bowl, species-specific food plus unlimited hay for "
                 "rabbits and guinea pigs, chew toys, and a wheel for hamsters. Guinea pigs also need vitamin C "
                 "every day."]},
    {"id": "pets.pet_insurance",
     # Not bare "plan*": "I'm planning a trip and need someone to watch my cat" is not insurance.
     "any": ["pet insurance*", "insurance*", "insurer*", "insurance plan*", "pet plan*", "wellness plan*",
             "health plan*", "coverage"],
     "also": [["pet", "pets", "dog*", "cat*", "puppy", "kitten*"]],
     "not": ["car", "health insurance", "travel"],
     "answers": ["Popular pet insurance companies include Trupanion, Healthy Paws, Embrace, Lemonade, Nationwide, "
                 "Pets Best and ASPCA Pet Health Insurance. Most cover accidents and illnesses with a deductible, "
                 "and signing up while your pet is young avoids pre-existing condition exclusions."]},
    {"id": "pets.active_dogs",
     "any": ["dog breed*", "breed*", "dogs", "type* of dog*"],
     "also": [_DOG, ["active", "runner*", "running", "hiking", "athletic", "energetic", "outdoorsy", "jogging"]],
     "answers": ["Great breeds for active owners are Border Collies, Australian Shepherds, Labrador Retrievers, "
                 "Vizslas, Weimaraners, German Shorthaired Pointers, Siberian Huskies and Belgian Malinois. They "
                 "need at least an hour or two of exercise a day, plus training games for their minds."]},
    {"id": "pets.calm_dogs",
     "any": ["dog breed*", "breed*", "dogs", "type* of dog*"],
     "also": [_DOG, ["calm", "lazy", "quiet", "low energy", "relaxed", "couch potato*", "first time owner*", "first dog"]],
     "answers": ["Calm, easygoing breeds are the Cavalier King Charles Spaniel, Basset Hound, Bulldog, Greyhound "
                 "(a famous couch potato), Shih Tzu, Bernese Mountain Dog, Great Dane and Newfoundland. An adult "
                 "dog from a shelter is also a great way to know its energy level upfront."]},
]
