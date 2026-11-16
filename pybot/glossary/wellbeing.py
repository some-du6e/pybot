"""Wellbeing concepts: mental health practices and conditions, relaxation techniques, nutrition
ideas and training concepts people hear about and ask to have explained."""

TERMS = [
    # mind and mental health
    {"term": "breathwork", "aka": ["breathing exercises", "breathing exercise", "breathing techniques"],
     "def": "Breathwork means breathing exercises done on purpose to calm the body or boost energy. Slow breathing "
            "with a longer exhale, like in for 4 and out for 6, switches on the body's relaxation response within "
            "a few minutes."},
    {"term": "box breathing", "aka": ["square breathing", "4 4 4 4 breathing"],
     "def": "Box breathing is a calming technique: breathe in for 4 seconds, hold for 4, breathe out for 4 and hold for "
            "4, then repeat for a few minutes. Navy SEALs use it to stay calm under pressure."},
    {"term": "progressive muscle relaxation", "aka": ["pmr", "progressive relaxation"],
     "def": "Progressive muscle relaxation is a technique where you tense one muscle group for about 5 seconds, then "
            "release it and notice the relaxation, working from your toes up to your face. It eases stress and helps "
            "with sleep."},
    {"term": "gratitude journaling", "aka": ["gratitude journal", "gratitude practice"],
     "def": "Gratitude journaling is writing down a few specific things you're thankful for, often three each evening. "
            "Studies link it to better mood and sleep, and specific details (\"my friend called to check on me\") "
            "work better than general ones."},
    {"term": "journaling", "aka": ["journal writing"],
     "def": "Journaling is regularly writing down your thoughts, feelings and experiences. It helps you process "
            "emotions, reduce stress and notice patterns; even five minutes or a single page each morning or night "
            "is enough."},
    {"term": "positive psychology",
     "def": "Positive psychology is the scientific study of what makes life fulfilling, like strengths, gratitude, "
            "optimism, meaning and good relationships, rather than only treating problems. Martin Seligman helped "
            "found it in the late 1990s."},
    {"term": "resilience", "aka": ["emotional resilience", "mental resilience"],
     "def": "Resilience is the ability to cope with and bounce back from stress, setbacks and hard times. Strong "
            "relationships, sleep, exercise, realistic optimism and seeing problems as solvable all build it."},
    {"term": "stress management",
     "def": "Stress management means the habits and techniques that keep stress under control: regular exercise, good "
            "sleep, breathing exercises, breaking big tasks into small steps, saying no, and talking things through "
            "with someone."},
    {"term": "emotional wellbeing", "aka": ["emotional well being", "emotional wellness", "emotional health"],
     "def": "Emotional wellbeing is being able to understand, express and manage your feelings, cope with stress and "
            "enjoy life. Connection with others, rest, movement and asking for help when needed protect it."},
    {"term": "wellness", "aka": ["wellbeing", "well being"],
     "def": "Wellness is actively looking after your whole health, physical, mental, emotional and social, through "
            "habits like moving daily, eating well, sleeping enough, managing stress and spending time with people "
            "you care about."},
    {"term": "holistic health", "aka": ["holistic medicine", "holistic approach"],
     "def": "Holistic health looks at the whole person, body, mind, emotions and lifestyle, rather than just one "
            "symptom, combining things like nutrition, exercise, sleep, stress care and relationships."},
    {"term": "forest bathing", "aka": ["shinrin yoku"],
     "def": "Forest bathing (shinrin-yoku) is a Japanese practice of slowly and mindfully spending time among trees, "
            "taking in the sights, sounds and smells. Even 20 minutes in nature can lower stress hormones."},
    {"term": "body positivity", "aka": ["body image", "body neutrality"],
     "def": "Body positivity is the movement encouraging people to accept and appreciate their bodies at any size, "
            "shape or ability. Body neutrality is a related idea: respecting your body for what it does rather than "
            "focusing on how it looks."},
    {"term": "mindful eating",
     "def": "Mindful eating is paying full attention while you eat: slowing down, noticing flavors and textures, and "
            "listening to hunger and fullness cues, without screens. It helps you enjoy food more and avoid "
            "overeating."},
    {"term": "intuitive eating",
     "def": "Intuitive eating is an approach of eating based on your body's hunger and fullness signals rather than "
            "strict diet rules, letting all foods fit while paying attention to how they make you feel."},
    {"term": "seasonal affective disorder", "aka": ["sad", "winter blues", "seasonal depression"],
     "sense": ["winter", "season", "seasonal", "dark", "light", "depression", "mood", "sunlight", "months", "therapy",
               "lamp", "disorder"],
     "def": "Seasonal affective disorder (SAD) is depression that comes and goes with the seasons, usually in the dark "
            "months of fall and winter, with low energy, oversleeping and low mood. Morning light, a 10,000-lux light "
            "therapy lamp, exercise and talking to a doctor help."},
    {"term": "panic attack", "aka": ["panic attacks"],
     "def": "A panic attack is a sudden rush of intense fear with physical symptoms like a pounding heart, shortness of "
            "breath, shaking and dizziness, peaking within about 10 minutes. Slow breathing and grounding (naming "
            "things you can see and hear) help it pass."},
    {"term": "adhd", "aka": ["attention deficit hyperactivity disorder", "attention deficit disorder"],
     "def": "ADHD (attention-deficit/hyperactivity disorder) is a brain-based condition that affects attention, "
            "impulse control and activity levels, in children and adults. Structure, routines, therapy and sometimes "
            "medication help."},
    {"term": "dyslexia",
     "def": "Dyslexia is a common learning difference that makes reading, spelling and decoding words harder, despite "
            "normal intelligence. Structured phonics teaching, audiobooks and extra time on tests help a lot."},
    {"term": "autism", "aka": ["autism spectrum disorder", "asd", "autistic"],
     "def": "Autism is a lifelong developmental difference that affects how people communicate, interact and "
            "experience the world, often with focused interests and sensory sensitivities. It's a spectrum, so needs "
            "and strengths vary widely."},
    {"term": "introvert", "aka": ["introversion", "introverted"],
     "def": "An introvert is someone who recharges by spending time alone and can feel drained by lots of social "
            "activity. Introverts often prefer deep one-on-one conversations; it's about energy, not shyness."},
    {"term": "extrovert", "aka": ["extroversion", "extroverted", "extravert"],
     "def": "An extrovert is someone who gets energy from being around other people and enjoys lively social "
            "settings. Many people are ambiverts, somewhere in the middle."},
    {"term": "love bombing",
     "def": "Love bombing is overwhelming someone with affection, gifts and attention very early in a relationship to "
            "gain control, often followed by criticism or withdrawal. Healthy relationships build trust gradually."},
    {"term": "gaslighting",
     "def": "Gaslighting is a form of manipulation where someone makes you doubt your own memory or perception, like "
            "insisting things you clearly remember never happened. Writing things down and talking to people you "
            "trust help."},
    {"term": "boundaries", "aka": ["setting boundaries", "personal boundaries", "healthy boundaries"],
     "no_plural": True,
     "def": "Personal boundaries are limits you set about what you're comfortable with, like how much time you give, "
            "how others speak to you or when you're available for work messages. Stating them calmly and clearly is "
            "a form of self-respect."},
    # nutrition concepts
    {"term": "macros", "aka": ["macronutrients", "macronutrient", "counting macros"], "no_plural": True,
     "def": "Macros (macronutrients) are the three nutrients you need in large amounts: protein (4 calories per gram), "
            "carbohydrates (4) and fat (9). Counting macros means tracking grams of each to meet goals like building "
            "muscle."},
    {"term": "micronutrients", "aka": ["micronutrient"],
     "def": "Micronutrients are the vitamins and minerals your body needs in small amounts, like vitamin C, iron, "
            "calcium and zinc. A varied diet with plenty of fruits and vegetables covers most of them."},
    {"term": "calorie deficit", "aka": ["caloric deficit"],
     "def": "A calorie deficit means eating fewer calories than your body burns, which makes it use stored fat for "
            "energy. A deficit of about 500 calories a day leads to losing roughly half a kilo (a pound) a week."},
    {"term": "bmr", "aka": ["basal metabolic rate", "resting metabolic rate", "rmr"],
     "def": "Your BMR (basal metabolic rate) is the number of calories your body burns at complete rest just to keep "
            "you alive, breathing, pumping blood and repairing cells. It makes up about 60 to 70% of the calories you "
            "burn each day."},
    {"term": "tdee", "aka": ["total daily energy expenditure"],
     "def": "TDEE (total daily energy expenditure) is the total calories you burn in a day: your resting metabolism "
            "plus digestion plus all movement and exercise. Eating at your TDEE keeps your weight steady."},
    {"term": "gut health", "aka": ["gut microbiome", "microbiome", "gut bacteria"],
     "def": "Gut health means a balanced community of trillions of microbes in your digestive system (the microbiome), "
            "which affects digestion, immunity and even mood. Fiber-rich plants, fermented foods like yogurt and "
            "kimchi, and variety feed the good bacteria."},
    {"term": "clean eating",
     "def": "Clean eating is a loose term for eating mostly whole, minimally processed foods, like vegetables, fruit, "
            "whole grains, lean proteins and healthy fats, and cutting back on added sugar and ultra-processed "
            "snacks."},
    {"term": "whole foods", "aka": ["whole food", "unprocessed food", "unprocessed foods"], "no_plural": True,
     "def": "Whole foods are foods in or close to their natural state, like fresh fruit and vegetables, beans, nuts, "
            "eggs, whole grains and plain meat or fish, without much processing or added ingredients."},
    {"term": "portion control", "aka": ["portion size", "portion sizes", "serving size"],
     "def": "Portion control means eating sensible amounts. Handy guides: a palm-sized portion of protein, a fist of "
            "carbs, a thumb of fat and half your plate vegetables; smaller plates help too."},
    {"term": "nutrition label", "aka": ["nutrition facts", "food label", "nutrition facts label"],
     "def": "A nutrition label shows what's in a packaged food per serving: calories, fat, carbs, sugar, protein, "
            "sodium and key vitamins. Check the serving size first, and aim low on added sugar and sodium."},
    {"term": "food safety",
     "def": "Food safety means handling food in ways that prevent illness: wash your hands, keep raw meat separate, "
            "cook to safe temperatures (chicken to 74 °C / 165 °F), and refrigerate leftovers within two hours."},
    {"term": "cross contamination", "aka": ["cross-contamination"],
     "def": "Cross-contamination is when germs or allergens spread from one food or surface to another, like using "
            "the same cutting board for raw chicken and salad. Use separate boards and wash hands and tools in "
            "between."},
    {"term": "food waste",
     "def": "Food waste is edible food thrown away, about a third of all food produced worldwide. Planning meals, "
            "storing food properly, using leftovers and freezing extras cut it down and save money."},
    {"term": "expiration date", "aka": ["best before date", "best by date", "use by date", "sell by date",
                                        "best before", "use by"],
     "def": "Food date labels mean different things: \"use by\" is about safety, so don't eat it after that date; "
            "\"best before\" or \"best by\" is about quality, so it's often fine for a while after; \"sell by\" is "
            "for the store."},
    # training concepts
    {"term": "plyometrics", "aka": ["plyometric", "plyometric exercises", "plyo", "jump training"],
     "def": "Plyometrics are explosive jumping exercises, like box jumps, jump squats, skater hops and bounding, that "
            "build power and speed by stretching muscles and then contracting them quickly. Start low and land "
            "softly."},
    {"term": "isometric exercise", "aka": ["isometric exercises", "isometrics", "isometric"],
     "def": "An isometric exercise works a muscle by holding a position without moving, like a plank, wall sit or "
            "glute bridge hold. It builds strength and stability and is gentle on the joints."},
    {"term": "suspension training", "aka": ["trx", "trx training"],
     "def": "Suspension training uses adjustable straps anchored overhead, like TRX, so you work against your own body "
            "weight; changing your angle makes moves like rows, push-ups and lunges easier or harder."},
    {"term": "kickboxing", "aka": ["cardio kickboxing", "muay thai"],
     "def": "Kickboxing is a combat sport and workout combining punches and kicks, often done on pads or a bag in "
            "class. Cardio kickboxing is a non-contact fitness version that's great for stamina and stress relief."},
    {"term": "boxing", "sense": ["sport", "workout", "exercise", "gym", "class", "fitness", "punch", "punches",
                                 "gloves", "ring", "boxer", "train", "training", "fight"],
     "def": "Boxing is a combat sport where two fighters wearing padded gloves throw punches in a ring, scored over "
            "timed rounds. As a workout, bag and pad work builds cardio, coordination and upper-body strength."},
    {"term": "water aerobics", "aka": ["aqua aerobics", "aqua fitness", "aquafit"],
     "def": "Water aerobics is a low-impact group workout done in waist- to chest-deep water, with the water adding "
            "resistance while supporting your joints, which makes it ideal for older adults, pregnancy and injuries."},
    {"term": "rebounding", "aka": ["mini trampoline workout", "trampoline fitness"],
     "def": "Rebounding is exercising on a mini trampoline, bouncing, jogging and jumping in place. It's fun cardio "
            "that's easier on the joints than running."},
    {"term": "overtraining", "aka": ["overtraining syndrome"],
     "def": "Overtraining is doing more exercise than your body can recover from, leading to fatigue, worse "
            "performance, poor sleep, irritability and injuries. Rest days, sleep and lighter weeks fix it."},
    {"term": "periodization",
     "def": "Periodization is planning training in phases, varying intensity and volume over weeks or months, like "
            "building a base, then strength, then peaking for a race, so you keep improving without burning out."},
    {"term": "body composition", "aka": ["body fat percentage", "body fat"],
     "def": "Body composition is the proportion of fat, muscle, bone and water in your body. Body fat percentage is "
            "more useful than weight alone: two people can weigh the same but look and perform very differently."},
    {"term": "lean muscle", "aka": ["lean muscle mass", "muscle mass"],
     "def": "Lean muscle mass is the weight of your muscles, without fat. Strength training and enough protein build "
            "it, and more muscle raises the calories you burn at rest."},
    {"term": "bulking", "aka": ["bulking and cutting", "cutting", "bulk"],
     "sense": ["muscle", "muscles", "gym", "weight", "calories", "lifting", "diet", "phase", "eat", "eating",
               "fitness", "cut", "bodybuilding", "gain"],
     "def": "Bulking means eating more calories than you burn while strength training to build muscle; cutting is the "
            "following phase of eating a little less to lose fat while keeping that muscle."},
    {"term": "gym etiquette",
     "def": "Gym etiquette is the unwritten rules of the gym: wipe down equipment after use, re-rack your weights, "
            "don't hog machines between sets, give people space and keep phone calls out of the weight room."},
    {"term": "mind body exercise", "aka": ["mind-body exercise", "mind body practices"],
     "def": "Mind-body exercise combines movement with focused breathing and attention, like yoga, tai chi, qigong and "
            "Pilates. It builds strength and flexibility while lowering stress."},
    {"term": "qigong", "aka": ["chi kung"],
     "def": "Qigong is a Chinese practice of slow, flowing movements, breathing and meditation, closely related to tai "
            "chi, done to improve balance, relaxation and energy."},

    {"term": "abs", "aka": ["abdominal muscles", "abdominals", "six pack", "six pack abs"], "no_plural": True,
     "def": "Abs are your abdominal muscles: the rectus abdominis at the front (the \"six-pack\"), the obliques at "
            "the sides and the deep transverse abdominis that wraps around like a belt. They stabilize your spine; "
            "planks, dead bugs and hanging knee raises train them, but a visible six-pack mostly depends on body "
            "fat."},
]
