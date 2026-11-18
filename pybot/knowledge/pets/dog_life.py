"""A dog's life beyond training: getting one (before you start, working full time, puppy age, male
or female, breeders, rescues), care services (vets, walkers, daycare, sitters or boarding,
groomers, trackers), exercise and weight, getting old, and common worries (eyes, scooting, worms,
heat cycle, hot cars, dry nose, marking, scavenging, a puppy and an older dog). Breed lists are the
examples module's (pybot/knowledge/lists/family_pets.py)."""

from .words import DOG, NOT_DOG, PUPPY

_GET = ["get a dog", "getting a dog", "get a puppy", "getting a puppy", "adopt a dog", "adopting a dog",
        "adopt a puppy", "adopting a puppy", "buy a puppy", "buying a puppy", "buy a dog", "buying a dog",
        "first dog", "new dog", "bring home a", "bringing home a"]

# Asks about the health problems of a group of dogs, not one change in yours.
_HEALTH_ISSUES = ["health issue*", "health problem*", "health concern*", "health risk*", "health condition*",
                  "medical issue*", "medical problem*", "medical condition*", "common problems", "common issues",
                  "common conditions", "disease*", "illnesses", "prone to", "what to watch for", "watch out for"]

# One senior ask with its own answer (dog_senior.py, or the dog entry for vaccines, teeth, grooming,
# weight and accidents): getting_old keeps the general "my dog is getting old" asks.
_ONE_ASK = ["vaccin*", "shot", "shots", "teeth", "dental", "breath", "groom*", "bath*", "toy", "toys", "exercise",
            "active", "walk", "walks", "walking", "stairs", "steps", "ramp*", "slipp*", "deaf*", "hearing", "blind*",
            "sight", "eyesight", "vision", "cataract*", "confus*", "dementia", "senile", "put down", "put to sleep",
            "euthan*", "quality of life", "time to put", "put him down", "put her down", "when it is time",
            "losing weight", "lost weight", "weight", "accident*", "pee*",
            "comfortable", "comfort", "pain", "in pain", "hurt*"]

ENTRIES = [
    {"id": "pets.dogs.before_getting",
     "any": ["what should i know", "what do i need to know", "things to know", "before getting", "before i get",
             "before adopting", "before i adopt", "before bringing", "ready for a", "first time owner*",
             "first time dog owner*", "what to expect", "what to consider", "things to consider", "tips for",
             "advice for", "prepare for", "preparing for", "how do i prepare"],
     "also": [DOG, _GET + ["first time owner*", "first time dog owner*", "a dog", "a puppy"]],
     # "a dog friendly park" is not getting a dog.
     "not": NOT_DOG + ["breed*", "name*", "vet", "flight", "fly", "plane", "baby", "new baby", "cat", "kitten",
                       "dog friendly", "dog park*", "park", "parks"],
     "answers": ["A dog is a 10 to 15-year commitment, so be ready for walks and play every day, training, and around "
                 "$1,500 to $2,500 a year in food, vet care and supplies. Choose a breed or mix whose energy and size "
                 "fit your home and schedule, check that your lease allows dogs, and line up a vet, a crate and "
                 "puppy-proofing before day one. Adult rescues are a great choice, since their personality is known."],
     "ask": "How much time do you have for walks each day?"},
    {"id": "pets.dogs.working_full_time",
     "any": ["work full time", "working full time", "full time job", "work long hours", "work all day",
             "at work all day", "work 9 to 5", "work nine to five", "busy schedule", "work from the office"],
     "also": [DOG, _GET + ["a dog", "a puppy", "own a dog", "have a dog", "dog owner*"]],
     "not": NOT_DOG,
     "answers": ["It can work if you plan for the day: an adult dog, rather than a puppy, can usually manage 4 to 6 "
                 "hours alone, so book a midday dog walker or doggy daycare for longer days. Calmer, lower-energy "
                 "breeds and adult rescues suit busy owners best, and a long walk before work plus play in the "
                 "evening keep them settled."],
     "ask": "How many hours are you usually out?"},
    {"id": "pets.dogs.puppy_age",
     "any": ["what age", "how old", "best age", "how young", "too young", "how early", "earliest"],
     "also": [PUPPY, ["get", "getting", "adopt", "adopting", "bring home", "bringing home", "take home",
                      "leave its mother", "leave their mother", "leave his mother", "leave her mother", "leave mom",
                      "taking home", "buy", "buying"]],
     "not": NOT_DOG + ["spay*", "neuter*", "train*", "walk*", "vaccin*", "shots", "food", "feed*", "bath*"],
     "answers": ["Most puppies are ready to go home at 8 to 10 weeks, after learning bite control and manners from "
                 "their mother and littermates, and many places make it illegal to sell them younger than 8 weeks. "
                 "Some toy breeds do better staying until 10 to 12 weeks. Bring your puppy home when you can spend "
                 "the first few days with them."],
     "ask": ""},
    {"id": "pets.dogs.male_or_female",
     "any": ["male or female", "female or male", "boy or girl", "girl or boy", "male or a female", "female or a male",
             "males or females", "females or males"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Either can make a great dog, and personality, breed and training matter far more than sex. Males "
                 "are often a little bigger and more boisterous and females can mature a bit sooner, but spaying or "
                 "neutering evens out most differences, like marking or heat cycles. If you already have a dog, the "
                 "opposite sex usually gets along best."],
     "ask": "Do you already have a dog at home?"},
    {"id": "pets.dogs.breeder",
     "any": ["breeder", "breeders", "puppy mill*", "find a puppy", "where to buy a puppy", "where should i buy",
             "where should i get"],
     "also": [DOG + ["breeder", "breeders"]],
     "not": NOT_DOG + ["adopt or", "or adopt", "versus", "vs", "instead of", "shelter or", "or a shelter",
                       # plant and animal breeders in genetics talk ("selective breeding", "new varieties")
                       "plant", "plants", "crop", "crops", "species", "selective", "genetic*", "gene", "genes",
                       "trait", "traits", "dna", "heredity", "inherit*", "livestock", "cattle", "farmer*",
                       "varieties", "hybrid*"],
     "answers": ["A good breeder lets you meet the mother, and ideally the father, at their home, shows health test "
                 "results for the breed (like hip and eye scores), has only one or two breeds and a waiting list, and "
                 "asks you plenty of questions too. They'll keep puppies until at least 8 weeks and take a dog back "
                 "at any age. Walk away from anyone selling online with no visit, or always having puppies ready."],
     "ask": "Which breed are you looking at?"},
    {"id": "pets.dogs.rescue_first_weeks",
     "any": ["rescue dog", "rescue dogs", "shelter dog", "shelter dogs", "adopted dog", "rescue puppy",
             "adopting a rescue", "adopt a rescue", "from a shelter", "from the shelter", "rescued a dog",
             "just adopted", "rehomed dog"],
     "also": [DOG],
     "not": NOT_DOG + ["breed*", "popular", "event*", "near me", "where can i", "senior", "older", "name*",
                       "cost*", "fee*", "versus", "vs", "or a breeder", "breeder or", "crate", "crates",
                       "crate train*",
                       # how adopting works is pet_species' adoption cells (dogs borrow them)
                       "process", "application*", "apply", "requirements", "how does it work", "what does it involve",
                       "where should i start", "where do i start", "how do i start"],
     "answers": ["Give a rescue dog time: many follow the 3-3-3 rule, about 3 days to decompress, 3 weeks to learn the "
                 "routine and 3 months to feel at home. Keep the first weeks quiet and predictable, with a crate or "
                 "bed as a safe spot, short walks and few visitors, and start reward-based training gently. Ask the "
                 "shelter about their history, and book a vet check in the first week."],
     "ask": "How long have you had them, or are you still deciding?"},
    {"id": "pets.dogs.owner_allergies",
     "any": ["i am allergic", "allergic to dogs", "allergic to my dog", "my allergies", "is allergic to dogs",
             "are allergic to dogs", "allergic to pet*", "pet allerg*", "dog allerg*", "sneeze around dogs",
             "allergies to dogs"],
     "also": [DOG + ["allergic to pet*", "pet allerg*"]],
     "not": NOT_DOG + ["my dog is allergic", "my dog has allergies", "food allerg*"],
     "answers": ["No dog is fully allergen-free, but low-shedding breeds like poodles, bichons, schnauzers, Portuguese "
                 "water dogs and their crosses bother many allergic people less. Spend time with the breed before "
                 "committing, keep the dog out of your bedroom, run a HEPA air purifier, and bathe them every week or "
                 "two. An allergist can test you and talk about allergy shots."],
     "ask": "How bad are your allergies usually?"},
    {"id": "pets.dogs.insurance",
     "any": ["insurance", "insure", "insured", "insurer*"],
     "also": [DOG + ["pet insurance"]],
     "not": NOT_DOG + ["home insurance", "car insurance", "health insurance", "renters insurance", "life insurance",
                       "cat", "cats", "cat's", "kitten", "kittens"],
     "answers": ["Pet insurance is worth it if a sudden $2,000 to $5,000 vet bill would be hard to cover. "
                 "Accident-and-illness plans usually cost about $30 to $70 a month for a dog, more for big or "
                 "older dogs, and it's best to buy while they're young, since pre-existing conditions aren't covered. "
                 "Compare deductibles, reimbursement rates and yearly limits, or save the same amount in a pet fund "
                 "instead."],
     "ask": "How old is your dog?"},
    {"id": "pets.dogs.new_baby",
     "any": ["baby", "newborn", "expecting", "pregnant", "new arrival"],
     "also": [DOG, ["prepare", "preparing", "ready", "introduc*", "meet", "adjust", "around", "react", "safe",
                    "jealous", "how do i", "how can i", "tips", "coming", "due", "on the way", "arrive*"]],
     "not": NOT_DOG + ["my dog is pregnant", "dog is pregnant", "pregnant dog", "puppies", "litter", "fur baby",
                       "baby teeth", "baby gate*", "baby food", "like a baby"],
     "answers": ["Start a few months ahead: set up the nursery early, practice new routines and walks with the "
                 "stroller, and play recordings of baby sounds at low volume while giving treats. Bring home a "
                 "blanket with the baby's scent before the first meeting, keep that meeting calm and leashed, and "
                 "give your dog attention when the baby is around, so good things happen then. Never leave them "
                 "alone together."],
     "ask": "How does your dog usually do with kids?"},
    {"id": "pets.dogs.rental",
     "any": ["dog friendly apartment*", "pet friendly apartment*", "pet friendly rental*", "dog friendly rental*",
             "pet friendly place*", "dog friendly place to live", "apartment that allows", "landlord*",
             "renting with", "rent with", "pet deposit", "pet rent", "pet policy", "lease", "apartment hunting",
             "rentals"],
     "also": [DOG + ["pet friendly apartment*", "pet friendly rental*", "pet deposit", "pet rent", "pet policy"]],
     "not": NOT_DOG + ["near me", "in my area", "hotel*", "vacation*", "airbnb"],
     "answers": ["Filter listings for pet-friendly rentals and ask early about breed or weight limits, pet deposits "
                 "and monthly pet rent. A short pet resume with vaccination records, a reference from a past landlord "
                 "and proof of training or renters insurance helps a lot. Private landlords are often more flexible "
                 "than big complexes, and get the pet clause in writing in your lease."],
     "ask": "How big is your dog?"},
    {"id": "pets.dogs.moving",
     "any": ["moving", "move", "relocat*", "new house", "new home", "new apartment", "new place"],
     "also": [DOG, ["adjust", "settle", "help him", "help her", "help my dog", "help them", "cope", "stress*",
                    "worried", "tips", "prepare", "preparing", "how do i", "how can i", "after the move", "anxious"]],
     "not": NOT_DOG + ["new puppy", "new dog", "just adopted", "brought home", "bring home", "rehom*", "adopt*",
                       "move around", "moves around", "will not move", "does not move", "can not move",
                       "move his", "move her", "bowel", "bowels"],
     "answers": ["Keep your dog's routine as normal as you can while you pack, and on moving day keep them in a quiet "
                 "room or with a friend so they can't slip out. At the new place, set up their bed, bowls and toys "
                 "first, walk the new neighborhood together, and stick to the usual meal and walk times. Update the "
                 "microchip and ID tag with your new address."],
     "ask": "Is it a big move, or just across town?"},
    {"id": "pets.dogs.second_dog",
     "any": ["second dog", "another dog", "two dogs", "a friend for my dog", "a companion for my dog",
             "a buddy for my dog", "a dog a friend", "get my dog a friend", "a playmate"],
     "also": [DOG, ["should i", "get", "getting", "adopt", "adopting", "add", "adding", "good idea", "worth",
                    "thinking", "considering", "want"]],
     "not": NOT_DOG + ["introduc*", "meet", "fight*", "get along", "walk two dogs", "feeding two"],
     "answers": ["A second dog can be great company if your first is social, well trained and at least a year or two "
                 "old, and you have the time and budget for two. Opposite sexes and similar energy levels usually "
                 "match best. Let them meet on neutral ground before you commit, and plan separate feeding spots and "
                 "some one-on-one time with each."],
     "ask": "How does your dog get on with other dogs now?"},
    {"id": "pets.dogs.family_breeds",
     "any": ["kids", "kid", "children", "child", "family", "families", "toddler*", "baby"],
     "also": [DOG, ["breed", "breeds", "kind of dog", "type of dog", "best dog", "good dog", "dog is best",
                    "dog is good", "dogs are good", "dogs are best", "family dog*"]],
     "not": NOT_DOG + ["names", "name", "allerg*", "hypoallergenic", "apartment*", "small dog*", "senior*",
                       "elderly", "trainer*"],
     "answers": ["Great family dogs include Labrador and golden retrievers, beagles, Cavalier King Charles spaniels, "
                 "standard poodles, boxers and Bernese mountain dogs, plus calm adult rescues whose temperament is "
                 "known. Look for a patient, sturdy, people-loving dog, avoid tiny breeds with toddlers, and match "
                 "the energy level to how active your family is. Always supervise young kids with any dog."],
     "ask": "How old are your kids?"},
    {"id": "pets.dogs.puppy_gift",
     "any": ["christmas", "for a gift", "as a gift", "as a present", "for a present", "surprise", "for his birthday",
             "for her birthday", "for my son", "for my daughter", "for my kids", "for my wife", "for my husband",
             "for my girlfriend", "for my boyfriend"],
     "also": [PUPPY + ["dog", "a dog"], ["get", "getting", "give", "giving", "buy", "buying", "good idea", "should i"]],
     "not": NOT_DOG + ["toy*", "treat*", "bed", "collar", "leash", "name*", "costume*", "sweater*", "gift for a",
                       "gift for my dog", "gifts for dog", "for my dog"],
     "answers": ["A puppy as a gift works only if the whole household wants one and is ready for 10 to 15 years of "
                 "care. The holidays are hectic for a new puppy, so a popular option is to give a leash, a toy and a "
                 "'coming soon' card, then pick the puppy together and bring them home in a calmer week. Never "
                 "surprise someone who hasn't chosen to have a dog."],
     "ask": "Is everyone in the house on board?"},
    {"id": "pets.dogs.vet_frequency",
     "any": ["how often", "how many times", "once a year", "twice a year", "every year", "regular check*",
             "yearly", "annual"],
     "also": [DOG, ["vet", "vets", "veterinarian", "check up", "checkup", "check ups", "checkups", "exam", "exams"]],
     "not": NOT_DOG + ["vaccin*", "shots", "booster*"],
     "answers": ["Healthy adult dogs need a check-up once a year, and seniors, from about age 7, every 6 months, since "
                 "problems like arthritis, dental and kidney disease are easier to treat when caught early. Puppies "
                 "visit every 3 to 4 weeks until about 16 weeks for their vaccine series. Go sooner for any change in "
                 "appetite, energy, thirst or toilet habits."],
     "ask": "How old is your dog?"},
    {"id": "pets.dogs.choosing_vet",
     "any": ["good vet", "a vet", "new vet", "the right vet", "choose a vet", "choosing a vet", "find a vet",
             "finding a vet", "pick a vet", "best vet", "vet clinic*", "animal hospital*"],
     "also": [DOG, ["find", "finding", "choose", "choosing", "pick", "look for", "looking for", "good", "best",
                    "recommend*", "new"]],
     "not": NOT_DOG + ["near me", "nearby", "open now", "emergency vet near", "how often", "prepare", "nervous",
                       "cost*", "price*"],
     "answers": ["Ask local dog owners and check reviews, then visit: the clinic should be clean, the staff calm with "
                 "anxious animals, and the vet happy to explain options and costs. Check the hours, who covers "
                 "emergencies at night, and whether they're AAHA-accredited or Fear Free certified. A practice that "
                 "lets you book with the same vet each time helps your dog get comfortable."],
     "ask": ""},
    {"id": "pets.dogs.walker",
     "any": ["dog walker", "dog walkers", "dog walking service*", "walker", "walkers"],
     "also": [DOG + ["dog walker", "dog walkers"]],
     "not": NOT_DOG + ["near me", "how much", "cost*", "price*", "become a", "job", "jobs", "career", "app", "apps",
                       "website", "websites"],
     "answers": ["Ask a dog walker whether they're insured and bonded, how many dogs they walk at once (one to four is "
                 "best), how long each walk really lasts, and what they do in an emergency or bad weather. Do a meet "
                 "and greet first to see how they handle your dog, and ask for references or check reviews on apps "
                 "like Rover or Wag."],
     "ask": "How long would you need them for each day?"},
    {"id": "pets.dogs.daycare",
     "any": ["daycare", "day care", "doggy daycare", "dog daycare", "doggie daycare"],
     "also": [DOG],
     "not": NOT_DOG + ["near me", "how much", "cost*", "price*", "kids", "kid", "child", "children", "baby",
                       "toddler", "son", "daughter"],
     "answers": ["Doggy daycare is great for young, social, high-energy dogs whose owners are out all day: they come "
                 "home tired and well socialized. It suits shy, older or reactive dogs less well. Look for one that "
                 "tests each dog's temperament, groups dogs by size, keeps about one staff member per 10 to 15 dogs, "
                 "and asks for vaccinations, and start with a half day."],
     "ask": "How does your dog usually get on with other dogs?"},
    {"id": "pets.dogs.boarding_or_sitter",
     "any": ["board", "boarding", "kennel", "kennels", "pet sitter*", "dog sitter*", "house sitter*", "sitter",
             "sitters", "pet hotel*", "dog hotel*"],
     "also": [DOG, ["vacation", "holiday", "trip", "away", "travel", "traveling", "travelling", "week", "weekend",
                    "out of town", "going away", "leave", "leaving", "or", "should i"]],
     "not": NOT_DOG + ["near me", "how much", "cost*", "price*", "board game*", "chalkboard", "skateboard*",
                       "on board", "flight", "fly", "plane", "airline*", "app", "apps", "website", "websites"],
     "answers": ["A sitter who comes to your home, or has your dog stay with them, suits most dogs best, since they "
                 "keep their routine and get one-on-one attention, which matters for seniors and anxious dogs. A good "
                 "boarding kennel is fine for social, confident dogs and adds round-the-clock staff. Either way, book "
                 "a trial night, check reviews and vaccine requirements, and leave food, meds and your vet's number."],
     "ask": "How long will you be away?"},
    {"id": "pets.dogs.exercise_needs",
     "any": ["exercise", "exercising", "walk", "walks", "walked", "walking", "activity", "active", "energy",
             "run", "running"],
     "also": [DOG, ["how much", "how many", "how long", "how often", "how far", "enough", "need", "needs",
                    "a day", "per day", "daily", "should i"]],
     "not": NOT_DOG + PUPPY + ["pull", "pulls", "pulling", "lunge*", "leash", "alone", "walker*", "food", "feed*",
                               "eat", "eats", "weight", "fat", "overweight", "winter", "snow", "cold", "heat", "hot",
                               "rain", "sick", "limp*"],
     "answers": ["Most adult dogs do well with two walks of about 30 minutes a day plus some play, so 30 minutes to 2 "
                 "hours of activity in all, depending on breed and age. Working breeds like huskies, border collies, "
                 "shepherds and labs need the top end, with running, fetch or games, while small and flat-faced "
                 "breeds and seniors are happy with shorter, gentler outings."],
     "ask": "What breed and age is your dog?"},
    {"id": "pets.dogs.weight_loss",
     "any": ["overweight", "fat", "chubby", "obese", "lose weight", "slim down", "weight loss", "gaining weight",
             "gained weight", "putting on weight", "gaining a lot", "too heavy", "diet"],
     "also": [DOG],
     "not": NOT_DOG + ["losing weight", "lost weight", "underweight", "skinny", "too thin", "gain weight",
                       "not gaining", "raw diet", "grain free", "allerg*", "fat content", "low fat",
                       # the owner's own weight: "I'm trying to lose weight, should I walk my dog more?"
                       "i am trying to lose", "i want to lose", "i need to lose", "i would like to lose",
                       "help me lose", "my own weight", "my weight", "i am overweight", "i have gained",
                       "i gained", "i am on a diet", "my diet", "for me"],
     "answers": ["Ask your vet for a target weight and daily calories, then measure every meal with a cup or scale, "
                 "cut treats to under 10% of calories, and swap biscuits for green beans or carrot sticks. Add an "
                 "extra walk or play session, and aim for a slow loss of 1 to 2% of body weight a week. You should be "
                 "able to feel your dog's ribs easily under a thin layer of fat."],
     "ask": "How much and how often does your dog eat now?"},
    {"id": "pets.dogs.underweight",
     "any": ["underweight", "too skinny", "too thin", "skinny", "gain weight", "not gaining", "losing weight",
             "lost weight", "bony", "ribs showing", "see his ribs", "see her ribs", "bulk up"],
     "also": [DOG],
     "not": NOT_DOG + ["lose weight", "overweight"],
     "answers": ["Unexplained weight loss needs a vet check first, since worms, dental pain, diabetes, thyroid or "
                 "kidney problems can cause it. Once your vet gives the all-clear, feed a bit more of a complete food, "
                 "or a higher-calorie formula, split into three meals, and weigh your dog every couple of weeks. You "
                 "should feel the ribs easily but not see them."],
     "ask": "What and how much does your dog eat now?"},
    {"id": "pets.dogs.getting_old",
     "any": ["getting old", "getting older", "growing old", "old age", "aging", "ageing", "senior dog*",
             "older dog*", "old dog*", "elderly dog*"],
     "also": [DOG, ["what", "how", "changes", "expect", "signs", "care", "help", "normal", "tips", "should"]],
     # Health problems of older dogs are pets.dogs.senior_health.
     "not": NOT_DOG + ["adopt*", "rescue*", "shelter*", "food", "feed*", "kibble", "diet", "treats", "puppy",
                       "puppies", "new puppy", "arthritis", "stiff*", "limp*", "sleep*",
                       # after a death: pets.loss.grief
                       "died", "passed away", "passed on", "put down", "put to sleep", "loss of",
                       "grief", "griev*", "mourn*", "rainbow bridge"] + _HEALTH_ISSUES + _ONE_ASK,
     "answers": ["From about 7, or earlier for giant breeds, expect a slower pace, more sleep, some stiffness, graying "
                 "around the muzzle and sometimes cloudy eyes or poorer hearing. Book vet checks every 6 months, keep "
                 "them lean, switch to shorter, gentler walks, and add soft bedding and rugs on slippery floors. "
                 "Confusion at night, drinking a lot or weight loss need a vet visit."],
     "ask": "How old is your dog now?"},
    # "What are some common health issues in older dogs?": the problems, not the signs of aging. The
    # getting_old answer (slower pace, graying) lost a val reply to the fallback here.
    {"id": "pets.dogs.senior_health",
     "any": _HEALTH_ISSUES,
     "also": [DOG, ["senior", "seniors", "older", "old", "elderly", "aging", "ageing", "geriatric", "old age"]],
     "not": NOT_DOG + PUPPY + ["adopt*", "food", "diet", "feed*", "kibble", "insurance", "breed*"],
     "answers": ["Common health problems in older dogs are arthritis, dental disease, obesity, kidney and liver "
                 "disease, heart disease, cancer, cataracts and hearing loss, and canine cognitive dysfunction, a kind "
                 "of dementia. Watch for stiffness, drinking more, new lumps, bad breath, coughing or confusion at "
                 "night, and book a senior check-up with blood work every 6 to 12 months."],
     "ask": "How old is your dog, and have you noticed any changes?",
     "weight": 0.1},
    {"id": "pets.dogs.professional_grooming",
     "any": ["groomer", "groomers", "professional groom*", "professionally groomed", "groomed professionally",
             "get groomed", "getting groomed", "getting my dog groomed", "getting him groomed",
             "getting her groomed", "to the groomer", "to the groomers", "grooming salon*",
             "get him groomed", "get her groomed", "get my dog groomed", "grooming appointment*", "haircut*",
             "hair cut*", "trim his hair", "trim her hair"],
     "also": [DOG],
     "not": NOT_DOG + ["near me", "how much", "cost*", "price*", "become a", "career", "job"],
     "answers": ["Dogs with coats that keep growing, like poodles, doodles, shih tzus and yorkies, need a groomer every "
                 "4 to 8 weeks to stay mat-free, while short-coated breeds rarely need one beyond the odd bath and "
                 "nail trim. Double-coated breeds like huskies and goldens benefit from a deshedding session in "
                 "spring and fall, but shouldn't be shaved. Brushing at home between visits keeps mats away."],
     "ask": "What breed is your dog?"},
    {"id": "pets.dogs.alone_enrichment",
     "any": ["entertained", "entertain", "occupied", "keep him busy", "keep her busy", "keep them busy", "busy",
             "bored", "boredom", "enrichment", "stimulat*", "something to do"],
     "also": [DOG, ["at work", "while i work", "while i am at work", "while i am out", "while i am away", "alone",
                    "home alone", "by himself", "by herself", "during the day", "when i leave", "gone", "away"]],
     "not": NOT_DOG,
     "answers": ["Before you leave, give a good walk, then hand over a Kong stuffed with frozen wet food or a puzzle "
                 "feeder, and hide a few treats or a snuffle mat for them to sniff out. Rotate toys so they feel new, "
                 "leave on calm music, and let them see out a window if that doesn't make them bark. On long days, a "
                 "midday walker or daycare makes the biggest difference."],
     "ask": "How long is your dog usually alone?"},
    {"id": "pets.dogs.gps_tracker",
     "any": ["gps", "tracker", "trackers", "tracking collar*", "airtag*", "tracking device*"],
     "also": [DOG],
     "not": NOT_DOG + ["fitness tracker*", "for me", "for myself", "run", "running", "my phone"],
     "answers": ["Popular GPS trackers for dogs are Tractive, Fi and Halo: they clip to the collar and show live "
                 "location in an app, with alerts when your dog leaves a safe zone, for a small monthly fee. An Apple "
                 "AirTag is cheaper but isn't made for pets and only updates near other iPhones. Look for good "
                 "battery life and waterproofing, and keep an ID tag and microchip too."],
     "ask": ""},
    {"id": "pets.dogs.puppy_and_older_dog",
     "any": ["older dog", "other dog", "first dog", "resident dog", "my old dog", "existing dog", "our dog"],
     "also": [PUPPY, ["new", "grumpy", "growl*", "snaps", "snapped", "annoyed", "jealous", "get along",
                      "introduc*", "meet", "hates", "does not like", "bothering", "pester*"]],
     "not": NOT_DOG + ["cat", "cats", "kitten", "kittens", "food", "feed*"],
     "answers": ["A short growl from an older dog at a pushy puppy is normal: it's how they teach manners, so let it "
                 "be as long as nobody gets hurt. Give your older dog breaks with a gate or crate for the puppy, keep "
                 "their walks, meals and bed separate at first, and give the older dog extra one-on-one time. Most "
                 "pairs settle within a few weeks."],
     "ask": "How old are the two dogs?"},
    {"id": "pets.dogs.eyes",
     "any": ["eye", "eyes", "eye discharge", "goopy", "cloudy", "squint*", "tear stain*", "eye boogers",
             "pink eye", "conjunctivitis"],
     "also": [DOG, ["red", "watery", "discharge", "goopy", "cloudy", "squint*", "swollen", "itchy", "infection",
                    "crusty", "stain*", "tear*", "rubbing", "boogers", "pink", "gunk"]],
     "not": NOT_DOG + ["eye contact", "look me in the eye", "puppy eyes", "puppy dog eyes", "keep an eye"],
     "answers": ["A little clear discharge is normal and can be wiped away with a damp cotton pad, but red, swollen, "
                 "cloudy or squinting eyes, or yellow or green goo, need a vet visit soon, since eye problems like "
                 "ulcers or glaucoma get worse fast. Don't use human eye drops. Tear stains on light-coated dogs are "
                 "usually harmless and can be wiped daily."],
     "ask": "How long has it been going on?"},
    {"id": "pets.dogs.scooting",
     "any": ["scoot", "scoots", "scooting", "drags his butt", "drags her butt", "dragging his butt", "dragging her butt",
             "rubs his butt", "rubs her butt", "butt on the floor", "bottom on the floor", "anal gland*"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Scooting usually means the anal glands are full or irritated, and less often worms, fleas or an "
                 "allergy. Your vet or groomer can empty the glands in a minute, and more fiber, like a spoonful of "
                 "plain pumpkin, can help them empty on their own. See your vet if it keeps happening or you notice "
                 "swelling, a bad smell or blood."],
     "ask": "How long has it been happening?"},
    {"id": "pets.dogs.worms",
     "any": ["worm", "worms", "deworm*", "tapeworm*", "roundworm*", "hookworm*", "whipworm*"],
     "also": [DOG],
     "not": NOT_DOG + ["heartworm*", "worm farm*", "earthworm*", "gummy worm*"],
     "answers": ["Take a stool sample to your vet, who can tell which worm it is and give the right dewormer, since "
                 "they don't all kill every type. Puppies are usually dewormed every 2 weeks until about 12 weeks, "
                 "and adults every 3 months or as your vet advises. Pick up poop promptly, keep up flea control, "
                 "since fleas spread tapeworm, and wash your hands, as some worms can pass to people."],
     "ask": ""},
    {"id": "pets.dogs.heat_cycle",
     "any": ["in heat", "her heat", "heat cycle*", "in season", "her season", "first heat", "comes into heat",
             "goes into heat", "spotting", "bleeding"],
     "also": [DOG],
     "not": NOT_DOG + ["he is", "his", "male", "heat wave", "heatwave", "hot weather"],
     "answers": ["Most female dogs come into heat about every 6 months, and each cycle lasts 2 to 3 weeks, with a "
                 "swollen vulva, some bleeding and more licking. Keep her on a leash and away from unneutered males, "
                 "since she can get pregnant, and doggy diapers help with the mess. Talk to your vet about spaying "
                 "once the cycle ends if you don't plan to breed her."],
     "ask": ""},
    {"id": "pets.dogs.hot_car",
     "any": ["leave my dog in the car", "leave him in the car", "leave her in the car", "leave a dog in the car",
             "leave dogs in the car", "left my dog in the car", "leave the dog in the car", "in a parked car",
             "in the car while", "wait in the car", "stay in the car"],
     "also": [DOG, ["leave", "left", "leaving", "wait", "stay", "okay", "ok", "safe", "minutes", "while"]],
     "not": NOT_DOG,
     "weight": 0.15,  # beats the transport_modes pets cell, which is about car trips
     "answers": ["It's not safe, even for a few minutes: on a 70°F (21°C) day the inside of a car can pass 100°F "
                 "(38°C) within 20 minutes, and cracking the windows barely helps. Dogs can't sweat to cool off, so "
                 "heatstroke sets in fast. Leave your dog at home, or choose a dog-friendly stop, and in many places "
                 "leaving a dog in a hot car is illegal."],
     "ask": ""},
    {"id": "pets.dogs.dry_nose",
     "any": ["dry nose", "nose is dry", "nose dry", "warm nose", "nose is warm", "cracked nose", "crusty nose",
             "wet nose", "nose is wet"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["A dry or warm nose on its own doesn't mean your dog is sick: noses often dry out after sleeping, in "
                 "the sun or with dry indoor air, and are wet again an hour later. Watch for real signs of illness "
                 "instead, like low energy, not eating, vomiting or a fever. A cracked or crusty nose may need a "
                 "dog-safe nose balm or a vet check."],
     "ask": ""},
    {"id": "pets.dogs.marking",
     "any": ["marking", "marks", "mark his territory", "mark territory", "lifts his leg", "lifting his leg",
             "pees on the furniture", "pees on furniture", "pees on everything"],
     "also": [DOG],
     "not": NOT_DOG + ["mark down", "marks on", "scratch marks", "bite marks", "question mark*", "bookmark*",
                       "birthmark*", "trademark*", "landmark*"],
     "answers": ["Marking is mostly a male dog leaving small amounts of urine on upright things, and neutering cuts it "
                 "down a lot, especially if done before the habit sets in. Clean marked spots with an enzyme cleaner "
                 "so the smell doesn't draw them back, supervise indoors or use a belly band, and go back to basic "
                 "house training with lots of outdoor breaks. A vet check rules out a urinary infection."],
     "ask": "Is your dog neutered?"},
    {"id": "pets.dogs.scavenging",
     "any": ["eats everything", "eats things off the ground", "eating things off the ground", "eats things",
             "eats rocks", "eats sticks", "eats socks", "picks things up", "picks up everything", "scaveng*",
             "eats trash", "into the trash", "garbage", "eats random", "swallows things", "eats anything"],
     "also": [DOG],
     "not": NOT_DOG + ["poop", "feces", "grass"],
     "answers": ["Teach a solid 'leave it': hold a treat in a closed fist, wait until your dog backs off, then reward "
                 "from the other hand, and practice until it works on walks. Keep your dog on a shorter leash in "
                 "risky spots, scan ahead for food and trash, and give chew toys so they have something allowed. Call "
                 "your vet if they swallow something sharp, a sock, or a toy part."],
     "ask": "What does your dog usually go for?"},
    {"id": "pets.dogs.bath_hate",
     "any": ["hates baths", "hates bath time", "hates the bath", "hates being bathed", "hates bathing", "scared of baths",
             "afraid of baths", "scared of the bath", "afraid of the bath", "fights baths", "bath time easier",
             "baths easier", "hate baths", "hates getting wet"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Make baths calmer by laying a non-slip mat in the tub, using lukewarm water and a handheld sprayer "
                 "instead of pouring water over their head, and smearing peanut butter on a lick mat stuck to the wall "
                 "to keep them busy. Keep water out of the ears, use treats throughout, and keep it short. Practicing "
                 "a few dry visits to the tub with treats helps too."],
     "ask": "Is your dog small enough for the sink?"},
]
