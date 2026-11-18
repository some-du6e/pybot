"""Other aspects of the human body and health-and-hygiene school topics (task #797).

Stomach growling, how long digestion takes, how long the intestines are, the after-lunch slump, lung
capacity, smoking and the lungs, how many muscles we have, muscles shaking during a plank, muscle
"turning into fat", bleeding gums, mouthwash, brushing before or after breakfast, how long to brush,
tetanus shots after a wound, flu and COVID shots on one visit, sleep and catching colds, the wet-hair
myth, and young kids' constant colds. Answer first, one everyday detail, two to four sentences.
"""

_PETS = ["dog", "dogs", "dog's", "puppy", "puppies", "puppy's", "cat", "cats", "cat's", "kitten", "kittens",
         "kitten's", "pet", "pets", "pet's", "vet", "vets", "horse", "horses", "horse's", "rabbit", "rabbits",
         "hamster", "guinea pig", "parrot", "bird", "birds"]

_STOMACH = ["stomach", "stomachs", "tummy", "tummies", "belly", "gut", "guts"]

_GUMS = ["gum", "gums", "gumline", "gum line"]


def _growl(turn, ctx):
    words = set(turn.text.split())
    if " after " in turn.padded and not words.isdisjoint(("eat", "eating", "ate", "meal", "meals", "lunch",
                                                          "dinner", "breakfast", "food")):
        return ("That gurgling is digestion at work: the muscles in your stomach and intestines squeeze in waves "
                "to mix food with digestive juices and move it along, and the liquid and gas shifting around make "
                "the noise. It's normal and tends to be louder after fizzy drinks, beans or eating fast. See a "
                "doctor only if it comes with pain, bloating that won't settle or diarrhea.")
    return ("Doctors call it borborygmi: the muscles in your stomach and intestines contract in waves to keep "
            "food, liquid and air moving. Once your stomach has been empty for about two hours, a new round of "
            "those waves starts up to sweep out what's left, and with nothing inside to dampen it, the gas "
            "sloshing around gets loud. It's harmless, and a small snack usually quiets it.")


def _smoking(turn, ctx):
    words = set(turn.text.split())
    if not words.isdisjoint(("vape", "vapes", "vaping", "vaper", "juul", "e cigarette", "e cigarettes")):
        return ("Vaping skips the tar of cigarettes, but the heated aerosol still irritates and inflames the "
                "airways, and most liquids contain nicotine, which is highly addictive. Regular vapers report more "
                "coughing, wheezing and bronchitis-like symptoms, and the long-term effects are still unknown, so "
                "it's safer than smoking but far from harmless.")
    return ("Cigarette smoke coats the airways with tar, paralyzes the tiny hairs called cilia that sweep out dust "
            "and germs, and slowly destroys the air sacs where oxygen passes into the blood. That's why smokers "
            "cough, get out of breath easily and have far higher risks of lung cancer, COPD and emphysema. "
            "Quitting helps at any age: breathing improves within a few months, and the lung cancer risk is "
            "about halved after 10 years.")


def _muscle_fat(turn, ctx):
    p = turn.padded
    if any(s in p for s in (" fat into muscle", " fat to muscle", " convert fat", " fat turn into muscle",
                            " fat turns into muscle", " fat become muscle")):
        return ("Not directly: fat and muscle are different tissues, so one can't change into the other. What "
                "happens is that strength training builds muscle while eating a little less burns fat, so both "
                "change at once and it looks like a swap. Two or three strength sessions a week plus plenty of "
                "protein is the way to get there.")
    return ("No, muscle can't turn into fat: they're different tissues. If you stop training, your muscles slowly "
            "shrink, and if you keep eating as much as before, the spare energy gets stored as fat, which is why it "
            "can look that way. Even two short strength sessions a week keep most of what you've built.")


def _gums(turn, ctx):
    words = set(turn.text.split())
    floss = not words.isdisjoint(("floss", "flossing", "flossed", "flosses"))
    act = "floss" if floss else "brush"
    return ("A bit of blood when you %s usually means your gums are mildly inflamed (gingivitis) from plaque "
            "along the gumline, so keep cleaning there gently rather than stopping. With a soft brush twice a day "
            "and flossing once a day, it typically clears up in about 10 days to two weeks as the gums firm up. "
            "If it doesn't, or your gums are swollen, sore or pulling back from your teeth, see your dentist." % act)


def _tetanus(turn, ctx):
    words = set(turn.text.split())
    wound = not words.isdisjoint(("nail", "nails", "rusty", "rust", "cut", "cuts", "wound", "wounds", "stepped",
                                  "puncture", "bite", "bitten", "scratch", "scratched", "scrape", "scraped", "glass",
                                  "metal", "splinter", "injury", "injured", "gash", "barbed"))
    if wound:
        return ("For a dirty or deep wound like a rusty nail, you need a tetanus booster if your last shot was more "
                "than 5 years ago or you can't remember; for a clean, minor cut the cutoff is 10 years. Get it as "
                "soon as you can, ideally within a day or two, at a pharmacy, urgent care or your doctor, and wash "
                "the wound well with soap and water now. Rust itself isn't the danger: tetanus bacteria live in "
                "soil and dirt, and deep punctures let them grow.")
    return ("Adults need a tetanus booster, given as Td or Tdap, every 10 years, and sooner after a dirty or deep "
            "wound if it has been more than 5 years since the last one. Most people get Tdap once as an adult and "
            "during each pregnancy, since it also protects against whooping cough. Your doctor or pharmacist can "
            "check your record if you're not sure when you had it.")


def _brush_meal(turn, ctx):
    words = set(turn.text.split())
    if "wait" in words or " how long " in turn.padded:
        return ("Wait about 30 to 60 minutes after eating before you brush, and the full hour after anything acidic "
                "like orange juice, fruit, soda or coffee: acid softens enamel for a while, and brushing straight away "
                "scrubs some of it off. Rinsing with water or chewing sugar-free gum right after the meal helps in the "
                "meantime, and brushing before breakfast sidesteps the wait.")
    return ("Before breakfast is usually the better habit: it clears the plaque that built up overnight and coats "
            "your teeth in fluoride before food acids reach them. If you'd rather brush after eating, wait 30 to 60 "
            "minutes, especially after orange juice, fruit or coffee, because acid softens enamel for a while and "
            "brushing straight away can wear it down.")


ENTRIES = [
    {"id": "school.body.stomach_growl",
     "any": ["growl", "growls", "growling", "growled", "rumble", "rumbles", "rumbling", "gurgle", "gurgles",
             "gurgling", "grumble", "grumbles", "grumbling", "churning", "makes noises", "make noises",
             "making noises", "loud noises", "noises", "noise"],
     "also": [_STOMACH],
     "not": _PETS + ["engine", "car", "dishwasher", "fridge", "pipes", "ulcer", "ulcers"],
     "weight": 0.1,
     "answers": [_growl]},
    {"id": "school.body.digestion_time",
     "any": ["how long", "how much time", "how many hours", "how fast", "how quickly"],
     "also": [["digest", "digests", "digesting", "digestion", "digested", "pass through your body",
               "go through your body", "goes through your body", "through your system", "through the body",
               "leave your body", "leaves your body", "pass through you"]],
     "not": _PETS + ["reader's digest", "newsletter", "email", "book", "books", "novel", "information", "news",
                     "article", "articles", "lecture", "material", "chapter"],
     "answers": ["A meal usually takes about 1 to 3 days to pass all the way through you. Food spends roughly "
                 "2 to 4 hours in your stomach and 2 to 6 hours in the small intestine, where most nutrients are "
                 "absorbed, then anywhere from 10 hours to 2 days in the large intestine. Fatty foods and big "
                 "meals move slowest, while fruit, rice and soup pass through faster."]},
    {"id": "school.body.intestine_length",
     "any": ["how long are", "how long is", "length", "how big", "how many feet", "how many meters",
             "how many metres", "long are your", "long is your", "long are the", "long is the"],
     "also": [["intestine", "intestines", "small intestine", "large intestine", "bowel", "bowels", "colon",
               "digestive tract", "guts"]],
     "not": _PETS + ["recovery", "surgery", "take", "takes", "stay", "stays", "pass", "last", "lasts", "cancer",
                     "food", "meal", "wait"],
     "weight": 0.1,
     "answers": ["Your small intestine is about 20 feet (6 meters) long and your large intestine about 5 feet "
                 "(1.5 meters), so together they run roughly 25 feet, about four times your height. They fit "
                 "because the small intestine is coiled up tightly in your belly, and its folds and tiny "
                 "finger-like villi give it a surface of about 30 square meters for soaking up nutrients."]},
    {"id": "school.body.sleepy_after_meal",
     "any": ["sleepy", "tired", "drowsy", "food coma", "crash", "sluggish", "doze off", "dozy", "lethargic",
             "exhausted", "energy dip", "slump", "yawning", "want to nap", "need a nap"],
     "also": [["after lunch", "after a big lunch", "after eating", "after i eat", "after meals", "after a meal",
               "after a big meal", "after dinner", "after big meals", "after we eat", "after eating lunch",
               "after i have lunch", "after having lunch", "post lunch", "big lunch", "big meal", "heavy meal",
               "large meal", "heavy lunch", "after thanksgiving dinner"]],
     "not": _PETS + ["baby", "babies", "newborn", "infant", "toddler"],
     "weight": 0.1,
     "answers": ["That after-lunch slump is normal, and much of it is your body clock: alertness naturally dips in "
                 "the early afternoon. A big meal deepens it, since digesting a large, carb-heavy lunch shifts your "
                 "body into rest-and-digest mode, and white bread, pasta or sweets spike your blood sugar and then "
                 "let it fall. A lighter lunch with protein and vegetables, a 10-minute walk afterward and enough "
                 "sleep at night all help."]},
    {"id": "school.body.lung_capacity",
     "any": ["how much air", "lung capacity", "capacity", "how many liters", "how many litres", "how many gallons",
             "how big are", "how big is", "volume"],
     "also": [["lung", "lungs"]],
     "not": _PETS + ["hold your breath", "hold my breath", "holding your breath", "holding my breath", "balloon",
                     "bag", "tank", "scuba", "increase", "improve", "strengthen", "build", "boost", "expand",
                     "stronger", "better"],
     "weight": 0.1,
     "answers": ["Adult lungs hold about 6 liters (roughly 1.5 gallons) of air when you breathe in as deeply as you "
                 "can, but a normal relaxed breath moves only about half a liter. Taller people, men and endurance "
                 "athletes tend to have more capacity, and about a liter always stays inside so the air sacs never "
                 "fully collapse."]},
    {"id": "school.body.smoking_lungs",
     "any": ["smoke", "smoking", "smokes", "smoked", "smoker", "smokers", "cigarette", "cigarettes", "cigar", "cigars",
             "tobacco", "vape", "vapes", "vaping", "secondhand smoke", "second hand smoke"],
     "also": [["lung", "lungs", "breathing", "airways"]],
     "not": _PETS + ["wildfire", "wildfires", "fire", "fires", "campfire", "campfires", "bonfire", "smog",
                     "pollution", "haze", "air quality", "smoke alarm", "smoke detector", "grill", "bbq",
                     "smoked salmon", "smoked meat", "incense", "candle", "candles", "weed", "marijuana", "cannabis", "pot", "joint",
                     "joints", "thc", "hookah"],
     "weight": 0.1,
     "answers": [_smoking]},
    {"id": "school.body.muscle_count",
     "any": ["how many muscles", "number of muscles", "how many muscle", "muscles are there", "muscles do we have",
             "muscles do you have", "muscles does the human body", "muscles in the body", "muscles in the human body",
             "muscles in your body", "muscles in our body", "muscles does a person have"],
     "not": _PETS + ["face", "facial", "smile", "frown", "eye", "eyes", "hand", "hands", "leg", "legs", "foot",
                     "feet", "back", "core", "abs", "work", "works", "train", "workout", "exercise"],
     "weight": 0.1,
     "answers": ["You have more than 600 skeletal muscles, the ones you move on purpose; most counts land around "
                 "640, depending on how the small ones are grouped. Together they make up roughly 40% of an adult's "
                 "body weight. The biggest is the gluteus maximus in your bottom, the smallest, the stapedius, sits "
                 "deep in your ear, and your heart and gut walls have their own kinds of muscle that work on their "
                 "own."]},
    {"id": "school.body.muscle_shake",
     "any": ["shake", "shakes", "shaking", "shaky", "tremble", "trembles", "trembling", "quiver", "quivers",
             "quivering", "wobble", "wobbles", "wobbling", "wobbly", "jittery"],
     "also": [["muscle", "muscles", "arms", "legs", "plank", "planks", "workout", "workouts", "lifting", "lift",
               "squat", "squats", "push up", "push ups", "pushups", "exercise", "exercising", "holding", "hold",
               "wall sit", "lunges", "core", "abs"],
              ["why", "how come", "normal", "what causes", "what makes", "is it bad", "should i worry", "reason",
               "is that okay", "is that ok", "mean"]],
     "not": ["protein shake", "protein shakes", "milkshake", "milkshakes", "shake weight", "smoothie", "smoothies",
             "nervous", "anxiety", "anxious", "caffeine", "coffee", "parkinson", "parkinson's", "shiver",
             "shivering", "cold", "hungry", "sugar", "dog", "dogs", "cat", "cats", "baby"],
     "weight": 0.05,
     "answers": ["That shaking means the muscle is tiring. As the fibers you started with fatigue, your nervous "
                 "system keeps calling in fresh ones, and the hand-offs aren't perfectly smooth, so the muscle "
                 "quivers. It's normal when you hold a plank or lift something heavy, especially when you're new to "
                 "it, and it fades as you get stronger; stop if it comes with sharp pain, dizziness or numbness."]},
    {"id": "school.body.muscle_to_fat",
     "any": ["turn into fat", "turn to fat", "turns into fat", "turns to fat", "turning into fat", "become fat",
             "muscle into fat", "muscle to fat", "muscles into fat", "fat into muscle", "fat to muscle",
             "convert fat", "fat turn into muscle", "fat turns into muscle", "fat become muscle"],
     "not": _PETS,
     "weight": 0.1,
     "answers": [_muscle_fat]},
    {"id": "school.health.gums_bleed",
     "any": ["bleed", "bleeds", "bleeding", "bled", "blood", "bloody"],
     "also": [_GUMS],
     "not": _PETS + ["chewing gum", "bubble gum", "nose", "nosebleed", "nosebleeds", "period", "tree", "sap"],
     "weight": 0.1,
     "answers": [_gums]},
    {"id": "school.health.mouthwash",
     "any": ["mouthwash", "mouthwashes", "mouth wash", "mouth rinse", "listerine"],
     "also": [["need", "necessary", "should i", "do i have to", "worth", "use", "using", "good", "bad", "point",
               "help", "helps", "helpful", "benefit*", "effective", "does it", "really", "enough", "instead",
               "what about"]],
     "not": _PETS + ["flight", "plane", "carry on", "tsa", "liquids", "luggage", "bag", "travel size", "buy",
                     "brand", "brands", "cheapest"],
     "answers": ["You don't strictly need it: brushing twice a day with fluoride toothpaste and cleaning between your "
                 "teeth do the real work. A fluoride mouthwash is a useful extra if you get cavities, and an "
                 "antibacterial one can help with gum trouble and bad breath, but use it at a different time from "
                 "brushing, like after lunch, so it doesn't rinse away the toothpaste's fluoride."]},
    {"id": "school.health.brush_breakfast",
     "any": ["before or after breakfast", "after breakfast", "before breakfast", "before or after eating",
             "after eating", "after i eat", "after meals", "after every meal", "after each meal",
             "right after eating", "after a meal"],
     "also": [["brush", "brushing", "brushed", "toothbrush", "teeth"]],
     "not": _PETS + ["hair", "makeup"],
     "weight": 0.05,
     "answers": [_brush_meal]},
    {"id": "school.health.brush_duration",
     "any": ["how long should i brush", "how long to brush", "how long do you brush", "how long should you brush",
             "how long should we brush", "how long should my kid brush", "how long should kids brush",
             "how many minutes", "how long", "two minutes", "2 minutes"],
     "also": [["brush", "brushing"], ["teeth", "tooth"]],
     "not": _PETS + ["hair", "wait", "after eating", "after breakfast", "after i eat", "after meals", "replace",
                     "toothbrush last", "charge", "battery"],
     "answers": ["Two full minutes, twice a day: about 30 seconds for each quarter of your mouth. Most people stop "
                 "after 45 seconds or so, so a phone timer, a song or an electric brush with a built-in timer helps. "
                 "Use gentle circles with a soft brush, since scrubbing hard wears down enamel and gums."]},
    {"id": "school.health.tetanus",
     "any": ["tetanus", "tetanus shot", "tetanus booster", "tetanus jab", "tetanus vaccine", "tdap", "lockjaw"],
     "also": [["nail", "nails", "rusty", "rust", "cut", "cuts", "wound", "wounds", "stepped", "puncture", "bite",
               "bitten", "scratch", "scratched", "scrape", "glass", "metal", "splinter", "injury", "hurt",
               "do i need", "need", "should i get", "when", "how often", "every"]],
     "not": _PETS,
     "answers": [_tetanus]},
    {"id": "school.health.flu_covid_same_visit",
     "any": ["same day", "same time", "together", "at once", "same visit", "same appointment", "one visit",
             "both shots", "both vaccines", "both at", "back to back"],
     "also": [["flu shot", "flu shots", "flu vaccine", "flu jab", "flu"],
              ["covid", "covid booster", "covid shot", "covid vaccine", "rsv", "shingles", "tdap", "pneumonia"]],
     "not": _PETS + ["symptoms", "difference", "tell the difference", "test", "sick", "have the flu", "have covid"],
     "weight": 0.2,
     "answers": ["Yes, getting them at the same visit is safe and is what the CDC recommends if you're due for both: "
                 "they're usually given one in each arm. Studies show each works just as well that way, and side "
                 "effects are about the same, perhaps slightly more tiredness or arm soreness the next day, and it "
                 "saves you a second trip."]},
    {"id": "health.colds.sleep_immunity",
     "any": ["sleep", "sleeping", "lack of sleep", "enough sleep", "less sleep", "poor sleep", "bad sleep",
             "sleep deprivation", "sleep deprived", "short on sleep"],
     "also": [["cold", "colds", "sick", "get sick", "getting sick", "immune system", "immunity", "infection",
               "infections", "flu", "bugs", "germs", "viruses"],
              ["catch", "make you", "make me", "makes you", "affect", "affects", "weaken", "weakens", "lower",
               "lowers", "more likely", "related", "connection", "linked", "link", "cause", "causes",
               "is it true", "does", "fight"]],
     "not": _PETS + ["cold room", "cold bedroom", "too cold", "cold feet", "cold hands", "cold sweat",
                     "temperature", "can not sleep", "cannot sleep", "trouble sleeping", "keeps me up", "stuffy",
                     "congested", "congestion", "baby", "babies", "newborn", "while sick", "when sick",
                     "when i am sick", "when you are sick", "position"],
     "answers": ["Yes. In one well-known study, people who slept under 6 hours a night were about four times as "
                 "likely to catch a cold after being exposed to the virus as those who slept 7 hours or more. Sleep "
                 "is when your body makes many of the proteins and immune cells that fight infection, so full "
                 "nights matter: 7 to 9 hours for adults, 9 to 12 for school-age kids and 10 to 13 for "
                 "preschoolers."]},
    {"id": "health.colds.wet_hair_myth",
     "any": ["wet hair", "hair wet", "wet head", "damp hair", "hair is wet", "without drying my hair",
             "without drying your hair", "cold air", "going out in the cold", "being cold", "getting cold",
             "without a coat", "without a jacket", "cold weather"],
     "also": [["catch a cold", "catch cold", "get a cold", "give you a cold", "gives you a cold", "give me a cold",
               "make you sick", "makes you sick", "make me sick", "get sick", "catch a chill", "pneumonia",
               "catch the flu", "cause a cold", "causes colds", "cause colds", "cause a cold", "catching a cold"]],
     "not": _PETS + ["baby", "babies", "newborn"],
     "weight": 0.1,
     "answers": ["No, wet hair and cold air can't give you a cold on their own: colds are caused by viruses, so you "
                 "only catch one from someone who has it. Getting chilled might make it a little easier for a virus "
                 "you've already picked up to take hold, and colds peak in winter mostly because people crowd "
                 "together indoors, but going out with wet hair won't make you sick by itself."]},
    {"id": "health.colds.kids_daycare",
     "any": ["colds", "cold", "sick", "ill", "germs", "bug", "bugs", "virus", "viruses", "runny nose",
             "runny noses", "coughs", "immune system", "immunity", "build up her immune system",
             "build up his immune system", "building her immune system", "building his immune system"],
     "also": [["daycare", "day care", "kindergarten", "preschool", "nursery", "childcare", "child care", "school"],
              ["normal", "always", "keeps", "keep", "constantly", "all the time", "so many", "so often",
               "every week", "every other week", "one after another", "again", "immune system", "immunity",
               "build up", "toughen", "worried", "worry", "how many"]],
     "not": _PETS + ["teacher", "teachers", "teach", "i teach", "i work", "staff", "coworker", "coworkers",
                     "office", "cold lunch", "sending", "send", "sent home", "rules", "policy", "note",
                     "cold weather", "cold outside", "send him", "send her", "stay home", "keep him home",
                     "keep her home"],
     "weight": 0.1,
     "answers": ["Yes, that's normal: young children catch 6 to 8 colds a year, and in the first year of daycare "
                 "or school it can be 10 or more, because every new group of kids shares new viruses. Each one "
                 "teaches the immune system to recognize another virus, so kids who start group care early tend "
                 "to get sick less in the years after. Call the pediatrician for trouble breathing, signs of "
                 "dehydration, a fever over 104°F (40°C) or one lasting more than 3 days."]},
]
