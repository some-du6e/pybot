"""Human body, health and hygiene, nutrition, mental health and sleep terms."""

TERMS = [
    # body systems and organs
    {"term": "skeleton", "aka": ["skeletal system"],
     "def": "The skeleton is the framework of bones that supports your body, protects organs like the brain and heart, "
            "and works with muscles to let you move. An adult has 206 bones, and the bone marrow inside some of them "
            "makes blood cells."},
    {"term": "bone",
     "def": "A bone is a hard, living organ made mostly of calcium and collagen that forms part of the skeleton. The "
            "femur in your thigh is the longest bone in your body, and the tiny stapes in your ear is the smallest."},
    {"term": "muscle", "aka": ["muscles"], "no_plural": True,
     "def": "A muscle is body tissue that contracts and relaxes to make movement happen. There are three kinds: "
            "skeletal muscles that move your bones, smooth muscles in organs like the stomach, and cardiac muscle in "
            "the heart."},
    {"term": "heart", "sense": ["body", "blood", "organ", "pump", "pumps", "beat", "beats", "human", "chest",
                                "circulatory", "science", "muscle", "rate", "works", "work"],
     "def": "The heart is a muscular organ about the size of your fist that pumps blood around your body through blood "
            "vessels. It beats about 60 to 100 times a minute at rest, delivering oxygen and nutrients to every cell."},
    {"term": "lungs", "aka": ["lung"], "no_plural": True,
     "def": "The lungs are two spongy organs in your chest that let you breathe. Air goes down your windpipe into "
            "millions of tiny sacs called alveoli, where oxygen passes into your blood and carbon dioxide passes out "
            "to be breathed away."},
    {"term": "brain",
     "def": "The brain is the control center of your body, an organ of about 86 billion nerve cells inside your skull. "
            "It handles thinking, memory, emotions and senses, and it controls everything from breathing to moving."},
    {"term": "nervous system",
     "def": "The nervous system is your body's communication network: the brain, spinal cord and billions of nerves. "
            "It carries electrical signals so you can feel, think and move, like pulling your hand away from a hot "
            "stove in a split second."},
    {"term": "nerve",
     "def": "A nerve is a bundle of fibers that carries messages as electrical signals between your brain and spinal "
            "cord and the rest of your body, so you can feel touch, pain and temperature and move your muscles."},
    {"term": "spinal cord",
     "def": "The spinal cord is a long bundle of nerves running from the brain down the middle of your backbone. It "
            "carries messages between the brain and body, and the bones of the spine protect it."},
    {"term": "digestive system", "aka": ["digestion"],
     "def": "The digestive system breaks food down into nutrients your body can use. Food travels from the mouth down "
            "the esophagus to the stomach, then the small intestine absorbs nutrients and the large intestine absorbs "
            "water before waste leaves the body."},
    {"term": "circulatory system", "aka": ["cardiovascular system"],
     "def": "The circulatory system is the heart, blood and blood vessels working together to carry oxygen, nutrients "
            "and hormones around the body and take away waste like carbon dioxide. Laid end to end, an adult's blood "
            "vessels would wrap around Earth more than twice."},
    {"term": "respiratory system",
     "def": "The respiratory system is the set of organs you breathe with: nose, mouth, windpipe (trachea) and lungs, "
            "helped by the diaphragm muscle. It brings oxygen into your blood and removes carbon dioxide."},
    {"term": "immune system",
     "def": "The immune system is your body's defense against germs like bacteria and viruses. White blood cells, "
            "antibodies, the skin and organs like the spleen work together to spot invaders and destroy them, and "
            "they remember germs so you fight them faster next time."},
    {"term": "stomach",
     "sense": ["body", "digestion", "digestive", "food", "organ", "acid", "intestine", "science", "human",
               "digest"],
     "def": "The stomach is a stretchy, muscular bag that churns food and mixes it with acid and enzymes to start "
            "breaking it down. It holds about a liter of food, which it squeezes into a thick liquid before passing "
            "it to the small intestine."},
    {"term": "small intestine",
     "def": "The small intestine is a long, coiled tube, about 6 meters long, between the stomach and the large "
            "intestine. It's where most digestion finishes and nutrients are absorbed into the blood."},
    {"term": "large intestine", "aka": ["colon"],
     "def": "The large intestine, or colon, is the wide tube at the end of the digestive system. It absorbs water and "
            "salts from leftover food and forms waste, and it's home to trillions of helpful gut bacteria."},
    {"term": "liver",
     "def": "The liver is the body's largest internal organ, in the upper right of your belly. It filters toxins from "
            "the blood, makes bile to digest fat, stores energy and vitamins, and can even regrow after damage."},
    {"term": "kidneys", "aka": ["kidney"], "no_plural": True,
     "def": "The kidneys are two bean-shaped organs near your lower back that filter waste and extra water out of your "
            "blood to make urine. They clean all of your blood many times a day and help control blood pressure."},
    {"term": "skin", "sense": ["body", "organ", "largest", "layers", "human", "protect", "protects", "science",
                               "epidermis"],
     "def": "Skin is the body's largest organ, a waterproof covering that protects you from germs, helps control your "
            "temperature through sweat, and lets you feel touch, heat and pain. Its outer layer is completely "
            "replaced about every month."},
    {"term": "blood",
     "def": "Blood is the red fluid your heart pumps around your body. It's made of plasma carrying red blood cells "
            "(which carry oxygen), white blood cells (which fight germs) and platelets (which help clotting); an adult "
            "has about 5 liters."},
    {"term": "red blood cells", "aka": ["red blood cell", "red cells"], "no_plural": True,
     "def": "Red blood cells carry oxygen from your lungs to the rest of your body and bring carbon dioxide back. They "
            "get their color from hemoglobin, an iron-rich protein, and each lives for about 120 days."},
    {"term": "white blood cells", "aka": ["white blood cell", "white cells"], "no_plural": True,
     "def": "White blood cells are the immune system's soldiers: they find and destroy bacteria, viruses and other "
            "invaders. When you're fighting an infection, your body makes more of them."},
    {"term": "platelets", "aka": ["platelet"], "no_plural": True,
     "def": "Platelets are tiny cell fragments in your blood that rush to a cut and clump together to form a clot, "
            "stopping the bleeding and starting the healing."},
    {"term": "artery", "aka": ["arteries"], "no_plural": True,
     "def": "An artery is a blood vessel that carries oxygen-rich blood away from the heart to the rest of the body. "
            "The aorta, the biggest artery, is about as wide as a garden hose."},
    {"term": "vein", "aka": ["veins"], "no_plural": True,
     "def": "A vein is a blood vessel that carries blood back to the heart, after the body has used its oxygen. Veins "
            "have little valves that stop blood flowing backward."},
    {"term": "capillary", "aka": ["capillaries"], "no_plural": True,
     "def": "A capillary is the tiniest kind of blood vessel, thinner than a hair, linking arteries to veins. Oxygen "
            "and nutrients pass through capillary walls into the cells, and waste passes back."},
    {"term": "joint", "sense": ["body", "bones", "bone", "knee", "elbow", "move", "skeleton", "hip", "shoulder",
                                "pain", "human", "science", "joints"],
     "def": "A joint is where two bones meet, letting your body bend and move. Knees and elbows are hinge joints that "
            "bend one way, while shoulders and hips are ball-and-socket joints that rotate."},
    {"term": "tendon",
     "def": "A tendon is a tough, rope-like cord that attaches a muscle to a bone. The Achilles tendon, connecting your "
            "calf muscle to your heel, is the strongest in the body."},
    {"term": "ligament",
     "def": "A ligament is a tough band of tissue that connects one bone to another at a joint, holding it stable. A "
            "sprained ankle is a stretched or torn ligament."},
    {"term": "cartilage",
     "def": "Cartilage is firm, flexible tissue that cushions the ends of bones at joints and gives shape to your nose "
            "and ears. Unlike bone, it has no blood supply, so it heals slowly."},
    {"term": "five senses", "aka": ["senses", "the five senses", "5 senses"], "no_plural": True,
     "def": "The five senses are sight (eyes), hearing (ears), smell (nose), taste (tongue) and touch (skin). They "
            "send information to your brain so you can understand the world around you."},
    {"term": "taste buds", "aka": ["taste bud"], "no_plural": True,
     "def": "Taste buds are tiny sensory clusters, mostly on your tongue, that detect sweet, salty, sour, bitter and "
            "savory (umami) flavors. You have about 2,000 to 8,000 of them, and they're replaced every couple of "
            "weeks."},
    {"term": "pupil", "sense": ["eye", "eyes", "light", "iris", "see", "vision", "body", "dark"],
     "def": "The pupil is the black circle in the middle of your eye, actually a hole that lets light in. It shrinks "
            "in bright light and widens in the dark to control how much light reaches the back of the eye."},
    {"term": "diaphragm",
     "def": "The diaphragm is a dome-shaped muscle under your lungs that does most of the work of breathing. When it "
            "tightens and flattens, air rushes into your lungs; when it relaxes, air flows out."},
    {"term": "hormone",
     "def": "A hormone is a chemical messenger made by glands and carried in the blood to tell parts of the body what "
            "to do. Insulin controls blood sugar, adrenaline readies you for action, and melatonin helps you sleep."},
    {"term": "metabolism",
     "def": "Metabolism is all the chemical processes your body uses to turn food into energy and to build and repair "
            "itself. Your metabolic rate is how many calories you burn, and it rises with muscle and activity."},
    {"term": "puberty",
     "def": "Puberty is the stage, usually between about 8 and 14, when a child's body starts changing into an "
            "adult's, triggered by hormones. Growth spurts, body hair, voice changes and mood swings are normal parts "
            "of it."},
    # health and hygiene
    {"term": "hygiene", "aka": ["personal hygiene", "good hygiene"],
     "def": "Hygiene is the habits that keep you clean and healthy and stop germs spreading: washing your hands with "
            "soap for 20 seconds, brushing your teeth twice a day, bathing regularly and covering coughs and "
            "sneezes."},
    {"term": "germs", "aka": ["germ"], "no_plural": True,
     "def": "Germs are tiny living things, like bacteria, viruses and fungi, that can make you sick. They spread "
            "through touch, coughs, sneezes and dirty surfaces, which is why washing your hands with soap is so "
            "effective."},
    {"term": "vaccine", "aka": ["vaccination", "immunization", "immunisation", "vaccines"], "no_plural": True,
     "def": "A vaccine is a medicine, usually a shot, that trains your immune system to recognize a germ without "
            "making you sick, so you're protected if you meet the real thing. Vaccines have wiped out smallpox and "
            "nearly eliminated polio."},
    {"term": "antibiotic", "aka": ["antibiotics"],
     "def": "An antibiotic is a medicine that kills bacteria or stops them multiplying, like penicillin, discovered by "
            "Alexander Fleming in 1928. Antibiotics treat bacterial infections such as strep throat but don't work "
            "against viruses like colds and flu."},
    {"term": "immunity",
     "def": "Immunity is your body's ability to resist a disease. You gain it after fighting off an infection or from "
            "a vaccine, because your immune system remembers the germ and attacks it fast next time."},
    {"term": "infection",
     "def": "An infection is when harmful germs like bacteria, viruses or fungi get into your body and multiply. "
            "Symptoms can include fever, redness, swelling or pain, depending on where it is."},
    {"term": "fever",
     "def": "A fever is a body temperature above normal, usually 38 °C (100.4 °F) or higher. It's a sign your immune "
            "system is fighting an infection; rest and plenty of fluids help, and a doctor should check a very high "
            "or long-lasting one."},
    {"term": "allergy", "aka": ["allergies"],
     "def": "An allergy is when your immune system overreacts to something harmless, like pollen, peanuts, pet dander "
            "or dust mites, causing sneezing, itching, rashes or swelling. Severe reactions (anaphylaxis) need "
            "emergency treatment with an epinephrine injection."},
    {"term": "plaque", "sense": ["teeth", "tooth", "dental", "dentist", "brush", "brushing", "floss", "gums",
                                 "cavity", "cavities", "mouth"],
     "def": "Plaque is a sticky film of bacteria that builds up on your teeth after eating. If you don't brush and "
            "floss it away, it makes acid that causes cavities and hardens into tartar that irritates your gums."},
    {"term": "cavity", "aka": ["tooth decay"],
     "def": "A cavity is a small hole in a tooth caused by decay. Bacteria in plaque turn sugar into acid that eats "
            "away the enamel; a dentist fixes it with a filling, and brushing twice a day with fluoride toothpaste "
            "helps prevent it."},
    {"term": "first aid",
     "def": "First aid is the immediate care you give someone who's hurt or suddenly ill before professional help "
            "arrives, like cleaning and bandaging a cut, cooling a burn under running water or doing CPR."},
    {"term": "cpr", "aka": ["cardiopulmonary resuscitation"],
     "def": "CPR (cardiopulmonary resuscitation) is an emergency technique used when someone's heart has stopped: you "
            "push hard and fast on the center of their chest, about 100 to 120 times a minute, to keep blood flowing "
            "until help arrives."},
    {"term": "blood pressure",
     "def": "Blood pressure is the force of blood pushing against your artery walls, written as two numbers like "
            "120/80. The first is the pressure when your heart beats and the second when it rests; consistently above "
            "about 130/80 is considered high."},
    {"term": "cholesterol",
     "def": "Cholesterol is a waxy fat your body needs to build cells, carried in the blood. Too much LDL (\"bad\") "
            "cholesterol can clog arteries, while HDL (\"good\") cholesterol helps clear it; fiber, exercise and "
            "less saturated fat help keep it in check."},
    {"term": "diabetes",
     "def": "Diabetes is a condition where blood sugar stays too high because the body doesn't make enough insulin "
            "(type 1) or doesn't use it well (type 2). Type 2, the most common, is linked to weight and inactivity "
            "and can often be managed with diet, exercise and medicine."},
    {"term": "body mass index", "aka": ["bmi"],
     "def": "Body mass index (BMI) is your weight in kilograms divided by your height in meters squared. For adults, "
            "18.5 to 24.9 is considered a healthy range, though it doesn't tell muscle from fat."},
    # nutrition
    {"term": "nutrition",
     "def": "Nutrition is how the food you eat gives your body what it needs to grow, work and stay healthy. Good "
            "nutrition means a balanced mix of fruits, vegetables, whole grains, protein and healthy fats, with "
            "plenty of water."},
    {"term": "nutrient", "aka": ["nutrients"],
     "def": "A nutrient is a substance in food that your body needs to live and grow. The six main types are "
            "carbohydrates, proteins, fats, vitamins, minerals and water."},
    {"term": "protein",
     "def": "Protein is a nutrient your body uses to build and repair muscles, skin and organs and to make enzymes. "
            "Good sources include meat, fish, eggs, beans, lentils, tofu, nuts and dairy; most adults need roughly "
            "0.8 grams per kilogram of body weight a day."},
    {"term": "carbohydrates", "aka": ["carbohydrate", "carbs", "carb"], "no_plural": True,
     "def": "Carbohydrates are your body's main source of energy, found in bread, rice, pasta, potatoes, fruit and "
            "beans. Whole-grain and high-fiber carbs release energy slowly, while sugary ones give a quick spike and "
            "crash."},
    {"term": "fat", "sense": ["food", "foods", "nutrient", "nutrients", "diet", "healthy", "eat", "eating",
                              "nutrition", "saturated", "body", "energy"],
     "def": "Fat is a nutrient that stores energy, helps your body absorb vitamins A, D, E and K, and protects your "
            "organs. Unsaturated fats in olive oil, nuts, avocados and fish are the healthiest; saturated fats in "
            "butter and red meat are best kept moderate."},
    {"term": "fiber", "aka": ["fibre", "dietary fiber", "dietary fibre"],
     "def": "Fiber is the part of plant foods your body can't digest, found in whole grains, beans, fruit, vegetables, "
            "nuts and seeds. It keeps digestion regular, helps you feel full and supports healthy cholesterol and "
            "blood sugar."},
    {"term": "vitamin", "aka": ["vitamins"],
     "def": "Vitamins are nutrients your body needs in small amounts to work properly. Vitamin C (in citrus and "
            "peppers) helps healing, vitamin D (from sunlight and fish) builds strong bones, and vitamin A (in "
            "carrots) helps your eyes."},
    {"term": "vitamin c",
     "def": "Vitamin C is a vitamin that helps your body heal wounds, absorb iron and keep your immune system working. "
            "Citrus fruits, strawberries, kiwis, bell peppers and broccoli are great sources."},
    {"term": "vitamin d",
     "def": "Vitamin D helps your body absorb calcium for strong bones and teeth. Your skin makes it in sunlight, and "
            "it's also in oily fish, egg yolks and fortified milk."},
    {"term": "calcium",
     "def": "Calcium is a mineral your body needs for strong bones and teeth, as well as for muscles and nerves to "
            "work. Milk, yogurt, cheese, leafy greens and fortified plant milks are good sources."},
    {"term": "iron", "sense": ["blood", "food", "foods", "diet", "nutrient", "nutrients", "mineral", "anemia",
                               "body", "health", "eat", "eating", "nutrition", "spinach"],
     "def": "Iron is a mineral your body uses to make hemoglobin, the part of red blood cells that carries oxygen. Red "
            "meat, beans, lentils, spinach and fortified cereals are good sources, and too little can leave you tired "
            "and anemic."},
    {"term": "mineral", "sense": ["food", "foods", "diet", "nutrient", "nutrients", "vitamins", "body", "health",
                                  "eat", "eating", "nutrition", "calcium", "iron"],
     "def": "In nutrition, minerals are elements your body needs from food to work properly, like calcium for bones, "
            "iron for blood and potassium for muscles and nerves."},
    {"term": "calorie", "aka": ["calories", "kcal"], "no_plural": True,
     "def": "A calorie is a unit of energy, used to measure how much energy food gives your body. Most adults need "
            "roughly 2,000 to 2,500 calories a day, and a medium banana has about 100."},
    {"term": "balanced diet",
     "def": "A balanced diet gives your body the right mix of nutrients: plenty of fruits and vegetables (about half "
            "your plate), whole grains, lean protein, some dairy or alternatives and healthy fats, with sugar, salt "
            "and processed foods kept low."},
    {"term": "food groups", "aka": ["food group", "five food groups", "main food groups", "5 food groups"],
     "no_plural": True,
     "def": "The five main food groups are fruits, vegetables, grains, protein foods (meat, fish, beans, eggs, nuts) "
            "and dairy (or fortified alternatives). Eating from all of them each day gives your body the nutrients "
            "it needs."},
    {"term": "food pyramid",
     "def": "The food pyramid was a chart showing how much to eat from each food group: grains, fruits and vegetables "
            "at the wide base, and fats and sweets in the small tip. In the US it was replaced in 2011 by MyPlate, a "
            "plate split into fruits, vegetables, grains and protein, with a cup of dairy."},
    {"term": "myplate", "aka": ["my plate"],
     "def": "MyPlate is the US guide to healthy eating, shaped like a dinner plate: half fruits and vegetables, a "
            "quarter grains (ideally whole), a quarter protein, plus a side of dairy."},
    {"term": "whole grains", "aka": ["whole grain", "wholegrain", "whole wheat"], "no_plural": True,
     "def": "Whole grains contain the entire grain kernel: the fiber-rich bran, the germ and the starchy endosperm. "
            "Oats, brown rice, quinoa and whole-wheat bread keep more fiber, vitamins and minerals than refined white "
            "flour and rice."},
    {"term": "processed food", "aka": ["processed foods", "ultra processed food", "ultra processed foods",
                                       "ultra-processed food"], "no_plural": True,
     "def": "Processed food has been changed from its natural state, by cooking, canning, freezing or adding "
            "ingredients. Lightly processed foods like frozen vegetables are fine, but ultra-processed ones like chips, "
            "soda and sugary cereal are high in salt, sugar and fat and best limited."},
    {"term": "hydration", "aka": ["staying hydrated"],
     "def": "Hydration means having enough water in your body to work well. Most adults need about 2 to 3 liters of "
            "fluid a day from drinks and food, more in heat or exercise; pale yellow urine is a good sign you're "
            "drinking enough."},
    {"term": "dehydration",
     "def": "Dehydration is when your body loses more water than it takes in. Signs include thirst, dark urine, "
            "headaches, tiredness and dizziness; sip water regularly, especially in heat or during exercise."},
    {"term": "probiotics", "aka": ["probiotic"], "no_plural": True,
     "def": "Probiotics are live, helpful bacteria and yeasts that support the balance of microbes in your gut. They're "
            "found in yogurt, kefir, sauerkraut, kimchi and kombucha, and in supplements."},
    {"term": "antioxidants", "aka": ["antioxidant"], "no_plural": True,
     "def": "Antioxidants are substances that protect your cells from damage by unstable molecules called free "
            "radicals. Berries, dark chocolate, green tea, nuts and colorful vegetables are rich in them."},
    {"term": "superfood", "aka": ["superfoods"],
     "def": "Superfood is a marketing term for foods packed with nutrients, like blueberries, kale, salmon, quinoa, "
            "chia seeds and nuts. They're great choices, but no single food beats an overall varied, balanced diet."},
    {"term": "gluten",
     "def": "Gluten is a protein found in wheat, barley and rye that gives bread its stretchy, chewy texture. People "
            "with celiac disease or gluten sensitivity need to avoid it, choosing foods like rice, corn, quinoa and "
            "certified gluten-free oats."},
    {"term": "celiac disease", "aka": ["coeliac disease", "celiac"],
     "def": "Celiac disease is an autoimmune condition where eating gluten, the protein in wheat, barley and rye, "
            "damages the lining of the small intestine. The only treatment is a strict gluten-free diet."},
    {"term": "lactose intolerance", "aka": ["lactose intolerant"],
     "def": "Lactose intolerance is when your body doesn't make enough lactase, the enzyme that digests the sugar in "
            "milk, so dairy causes bloating, gas or stomach pain. Lactose-free milk, hard cheeses and yogurt are often "
            "easier to handle."},
    # mental health
    {"term": "mental health",
     "def": "Mental health is your emotional, psychological and social well-being: how you think, feel and cope with "
            "stress, relationships and choices. Sleep, exercise, time with people you trust and talking to a "
            "professional when you're struggling all help protect it."},
    {"term": "stress",
     "def": "Stress is your body's reaction to pressure or a challenge, releasing hormones like cortisol and "
            "adrenaline that raise your heart rate and put you on alert. A little can help you focus, but long-term "
            "stress affects sleep, mood and health; exercise, breathing exercises and breaks help."},
    {"term": "anxiety",
     "def": "Anxiety is a feeling of worry, nervousness or unease about what might happen, often with a racing heart, "
            "tense muscles or trouble sleeping. Everyone feels it sometimes, but if it's frequent and hard to control, "
            "a doctor or therapist can help."},
    {"term": "depression",
     "sense": ["mental", "health", "sad", "sadness", "feeling", "feel", "mood", "therapy", "therapist", "doctor",
               "symptoms", "anxiety", "lonely"],
     "def": "Depression is a common mental health condition that causes persistent sadness, loss of interest in things "
            "you usually enjoy, low energy and changes in sleep or appetite for weeks at a time. It's treatable with "
            "therapy, medication or both, so talking to a doctor is a good first step."},
    {"term": "burnout",
     "def": "Burnout is physical and emotional exhaustion from long-term stress, often at work. Signs include feeling "
            "drained, cynical and less effective; real rest, firmer boundaries and talking to your manager or a "
            "professional help you recover."},
    {"term": "mindfulness",
     "def": "Mindfulness is paying full attention to the present moment, your breath, body and surroundings, without "
            "judging it. Even five minutes a day of noticing your breathing can lower stress and improve focus."},
    {"term": "meditation",
     "def": "Meditation is a practice of training your attention, often by sitting quietly and focusing on your breath, "
            "a word or a sound, and gently bringing your mind back when it wanders. Ten minutes a day can reduce "
            "stress and improve sleep and focus."},
    {"term": "self care", "aka": ["self-care", "selfcare"],
     "def": "Self-care means looking after your own physical and mental health: getting enough sleep, eating well, "
            "moving your body, setting boundaries and making time for things that recharge you, like a walk or a "
            "favorite hobby."},
    {"term": "therapy", "sense": ["mental", "health", "therapist", "counseling", "counselor", "anxiety",
                                  "depression", "stress", "talk", "talking", "feelings"],
     "def": "Therapy, or counseling, is talking regularly with a trained professional about your thoughts, feelings and "
            "problems to understand them and find better ways to cope. It helps with stress, anxiety, depression, "
            "grief and relationships."},
    {"term": "cognitive behavioral therapy", "aka": ["cbt", "cognitive behavioural therapy"],
     "def": "Cognitive behavioral therapy (CBT) is a practical, short-term talk therapy that helps you spot unhelpful "
            "thought patterns and change how you respond to them. It's one of the most effective treatments for "
            "anxiety and depression."},
    {"term": "endorphins", "aka": ["endorphin"], "no_plural": True,
     "def": "Endorphins are chemicals your brain releases that relieve pain and lift your mood. Exercise, laughing and "
            "even spicy food can trigger them, which is where the runner's high comes from."},
    {"term": "serotonin",
     "def": "Serotonin is a brain chemical that helps regulate mood, sleep and appetite. Sunlight, exercise and regular "
            "sleep support healthy levels."},
    {"term": "dopamine",
     "def": "Dopamine is a brain chemical involved in pleasure, motivation and reward. It surges when you achieve "
            "something or expect a reward, which is part of why phone notifications feel so compelling."},
    {"term": "cortisol",
     "def": "Cortisol is the body's main stress hormone, made by the adrenal glands. It gives you energy and focus in "
            "short bursts, but staying high for long periods can disturb sleep, raise blood pressure and weaken "
            "immunity."},
    {"term": "adrenaline", "aka": ["epinephrine"],
     "def": "Adrenaline is a hormone your body releases when you're scared, excited or stressed. It makes your heart "
            "pound, sends blood to your muscles and sharpens your senses, the fight-or-flight response."},
    # sleep
    {"term": "rem sleep", "aka": ["rem", "rapid eye movement sleep", "rapid eye movement"],
     "def": "REM (rapid eye movement) sleep is the stage of sleep when your eyes dart around and most vivid dreaming "
            "happens. Your brain is very active, helping with memory and mood, and you go through it four or five "
            "times a night, about every 90 minutes."},
    {"term": "deep sleep", "aka": ["slow wave sleep", "non rem sleep", "nrem sleep"],
     "def": "Deep sleep, or slow-wave sleep, is the most restful stage of sleep, when your breathing and heart rate "
            "slow down and your body repairs muscles, strengthens the immune system and stores memories. It mostly "
            "happens in the first half of the night."},
    {"term": "circadian rhythm", "aka": ["body clock", "internal clock", "circadian rhythms"],
     "def": "Your circadian rhythm is your body's internal 24-hour clock, which tells you when to feel sleepy and when "
            "to feel alert. Light is its main signal, so morning sunlight and a dim, screen-free evening help keep "
            "it on track."},
    {"term": "melatonin",
     "def": "Melatonin is the hormone your brain releases in the evening as it gets dark, signaling that it's time to "
            "sleep. Bright screens at night can delay it, and low-dose supplements can help with jet lag."},
    {"term": "insomnia",
     "def": "Insomnia is having trouble falling asleep or staying asleep, or waking too early, at least a few nights a "
            "week. A regular sleep schedule, less caffeine and screens before bed and a cool, dark bedroom help; if "
            "it lasts months, a type of therapy called CBT-I works well."},
    {"term": "sleep apnea", "aka": ["sleep apnoea", "apnea"],
     "def": "Sleep apnea is a disorder where breathing repeatedly stops and starts during sleep, often with loud "
            "snoring and gasping. It leaves people exhausted during the day, and a doctor can diagnose it with a "
            "sleep study; a CPAP machine is a common treatment."},
    {"term": "power nap",
     "def": "A power nap is a short nap of about 10 to 20 minutes, ideally in the early afternoon. It boosts alertness "
            "and mood without letting you fall into deep sleep, so you wake up refreshed instead of groggy."},
    {"term": "jet lag", "aka": ["jetlag"],
     "def": "Jet lag is the tiredness and fogginess you feel after flying across several time zones, because your body "
            "clock is still set to home. Getting daylight at your destination's morning and sleeping on local time "
            "helps you adjust, usually about a day per time zone."},
    {"term": "sleep hygiene",
     "def": "Sleep hygiene means the habits that help you sleep well: a regular bedtime and wake time, a cool, dark, "
            "quiet bedroom, no caffeine late in the day, and screens off for the last hour before bed."},

    {"term": "restless legs syndrome", "aka": ["restless leg syndrome", "rls", "restless legs"],
     "def": "Restless legs syndrome is a condition that causes an uncomfortable, crawling urge to move your legs, "
            "usually in the evening or when lying down, which can make it hard to fall asleep. Regular exercise, "
            "cutting caffeine and alcohol, stretching or a warm bath before bed help, and a doctor can check for "
            "low iron, a common cause."},
    {"term": "sleep cycle", "aka": ["sleep cycles", "stages of sleep", "sleep stages"], "no_plural": True,
     "def": "A sleep cycle is one round of the stages of sleep, light sleep, deep sleep and REM sleep, lasting about 90 "
            "minutes. Most adults go through four to six cycles a night, and waking at the end of one helps you "
            "feel less groggy."},
    {"term": "sleep paralysis",
     "def": "Sleep paralysis is briefly being unable to move or speak while falling asleep or waking up, sometimes with "
            "vivid, scary sensations. It happens when your brain wakes before REM sleep's natural muscle freeze wears "
            "off, and it passes in seconds to a couple of minutes."},
    {"term": "white noise", "aka": ["white noise machine", "sound machine", "pink noise", "brown noise"],
     "def": "White noise is a steady hiss that contains all sound frequencies evenly, like a fan or TV static. It masks "
            "sudden sounds such as traffic or snoring so they're less likely to wake you; pink and brown noise are "
            "deeper, softer versions."},
    {"term": "weighted blanket",
     "def": "A weighted blanket is a heavy blanket filled with glass beads or pellets, usually about 10% of your body "
            "weight. The gentle, even pressure feels like a hug and helps some people relax and sleep better."},
    {"term": "sleep debt",
     "def": "Sleep debt is the gap between the sleep you need and the sleep you actually get, which adds up over days. "
            "An hour short each night for a week is like missing a whole night, and it's repaid best with earlier "
            "bedtimes rather than long lie-ins."},
    {"term": "chronotype", "aka": ["night owl", "early bird", "morning person", "night person"],
     "def": "A chronotype is your body's natural timing for sleep and alertness: early birds feel best in the morning, "
            "night owls in the evening. It's partly genetic, and it shifts later in the teenage years."},
    {"term": "narcolepsy",
     "def": "Narcolepsy is a long-term sleep disorder where the brain can't regulate sleep and wakefulness properly, "
            "causing overwhelming daytime sleepiness and sudden sleep attacks. Doctors treat it with medication and "
            "planned naps."},
    {"term": "sleepwalking", "aka": ["sleep walking", "somnambulism"],
     "def": "Sleepwalking is getting up and walking or doing other activities while still deeply asleep, usually early "
            "in the night. It's common in children; gently guide a sleepwalker back to bed rather than startling "
            "them."},
    {"term": "lucid dreaming", "aka": ["lucid dream", "lucid dreams"], "no_plural": True,
     "def": "Lucid dreaming is being aware that you're dreaming while it's happening, and sometimes being able to "
            "steer the dream. Keeping a dream journal and doing reality checks during the day make it more likely."},
    {"term": "migraine", "aka": ["migraines"],
     "def": "A migraine is an intense, throbbing headache, often on one side, that can last hours to days, frequently "
            "with nausea and sensitivity to light and sound. Some people see an aura, like flashing lights, "
            "beforehand; triggers include stress, poor sleep and skipped meals."},
    {"term": "inflammation",
     "def": "Inflammation is the body's response to injury or infection: redness, heat, swelling and pain as the "
            "immune system rushes blood and cells to the area to heal it. Long-lasting inflammation, though, is "
            "linked to diseases like heart disease."},
    {"term": "antibodies", "aka": ["antibody"], "no_plural": True,
     "def": "Antibodies are Y-shaped proteins made by your immune system that latch onto specific germs and mark them "
            "for destruction. Vaccines teach your body to make them before you ever get sick."},
    {"term": "telehealth", "aka": ["telemedicine", "virtual doctor visit", "virtual visit"],
     "def": "Telehealth means seeing a doctor or therapist remotely, by video call, phone or app, instead of in person. "
            "It's handy for minor illnesses, prescriptions, mental health sessions and follow-ups."},
    {"term": "urgent care", "aka": ["urgent care center", "walk in clinic"],
     "def": "Urgent care is a walk-in clinic for illnesses and injuries that need prompt care but aren't emergencies, "
            "like sprains, minor cuts, flu or ear infections. It's usually faster and cheaper than the ER; go to the "
            "ER for chest pain, stroke signs or severe injuries."},
    {"term": "physical therapy", "aka": ["physiotherapy", "physio", "physical therapist"],
     "def": "Physical therapy (physiotherapy) helps you recover strength, movement and function after an injury, "
            "surgery or illness, through targeted exercises, stretching and hands-on treatment from a trained "
            "therapist."},
    {"term": "acupuncture",
     "def": "Acupuncture is a traditional Chinese practice where very thin needles are placed at specific points on the "
            "body. Many people use it for pain, like back pain and headaches."},
    {"term": "aromatherapy", "aka": ["essential oils", "essential oil"],
     "def": "Aromatherapy uses scented plant oils, called essential oils, like lavender, peppermint and eucalyptus, to "
            "promote relaxation and well-being, usually through a diffuser or diluted in massage oil. Never swallow "
            "them, and keep them away from pets."},
    {"term": "spf", "aka": ["sun protection factor", "sunscreen"],
     "def": "SPF (sun protection factor) shows how well a sunscreen blocks UVB rays, which cause sunburn. SPF 30 blocks "
            "about 97% and SPF 50 about 98%; choose broad-spectrum, apply generously and reapply every two hours."},
    {"term": "heat stroke", "aka": ["heatstroke", "heat exhaustion"],
     "def": "Heat stroke is a dangerous rise in body temperature, above about 40 °C (104 °F), when the body can't cool "
            "itself in extreme heat. Confusion, hot dry skin and fainting are signs; call emergency services and cool "
            "the person with water and shade. Heat exhaustion is the milder warning stage."},
    {"term": "hypothermia",
     "def": "Hypothermia is when your body temperature drops below about 35 °C (95 °F) from cold exposure. Shivering, "
            "confusion and slurred speech are signs; get the person somewhere warm, remove wet clothes and call for "
            "help."},
    {"term": "concussion",
     "def": "A concussion is a mild brain injury from a blow or jolt to the head, common in sports and falls. Symptoms "
            "include headache, dizziness, confusion and nausea; rest and a doctor's check before returning to sport "
            "are essential."},
    {"term": "sprain",
     "def": "A sprain is a stretched or torn ligament, the tissue connecting bones at a joint, often in the ankle or "
            "wrist. Rest, ice, compression and elevation (RICE) help in the first couple of days."},
    {"term": "shin splints",
     "def": "Shin splints are pain along the inner edge of the shinbone, common in runners who increase mileage too "
            "fast. Rest, ice, supportive shoes and building up gradually help them heal."},
    {"term": "posture",
     "def": "Posture is how you hold your body when sitting, standing and moving. Good posture keeps your ears over "
            "your shoulders and your shoulders over your hips, which eases strain on your back and neck."},
    {"term": "ergonomics", "aka": ["ergonomic"],
     "def": "Ergonomics is designing workspaces and tools to fit the body and prevent strain. At a desk, that means a "
            "screen at eye level, elbows at about 90 degrees, feet flat on the floor and regular breaks to move."},
    {"term": "sedentary lifestyle", "aka": ["sedentary"],
     "def": "A sedentary lifestyle means spending most of the day sitting or lying down with little physical activity. "
            "It raises the risk of heart disease, diabetes and back pain; breaking up sitting with a few minutes of "
            "movement every hour helps."},
    {"term": "blood sugar", "aka": ["blood glucose", "glucose"],
     "def": "Blood sugar (glucose) is the main sugar in your blood and your body's key fuel. Insulin keeps it in a "
            "healthy range; meals with fiber, protein and healthy fat keep it steadier than sugary snacks."},
    {"term": "insulin",
     "def": "Insulin is a hormone made by the pancreas that lets your cells take in sugar from the blood for energy. "
            "People with type 1 diabetes don't make it, so they take insulin by injection or pump."},
    {"term": "hypertension", "aka": ["high blood pressure"],
     "def": "Hypertension, or high blood pressure, means blood pushes too hard against artery walls, consistently "
            "around 130/80 or above. It often has no symptoms but raises the risk of heart attack and stroke; less "
            "salt, exercise and medicine help."},
]
