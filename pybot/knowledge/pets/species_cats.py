"""Cat and dog rows for the pet species table (pybot/modules/pet_species.py; no ENTRIES, so the
knowledge module skips this file). Dogs have only two cells (a trip without the dog, food
brands): the dog entries in this folder answer the rest, and the rows exist so a dog in the
message blocks another species' answer. Cat cells
fill only what no entry or list answers; a "" cell leaves the ask to them (signs of illness and
senior health: lists/family_pets.py; scratching and the litter box: cats.py; vet visits and
introductions: the fallback topics)."""

SPECIES = [
    {"id": "dog",
     "names": ["dog", "dogs", "doggy", "doggie", "doggo", "pooch", "canine", "canines", "labrador", "labradors",
               "golden retriever", "golden retrievers", "german shepherd", "german shepherds", "beagle", "beagles",
               "poodle", "poodles", "bulldog", "bulldogs", "french bulldog", "terrier", "terriers", "husky",
               "huskies", "chihuahua", "chihuahuas", "dachshund", "dachshunds", "corgi", "corgis", "pug", "pugs",
               "border collie", "border collies", "labradoodle", "goldendoodle", "shih tzu", "yorkie", "pit bull",
               "pitbull", "rottweiler", "greyhound", "boxer dog", "great dane", "senior dog", "older dog", "old dog"],
     "not": ["prairie dog", "prairie dogs", "top dog", "dog days", "dog eared", "dog ear", "dog tired",
             "sick as a dog", "downward dog", "downward facing dog", "upward dog", "dog pose", "dog fight"],
     # Only what no dog entry answers: a trip without the dog, and which food brand to buy.
     "vacation": ("For a trip without your dog, the main options are a pet sitter who visits or stays in your home, a "
                  "trusted friend, or a boarding kennel; most kennels require rabies, DHPP and Bordetella vaccines. Book "
                  "early for holidays, check reviews, and leave food, medications and your vet's number."),
     "brand": ("Popular, vet-trusted dog food brands include Purina Pro Plan, Hill's Science Diet, Royal Canin and "
               "Iams, with Orijen, Acana and Blue Buffalo among the premium picks. Choose a complete formula for his size "
               "and life stage, with the AAFCO statement and a named meat first."),
     "left_alone": ""},
    {"id": "puppy", "parent": "dog",
     "names": ["puppy", "puppies", "pup", "pups"],
     "not": ["puppy love", "puppy fat", "hush puppy", "hush puppies"]},

    {"id": "cat",
     "names": ["cat", "cats", "kitty", "kitties", "feline", "felines", "tabby", "tabbies", "persian cat", "maine coon",
               "maine coons", "siamese cat", "ragdoll", "ragdolls", "bengal cat", "sphynx", "british shorthair",
               "scottish fold", "russian blue cat", "tomcat", "house cat", "indoor cat", "outdoor cat"],
     "not": ["cat 5", "cat 6", "cat 7", "cat 8", "cat eye", "cat eyes", "cat eyeliner", "cat ears", "cat nap",
             "cat naps", "cat napping", "cat burglar", "cat call", "cat calls", "cat calling", "cat walk",
             "cat and mouse", "cat in the hat", "copy cat", "fat cat", "cool cat", "big cat", "big cats", "wild cat",
             "wild cats", "cat scan", "cat out of the bag", "curiosity killed the cat", "cat got your tongue",
             "cats the musical", "cat pose", "cat cow", "cat stretch", "scaredy cat", "cat fight", "raining cats"],
     "overview": ("Cats need fresh food and water daily, a litter box scooped every day, a scratching post, and two "
                  "or three short play sessions; an adult cat is fine alone through a workday. Book a vet check for "
                  "vaccines, spaying or neutering and a microchip, and plan on 12 to 18 years together."),
     "food": ("Pick a complete and balanced cat food (look for the AAFCO statement) with a named meat first, since "
              "cats are strict carnivores. Well-regarded brands include Royal Canin, Hill's Science Diet, Purina "
              "Pro Plan and Wellness, and mixing in wet food helps keep her hydrated."),
     "feeding": ("Most adult cats do well on two or three measured meals a day, roughly 200 to 250 calories for a "
                 "10-pound indoor cat, so follow the chart on the bag and adjust to keep her lean. Kittens need "
                 "three or four meals a day until about six months."),
     "treats": ("Keep treats under 10% of her daily calories: freeze-dried chicken or fish, small bits of plain cooked "
                "chicken, turkey or salmon, and commercial cat treats all work. Skip milk, since most adult cats are "
                "lactose intolerant, and never give onion, garlic, grapes or chocolate."),
     "milk": ("Most adult cats are lactose intolerant, so cow's milk often gives them an upset stomach or diarrhea. "
              "Fresh water is all they need; lactose-free cat milk is fine as an occasional treat, and kittens "
              "should only have their mother's milk or kitten milk replacer."),
     "toxic": ("The most dangerous things for cats are lilies (even the pollen or vase water can cause kidney "
               "failure), onions, garlic and chives, chocolate, grapes and raisins, alcohol, caffeine and xylitol. "
               "Sago palms, tulips, daffodils and dog flea products with permethrin are toxic too."),
     "grooming": ("Brush a short-haired cat once or twice a week and a long-haired one like a Persian or Maine Coon "
                  "every day or two; regular brushing cuts down on shedding, mats and hairballs. A slicker brush or a "
                  "rubber grooming mitt works well, and short sessions ending in a treat keep it a good experience."),
     "nails": ("Trim a cat's nails every 2 to 3 weeks with cat clippers: press the toe pad to extend the claw and clip "
               "only the clear tip, well away from the pink quick. Do a paw or two at a time when she's sleepy, with "
               "a treat after. Declawing is an amputation, so nail caps or scratching posts are the kinder fix."),
     "bathing": ("Most cats never need a bath, since they groom themselves; bathe one only if she gets into something "
                 "sticky or toxic, or if a vet prescribes it. Use lukewarm water and a cat shampoo, keep her head dry, "
                 "and towel her off in a warm room. Long-haired or elderly cats may need a bottom trim instead."),
     "exercise": ("Indoor cats need about 20 to 30 minutes of active play a day, best in two or three short sessions "
                  "with a wand toy, ending with a treat so she feels she caught her prey. Cat trees, window perches "
                  "and puzzle feeders keep her moving in between."),
     "toys": ("Cats love wand toys with feathers, small balls, crinkle toys, catnip or silvervine mice, and puzzle "
              "feeders. Rotate a few toys each week so they stay new, and put away string, ribbon and hair ties, "
              "which are dangerous if swallowed."),
     "training": ("Cats learn well with treats and a clicker: reward the behavior you want the moment it happens, keep "
                  "sessions to a few minutes, and never punish, which only makes them fearful. Many cats learn to sit, "
                  "come when called, high-five and even walk on a harness."),
     "noise": ("Cats meow to ask for something: food, attention, play, or to be let in or out, and older cats can get "
               "louder from hearing loss or confusion. Don't reward it with food; give her a play session and a meal "
               "before bed, and see a vet if it's sudden, since thyroid problems and pain can cause it."),
     "housing": ("Cats need territory more than space: a cat tree or shelves to climb, a window perch, a hiding spot, "
                 "scratching posts, and food, water and the litter box in separate quiet spots. Most like to sleep "
                 "somewhere warm and high, so a bed on a perch or sofa often beats one on the floor."),
     "supplies": ("For a new cat you need a litter box and unscented clumping litter, food and water bowls, a sturdy "
                  "carrier, a scratching post, a few toys, a brush, nail clippers and a cozy bed. A cat tree and a "
                  "puzzle feeder are great extras."),
     "teeth": ("Brush her teeth a few times a week with a cat toothbrush or finger brush and pet toothpaste (never "
               "human toothpaste), starting slowly with a taste of the paste. Dental treats or diets with the VOHC "
               "seal help, and a yearly vet dental check catches problems early."),
     "vomiting": ("An occasional hairball is normal, especially for long-haired cats, and regular brushing plus a "
                  "hairball formula food helps. Vomiting more than once or twice a month, or with lethargy, diarrhea "
                  "or not eating, needs a vet visit, and so does retching with nothing coming up."),
     "not_eating": ("A cat that skips food for more than a day needs a vet visit, since cats that stop eating can "
                    "develop a serious liver condition (hepatic lipidosis) within days. Meanwhile, warm some wet food "
                    "slightly to boost the smell, and think about stress, dental pain or a recent food change."),
     "fleas": ("Use a vet-recommended cat flea treatment such as Revolution, Bravecto or Advantage II, and treat every "
               "pet in the home. Never use dog flea products on cats, since permethrin is toxic to them, and wash "
               "bedding and vacuum daily for a few weeks to clear eggs and larvae."),
     "weight": ("Ask your vet for her target weight, then feed measured meals, keep treats under 10% of calories, and "
                "add puzzle feeders and two or three play sessions a day. Aim for slow loss of about 1% of body weight "
                "a week, since crash diets can cause a dangerous liver condition in cats."),
     "sad": ("Cats can seem down after a change like a move, a new pet or baby, losing a companion or less time with "
             "you, but hiding, sleeping more or eating less can also mean pain or illness, which cats hide well, so "
             "see your vet if it lasts more than a day or two. Keep her routine steady, add two short play sessions "
             "a day with a wand toy, and give her quiet hiding spots and high perches."),
     "spay": ("Most vets spay or neuter cats at about 4 to 6 months, before the first heat, which can start as early "
              "as 5 months, and shelters safely do it as young as 8 weeks. It prevents litters, spraying, yowling and "
              "roaming, and spaying early sharply cuts the risk of mammary cancer. Most cats bounce back within a few "
              "days; keep her quiet and stop her licking the incision."),
     "vet": ("Adult cats need a check-up once a year, and seniors over 10 every six months, even if they stay indoors, "
             "since cats hide illness well. Core vaccines are FVRCP and rabies, boosted every one to three years, and "
             "most vets suggest spaying or neutering by about five or six months."),
     "lifespan": ("Indoor cats usually live 12 to 18 years, and many reach their 20s, while outdoor cats average closer "
                  "to 5 to 10 because of cars, fights and disease. Staying indoors, keeping a healthy weight and yearly "
                  "check-ups give her the best odds."),
     "cost": ("Expect roughly $1,000 to $1,500 a year for a cat in the US: food and litter run $500 to $900, and routine "
              "vet care and vaccines $200 to $400, plus toys and flea treatment. The first year costs more with "
              "spaying, vaccines, a microchip and supplies."),
     "left_alone": ("A healthy adult cat can manage alone for a day or two with plenty of food, fresh water and a clean "
                    "litter box, but for anything longer have a pet sitter or friend visit at least once a day. "
                    "Kittens and senior cats need more frequent check-ins."),
     "moving": ("On moving day, keep your cat shut in a quiet room with her litter box, food, water and bedding, then "
                "start her in one room of the new home and open up the rest over a few days. Familiar smells and a "
                "steady feeding routine help most cats settle within a couple of weeks."),
     "travel": ("Most cats travel best in a sturdy carrier covered with a towel and belted onto the back seat. Leave "
                "the carrier out at home for a week or two first so it becomes a familiar den, and ask your vet about "
                "anti-anxiety medicine if she gets very stressed on trips."),
     "indoor_outdoor": ("Indoor cats live much longer, safe from cars, fights, disease and predators, and they're happy "
                        "with enough play and climbing space. For outdoor time, try a catio, a window box or harness "
                        "walks, and microchip her either way."),
     "companionship": ("Many adult cats are happy as the only cat, but kittens and young, playful cats often do better "
                       "in pairs, and adopting two bonded kittens is the easiest way. If you add a cat, introduce them "
                       "slowly over a week or two, starting with separate rooms and swapped bedding."),
     "sleep": ("Cats sleep 12 to 16 hours a day, and older cats even more, so lots of napping is normal. They're most "
               "active at dawn and dusk, and a play session followed by a meal before bed helps a cat that keeps you "
               "up at night."),
     "kids": ("Cats can be great with kids, especially a calm, people-friendly adult cat or a pair of kittens with "
              "older children. Teach kids to stroke gently, let the cat come to them and never chase her, and give "
              "her a high spot to escape to."),
     "seniors": ("An adult or senior cat is one of the best pets for an older person: affectionate, quiet and "
                 "independent, with no walks to manage. A calm lap cat from a shelter, where staff know its "
                 "personality, is a safer bet than a lively kitten."),
     "apartment": ("Cats are one of the best pets for apartments: they're quiet, use a litter box and don't need walks. "
                   "Give her vertical space with a cat tree or shelves, a window perch and daily play, and a calm adult "
                   "cat suits a small home better than a hyper kitten."),
     "good_pet": ("Cats make great pets if you want an affectionate companion that's fairly independent: they need "
                  "daily feeding, a clean litter box, play and a yearly vet visit, but no walks. They live 12 to 18 "
                  "years, so plan for the long run."),
     "allergies": ("No cat is truly hypoallergenic, but Siberians, Balinese, Devon and Cornish Rex and Sphynx cats tend to "
                   "bother allergy sufferers less, and neutered males and females make fewer allergens. Spend time with "
                   "the cat before adopting, keep her out of your bedroom, and use a HEPA filter."),
     "aging": ("Older cats do best with a senior food and more wet food, vet checks every six months with blood work, "
               "a warm bed, ramps or steps to favorite spots and a litter box with a low side. Weight loss, drinking "
               "more and stiffness are common in older cats and very treatable when caught early."),
     "vet_visit": ("At a routine check-up the vet weighs your cat, takes her temperature, listens to her heart and "
                   "lungs, checks her eyes, ears, teeth, skin and belly, and gives any vaccines due, like FVRCP or rabies. "
                   "Bring her in a carrier with a familiar blanket, covered with a towel, plus her records and your "
                   "questions."),
     "brand": ("Popular, vet-trusted cat food brands include Royal Canin, Hill's Science Diet, Purina Pro Plan and "
               "Wellness. Pick a complete and balanced formula for her life stage (look for the AAFCO statement) with a "
               "named meat first, and mix in some wet food to keep her hydrated."),
     "illness": "", "health": "", "introduce": "", "litter": "", "scratching": "", "breeds": "",
     "temperature": "", "cleaning": ""},

    {"id": "kitten", "parent": "cat",
     "names": ["kitten", "kittens"],
     "not": ["kitten heels", "kitten heel", "sex kitten"],
     "overview": ("A new kitten needs kitten food three or four times a day, a shallow litter box, a scratching post, "
                  "safe toys and a kitten-proofed room to start in. Book a vet visit in the first week for vaccines "
                  "and deworming, and play with her every day so she grows up confident."),
     "food": ("Feed a complete kitten formula until about 12 months (Royal Canin, Hill's Science Diet and Purina Pro "
              "Plan all make one), since kittens need extra protein and calories to grow. A mix of wet and dry food is "
              "ideal, with fresh water always available."),
     "feeding": ("Kittens need three or four small meals a day until about six months, then two or three until their "
                 "first birthday. Follow the chart on the kitten food, and expect a growing kitten to eat about twice "
                 "as much per pound as an adult cat."),
     "milk": ("Kittens shouldn't have cow's milk, which gives them diarrhea. A kitten under four weeks old needs its "
              "mother or a kitten milk replacer like KMR from a bottle, and after weaning, water and kitten food are "
              "all she needs."),
     "vet_visit": ("A kitten's first vet visit includes a full nose-to-tail exam, her first FVRCP vaccine, deworming and "
                   "a stool test, and often an FeLV and FIV test. The vet will set a booster schedule every 3 to 4 weeks "
                   "until about 16 weeks and talk about spaying or neutering and flea prevention."),
     "brand": ("Good kitten food brands include Royal Canin Kitten, Hill's Science Diet Kitten, Purina Pro Plan Kitten "
               "and Wellness Complete Health Kitten. Choose a complete kitten formula with meat first, and feed it until "
               "she's about a year old."),
     "vet": ("Kittens start vaccines at 6 to 8 weeks, with FVRCP boosters every 3 to 4 weeks until about 16 weeks and "
             "rabies at 12 to 16 weeks. The vet will also deworm her, test for FeLV and FIV, and plan spaying or "
             "neutering at around five or six months."),
     "training": ("Kittens bite hands because they're practicing hunting, so never play with your fingers: redirect "
                  "her to a wand toy or kicker toy, and stop the game the moment teeth touch skin. Two or three good "
                  "play sessions a day burn off most of the energy behind the biting."),
     "litter": ("Most kittens litter train by instinct: use a shallow box with unscented clumping litter, set her in "
                "it after meals and naps, and praise her when she goes. Keep the box close by while she's small and "
                "clean up accidents with an enzyme cleaner so she isn't drawn back."),
     "sleep": ("Kittens sleep 16 to 20 hours a day, and short bursts of wild play between naps are normal. A warm, "
               "quiet bed and a play session before your bedtime help her settle at night."),
     "toys": ("Kittens love wand toys, crinkle balls, small plush mice and tunnels, and they need a few short play "
              "sessions a day. Avoid string, ribbon and tiny parts she could swallow, and never use your hands as "
              "toys."),
     "companionship": ("Two kittens are often easier than one: they play together, wear each other out and learn "
                       "gentle play, which means less biting and night-time mischief. A single kitten does best with "
                       "a playful resident cat or lots of daily play with you."),
     "not_eating": ("A kitten that won't eat for more than 12 to 24 hours needs a vet the same day, since young kittens "
                    "can get weak and dehydrated fast. Try warming some wet kitten food, and check she's had her "
                    "vaccines and deworming.")},

    {"id": "senior_cat", "parent": "cat",
     "names": ["senior cat", "senior cats", "older cat", "older cats", "old cat", "old cats", "elderly cat",
               "elderly cats", "aging cat", "aging cats", "geriatric cat", "geriatric cats", "senior kitty"],
     "food": ("Many cats over 10 do well on a senior formula with highly digestible protein, and more wet food helps "
              "with hydration, which supports aging kidneys. Older cats often lose weight rather than gain it, so weigh "
              "her monthly and ask your vet before cutting calories."),
     "vet": ("Senior cats should see the vet every six months, with yearly blood and urine tests, since kidney "
             "disease, an overactive thyroid and diabetes are common and much easier to manage when caught early. "
             "Mention any change in thirst, appetite, weight or litter habits."),
     "exercise": ("Older cats still need gentle daily play: a slow wand toy, a treat ball or a few minutes of chasing "
                  "keeps joints moving and minds sharp. Add steps or ramps to her favorite spots, and a heated bed if "
                  "she's stiff."),
     "grooming": ("Older cats groom less, especially with stiff joints, so brush her a few times a week and check for "
                  "mats along the back and hips. Trim her nails more often too, since senior cats' claws grow thick "
                  "and can curl into the pads."),
     "sleep": ("Senior cats often sleep 16 to 20 hours a day, so more napping is normal. Sudden restlessness, crying at "
               "night or changes in sleep can point to pain, thyroid problems or confusion, which a vet can help with."),
     "weight": ("Older cats more often lose weight than gain it, and steady loss can mean kidney disease, an "
                "overactive thyroid, diabetes or dental pain. Weigh her monthly and see your vet if she's dropping, "
                "even if she's eating well.")},
]
