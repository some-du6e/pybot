"""Health and sleep: relaxation, therapy, vitamins, remedies, first aid and sleep aids."""

_OLDER = ["older", "senior*", "aging", "ageing", "elderly", "getting old*", "over 50", "over 60", "over 65",
          "retire*", "age"]

LISTS = [
    {"id": "health.relaxation",
     "any": ["relaxation*", "relaxing activit*", "ways to relax", "stress relie*", "stress reduc*", "self care",
             "activities to relax", "relax", "unwind", "destress", "de stress", "calm down", "calming activit*",
             "ways to cope", "coping", "manage stress", "reduce stress"],
     "not": ["music", "song*", "playlist*", "vacation*", "trip*", "destination*", "retreat*", "spa*", "dog*",
             "cat*", "pet*"],
     "answers": ["Good ways to relax include slow breathing (in for 4 counts, out for 6), a short walk outside, "
                 "yoga or gentle stretching, a warm bath, journaling, calm music, reading, and guided "
                 "meditation apps like Headspace or Calm. Even ten minutes of one of these each day helps "
                 "lower stress."]},
    {"id": "health.therapy",
     "any": ["therap*", "counseling", "counselling", "talk therapy"],
     "not": ["physical therap*", "physiotherap*", "speech therap*", "occupational therap*", "music therap*",
             "art therap*", "dog*", "pet*", "massage*"],
     "answers": ["Common therapy options are cognitive behavioral therapy (CBT, very effective for stress and "
                 "anxiety), talk therapy or counseling, mindfulness-based therapy, group therapy and online "
                 "therapy through services like BetterHelp or Talkspace. Your doctor can refer you, and many "
                 "employers offer free sessions through an employee assistance program."]},
    {"id": "health.mental_health_resources",
     "any": ["mental health resource*", "mental health support", "mental health app*", "mental health service*",
             "resource*", "support", "help line*", "helpline*", "hotline*"],
     "also": [["mental health", "depress*", "anxiety", "anxious", "stress*", "overwhelmed", "lonely",
               "suicid*", "struggling"]],
     "answers": ["Good mental health resources are your doctor, a licensed therapist (Psychology Today has a "
                 "searchable directory), the 988 Suicide and Crisis Lifeline in the US (call or text 988), "
                 "Crisis Text Line (text HOME to 741741), NAMI's helpline, and apps like Headspace or Calm "
                 "for daily support. Outside the US, your doctor can point you to local services."]},
    {"id": "health.vitamins_older",
     "any": ["vitamin*", "supplement*", "multivitamin*"],
     "also": [_OLDER],
     "not": ["dog*", "cat*", "pet*"],
     "answers": ["Supplements often recommended for older adults are vitamin D (bones and immunity), calcium, "
                 "vitamin B12 (absorption drops with age), omega-3 fish oil for heart health, and magnesium. "
                 "Ask your doctor for a quick blood test first, since needs vary and some supplements interact "
                 "with medicines."]},
    {"id": "health.vitamins",
     "any": ["vitamin*", "essential vitamin*", "types of vitamin*", "multivitamin*"],
     "not": _OLDER + ["vitamin c", "vitamin d", "dog*", "cat*", "pet*", "workout*", "gym", "muscle*"],
     "answers": ["The essential vitamins are A (eyes and skin), the B vitamins (energy, nerves and blood), C "
                 "(immunity and healing), D (bones, made in sunlight), E (protects cells) and K (blood "
                 "clotting). Most people get enough from a varied diet, though vitamin D often runs low in "
                 "winter."]},
    {"id": "health.vitamin_d",
     "any": ["vitamin d"],
     "also": [["food*", "source*", "rich", "eat", "get"]],
     "answers": ["Good sources of vitamin D are sunlight on your skin, oily fish like salmon, sardines and "
                 "mackerel, egg yolks, cod liver oil, and fortified milk, cereals and orange juice. In winter "
                 "many people need a supplement, since there isn't enough sun."]},
    {"id": "health.minerals",
     "any": ["mineral*"],
     "also": [["body", "diet", "health*", "need", "essential", "nutrition*"]],
     "not": ["rock*", "water", "earth"],
     "answers": ["Essential minerals include calcium (bones and teeth), iron (carries oxygen in blood), "
                 "potassium (heart and muscles), magnesium (nerves and sleep), zinc (immunity and healing), "
                 "sodium, and iodine (thyroid). A varied diet with dairy, leafy greens, beans, nuts and meat or "
                 "fish covers most of them."]},
    {"id": "health.healthy_habits",
     "any": ["healthy habit*", "good habit*", "healthy lifestyle*", "healthy routine*", "habits"],
     "not": ["bad habit*", "money", "study*", "spending", "sleep*"],
     "answers": ["Healthy habits worth building are getting 7 to 9 hours of sleep, drinking water through the "
                 "day, eating vegetables at most meals, moving for at least 30 minutes a day, limiting alcohol "
                 "and sugary drinks, taking breaks from screens and getting regular checkups."]},
    {"id": "health.cold_remedies",
     "any": ["remed*", "treatment*", "cure*", "home remed*", "things that help"],
     "also": [["cold", "colds", "flu", "cough*", "sore throat", "runny nose", "congestion", "stuffy"]],
     "not": ["weather", "cold feet", "cold water"],
     "answers": ["Helpful cold remedies are rest, plenty of fluids, warm drinks with honey and lemon, salt-water "
                 "gargles for a sore throat, steam or a humidifier for congestion, and over-the-counter pain "
                 "relievers like acetaminophen or ibuprofen. Honey eases coughs, but never give it to babies "
                 "under one."]},
    {"id": "health.headache_remedies",
     "any": ["remed*", "treatment*", "cure*", "things that help", "relief"],
     "also": [["headache*", "migraine*"]],
     "answers": ["Things that help a headache are drinking a big glass of water, resting in a dark, quiet "
                 "room, a cold pack on your forehead or a warm one on your neck, caffeine in small amounts, "
                 "and over-the-counter pain relievers like ibuprofen or acetaminophen. See a doctor for sudden, "
                 "severe or frequent headaches."]},
    {"id": "health.first_aid_kit",
     "any": ["first aid kit*", "first aid supplies", "first aid item*", "first aid essential*",
             "medicine cabinet*"],
     "answers": ["A basic first aid kit should have adhesive bandages in several sizes, sterile gauze pads, "
                 "medical tape, an elastic bandage, antiseptic wipes, tweezers, scissors, disposable gloves, "
                 "pain relievers, antihistamines, hydrocortisone cream, a thermometer and an instant cold "
                 "pack."]},
    {"id": "health.dehydration_signs",
     "any": ["sign*", "symptom*"],
     "also": [["dehydrat*"]],
     "answers": ["Signs of dehydration are thirst, dark yellow urine, peeing less often, a dry mouth, "
                 "tiredness, headache and dizziness. Sip water steadily, and add an electrolyte drink if "
                 "you've been sweating a lot or have been ill."]},
    {"id": "health.stress_signs",
     "any": ["sign*", "symptom*"],
     "also": [["stress*", "burnout", "burn out", "burned out", "overwork*"]],
     "answers": ["Common signs of stress or burnout are trouble sleeping, constant tiredness, headaches, "
                 "irritability, trouble concentrating, changes in appetite, getting sick more often and "
                 "losing interest in things you enjoy. Talking to someone and building in real breaks are good "
                 "first steps."]},
    {"id": "health.meditation_types",
     "any": ["meditation*", "meditate", "mindfulness"],
     "not": ["benefit*", "app*", "music", "pose*"],
     "answers": ["Popular types of meditation are mindfulness (noticing your breath and thoughts), guided "
                 "meditation (following a recording), body scan, loving-kindness, mantra meditation, and "
                 "walking meditation. A 5 to 10 minute guided session on an app like Headspace or Insight "
                 "Timer is the easiest start."]},
    {"id": "health.meditation_apps",
     "any": ["app*"],
     "also": [["meditat*", "mindful*", "mental health", "calm", "anxiety", "relax*", "sleep*"]],
     "answers": ["Popular meditation and wellbeing apps are Headspace, Calm, Insight Timer (a huge free "
                 "library), Ten Percent Happier, Balance and Waking Up. Headspace is great for beginners, and "
                 "Calm is especially good for sleep stories."]},
    {"id": "health.breathing",
     "any": ["breathing exercise*", "breathing technique*", "breathing method*", "breathwork"],
     "answers": ["Helpful breathing exercises are box breathing (in 4, hold 4, out 4, hold 4), 4-7-8 breathing "
                 "(in 4, hold 7, out 8), belly breathing with a hand on your stomach, and alternate nostril "
                 "breathing. Long, slow exhales are what calm your nervous system."]},
    {"id": "health.benefits_meditation",
     "any": ["benefit*", "advantage*", "good thing*", "pros"],
     "also": [["meditat*", "mindfulness"]],
     "answers": ["Meditation lowers stress and anxiety, improves focus and memory, helps you sleep better and "
                 "can lower blood pressure. Just 10 minutes a day with an app like Headspace or Insight Timer "
                 "is enough to notice a difference within a few weeks."]},
    {"id": "health.hygiene_habits",
     "any": ["hygiene habit*", "hygiene practice*", "hygiene tip*", "good hygiene", "hygiene"],
     "not": ["sleep hygiene", "dental", "dog*", "cat*", "pet*"],
     "answers": ["Good hygiene habits are washing your hands with soap for 20 seconds, brushing your teeth "
                 "twice a day and flossing, showering regularly, wearing clean clothes, covering coughs and "
                 "sneezes, keeping nails trimmed, and not sharing toothbrushes or towels."]},
    {"id": "health.sleep_aids",
     "any": ["sleep aid*", "sleeping aid*", "sleep remed*", "sleeping pill*", "sleep supplement*", "sleep product*",
             "natural sleep aid*", "sleep gadget*", "sleeping tablet*", "sleep medication*"],
     "answers": ["Common sleep aids include melatonin (best for jet lag and shifted schedules), magnesium, "
                 "chamomile tea, white noise machines, blackout curtains and an eye mask. Antihistamine sleep "
                 "tablets are fine occasionally but can leave you groggy, and for ongoing insomnia, CBT-I "
                 "(therapy for insomnia) works better than pills."]},
    {"id": "health.sleep_positions",
     "any": ["sleep position*", "sleeping position*", "positions to sleep"],
     "answers": ["The main sleep positions are on your back (good for the spine but can worsen snoring), on "
                 "your side (the most common, helps with snoring and reflux) and on your stomach (can strain "
                 "the neck and lower back). Side sleeping with a pillow between the knees suits most people."]},
    {"id": "health.bedtime_drinks",
     "any": ["drink*", "beverage*", "tea", "teas"],
     "also": [["sleep*", "bed", "bedtime", "before bed", "at night", "insomnia"]],
     "answers": ["Good drinks before bed are chamomile tea, warm milk, tart cherry juice (a natural source of "
                 "melatonin), golden milk with turmeric, peppermint or valerian tea and plain water. Avoid "
                 "caffeine after early afternoon and go easy on alcohol, which disrupts deep sleep."]},
    {"id": "health.foods_for_sleep",
     "any": ["food*", "snack*", "things to eat"],
     "also": [["sleep*", "bedtime", "before bed", "insomnia"]],
     "answers": ["Foods that can help you sleep include tart cherries, kiwis, bananas, almonds and walnuts, "
                 "oatmeal, turkey, fatty fish like salmon, and warm milk or chamomile tea. Keep evening snacks "
                 "light and finish big meals two to three hours before bed."]},
    {"id": "health.allergy_symptoms",
     "any": ["sign*", "symptom*"],
     "also": [["allerg*", "hay fever"]],
     "not": ["dog*", "cat*", "pet*", "food allerg*"],
     "answers": ["Common allergy symptoms are sneezing, a runny or stuffy nose, itchy or watery eyes, an itchy "
                 "throat, coughing and skin rashes or hives. Antihistamines like cetirizine or loratadine help "
                 "most seasonal allergies; trouble breathing or swelling of the face needs urgent care."]},
    {"id": "health.heart_healthy",
     "any": ["food*", "things to eat", "diet*"],
     "also": [["heart", "cholesterol", "blood pressure", "cardiovascular"]],
     "answers": ["Heart-healthy foods include oily fish like salmon, oats, beans and lentils, nuts, olive oil, "
                 "berries, leafy greens, avocados and whole grains. Cutting back on salt, processed meats and "
                 "sugary drinks helps your blood pressure and cholesterol too."]},
    {"id": "health.immune_foods",
     "any": ["food*", "things to eat", "vitamin*", "ways to"],
     "also": [["immun*"]],
     "answers": ["Foods that support your immune system are citrus fruits and red peppers (vitamin C), yogurt "
                 "and kefir, garlic, ginger, spinach, almonds, sunflower seeds, and shellfish or beans for "
                 "zinc. Good sleep, exercise and managing stress matter just as much as diet."]},
    {"id": "health.water_alternatives",
     "any": ["way* to drink more water", "ways to stay hydrated", "hydrating drink*", "hydrating food*",
             "alternatives to water", "instead of water"],
     "answers": ["Good ways to stay hydrated are carrying a refillable bottle, adding lemon, cucumber, mint or "
                 "berries to water, drinking herbal tea or sparkling water, and eating water-rich foods like "
                 "watermelon, cucumber, oranges and soup. A glass with every meal adds up fast."]},
    {"id": "health.skincare",
     "any": ["skincare product*", "skin care product*", "skincare routine*", "skin care routine*",
             "skincare step*", "skincare essential*", "skincare", "skin care"],
     "answers": ["A simple skincare routine has a gentle cleanser, a moisturizer suited to your skin type and "
                 "broad-spectrum sunscreen (SPF 30 or higher) every morning. Popular extras are vitamin C "
                 "serum, hyaluronic acid for hydration, niacinamide for oily skin and retinol at night for "
                 "aging."]},
    {"id": "health.flu_symptoms",
     "any": ["sign*", "symptom*"],
     "also": [["flu", "influenza"]],
     "answers": ["Common flu symptoms are a sudden fever, chills, body aches, a dry cough, sore throat, headache, "
                 "tiredness and a runny or stuffy nose; children may also vomit. Rest, fluids and fever reducers "
                 "help, and see a doctor quickly if you have trouble breathing or are in a high-risk group."]},
    {"id": "health.cold_symptoms",
     "any": ["sign*", "symptom*"],
     "also": [["cold", "colds"]],
     "not": ["flu", "influenza", "weather", "cold water", "hypotherm*"],
     "answers": ["Common cold symptoms are a runny or stuffy nose, sneezing, a sore or scratchy throat, a mild "
                 "cough, a slight headache, and sometimes a low fever. They usually build over a day or two and "
                 "clear within a week to ten days; rest, fluids, honey and saline rinses help."]},
    {"id": "health.phobias",
     "any": ["phobia*", "fears", "common fear*", "irrational fear*"],
     "answers": ["Common phobias are arachnophobia (spiders), acrophobia (heights), claustrophobia (tight spaces), "
                 "aerophobia (flying), ophidiophobia (snakes), glossophobia (public speaking), cynophobia (dogs) "
                 "and trypophobia (clusters of small holes). Gradual exposure with a therapist helps most "
                 "phobias."]},
]
