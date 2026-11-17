"""Everyday asks the sets file under genetics and heredity and the human body: a baby's eye
color, looking like a parent, siblings who look different, red hair, baldness, DNA kits, height,
twins, inherited talent, knuckle cracking, pruney fingers, night cramps, resting heart rate and
strong bones (task #267). Answer first, two to four sentences."""

_PETS = ["dog", "dogs", "dog's", "puppy", "puppies", "puppy's", "cat", "cats", "cat's", "kitten", "kittens",
         "kitten's", "pet", "pets", "pet's", "husky", "horse", "horses"]

ENTRIES = [
    # ---- genetics and heredity ----
    {"id": "school.genetics.eye_color",
     "any": ["blue eyes", "brown eyes", "green eyes", "hazel eyes", "gray eyes", "grey eyes", "eye color",
             "eye colour", "blue-eyed", "brown-eyed"],
     "also": [["baby", "babies", "child", "children", "kids", "our baby", "inherit*", "parents", "genetic",
               "genes", "gene", "both have", "pass down", "passed down"]],
     "not": _PETS + ["contacts", "contact lenses", "makeup", "eyeshadow", "hair color", "outfit", "wear"],
     "answers": ["Eye color is shaped by several genes, so two brown-eyed parents can each carry a hidden version for "
                 "lighter eyes and pass it on: if both carry it, roughly one child in four may have blue eyes. Two "
                 "blue-eyed parents usually have blue-eyed children, though brown or green eyes occasionally appear. "
                 "Many babies are born with blue or gray eyes that darken by about their first birthday."],
     "ask": ""},
    {"id": "school.genetics.look_like_parent",
     "any": ["look like my mom", "look like my mother", "look like my dad", "look like my father",
             "look like my parents", "look like my mum", "look so much like my", "resemble my mom", "resemble my dad",
             "resemble my mother", "resemble my father", "take after my", "look more like my", "looks like my dad",
             "looks like my mom", "looks just like my", "look just like my"],
     "also": [["why", "how come", "genes", "genetic", "inherit*"]],
     "not": _PETS,
     "answers": ["You got half your DNA from each parent, and features like face shape, nose, hair and eye color are "
                 "each shaped by several genes, so you can end up with more of the versions that make you look like "
                 "one parent. Which ones you get is partly chance, which is why one sibling may look like Mom and "
                 "another like Dad. Shared expressions, habits and style make you seem even more alike."],
     "ask": ""},
    {"id": "school.genetics.siblings_differ",
     "any": ["siblings look different", "siblings so different", "siblings look so different",
             "brothers and sisters look different", "siblings look nothing alike", "look nothing alike",
             "do not look alike", "look so different from each other", "look different from each other",
             "my brother and i look", "my sister and i look", "siblings different from each other"],
     "not": _PETS + ["twins", "identical"],
     "answers": ["Each child gets a different, random half of each parent's DNA, reshuffled every time an egg or "
                 "sperm cell forms, so apart from identical twins, siblings share only about half their genes. "
                 "Different mixes of the many genes behind height, hair, skin and face shape can make brothers and "
                 "sisters look quite different, even with the same parents."],
     "ask": ""},
    {"id": "school.genetics.red_hair",
     "any": ["red hair", "redheads", "redhead", "ginger hair", "red-haired", "red haired"],
     "also": [["why", "how", "gene", "genes", "genetic", "inherit*", "rare", "come from", "parents", "cause*"]],
     "not": _PETS + ["dye", "dyed", "dyeing", "color my hair", "colour my hair", "shampoo", "ale", "tea", "root",
                     "recipe", "biscuit*", "cookie*", "spice"],
     "answers": ["Red hair comes mainly from variants of one gene, MC1R, which make the hair produce the reddish "
                 "pigment pheomelanin instead of dark eumelanin. It's recessive, so a child needs a copy from both "
                 "parents, which is how two dark-haired parents who both carry it can have a redhead. Only about 1 "
                 "to 2% of people have red hair, most often in Scotland and Ireland."],
     "ask": ""},
    {"id": "school.genetics.baldness",
     "any": ["baldness", "balding", "hair loss", "going bald", "bald"],
     "also": [["mother's side", "mom's side", "mum's side", "father's side", "dad's side", "inherit*", "genetic",
               "genes", "hereditary", "run in", "passed down", "come from", "comes from"]],
     "not": _PETS,
     "answers": ["Partly: a key gene for male-pattern baldness sits on the X chromosome, which men get from their "
                 "mother, so her father's hairline is a useful hint. But many other genes from both parents matter "
                 "too, so a balding dad raises your odds as well. Treatments like minoxidil and finasteride work best "
                 "when started early."],
     "ask": ""},
    {"id": "school.genetics.dna_test",
     "any": ["dna test", "dna tests", "ancestry test", "23andme", "ancestry dna", "ancestrydna", "dna kit",
             "home dna", "genetic test", "genetic testing"],
     "also": [["tell", "learn", "find out", "show", "accurate", "worth", "what can", "should i", "thinking about",
               "how do", "what do"]],
     "not": _PETS + ["paternity", "pregnan*", "prenatal", "cancer"],
     "answers": ["A home DNA test like AncestryDNA or 23andMe estimates where your ancestors came from, matches you "
                 "with relatives who have also tested, and some versions report traits and certain health risks. The "
                 "ancestry percentages are estimates that shift as the companies update them, and relative matches "
                 "can turn up surprises. Check the privacy settings, since the company stores your data and you "
                 "choose whether it's shared."],
     "ask": ""},
    {"id": "school.genetics.height",
     "any": ["height genetic", "height is genetic", "height hereditary", "height inherited", "how tall will i",
             "how tall will my", "how tall will he", "how tall will she", "inherit height", "height from parents",
             "height from my parents", "height determined", "height come from", "determines height",
             "determines how tall"],
     "not": _PETS,
     "answers": ["Mostly, yes: about 80% of the differences in height between people come from genes, hundreds of "
                 "them each adding a little, and the rest from nutrition, sleep and health during childhood. A rough "
                 "guess for a child's adult height is the parents' average height plus about 6.5 cm (2.5 inches) "
                 "for a boy, or minus that for a girl."],
     "ask": ""},
    {"id": "school.genetics.twins",
     "any": ["twins run in families", "twins run in the family", "twins run in my family", "twins run in our family",
             "do twins run", "chance of having twins", "chances of having twins", "more likely to have twins",
             "odds of having twins", "likely to have twins", "twins hereditary", "twins genetic"],
     "answers": ["Fraternal twins can run in families on the mother's side, because some women inherit a tendency to "
                 "release two eggs in one cycle; a woman who is a fraternal twin is about twice as likely to have "
                 "twins. Identical twins happen by chance when one fertilized egg splits, so they don't run in "
                 "families. Older mothers and fertility treatments also raise the odds."],
     "ask": ""},
    {"id": "school.genetics.talent",
     "any": ["inherit talent", "talent genetic", "talent from your parents", "talent from my parents",
             "inherit intelligence", "intelligence genetic", "intelligence inherited", "born smart",
             "born with talent", "musical talent genetic", "athletic ability genetic", "talent inherited",
             "talent runs in", "inherit musical", "inherit athletic"],
     "not": _PETS + ["show", "contest", "agent", "competition"],
     "answers": ["Partly: genes affect things like height, reaction speed, an ear for pitch and how quickly you "
                 "learn, so some abilities do run in families. But talent mostly grows through practice, coaching "
                 "and encouragement, and families who play music or sport together pass on the habit too, so "
                 "thousands of hours of practice matter more than most head starts."],
     "ask": ""},
    # ---- nutrition and exercise ----
    {"id": "school.nutrition.vegetarian_protein",
     "any": ["vegetarian", "vegan", "plant based", "plant-based", "do not eat meat", "no meat", "without meat",
             "stopped eating meat", "quit eating meat", "give up meat", "gave up meat", "giving up meat"],
     "also": [["protein", "proteins", "enough protein"]],
     "not": _PETS + ["recipe", "recipes", "dinner", "dinners", "meal plan", "restaurant", "powder", "shake*"],
     "answers": ["You can get plenty without meat: lentils (about 18 g per cooked cup), beans, chickpeas, tofu, "
                 "tempeh, edamame, seitan, quinoa, nuts, seeds and peanut butter, plus eggs, Greek yogurt and cottage "
                 "cheese if you eat them. Most adults need about 0.8 g of protein per kg of body weight a day, roughly "
                 "50 to 60 g, so a portion of beans, tofu or eggs at each meal plus a snack like nuts covers it, and "
                 "a mix of beans and grains over the day gives you all the essential amino acids."]},
    {"id": "school.fitness.first_sport",
     "any": ["good sport for", "best sport for", "sport for someone", "sport for me", "which sport", "what sport",
             "sport to try", "sport to start", "easy sport", "easiest sport", "sport for beginners",
             "sport for adults", "sports for beginners", "sports for adults", "sport to pick up", "sport to take up",
             "good sports for", "best sports for"],
     "also": [["not very athletic", "not athletic", "unathletic", "beginner", "beginners", "out of shape",
               "not sporty", "clumsy", "never played", "adult", "adults", "easy", "easiest", "try", "take up",
               "pick up", "not good at sports", "bad at sports", "uncoordinated", "overweight"]],
     "not": _PETS + ["my son", "my daughter", "my kid", "my child", "kids", "children", "toddler", "watch",
                     "betting", "bet on", "fan"],
     "answers": ["Swimming, cycling, hiking, golf, bowling, table tennis, pickleball and badminton are good places to "
                 "start: easy to learn, gentle on the joints and fun at any fitness level. Many towns have beginner "
                 "leagues and social clubs for pickleball, kickball and volleyball, and a martial arts or dance class "
                 "builds coordination from scratch. Pick whichever sounds most fun, since that's the one you'll stick "
                 "with."]},
    # ---- human body ----
    {"id": "school.body.knuckle_cracking",
     "any": ["crack my knuckles", "cracking my knuckles", "cracking knuckles", "crack knuckles", "knuckle cracking",
             "cracking your knuckles", "crack your knuckles", "pop my knuckles", "popping my knuckles",
             "crack my joints", "cracking my joints", "knuckles crack", "knuckles pop"],
     "answers": ["No, it's harmless: the pop is a gas bubble forming in the fluid that cushions the joint, and "
                 "studies, including one doctor who cracked the knuckles of only one hand for 60 years, found no "
                 "link to arthritis. Doing it constantly may cause slight swelling, and cracking that comes with "
                 "pain or swelling is worth having a doctor check."],
     "ask": ""},
    {"id": "school.body.pruney_fingers",
     "any": ["wrinkly fingers", "fingers wrinkly", "fingers get wrinkly", "fingers wrinkle", "fingers prune",
             "pruney fingers", "pruny fingers", "wrinkly toes", "fingers get wrinkled", "wrinkled fingers",
             "prune fingers", "fingers go wrinkly", "fingertips wrinkle", "fingers get pruney", "fingers get pruny"],
     "answers": ["It's your nervous system at work: after about five minutes in water, nerves tell the blood vessels "
                 "in your fingertips and toes to narrow, which pulls the skin into wrinkles. Scientists think it "
                 "helps you grip wet things, a bit like the tread on a tire, and in one study people with wrinkly "
                 "fingers moved wet objects faster. It fades within minutes of drying off."],
     "ask": ""},
    {"id": "school.body.night_cramps",
     "any": ["muscle cramps", "muscle cramp", "leg cramps", "leg cramp", "calf cramps", "calf cramp",
             "charley horse", "foot cramps", "foot cramp", "cramps at night", "night cramps", "cramp in my leg",
             "cramps in my legs", "cramp in my calf", "cramps in my calves"],
     "not": ["period", "menstrual", "stomach", "abdominal", "belly", "tummy", "swim*", "dog", "cat"],
     "answers": ["When one hits, straighten your leg and pull your toes up toward your shin, or stand and press your "
                 "heel down, then massage the muscle. To prevent them, stretch your calves for a minute before bed, "
                 "drink enough water during the day, and eat foods with magnesium and potassium like bananas, nuts "
                 "and leafy greens. Frequent cramps, or ones with swelling or weakness, are worth a doctor's visit, "
                 "since some medicines cause them."]},
    {"id": "school.body.resting_heart_rate",
     "any": ["resting heart rate", "normal heart rate", "heart rate normal", "healthy heart rate", "good heart rate",
             "average heart rate", "normal pulse", "resting pulse", "normal resting heart rate"],
     "not": ["exercise", "exercising", "workout", "running", "zone", "zones", "max", "maximum", "during", "dog",
             "cat", "baby", "newborn", "puppy", "pregnan*", "watch", "fitbit"],
     "answers": ["A normal resting heart rate for adults is 60 to 100 beats a minute, and fit people often sit around "
                 "50 to 60, since a stronger heart pumps more blood with each beat. Check yours after sitting quietly "
                 "for a few minutes by counting your pulse at the wrist for 30 seconds and doubling it. A resting "
                 "rate often above 100, or under 50 with dizziness or tiredness, is worth mentioning to a doctor."],
     "ask": ""},
    {"id": "school.body.strong_bones",
     "any": ["bones strong", "strong bones", "stronger bones", "bone health", "bone density", "healthy bones",
             "strengthen my bones", "build bone", "prevent osteoporosis", "osteoporosis", "bones healthy"],
     "also": [["how", "keep", "build", "tips", "what", "help", "food", "foods", "eat", "prevent", "improve",
               "best way"]],
     "not": _PETS,
     "answers": ["Get enough calcium, about 1,000 mg a day for most adults, from dairy, fortified plant milks, leafy "
                 "greens, tofu and canned fish with bones, plus vitamin D from sunlight, eggs, oily fish or a winter "
                 "supplement. Weight-bearing and strength exercise, like walking, running, dancing and lifting "
                 "weights, tells bones to grow denser. Not smoking and keeping alcohol low help too."]},
]
