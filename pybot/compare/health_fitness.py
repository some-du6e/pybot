"""Health, nutrition, fitness and sleep pairs: illnesses, medicines, care providers,
nutrients, diets, training styles, equipment, sleep stages and mattresses."""

PAIRS = [
    {"id": "health.cold_flu",
     "sides": [["cold", "common cold", "colds", "a cold"], ["flu", "influenza", "the flu"]],
     "not": ["weather", "shower", "showers", "water", "drink", "drinks", "brew", "plunge", "season", "shot"],
     "answer": "Flu usually hits suddenly and hard, with fever, chills, body aches and exhaustion "
               "that can keep you in bed for days, and it can lead to complications like pneumonia. "
               "A cold comes on gradually and stays milder: mostly a runny or stuffy nose, sneezing "
               "and a sore throat. Both are viruses, so antibiotics won't help; rest, fluids and a "
               "yearly flu shot do."},
    {"id": "health.cold_allergies",
     "sides": [["cold", "common cold", "colds", "a cold"], ["allergy", "allergies", "hay fever", "allergic"]],
     "not": ["weather", "shower", "water", "drink"],
     "answer": "Allergies cause itchy, watery eyes and sneezing that can drag on for weeks and flare "
               "around triggers like pollen, dust or pets, with clear mucus and no fever or aches. "
               "A cold usually brings a sore throat, sometimes a mild fever and aches, thicker "
               "mucus, and clears up in 7 to 10 days. If antihistamines help, it's probably "
               "allergies."},
    {"id": "health.flu_covid",
     "sides": [["flu", "influenza", "the flu"], ["covid", "covid 19", "coronavirus", "covid19"]],
     "answer": "They feel alike, with fever, cough, aches and tiredness, and only a test can tell them "
               "apart for sure. COVID more often causes loss of taste or smell, can take longer to "
               "show symptoms (2 to 14 days, against 1 to 4 for flu), and stays contagious longer. "
               "Both have yearly vaccines and are most dangerous for older adults and people with "
               "health conditions."},
    {"id": "hygiene.soap_sanitizer",
     "sides": [["soap", "soap and water", "hand washing", "handwashing", "washing hands", "washing your hands"],
               ["hand sanitizer", "sanitizer", "hand sanitiser", "sanitiser", "alcohol gel", "hand gel"]],
     "answer": "Washing with soap and water for 20 seconds is the better choice: it physically lifts "
               "off germs, dirt and grease, and works on germs sanitizer misses, like norovirus. A "
               "hand sanitizer with at least 60% alcohol is a good backup when there's no sink, but "
               "it doesn't work well on visibly dirty or greasy hands."},
    {"id": "hygiene.antibacterial_regular_soap",
     "sides": [["antibacterial", "antibacterial soap", "antimicrobial"],
               ["regular soap", "regular", "plain soap", "normal soap", "ordinary soap"]],
     "also": [["soap", "soaps", "hand wash", "handwash", "body wash"]],
     "answer": "For everyday handwashing, plain soap works just as well as antibacterial soap: the "
               "scrubbing and rinsing are what remove germs. The US FDA found no evidence that "
               "antibacterial soaps prevent illness better and banned several of their ingredients, "
               "including triclosan, from consumer hand soaps in 2016."},
    {"id": "skin.mineral_chemical_sunscreen",
     "sides": [["mineral", "physical", "zinc", "zinc oxide", "mineral sunscreen"], ["chemical", "chemical sunscreen"]],
     "also": [["sunscreen", "sunscreens", "sunblock", "spf"]],
     "answer": "Mineral (physical) sunscreens use zinc oxide or titanium dioxide that sits on the skin "
               "and blocks UV; they work right away and are gentle on sensitive skin and children, "
               "but can leave a white cast. Chemical sunscreens absorb UV with filters like "
               "avobenzone, rub in clear and feel lighter, but need about 15 minutes to start "
               "working. Either is fine if it's broad-spectrum SPF 30 or higher."},
    {"id": "skin.sunscreen_sunblock",
     "sides": [["sunscreen", "sunscreens"], ["sunblock", "sun block", "sunblocks"]],
     "answer": "'Sunblock' was the old name for thick mineral creams that physically block UV, while "
               "'sunscreen' meant lotions that absorb it. The US FDA no longer allows 'sunblock' on "
               "labels because no product blocks 100% of rays. What matters is choosing "
               "broad-spectrum SPF 30 or higher and reapplying every two hours."},
    {"id": "skin.spf_30_50",
     "sides": [["spf 30", "30"], ["spf 50", "50", "spf 100", "100", "spf 70", "70"]],
     "also": [["spf", "sunscreen", "sunscreens"]],
     "answer": "Less than you'd think: SPF 30 blocks about 97% of UVB rays and SPF 50 about 98%. "
               "Higher SPF helps if you're very fair or outside for hours, but how you apply it "
               "matters far more: use about a shot glass of lotion for your body and reapply every "
               "two hours and after swimming."},
    {"id": "health.type1_type2_diabetes",
     "sides": [["type 1", "type one", "type i"], ["type 2", "type two", "type ii"]],
     "also": [["diabetes", "diabetic", "diabetics"]],
     "answer": "In type 1 diabetes the immune system destroys the insulin-making cells of the "
               "pancreas, so the body makes almost no insulin; it often starts in childhood and "
               "always needs insulin treatment. In type 2, by far the most common, the body still "
               "makes insulin but doesn't respond to it well; it usually develops in adults and is "
               "often managed with diet, exercise and tablets."},
    {"id": "health.hdl_ldl",
     "sides": [["hdl", "good cholesterol"], ["ldl", "bad cholesterol"]],
     "answer": "LDL is called 'bad' cholesterol because too much of it builds up as plaque in artery "
               "walls, raising the risk of heart attack and stroke, so lower is better. HDL is "
               "'good' cholesterol because it carries cholesterol away from the arteries back to the "
               "liver, so higher is better. Exercise raises HDL, and cutting saturated and trans "
               "fats lowers LDL."},
    {"id": "health.generic_brand",
     "sides": [["generic", "generics", "generic brand", "store brand", "own brand"],
               ["brand name", "brand", "name brand", "branded", "brand names"]],
     "answer": "Generic medicines contain the same active ingredient, strength and dose as the "
               "brand-name version and must work the same way to be approved; only the fillers, "
               "color, shape and price differ, often 80 to 85% cheaper. Store-brand groceries and "
               "cleaning products are similar, frequently made in the same factories as the big "
               "names."},
    {"id": "health.ibuprofen_acetaminophen",
     "sides": [["ibuprofen", "advil", "motrin", "nurofen"], ["acetaminophen", "paracetamol", "tylenol", "panadol"]],
     "answer": "Both ease pain and fever. Ibuprofen also reduces inflammation, so it's better for "
               "sprains, toothache, period pain and arthritis, but it can upset the stomach, so take "
               "it with food. Acetaminophen (paracetamol) is gentler on the stomach and good for "
               "headaches and fevers, but never exceed the daily maximum on the label, since too "
               "much damages the liver."},
    {"id": "health.sprain_strain",
     "sides": [["sprain", "sprains", "sprained"], ["strain", "strains", "strained", "pulled muscle"]],
     "answer": "A sprain is an injury to a ligament, the tissue joining bone to bone at a joint, often "
               "from rolling an ankle or twisting a knee. A strain is an injury to a muscle or "
               "tendon, often from overstretching or lifting, like a pulled hamstring or back. Both "
               "are treated with rest, ice, compression and elevation for the first couple of days."},
    {"id": "health.heart_attack_stroke",
     "sides": [["heart attack", "heart attacks"], ["stroke", "strokes"], ["cardiac arrest"]],
     "answer": "A heart attack is a blocked artery cutting off blood to part of the heart, causing "
               "chest pain, breathlessness and sweating. A stroke is a blockage or bleed cutting off "
               "blood to part of the brain, causing face drooping, arm weakness and slurred speech. "
               "Cardiac arrest is the heart suddenly stopping, needing CPR and a defibrillator. All "
               "three are emergencies: call for help at once."},
    {"id": "mental.anxiety_stress",
     "sides": [["anxiety", "anxious"], ["stress", "stressed"]],
     "answer": "Stress is a response to a specific pressure, like a deadline or an argument, and it "
               "usually eases once that's over. Anxiety is persistent worry or dread that can carry "
               "on without a clear trigger, or long after it's gone, sometimes with a racing heart "
               "or trouble sleeping. If anxiety lasts weeks and gets in the way of daily life, it's "
               "worth talking to a doctor."},
    {"id": "mental.sadness_depression",
     "sides": [["sadness", "sad", "feeling down", "the blues"], ["depression", "depressed"]],
     "answer": "Sadness is a normal reaction to a loss, letdown or hard time; it hurts but eases with "
               "time and you can still enjoy things. Depression is a health condition: a low mood "
               "or loss of interest lasting two weeks or more, often with changes in sleep, "
               "appetite and energy, and it usually needs support or treatment. If it's lasting, "
               "talk to a doctor."},
    {"id": "care.psychologist_psychiatrist_therapist",
     "sides": [["psychologist", "psychologists"], ["psychiatrist", "psychiatrists"],
               ["therapist", "therapists", "counselor", "counselors", "counsellor", "counsellors"]],
     "answer": "A psychiatrist is a medical doctor who can diagnose mental health conditions and "
               "prescribe medication. A psychologist has a doctorate in psychology and provides "
               "talk therapy and testing but usually can't prescribe. Therapist and counselor are "
               "broader terms for licensed professionals who offer talk therapy. Many people see a "
               "therapist for therapy and a psychiatrist for medication."},
    {"id": "care.urgent_care_er",
     "sides": [["urgent care", "walk in clinic", "walk in"], ["er", "emergency room", "a and e",
               "emergency department", "the emergency room"]],
     "answer": "Urgent care handles problems that need attention today but aren't life-threatening, "
               "like sprains, minor cuts that need stitches, fevers, UTIs or sore throats, and it's "
               "usually faster and much cheaper. The emergency room is for serious or "
               "life-threatening issues: chest pain, trouble breathing, stroke signs, major injuries "
               "or heavy bleeding. When in doubt about something serious, go to the ER."},
    {"id": "care.dentist_orthodontist",
     "sides": [["dentist", "dentists"], ["orthodontist", "orthodontists"]],
     "answer": "A dentist is your general mouth doctor: checkups, cleanings, fillings, root canals and "
               "gum care. An orthodontist is a dentist with two to three extra years of training who "
               "specializes in straightening teeth and fixing bites with braces, clear aligners and "
               "retainers. Your dentist will usually refer you when needed."},
    {"id": "care.eye_doctors",
     "sides": [["optometrist", "optometrists"], ["ophthalmologist", "ophthalmologists"], ["optician", "opticians"]],
     "answer": "An optometrist does eye exams, prescribes glasses and contact lenses and screens for "
               "eye disease. An ophthalmologist is a medical doctor specializing in eyes who also "
               "treats serious conditions and performs surgery, like cataract or LASIK operations. "
               "An optician fits and sells the glasses or contacts your prescription calls for."},
    {"id": "nutrition.vitamins_supplements",
     "sides": [["vitamin", "vitamins", "multivitamin", "multivitamins"],
               ["supplement", "supplements", "dietary supplement", "dietary supplements"]],
     "answer": "Vitamins are specific nutrients your body needs in small amounts, like vitamin C or D. "
               "'Supplements' is the wider category of pills, powders and drinks taken on top of your "
               "diet, which can contain vitamins but also minerals, fish oil, protein, probiotics or "
               "herbs. So a vitamin pill is a supplement, but not every supplement is a vitamin. "
               "Food comes first; supplements fill gaps."},
    {"id": "nutrition.vitamins_minerals",
     "sides": [["vitamin", "vitamins"], ["mineral", "minerals"]],
     "answer": "Vitamins are organic compounds made by plants and animals, like vitamins A, C, D and "
               "the B group, and heat or light can break them down. Minerals are inorganic elements "
               "that come from soil and water, like calcium, iron, zinc and potassium, which plants "
               "absorb and we eat. Your body needs both in small amounts, and a varied diet covers "
               "most of them."},
    {"id": "nutrition.fat_water_soluble",
     "sides": [["fat soluble"], ["water soluble"]],
     "also": [["vitamin", "vitamins"]],
     "answer": "Fat-soluble vitamins (A, D, E and K) are absorbed along with dietary fat and stored in "
               "the liver and fat tissue, so you don't need them daily, but high-dose supplements "
               "can build up to harmful levels. Water-soluble vitamins (C and the B group) dissolve "
               "in water, aren't stored much, and the extra leaves in urine, so you need them "
               "regularly."},
    {"id": "nutrition.probiotics_prebiotics",
     "sides": [["probiotic", "probiotics"], ["prebiotic", "prebiotics"]],
     "answer": "Probiotics are live beneficial bacteria, found in yogurt, kefir, sauerkraut, kimchi "
               "and supplements. Prebiotics are the fibers that feed those gut bacteria, found in "
               "foods like bananas, onions, garlic, oats and asparagus. Think of probiotics as the "
               "seeds and prebiotics as the fertilizer."},
    {"id": "nutrition.simple_complex_carbs",
     "sides": [["simple"], ["complex"]],
     "also": [["carb", "carbs", "carbohydrate", "carbohydrates", "sugar", "sugars"]],
     "answer": "Simple carbs are sugars that digest fast and spike blood sugar, like candy, soda and "
               "white bread, though fruit and milk count too. Complex carbs are long chains of "
               "sugars, usually with fiber, that digest slowly and give steady energy, like oats, "
               "whole grains, beans, lentils and vegetables. Aim for mostly complex carbs and whole "
               "fruit rather than added sugar."},
    {"id": "nutrition.saturated_unsaturated_fat",
     "sides": [["saturated", "saturated fat", "saturated fats"],
               ["unsaturated", "unsaturated fat", "unsaturated fats", "monounsaturated", "polyunsaturated"],
               ["trans fat", "trans fats", "trans"]],
     "also": [["fat", "fats"]],
     "answer": "Saturated fats are solid at room temperature and come mostly from animal foods like "
               "butter, cheese and fatty meat, plus coconut oil; too much raises LDL cholesterol. "
               "Unsaturated fats are liquid at room temperature and come from olive oil, nuts, seeds, "
               "avocados and fish, and they protect your heart. Trans fats from partially "
               "hydrogenated oils are the worst and are now banned in many countries."},
    {"id": "nutrition.calories_macros",
     "sides": [["calorie", "calories", "kcal"], ["macro", "macros", "macronutrients"]],
     "answer": "Calories measure the total energy in food, while macros (macronutrients) are where "
               "that energy comes from: protein and carbs have about 4 calories per gram, fat about "
               "9. Two meals with the same calories can affect hunger and muscle very differently, "
               "so many people track protein as well as calories."},
    {"id": "fitness.aerobic_anaerobic",
     "sides": [["aerobic", "aerobic exercise"], ["anaerobic", "anaerobic exercise"]],
     "not": ["respiration", "bacteria", "cells", "cell", "fermentation"],
     "answer": "Aerobic exercise is steady activity you can keep up for a while because your body "
               "fuels it with oxygen, like jogging, cycling or swimming at a pace where you can "
               "still talk; it builds endurance and heart health. Anaerobic exercise is short, "
               "intense bursts where muscles outrun their oxygen supply, like sprinting or heavy "
               "lifting; it builds power, speed and muscle."},
    {"id": "fitness.cardio_strength",
     "sides": [["cardio", "cardiovascular exercise", "cardio exercise", "aerobic exercise", "running"],
               ["strength training", "weights", "weight training", "lifting", "weightlifting",
                "lifting weights", "resistance training", "strength", "weight lifting"]],
     "answer": "Cardio, like running, cycling or swimming, strengthens your heart and lungs and burns "
               "more calories during the session. Strength training builds muscle and bone, which "
               "raises your resting metabolism, shapes your body and protects joints as you age. "
               "For weight loss and health, combine both: about 150 minutes of moderate cardio and "
               "two strength sessions a week."},
    {"id": "fitness.hiit_steady_state",
     "sides": [["hiit", "high intensity interval training", "interval training", "intervals", "high intensity"],
               ["steady state", "liss", "low intensity", "steady cardio", "moderate cardio", "zone 2"]],
     "answer": "HIIT alternates short all-out bursts with rest, like 30 seconds of sprinting and 60 "
               "seconds walking, so you get a big fitness boost in 15 to 25 minutes, but it's tough "
               "on the body and needs recovery days. Steady-state cardio, like a 45-minute jog or "
               "brisk walk at an even pace, is gentler, easier to recover from and great for "
               "endurance. A mix of both works best."},
    {"id": "fitness.yoga_pilates",
     "sides": [["yoga"], ["pilates"]],
     "answer": "Yoga combines poses, breathing and often meditation, with a big focus on "
               "flexibility, balance and calming the mind; styles range from gentle to sweaty. "
               "Pilates focuses on core strength, posture and small, controlled movements, on a mat "
               "or a reformer machine, so it's great for toning and back health. Choose yoga for "
               "flexibility and stress relief, Pilates for core strength."},
    {"id": "fitness.treadmill_elliptical_bike",
     "sides": [["treadmill", "treadmills"], ["elliptical", "ellipticals", "cross trainer", "cross trainers"],
               ["stationary bike", "exercise bike", "spin bike", "stationary bikes", "exercise bikes",
                "rowing machine", "rower"]],
     "answer": "A treadmill lets you walk or run naturally, burns slightly more calories, and the "
               "impact helps build bone strength, but it's harder on knees and joints. An "
               "elliptical is low-impact and works arms and legs together, though the movement "
               "feels less natural. A stationary bike is the gentlest on joints and takes the least "
               "space; a rower works the most muscles."},
    {"id": "fitness.running_walking",
     "sides": [["running", "run", "jogging", "jog"], ["walking", "walk", "walks"]],
     "answer": "Running burns roughly twice as many calories per minute as walking and builds fitness "
               "faster, but it's higher impact with more injury risk. Walking is gentle on joints, "
               "easy to stick with, and still cuts the risk of heart disease and diabetes. Over the "
               "same distance they burn fairly similar calories; running just gets it done sooner."},
    {"id": "fitness.jogging_running",
     "sides": [["jogging", "jog", "jogs"], ["running", "run", "sprinting"]],
     "answer": "Jogging is simply slow, relaxed running, usually at a pace where you can still hold a "
               "conversation, often around 10 minutes per mile (6 per km) or slower. Running is "
               "faster and harder on your breathing. There's no official cutoff, and both build "
               "fitness; jogging is easier to keep up and kinder to joints."},
    {"id": "fitness.free_weights_machines",
     "sides": [["free weights", "free weight", "dumbbells", "barbells", "dumbbell", "barbell"],
               ["machines", "machine", "weight machines", "weight machine", "cable machine", "cable machines"]],
     "answer": "Free weights like dumbbells and barbells make you balance and control the load, so "
               "they work more stabilizing muscles and build more real-world strength, but good form "
               "takes practice. Machines guide the movement along a fixed path, so they're safer "
               "for beginners and great for isolating one muscle. A good routine uses both."},
    {"id": "fitness.dumbbell_barbell_kettlebell",
     "sides": [["dumbbell", "dumbbells"], ["barbell", "barbells"], ["kettlebell", "kettlebells"]],
     "answer": "Dumbbells are short handheld weights, one per hand, so they're versatile, fix "
               "left-right imbalances and suit home gyms. A barbell is a long bar loaded with plates "
               "and gripped with both hands, so you can lift much heavier for squats, deadlifts and "
               "bench press. Kettlebells have a handle on a ball-shaped weight, ideal for swings and "
               "full-body power moves."},
    {"id": "fitness.sets_reps",
     "sides": [["set", "sets"], ["rep", "reps", "repetition", "repetitions"]],
     "answer": "A rep (repetition) is one complete movement, like one push-up. A set is a group of "
               "reps done in a row before resting. So '3 sets of 10 reps' means 10 push-ups, rest, "
               "10 more, rest, and 10 more. For strength, people often do 3 to 6 heavy reps; for "
               "muscle growth, about 8 to 12."},
    {"id": "fitness.compound_isolation",
     "sides": [["compound", "compound exercises", "compound lifts"], ["isolation", "isolation exercises"]],
     "also": [["exercise", "exercises", "movement", "movements", "lift", "lifts", "workout", "workouts"]],
     "answer": "Compound exercises work several joints and muscle groups at once, like squats, "
               "deadlifts, push-ups and pull-ups, so they build overall strength efficiently and "
               "burn more calories. Isolation exercises target one muscle with one joint moving, "
               "like bicep curls or leg extensions, useful for weak spots. Build workouts around "
               "compounds, then add isolation."},
    {"id": "fitness.static_dynamic_stretching",
     "sides": [["static", "static stretching", "static stretches"], ["dynamic", "dynamic stretching", "dynamic stretches"]],
     "also": [["stretch", "stretches", "stretching"]],
     "answer": "Dynamic stretches are controlled movements through a full range of motion, like leg "
               "swings, arm circles and walking lunges, and they're best before exercise to warm up. "
               "Static stretches mean holding a position for 20 to 60 seconds, like touching your "
               "toes, and they're best after a workout or on their own for flexibility."},
    {"id": "fitness.warm_up_cool_down",
     "sides": [["warm up", "warmup", "warming up", "warm ups"], ["cool down", "cooldown", "cooling down", "cool downs"]],
     "answer": "A warm-up comes before exercise: 5 to 10 minutes of light cardio and dynamic "
               "stretches to raise your heart rate and loosen muscles, which lowers injury risk. A "
               "cool-down comes after: a few minutes of easy movement to bring your heart rate down "
               "gradually, then static stretches to help flexibility and recovery."},
    {"id": "fitness.protein_types",
     "sides": [["whey", "whey protein"], ["plant protein", "plant based protein", "pea protein", "vegan protein",
                                         "soy protein"], ["casein", "casein protein"]],
     "answer": "Whey is a milk protein that digests fast and is rich in leucine, which drives muscle "
               "growth, so it's the classic post-workout choice. Casein, also from milk, digests "
               "slowly, so some people take it before bed. Plant proteins like pea, soy or rice "
               "blends suit vegans and people who struggle with dairy; blends match whey's amino "
               "acids closely, though some taste earthier."},
    {"id": "fitness.bulking_cutting",
     "sides": [["bulking", "bulk", "bulk up"], ["cutting", "cut", "shredding"]],
     "also": [["muscle", "muscles", "fat", "gym", "lifting", "calories", "bulk", "bulking", "weight"]],
     "answer": "Bulking means eating more calories than you burn, usually a few hundred extra a day, "
               "while lifting heavy to build muscle, accepting a little fat gain. Cutting means "
               "eating fewer calories than you burn, with plenty of protein and continued lifting, "
               "to lose fat while keeping the muscle. Many lifters alternate between the two."},
    {"id": "fitness.weight_loss_fat_loss",
     "sides": [["weight loss", "losing weight", "lose weight"], ["fat loss", "losing fat", "lose fat", "burning fat",
                                                                  "burn fat"]],
     "answer": "Weight loss is any drop on the scale, which can be water, muscle or fat. Fat loss is "
               "specifically losing body fat while keeping muscle, the change that actually "
               "improves health and shape. To make sure it's fat, eat enough protein, lift weights, "
               "and track your waist or how clothes fit, not just the scale."},
    {"id": "fitness.bmi_body_fat",
     "sides": [["bmi", "body mass index"], ["body fat", "body fat percentage", "body fat percent"]],
     "answer": "BMI is just your weight divided by your height squared, so it's quick but can't tell "
               "muscle from fat: a muscular athlete can come out 'overweight'. Body fat percentage "
               "measures how much of your weight is actually fat, which says more about health; "
               "roughly 10 to 20% is healthy for men and 18 to 28% for women."},
    {"id": "fitness.lifting_sports",
     "sides": [["powerlifting", "powerlifter", "powerlifters"], ["bodybuilding", "bodybuilder", "bodybuilders"],
               ["olympic weightlifting", "weightlifting", "olympic lifting", "weightlifter", "weightlifters"],
               ["crossfit"]],
     "answer": "Powerlifting is about maximum strength in three lifts: squat, bench press and "
               "deadlift. Bodybuilding is about how muscles look, building size, symmetry and low "
               "body fat for the stage. Olympic weightlifting tests explosive power in the snatch "
               "and the clean and jerk. CrossFit mixes lifting, gymnastics and cardio in varied, "
               "intense workouts."},
    {"id": "fitness.calisthenics_weights",
     "sides": [["calisthenics", "bodyweight", "body weight", "bodyweight exercises", "body weight exercises"],
               ["weights", "weightlifting", "weight training", "lifting", "gym", "lifting weights"]],
     "not": ["lose", "losing", "gain", "gaining"],
     "answer": "Calisthenics uses your own body weight, with push-ups, pull-ups, dips, squats and "
               "planks, so it's free, works anywhere, and builds strength, control and mobility. "
               "Weight training lets you add load in small steps, which makes it easier to keep "
               "building strength and size, especially in the legs. Many people combine them."},
    {"id": "fitness.home_gym",
     "sides": [["home workout", "home workouts", "working out at home", "home gym", "at home"],
               ["gym", "gym membership", "the gym", "going to the gym"]],
     "answer": "Working out at home is free or cheap, saves travel time and is private, and you can do "
               "a lot with bodyweight moves, bands and a couple of dumbbells. A gym gives you heavy "
               "weights, machines, classes and space, plus the motivation of being there, which "
               "helps many people stay consistent. The best choice is the one you'll actually stick "
               "with."},
    {"id": "sleep.rem_non_rem",
     "sides": [["rem", "rem sleep"], ["non rem", "nrem", "deep sleep", "light sleep", "slow wave", "non rem sleep"]],
     "answer": "REM (rapid eye movement) sleep is when most vivid dreaming happens: your brain is very "
               "active, your eyes dart around and your body is briefly paralyzed; it helps memory and "
               "mood. Non-REM sleep has three stages, from light sleep down to deep slow-wave sleep, "
               "when your body repairs tissue and your immune system recharges. You cycle through "
               "both about every 90 minutes."},
    {"id": "sleep.insomnia_apnea",
     "sides": [["insomnia"], ["sleep apnea", "apnea", "sleep apnoea", "apnoea"]],
     "answer": "Insomnia is trouble falling or staying asleep, often linked to stress, habits or "
               "caffeine, and it's treated with better routines and CBT-I therapy. Sleep apnea is a "
               "breathing problem: your airway keeps closing during sleep, causing loud snoring, "
               "gasping and daytime exhaustion even after a full night, and it's treated with a "
               "CPAP machine or mouthguard. See a doctor if you suspect apnea."},
    {"id": "sleep.melatonin_sleeping_pills",
     "sides": [["melatonin"], ["sleeping pills", "sleeping pill", "sleep aids", "sleep aid", "ambien",
               "zzzquil", "unisom", "benadryl", "diphenhydramine", "sleeping tablets"]],
     "answer": "Melatonin is a hormone your body makes when it gets dark; supplements gently shift "
               "your body clock, so they're best for jet lag or shift work, at low doses around 0.5 "
               "to 3 mg. Sleeping pills, from antihistamines to prescription drugs, sedate you "
               "directly but can cause grogginess and dependence. Neither fixes long-term insomnia; "
               "sleep habits and CBT-I do."},
    {"id": "sleep.mattress_types",
     "sides": [["memory foam", "foam"], ["spring", "springs", "innerspring", "pocket spring", "coil", "coils",
                                          "pocket sprung"], ["hybrid", "hybrids"], ["latex"]],
     "also": [["mattress", "mattresses", "bed", "beds"]],
     "answer": "Memory foam molds to your body and soaks up movement, so it relieves pressure on hips "
               "and shoulders and you won't feel a partner tossing, but it can trap heat. "
               "Innerspring mattresses are bouncier, cooler and usually cheaper, with firm edges, "
               "but pass on more motion. Hybrids put foam over pocketed coils for some of both, and "
               "latex is springy, cool and long-lasting."},
    {"id": "sleep.firm_soft_mattress",
     "sides": [["firm", "firmer", "hard"], ["soft", "softer", "plush"], ["medium firm", "medium"]],
     "also": [["mattress", "mattresses", "bed", "pillow", "pillows"]],
     "answer": "It depends on how you sleep. Side sleepers usually do best on softer to medium "
               "mattresses that let the shoulder and hip sink in, back sleepers often prefer "
               "medium-firm, and stomach sleepers need firmer support so their hips don't sag. "
               "Medium-firm suits most people with back pain. Lighter people feel any mattress as "
               "firmer than heavier people do."},
    {"id": "sleep.morning_night_owl",
     "sides": [["morning person", "early bird", "early birds", "morning people", "early riser", "lark", "larks"],
               ["night owl", "night owls", "night person", "evening person", "night people"]],
     "answer": "Your chronotype, partly genetic, sets when you naturally feel alert and sleepy: early "
               "birds wake easily and peak in the morning, while night owls hit their stride in the "
               "evening and struggle with early alarms. Neither is healthier as long as you get 7 to "
               "9 hours, and morning light, fixed wake times and less evening screen time can shift "
               "you earlier."},
    {"id": "sleep.nap_night",
     "sides": [["nap", "naps", "napping", "power nap"], ["sleep", "night sleep", "sleeping at night", "a full night"]],
     "also": [["nap", "naps", "napping"]],
     "not": ["baby", "toddler", "newborn", "puppy", "cat", "dog"],
     "answer": "A short nap of 10 to 20 minutes boosts alertness without leaving you groggy, because "
               "you wake before deep sleep; longer naps can cause grogginess and make it harder to "
               "sleep at night. Naps can't replace nighttime sleep, which runs through full 90-minute "
               "cycles your brain and body need, so aim for 7 to 9 hours and nap before about 3 pm."},
    {"id": "insurance.hmo_ppo",
     "sides": [["hmo", "hmos"], ["ppo", "ppos"], ["epo", "epos"], ["hdhp", "high deductible", "high deductible plan"]],
     "answer": "An HMO usually has lower premiums and costs, but you must pick a primary care doctor, "
               "get referrals to see specialists, and stay in its network except in emergencies. A "
               "PPO costs more but lets you see any doctor, including specialists without a "
               "referral, and covers some out-of-network care. An EPO sits in between: no referrals, "
               "but in-network only."},
    {"id": "insurance.deductible_copay",
     "sides": [["deductible", "deductibles"], ["copay", "copays", "co pay", "copayment", "copayments"],
               ["coinsurance", "co insurance"], ["premium", "premiums"], ["out of pocket maximum", "out of pocket max"]],
     "also": [["insurance", "health", "plan", "plans", "doctor", "medical", "coverage", "deductible", "copay",
               "coinsurance"]],
     "answer": "The premium is what you pay every month just to have the plan. The deductible is what "
               "you pay for care each year before insurance starts sharing costs. A copay is a flat "
               "fee per visit or prescription, like $30, while coinsurance is a percentage, like "
               "20%, you pay after the deductible. The out-of-pocket maximum caps your yearly total."},
    {"id": "firstaid.fracture_sprain",
     "sides": [["fracture", "fractures", "fractured", "broken bone", "broken", "break"],
               ["sprain", "sprains", "sprained", "strain", "pulled"]],
     "also": [["ankle", "wrist", "bone", "bones", "arm", "leg", "foot", "finger", "toe", "knee", "injury",
               "injured", "fracture", "sprain", "x ray"]],
     "answer": "A fracture is a crack or break in the bone itself; a sprain is a stretched or torn "
               "ligament around a joint. Both cause pain and swelling, but a fracture is more "
               "likely if you heard a crack, the limb looks bent, you can't bear any weight, or "
               "pain is sharp right over the bone. Only an X-ray can tell for sure, so get it "
               "checked if in doubt."},
    {"id": "diet.allergy_intolerance",
     "sides": [["allergy", "allergies", "allergic", "food allergy"], ["intolerance", "intolerances", "intolerant",
                                                                      "sensitivity", "sensitivities"]],
     "also": [["food", "foods", "lactose", "gluten", "milk", "dairy", "peanut", "peanuts", "eggs", "wheat",
               "shellfish", "eat", "eating", "intolerance", "intolerant"]],
     "answer": "A food allergy is an immune system reaction: even a tiny amount can cause hives, "
               "swelling, vomiting or life-threatening anaphylaxis within minutes, as with peanuts "
               "or shellfish. A food intolerance is a digestive problem, like lactose intolerance: "
               "it causes bloating, gas or stomach upset, often hours later and depending on how "
               "much you eat, and it isn't dangerous."},
    {"id": "diet.portion_serving",
     "sides": [["portion", "portions", "portion size"], ["serving", "servings", "serving size"]],
     "answer": "A serving size is a standard, measured amount used on nutrition labels and "
               "guidelines, like 1 cup of cereal or 3 ounces of meat. A portion is however much you "
               "actually put on your plate, which is often two or three servings. Checking labels "
               "against your real portion helps you see how much you're eating."},
    {"id": "diet.celiac_gluten_sensitivity",
     "sides": [["celiac", "coeliac", "celiac disease", "coeliac disease"], ["gluten intolerance", "gluten sensitivity",
                                                                             "non celiac", "gluten intolerant"]],
     "answer": "Celiac disease is an autoimmune condition: gluten makes the immune system attack the "
               "small intestine, causing damage and nutrient problems even from crumbs, so a strict "
               "lifelong gluten-free diet is needed. Gluten sensitivity causes similar symptoms, "
               "like bloating, tiredness and stomach pain, but no intestinal damage. A doctor can "
               "test for celiac before you cut out gluten."},
    {"id": "sleep.white_pink_brown_noise",
     "sides": [["white noise"], ["pink noise"], ["brown noise", "brownian noise", "red noise"]],
     "answer": "White noise has equal energy at every frequency, so it sounds like hissing static or "
               "a fan and masks sudden sounds well. Pink noise has more energy in the lower "
               "frequencies, so it's softer and more natural, like steady rain or wind. Brown noise "
               "is deeper still, like a low rumble or distant waterfall, and many people find it "
               "the most soothing for sleep or focus."},
    {"id": "sleep.nightmare_night_terror",
     "sides": [["nightmare", "nightmares", "bad dream", "bad dreams"], ["night terror", "night terrors", "sleep terror",
                                                                        "sleep terrors"]],
     "answer": "Nightmares are frightening dreams during REM sleep, usually late in the night; you wake "
               "up, remember them and can be comforted. Night terrors happen in deep non-REM sleep, "
               "usually early in the night, mostly in young children: they may scream, thrash or sit "
               "up looking terrified but stay asleep and remember nothing. Don't wake them; just "
               "keep them safe."},
    {"id": "sleep.tired_fatigue",
     "sides": [["tired", "tiredness", "sleepy", "sleepiness", "drowsy"], ["fatigue", "fatigued", "exhaustion",
                                                                         "exhausted"]],
     "also": [["tired", "tiredness", "sleepy", "fatigue", "fatigued", "exhaustion", "exhausted", "drowsy", "energy"]],
     "answer": "Sleepiness is the urge to fall asleep, usually fixed by a good night's sleep or a nap. "
               "Fatigue is a deeper lack of energy for body and mind that sleep doesn't fix, often "
               "linked to stress, illness, low iron, thyroid problems or depression. If you're "
               "exhausted for weeks despite enough sleep, see a doctor."},
    {"id": "dental.plaque_tartar",
     "sides": [["plaque"], ["tartar", "calculus"], ["cavity", "cavities", "tooth decay"]],
     "also": [["teeth", "tooth", "dental", "dentist", "gum", "gums", "brush", "brushing", "plaque", "tartar"]],
     "answer": "Plaque is the soft, sticky film of bacteria that builds up on teeth every day; "
               "brushing and flossing remove it. If it's left, it hardens within a day or two into "
               "tartar (calculus), a yellow or brown crust that only a dental cleaning can scrape "
               "off. Plaque acids are what eat holes in enamel, so cavities start with plaque."},
    {"id": "dental.electric_manual_toothbrush",
     "sides": [["electric toothbrush", "electric toothbrushes", "electric", "sonic", "oral b", "sonicare"],
               ["manual toothbrush", "manual toothbrushes", "manual", "regular toothbrush", "normal toothbrush"]],
     "also": [["toothbrush", "toothbrushes", "brush", "brushing", "teeth"]],
     "answer": "Studies find electric toothbrushes, especially rotating ones, remove a bit more plaque "
               "and reduce gum inflammation more than manual ones, and built-in two-minute timers "
               "and pressure sensors help. A manual brush works just as well if your technique is "
               "good: two minutes, gentle circles, twice a day, and a new head every three months."},
    {"id": "fitness.trainer_app",
     "sides": [["personal trainer", "personal trainers", "trainer", "pt"], ["app", "apps", "fitness app",
                                                                           "fitness apps", "online program",
                                                                           "youtube", "videos"]],
     "also": [["workout", "workouts", "fitness", "gym", "exercise", "training", "trainer", "app"]],
     "answer": "A personal trainer watches your form, adjusts the plan to you on the spot and keeps "
               "you accountable, which is worth it for beginners, injuries or big goals, but costs "
               "$40 to $100 or more per session. A fitness app or online program costs little or "
               "nothing and fits any schedule, but you need self-motivation and can't get live "
               "corrections. Many people book a few sessions to learn form, then switch to an app."},
    {"id": "fitness.foam_roller_massage_gun",
     "sides": [["foam roller", "foam rollers", "foam rolling"], ["massage gun", "massage guns", "percussion gun",
                                                                 "theragun"]],
     "answer": "A foam roller is cheap and covers big muscle areas like the back, quads and calves, "
               "using your body weight for steady pressure, which is great for warming up and "
               "loosening tightness. A massage gun delivers rapid percussive pulses to targeted spots "
               "with less effort and reaches knots more precisely, but costs much more. Both ease "
               "soreness; neither replaces stretching and rest."},
]
