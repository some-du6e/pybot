"""Dog care and health: teeth and breath, baths, brushing and shedding, nails, ears, itching and paw
licking, ticks, vaccines, getting ready for the vet, spay or neuter age, microchips, lifespan, age in
human years, sleep, winter walks, car sickness, stiff joints, upset stomach, appetite, thirst, beds and
harnesses. Weekly checks and general vet visits are left to the fallback topics in
pybot/topics/home_life.py; X-vs-Y pairs (harness or collar) to pybot/compare/."""

from .words import DOG, NOT_DOG, PUPPY

_ASK_WHEN = ["when", "what age", "how old", "best age", "right age", "how early", "too early", "too young", "wait"]

ENTRIES = [
    {"id": "pets.dogs.dental_care",
     "any": ["teeth", "tooth", "dental", "toothbrush*", "toothpaste", "tartar", "plaque", "gums", "gum disease"],
     "also": [DOG],
     "not": NOT_DOG + ["how many teeth", "baby teeth", "puppy teeth", "losing teeth", "teeth falling out", "lose teeth",
                       "lose their teeth", "teething"],
     "answers": ["Brush your dog's teeth daily, or at least a few times a week, with a soft dog toothbrush or finger "
                 "brush and dog toothpaste, never human toothpaste, which can contain xylitol. Start by letting them "
                 "lick the paste, then brush the outer surfaces in small circles. Dental chews with the VOHC seal help "
                 "too, and your vet can tell you when a professional cleaning is due."],
     "ask": "Does your dog let you handle their mouth?"},
    {"id": "pets.dogs.puppy_teeth",
     "any": ["how many teeth", "baby teeth", "puppy teeth", "losing teeth", "losing his teeth", "losing her teeth",
             "teeth falling out", "lose teeth", "lose their teeth", "teething", "adult teeth"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Puppies have 28 baby teeth, which fall out from about 3 to 4 months, and the 42 adult teeth are "
                 "usually all in by 6 to 7 months. While teething they chew and nip more, so offer cold or frozen chew "
                 "toys, like a frozen Kong or a knotted wet washcloth, to soothe sore gums. If a baby tooth is still "
                 "there once the adult one has come in, mention it to your vet."],
     "ask": "How old is your puppy?"},
    {"id": "pets.dogs.bad_breath",
     "any": ["bad breath", "breath smells", "stinky breath", "smelly breath", "breath stinks", "halitosis",
             "breath is bad", "breath is terrible", "breath"],
     "also": [DOG],
     "not": NOT_DOG + ["out of breath", "short of breath", "breathing", "breathe"],
     "answers": ["Bad breath in dogs is usually dental disease, from plaque and tartar building up, so it's worth a vet "
                 "check, especially with red gums, loose teeth or drooling. Daily brushing with dog toothpaste and "
                 "VOHC-approved dental chews help prevent it. A sweet or fruity smell, or breath that smells like "
                 "urine, can point to diabetes or kidney trouble and needs a prompt visit."],
     "ask": "When did your dog last have a dental check?"},
    {"id": "pets.dogs.bathing",
     "any": ["bath", "baths", "bathe", "bathing", "wash him", "wash her", "wash my dog", "wash my puppy",
             "washing my dog", "shampoo*"],
     "also": [DOG],
     "not": NOT_DOG + ["eco friendly", "natural shampoo*", "organic", "brand*"],
     "answers": ["Most dogs only need a bath about once a month, or whenever they're dirty or smelly; bathing much more "
                 "often can dry out their skin. Use a dog shampoo, since human shampoo is too harsh for their skin, "
                 "with lukewarm water, keep water out of the ears and rinse really well. Brushing between baths keeps "
                 "the coat clean, and puppies can have their first bath from about 8 weeks."],
     "ask": "What breed or coat type is your dog?"},
    {"id": "pets.dogs.brushing_shedding",
     "any": ["brush", "brushes", "brushing", "shed", "sheds", "shedding", "fur", "hair", "coat", "matted", "mats",
             "deshed*", "undercoat", "blow coat", "blowing coat"],
     "also": [DOG],
     "not": NOT_DOG + ["teeth", "tooth", "toothbrush*", "toothpaste", "rain coat", "raincoat", "winter coat",
                       "jacket", "sweater", "cold", "snow", "eco friendly", "products", "product",
                       # breed asks are the examples lists' ("a dog that doesn't shed")
                       "breed", "breeds", "hypoallergenic", "does not shed", "do not shed", "will not shed",
                       "low shedding", "non shedding", "shed less", "sheds less", "that sheds", "less hair"],
     "answers": ["Brush short-coated dogs about once a week and long or double-coated breeds, like huskies, goldens and "
                 "shepherds, several times a week, and daily during the spring and fall shedding seasons. A slicker "
                 "brush plus an undercoat rake or deshedding tool pulls out loose fur before it lands on the sofa, and "
                 "food with omega-3s keeps the coat healthy. Bald patches or constant itching need a vet check."],
     "ask": "What breed is your dog?"},
    {"id": "pets.dogs.nails",
     "any": ["nail", "nails", "nail trim*", "trim his nails", "trim her nails", "claw", "claws", "toenail*",
             "dew claw*", "dewclaw*", "nail clipper*", "nail grinder*"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Trim your dog's nails every 3 to 4 weeks, or when you hear them click on the floor. Take small "
                 "slivers off the tip with sharp dog clippers or a grinder and stay clear of the pink quick inside; on "
                 "dark nails, stop when you see a dark dot in the middle of the cut. Do a paw or two at a time with "
                 "treats, and keep styptic powder handy in case of bleeding."],
     "ask": "Does your dog let you handle their paws?"},
    {"id": "pets.dogs.ears",
     "any": ["ear", "ears", "ear infection*", "ear cleaner", "clean his ears", "clean her ears", "ear wax",
             "earwax", "shakes his head", "shakes her head", "shaking his head", "shaking her head",
             "head shaking"],
     "also": [DOG],
     "not": NOT_DOG + ["ears back", "ears up", "ears perk*", "ear plug*", "earplug*", "my ears"],
     "answers": ["Check your dog's ears weekly and clean them only when they look dirty: fill the canal with a "
                 "vet-approved ear cleaner, massage the base for 20 to 30 seconds, let them shake, then wipe the outer "
                 "ear with cotton wool, never a cotton bud. Floppy-eared dogs and swimmers need it more often. Redness, "
                 "a bad smell, dark discharge or lots of head shaking mean an infection, so see your vet."],
     "ask": "Have you noticed any redness or smell?"},
    {"id": "pets.dogs.itching",
     "any": ["licks his paws", "licking his paws", "licks her paws", "licking her paws", "licking paws",
             "licks paws", "licking his feet", "licks his feet", "licking her feet", "chews his paws",
             "chewing his paws", "chews her paws", "chewing her paws", "paw licking", "licking its paws",
             "itch", "itches", "itchy", "itching", "scratch", "scratches", "scratching", "hot spot*", "rash",
             "red skin", "dry skin", "flaky skin", "dandruff", "losing hair", "hair loss", "bald spot*",
             "allergies", "allergy symptoms", "seasonal allerg*", "skin allerg*"],
     "also": [DOG],
     "not": NOT_DOG + ["door", "doors", "furniture", "couch", "sofa", "floor", "floors", "carpet", "car",
                       "scratch me", "scratches me", "scratched me", "cat", "cats", "kitten", "kittens",
                       "i am allergic", "allergic to dogs", "allergic to my dog", "allergic to him", "allergic to her",
                       "my allergies", "is allergic to", "are allergic to", "food allerg*", "elimination diet",
                       "hypoallergenic"],
     "answers": ["Constant scratching, licking or chewing at the paws is most often fleas or an allergy to something "
                 "like pollen, grass or an ingredient in the food. Check the coat for fleas or black specks, keep your "
                 "dog on a monthly flea preventive, and wipe their paws after walks. If it lasts more than a week, or "
                 "the skin looks red, broken or smelly, see your vet, who can test for allergies or infection."],
     "ask": "Is it all year round, or worse in certain seasons?"},
    {"id": "pets.dogs.paw_licking",
     "any": ["lick", "licks", "licking", "chew", "chews", "chewing", "bite", "bites", "biting", "nibbl*", "gnaw*"],
     "also": [DOG, ["paw", "paws", "feet", "foot", "toes", "legs", "leg"]],
     "not": NOT_DOG + ["give paw", "shake paw", "my feet", "my foot", "my toes", "my legs", "my leg", "your feet",
                       "people's feet", "ankles", "heels"],
     "answers": ["Constant licking or chewing at the paws is most often an allergy, to pollen, grass or an ingredient "
                 "in the food, or fleas, and sometimes boredom or a sore spot. Wipe the paws after walks, check between "
                 "the toes for redness, splinters or yeasty smell, and keep up a monthly flea preventive. If it lasts "
                 "more than a week or the skin looks red or broken, see your vet."],
     "ask": "Is it all year round, or worse in certain seasons?"},
    {"id": "pets.dogs.flea_prevention",
     "any": ["prevent*", "protect*", "keep away", "keep fleas away", "keep ticks away", "keep them off",
             "avoid", "stop him getting", "stop her getting", "getting fleas", "getting ticks", "get fleas",
             "get ticks", "best flea", "best tick", "flea and tick medicine",
             "flea medicine", "tick medicine", "flea treatment*", "tick treatment*", "flea collar*", "tick collar*",
             "worried about fleas", "worried about ticks", "worried about fleas and ticks"],
     "also": [DOG, ["flea", "fleas", "tick", "ticks"]],
     "not": NOT_DOG + ["natural", "naturally", "home remed*", "essential oil*", "remove", "pull", "found a",
                       "has fleas", "have fleas", "got fleas", "infest*", "get rid"],
     "answers": ["The most reliable protection is a vet-recommended preventive used all year: a monthly chew like "
                 "NexGard or Simparica, a spot-on like Frontline, or a Seresto collar that lasts about 8 months. Check "
                 "your dog's coat and between the toes after walks in long grass or woods, and wash their bedding "
                 "regularly. Never use dog flea products on cats, since some are toxic to them."],
     "ask": "Does your dog spend much time in woods or long grass?"},
    {"id": "pets.dogs.flea_treatment",
     "any": ["get rid of fleas", "get rid of the fleas", "get rid of them", "has fleas", "have fleas", "got fleas",
             "flea infestation", "infested", "infestation", "flea problem", "covered in fleas", "kill fleas",
             "fleas in the house", "fleas in my house", "fleas everywhere", "found fleas", "full of fleas"],
     "also": [DOG, ["flea", "fleas"]],
     "not": NOT_DOG + ["natural", "naturally", "home remed*", "essential oil*", "without chemicals"],
     "answers": ["Start with a fast-acting vet-recommended product, like a NexGard, Simparica or Bravecto chew, which "
                 "kill fleas within hours, and treat every pet in the home. Wash all bedding in hot water and vacuum "
                 "daily for two weeks, emptying the vacuum outside, since eggs keep hatching. Keep up the treatment "
                 "for at least three months to break the life cycle."],
     "ask": ""},
    {"id": "pets.dogs.tick_removal",
     "any": ["remove a tick", "remove the tick", "remove ticks", "get a tick off", "get the tick off",
             "pull a tick", "pull the tick", "tick off", "found a tick", "a tick on", "tick bite*", "tick removal",
             "tick head", "embedded tick"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Use fine-tipped tweezers or a tick hook, grab the tick as close to the skin as you can, and pull "
                 "straight out with slow, steady pressure, without twisting or squeezing its body. Clean the spot with "
                 "antiseptic and wash your hands. Watch for limping, fever or tiredness over the next few weeks, which "
                 "can mean Lyme disease, and keep your dog on a monthly tick preventive."],
     "ask": ""},
    {"id": "pets.dogs.natural_flea",
     "any": ["natural", "naturally", "home remed*", "without chemicals", "chemical free", "essential oil*",
             "apple cider vinegar", "diatomaceous earth", "holistic"],
     "also": [DOG, ["flea", "fleas", "tick", "ticks"]],
     "not": NOT_DOG,
     "answers": ["Natural remedies like essential oils, garlic or vinegar don't reliably kill fleas, and some oils, "
                 "like tea tree, are toxic to pets. What does help without chemicals is a fine flea comb every day, "
                 "washing bedding in hot water, and vacuuming daily for a couple of weeks to catch eggs. For an actual "
                 "infestation, a vet-recommended preventive is the safest way to break the cycle."],
     "ask": ""},
    {"id": "pets.dogs.heartworm",
     "any": ["heartworm*", "heart worm*"],
     "also": [DOG + ["heartworm*", "heart worm*"]],
     "not": NOT_DOG + ["cat", "cats", "kitten", "kittens"],
     "answers": ["Heartworm spreads through mosquito bites, so give a vet-prescribed preventive every month all year, "
                 "such as Heartgard, Interceptor or an all-in-one chew like Simparica Trio, and have your vet do a "
                 "blood test once a year. Prevention is far easier than treatment, which takes months of injections "
                 "and strict rest. Coughing, tiring easily on walks or weight loss need a vet check."],
     "ask": ""},
    {"id": "pets.dogs.ate_something",
     "any": ["ate something", "ate a", "ate some", "ate my", "ate the", "swallowed", "got into the", "got into my",
             "chewed up a", "might have eaten", "may have eaten", "has eaten", "just ate", "ate part of"],
     "also": [DOG, ["vomit*", "throwing up", "threw up", "throws up", "sick", "lethargic", "not eating",
                    "diarrh*", "what should i do", "what do i do", "worried", "bad", "toxic", "poison*",
                    "emergency", "drooling", "shaking"]],
     "not": NOT_DOG + ["chocolate", "grape*", "raisin*", "xylitol", "onion*", "garlic", "grass", "poop"],
     "answers": ["If your dog ate something toxic or a non-food object and is vomiting, call your vet or a pet poison "
                 "line now, such as ASPCA Animal Poison Control (888-426-4435), with what and how much they ate and "
                 "their weight. Don't make them vomit unless a vet tells you to. Repeated vomiting, a swollen belly, "
                 "straining, weakness or not keeping water down are emergencies."],
     "ask": "Do you know what they ate?"},
    {"id": "pets.dogs.swimming",
     "any": ["swim", "swims", "swimming", "lake", "lakes", "river", "pond", "beach", "ocean", "pool", "water safety"],
     "also": [DOG, ["safe", "okay", "ok", "dangerous", "risk*", "tips", "should i", "can my dog", "can dogs",
                    "worried", "careful", "teach", "learn"]],
     "not": NOT_DOG + ["life jacket*", "life vest*", "pool party", "car", "drinking water",
                       "water bowl*"],
     "weight": 0.15,  # beats the sports module's swimming safety cell (0.8), which is for people
     "answers": ["Most dogs can swim safely with a few precautions: skip water with green scum or a blue-green algae "
                 "warning, which can be deadly, avoid strong currents, and use a dog life jacket for boating or "
                 "weak swimmers. Bring fresh drinking water so they don't gulp lake or sea water, rinse them off "
                 "afterwards, and dry their ears to prevent infections."],
     "ask": "Is your dog a confident swimmer?"},
    {"id": "pets.dogs.depressed",
     "any": ["depressed", "depression", "sad", "down", "grieving", "mourning", "mopey", "listless", "unhappy",
             "not himself", "not herself", "lost interest"],
     "also": [DOG],
     "not": NOT_DOG + ["died", "passed away", "put down", "put to sleep", "lie down", "lies down", "lay down",
                       "sit down", "calm down", "settle down", "cool down", "slow down", "slowing down", "down the",
                       "slow him down", "slow her down", "slow them down", "slow it down",
                       "down stairs", "downstairs", "up and down", "i am sad", "i feel sad", "i am depressed",
                       "makes me sad", "my depression", "when i leave", "alone", "jump*"],
     "answers": ["A down dog often sleeps more, loses interest in walks, play or food, hides or gets clingy, usually "
                 "after a change like a move, a new schedule or losing a companion. Keep the routine steady, add "
                 "short walks somewhere new, play and puzzle toys, and reward any spark of interest. If it lasts more "
                 "than a week or two, or comes with not eating, see your vet to rule out pain or illness."],
     "ask": "Has anything changed at home lately?"},
    {"id": "pets.dogs.happy_signs",
     "any": ["happy", "happiness", "content", "enjoying", "loves me", "love me", "likes me", "bonded", "trusts me"],
     "also": [DOG, ["how do i know", "how can i tell", "how to tell", "how do you know", "signs", "is my dog",
                    "tell if", "know if"]],
     "not": NOT_DOG + ["make my dog happy", "keep my dog happy", "make him happy", "make her happy"],
     "answers": ["A happy dog has a relaxed body and face, soft eyes, a loose, wiggly tail wag and ears in their "
                 "natural position, and often leans on you, rolls over for belly rubs or brings you toys. Eating "
                 "well, sleeping soundly and wanting to play are good signs too. Lip licking, yawning, a tucked tail "
                 "or whale eye, showing the whites, mean they're stressed."],
     "ask": ""},
    {"id": "pets.dogs.vaccines",
     "any": ["vaccin*", "shots", "jabs", "booster*", "rabies", "parvo*", "distemper", "kennel cough", "lepto*",
             "bordetella", "dhpp"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["The core vaccines for dogs are rabies and DHPP, which covers distemper, hepatitis, parvovirus and "
                 "parainfluenza. Puppies get DHPP every 3 to 4 weeks from about 6 to 8 weeks old until 16 weeks, with "
                 "rabies at around 12 to 16 weeks, then boosters at one year and every 1 to 3 years after that. Your "
                 "vet may add leptospirosis, kennel cough or Lyme depending on where you live."],
     "ask": "How old is your dog?"},
    {"id": "pets.dogs.checkup",
     "any": ["what to expect", "what can i expect", "what should i expect", "what happens", "what will happen",
             "what do they do", "what does the vet do", "what will the vet do", "what is involved",
             "what do vets check", "what does the vet check", "what will they check"],
     "also": [DOG, ["vet", "vets", "vet's", "veterinarian", "check up", "checkup", "vet visit", "appointment",
                    "exam", "wellness"]],
     "not": NOT_DOG + ["surgery", "spay*", "neuter*", "dental cleaning", "put down", "euthan*"],
     "answers": ["At a check-up the vet weighs your dog and checks their temperature, heart and lungs, then looks at "
                 "the eyes, ears, teeth, skin and coat, feels the belly and joints, and gives any vaccines due. Many "
                 "vets also suggest a stool test for parasites and a yearly heartworm blood test. It's a good moment "
                 "to ask about diet, weight or behavior, so bring any questions."],
     "ask": "How old is your dog?"},
    {"id": "pets.dogs.vet_prep",
     "any": ["prepare", "preparing", "get ready", "nervous", "scared", "afraid", "hates", "anxious", "stress*",
             "calm", "tips", "first time", "first visit", "first vet"],
     "also": [DOG, ["vet", "vets", "vet's", "veterinarian", "vet visit", "check up", "checkup", "appointment"]],
     "not": NOT_DOG + ["what to expect", "what can i expect", "what should i expect", "what happens", "cost*",
                       "price*", "how much", "find a", "choose a", "choosing a", "good vet"],
     "answers": ["Bring your dog's vaccination records, any medications, and a short list of questions or changes "
                 "you've noticed, plus a fresh stool sample if the clinic asks. Take a short walk beforehand so they "
                 "can pee, pack their favorite treats, and keep them on a short leash in the waiting room. Stay calm "
                 "yourself, since dogs pick up on your mood."],
     "ask": "Is it a routine check-up, or is something bothering your dog?"},
    {"id": "pets.dogs.spay_neuter_age",
     "any": _ASK_WHEN,
     "also": [DOG, ["spay", "spayed", "spaying", "neuter", "neutered", "neutering", "fixed", "castrat*", "desex*"]],
     "not": NOT_DOG,
     "weight": 0.15,  # beats the compare module's spay-vs-neuter pair, which never says when
     "answers": ["Many vets spay or neuter small and medium dogs at around 6 months, while large and giant breeds "
                 "often do better waiting until 12 to 18 months, once they've finished growing, since early surgery "
                 "can affect their joints. Spaying before the first or second heat lowers the risk of mammary cancer, "
                 "so ask your vet what suits your dog's breed and size."],
     "ask": "What breed is your dog?"},
    # Any other spay or neuter ask ("What should I know?"); the "when" entry above outranks it.
    {"id": "pets.dogs.spay_neuter",
     "any": ["spay", "spayed", "spaying", "neuter", "neutered", "neutering", "castrat*", "desex*", "him fixed",
             "her fixed", "dog fixed", "puppy fixed", "pup fixed"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Spaying or neutering is a routine surgery under anesthesia: most dogs go home the same day and "
                 "recover in 10 to 14 days with a cone and short leash walks. It prevents unwanted litters, uterine "
                 "infections and testicular cancer, and can cut roaming and marking. Small breeds are usually done "
                 "around 6 months, while large breeds may do better at 12 to 18 months, so ask your vet about "
                 "timing."],
     "ask": "How old is your dog, and what breed?",
     "weight": 0.1},
    {"id": "pets.dogs.microchip",
     "any": ["microchip*", "chip", "chipped"],
     "also": [DOG],
     "not": NOT_DOG + ["chocolate", "chips", "potato"],
     "answers": ["Yes, it's worth it: a microchip is a rice-sized chip placed under the skin between the shoulder "
                 "blades, about as quick as a vaccine, and it usually costs $25 to $60. Shelters and vets scan it to "
                 "find you if your dog gets lost. It isn't a GPS tracker, so register the chip, keep your contact "
                 "details up to date, and still use a collar with an ID tag."],
     "ask": ""},
    {"id": "pets.dogs.lifespan",
     "any": ["lifespan", "life span", "life expectancy", "live", "lives", "live for", "live to", "live longer"],
     "also": [DOG, ["how long", "how many years", "how old", "average", "typical", "usually", "expect", "lifespan",
                    "life span", "life expectancy", "longer"]],
     "not": NOT_DOG + ["i live", "we live", "i am living", "we are living", "live in a", "live in an", "live with",
                       "living with", "living in", "live near", "where i live", "where we live", "with me",
                       "with us", "live alone", "who lives", "lives with", "lives in"],
     "answers": ["Most dogs live about 10 to 13 years. Small breeds like Chihuahuas and toy poodles often reach 14 to "
                 "16, while large and giant breeds like Great Danes and mastiffs average 7 to 10. Keeping your dog "
                 "lean and active, with regular vet checks and dental care, is the best way to add years."],
     "ask": ""},
    {"id": "pets.dogs.human_years",
     "any": ["human years", "dog years", "people years", "in human terms", "age in human", "human age"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["The old 7-to-1 rule is too simple: a dog's first year is about 15 human years, the second adds about "
                 "9, and each year after that adds 4 to 5, so a 5-year-old medium dog is roughly 36 to 39. Small "
                 "breeds age more slowly later in life, and giant breeds faster."],
     "ask": ""},
    {"id": "pets.dogs.sleep_hours",
     "any": ["sleep", "sleeps", "sleeping", "naps", "napping"],
     "also": [DOG, ["how much", "how many hours", "how long", "a lot", "all day", "normal", "too much", "so much",
                    "hours", "lazy", "lethargic"]],
     "not": NOT_DOG + ["my bed", "in bed", "the bed", "our bed", "his bed", "her bed", "in my room", "where should",
                       "crate", "night", "nights", "bark*", "cry", "cries", "crying", "whin*", "i can not sleep",
                       "keeps me", "wakes me", "waking me", "wake me", "snor*"],
     "answers": ["Adult dogs sleep about 12 to 14 hours a day, and puppies and seniors up to 18 to 20, so lots of "
                 "snoozing is normal, especially in large breeds. What matters is change: if your dog suddenly sleeps "
                 "much more, seems weak or stiff, or loses interest in food or walks, check with your vet."],
     "ask": "How old is your dog?"},
    {"id": "pets.dogs.sleep_in_bed",
     "any": ["my bed", "our bed", "in bed with", "the bed with", "sleep with me", "sleep with us", "sleeps with me",
             "sleeps with us", "sleep in my room", "sleep in the bedroom", "co sleep*"],
     "also": [DOG, ["sleep", "sleeps", "sleeping", "let", "allow", "okay", "ok", "should", "bad", "good idea"]],
     "not": NOT_DOG + ["pee", "pees", "peeing", "wets", "wet", "accident*", "jump*", "chew*"],
     "answers": ["It's fine for most healthy, house-trained dogs, and many owners find it comforting, as long as you "
                 "both sleep well. Skip it if you have allergies or asthma, if your dog growls when you move them, or "
                 "while a puppy is still learning to settle in a crate. Keep up flea and worming treatments, and give "
                 "them their own bed too, so they're happy either way."],
     "ask": ""},
    {"id": "pets.dogs.cost",
     "any": ["cost", "costs", "expensive", "afford", "budget", "how much money", "spend"],
     "also": [DOG, ["own", "owning", "have a", "having a", "raise", "raising", "a year", "per year", "a month",
                    "per month", "first year", "get a", "getting a", "keep a", "keeping a"]],
     "not": NOT_DOG + ["insurance", "vet visit", "surgery", "groom*", "trainer*", "walker*", "daycare", "boarding",
                       "sitter*", "toy", "toys", "bed", "crate", "harness", "food", "flight", "fly", "plane"],
     "answers": ["Expect roughly $1,500 to $3,000 in the first year, covering adoption or purchase, vaccines, spay or "
                 "neuter, a microchip and supplies like a crate and bed, then about $1,500 to $2,500 a year after that "
                 "for food, vet check-ups, flea, tick and heartworm prevention and insurance. Big dogs, grooming-heavy "
                 "coats and emergencies push it higher, so a small savings fund helps."],
     "ask": "What size of dog are you thinking about?"},
    {"id": "pets.dogs.winter",
     "any": ["winter", "cold weather", "snow", "snowy", "freezing", "icy", "ice", "cold", "salt", "chilly",
             "below zero"],
     "also": [DOG, ["walk", "walks", "walking", "outside", "outdoors", "paws", "paw", "warm", "safe", "tips",
                    "care", "protect"]],
     # clothing asks are dog_gear.py's ("does my dog need a sweater this winter?")
     "not": NOT_DOG + ["a cold", "has a cold", "caught a cold", "kennel cough", "sneez*", "cough*", "runny nose",
                       "ice cream", "ice cube*", "cold water", "sweater*", "jumper*", "coat", "coats", "jacket*",
                       "boots", "booties", "clothes"],
     "answers": ["In winter, shorten walks on bitter days and put a coat on short-haired, small or senior dogs, who feel "
                 "the cold most. Wipe paws after every walk to remove salt and de-icer, which burn pads and are toxic "
                 "if licked, or use booties or paw balm. Keep them away from antifreeze, which tastes sweet but is "
                 "deadly, and watch for shivering or lifting paws as a sign to head home."],
     "ask": "What breed is your dog?"},
    {"id": "pets.dogs.car_sickness",
     "any": ["carsick", "car sick", "car sickness", "motion sick*", "travel sick*", "throw up", "throws up",
             "threw up", "throwing up", "vomit*", "puke*", "pukes", "drool*", "nause*", "queasy"],
     "also": [DOG, ["car", "cars", "drive", "drives", "driving", "car ride*", "ride in the car", "road trip*",
                    "journey", "journeys", "carsick", "car sick", "car sickness", "motion sick*", "travel sick*"]],
     "not": NOT_DOG,
     "weight": 0.15,  # beats the transport_modes motion-sickness cell, which advises people
     "answers": ["Car sickness is common in puppies, and many grow out of it. Skip food for a few hours before the "
                 "trip, have them face forward in a crate or harness in the back seat, crack the windows for fresh "
                 "air, and start with short drives that end somewhere fun, like the park. For longer trips, ask your "
                 "vet about anti-nausea medicine such as maropitant (Cerenia)."],
     "ask": "How long are your usual drives?"},
    {"id": "pets.dogs.joints",
     "any": ["arthritis", "joint", "joints", "stiff", "stiffness", "limp", "limps", "limping", "hip dysplasia",
             "hips", "slowing down", "trouble walking", "trouble getting up", "struggles to get up", "mobility",
             "can not jump", "achy"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Stiffness, limping or trouble getting up is often arthritis in an older dog, so start with a vet "
                 "check: there are good dog-safe pain relievers, but never give human ibuprofen or acetaminophen. At "
                 "home, keep them lean, swap long walks for a few short gentle ones, lay rugs on slippery floors, and "
                 "add a ramp and a thick orthopedic bed. Omega-3 fish oil can help too."],
     "ask": "How old is your dog?"},
    {"id": "pets.dogs.upset_stomach",
     "any": ["diarrh*", "vomit*", "throwing up", "threw up", "throws up", "upset stomach", "upset tummy",
             "stomach ache", "tummy ache", "runny poop", "loose stool*", "soft poop", "sick to his stomach",
             "sick to her stomach"],
     "also": [DOG],
     "not": NOT_DOG + ["car", "cars", "drive", "drives", "car ride*", "carsick", "car sick", "ate", "eaten",
                       "swallowed", "chocolate", "grape*", "raisin*", "xylitol", "poison*", "toxic"],
     "answers": ["For a mild upset stomach in an otherwise lively adult dog, keep water available, skip a meal, then "
                 "feed small portions of plain boiled chicken and white rice for a day or two before mixing their usual "
                 "food back in. Call your vet the same day if there's blood, repeated vomiting, lethargy or a swollen "
                 "belly, or if it's a puppy or senior, since they dehydrate fast."],
     "ask": "How long has it been going on?"},
    {"id": "pets.dogs.not_eating",
     "any": ["not eating", "will not eat", "stopped eating", "refuses to eat", "refusing to eat", "lost his appetite",
             "lost her appetite", "loss of appetite", "no appetite", "picky eater", "picky", "fussy eater", "fussy",
             "does not eat", "barely eating", "is not eating", "off his food", "off her food"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["If an adult dog skips a meal but is otherwise bright, it's often minor, so offer the usual food again "
                 "later and cut out treats and table scraps, which make dogs picky. Call your vet if they refuse food "
                 "for more than a day, or right away with vomiting, lethargy or pain, and sooner for puppies. For "
                 "fussy eaters, put the bowl down for 15 to 20 minutes, then pick it up until the next meal."],
     "ask": "How long has your dog been off their food?"},
    {"id": "pets.dogs.thirst",
     "any": ["drinking a lot", "drinks a lot", "drinking more", "drinks more", "drinking so much", "drinks so much",
             "always thirsty", "very thirsty", "excessive thirst", "how much water", "drink enough",
             "drinking enough", "not drinking", "will not drink", "drink more water", "drinks too much",
             "drinking too much"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["A healthy dog drinks roughly an ounce of water per pound of body weight a day, more in hot weather "
                 "or after exercise. If your dog suddenly drinks and pees much more than usual, see your vet, since it "
                 "can be an early sign of diabetes, kidney disease or a hormone problem. If they drink too little, add "
                 "water to their food and keep fresh bowls in a few spots."],
     "ask": "Have you noticed them peeing more too?"},
    {"id": "pets.dogs.bed",
     "any": ["dog bed", "dog beds", "bed for my dog", "bed for my puppy", "bed for a dog", "beds for dogs",
             "orthopedic bed*", "bed", "beds"],
     "also": [DOG],
     "not": NOT_DOG + ["my bed", "in bed", "bedtime", "on the bed", "our bed", "to bed", "wet the bed",
                       "wets the bed", "sleep in", "sleeps in", "sleeping in", "flower bed*", "garden bed*",
                       "bed bug*", "out of bed", "his bed at night", "her bed at night"],
     "answers": ["Pick a bed long enough for your dog to stretch out: measure them lying down from nose to tail and add "
                 "6 to 12 inches. Orthopedic memory foam suits seniors and big dogs with achy joints, a bolster or "
                 "donut bed suits dogs that curl up, and a raised cot stays cool in hot weather. A removable, washable "
                 "cover is worth it, and heavy chewers need a chew-resistant one."],
     "ask": "How big is your dog?"},
    {"id": "pets.dogs.harness",
     "any": ["harness", "harnesses"],
     "also": [DOG],
     "not": NOT_DOG + ["collar or", "or collar", "or a collar", "versus", "vs", "better", "instead", "pull",
                       "pulls", "pulling", "car", "seat belt*"],
     "answers": ["A padded Y-front harness is comfortable and keeps pressure off the throat, which matters most for "
                 "small dogs and flat-faced breeds, and a front-clip harness helps with pulling. Popular picks include "
                 "the Ruffwear Front Range, PetSafe Easy Walk and Rabbitgoo. For a good fit, you should be able to "
                 "slide two fingers under every strap."],
     "ask": "How much does your dog weigh?"},
]
