"""Yes/no verdicts for food, cooking, health and fitness topics (format in __init__.py)."""

# Cells written for adults: a message about pets, children or pregnancy keeps the topic's tip.
_PETS = ["dog", "dogs", "cat", "cats", "puppy", "puppies", "kitten*", "pet", "pets"]
_KIDS_PETS = ["pregnan*", "kid", "kids", "child", "children", "teen*", "toddler*", "baby", "babies"] + _PETS

YESNO = {
    "food.coffee": {
        "healthy": "Yes, for most adults coffee is fine in moderation: up to about 400 mg of caffeine a day, roughly 3 to "
                   "4 cups, is considered safe and is linked to a lower risk of type 2 diabetes. Skip it after "
                   "mid-afternoon so it doesn't hurt your sleep.",
        "popular": "Yes, coffee is one of the most popular drinks in the world, with around 2 billion cups drunk every "
                   "day. Finland drinks the most per person, close to four cups a day.",
        "not": _KIDS_PETS,
    },
    "food.tea": {
        "healthy": "Yes, tea is a healthy drink: green and black tea are rich in antioxidants and have about half the "
                   "caffeine of coffee, and herbal teas like chamomile and peppermint have none. Just go easy on "
                   "added sugar.",
        "not": _KIDS_PETS,
    },
    "food.juice": {
        "healthy": "In small amounts: 100% fruit juice has vitamins but about as much sugar as soda and little of the "
                   "fruit's fiber, so keep it to one small glass (about 150 ml) a day and eat whole fruit when you can.",
        "not": ["thirsty"] + _PETS,
    },
    "food.smoothies": {
        "healthy": "Yes, if you make them right: blend fruit with a handful of spinach or kale and some protein like "
                   "Greek yogurt, milk or nut butter, and skip added sugar and juice. Many store-bought smoothies pack "
                   "50 g of sugar or more.",
        "not": ["shake", "shakes", "protein shake*", "milkshake*"] + _PETS,
    },
    "food.snacks": {
        "okay": "Yes, snacking is fine when you plan it: pick something with protein or fiber, like fruit with nuts, "
                "yogurt, or hummus and vegetables, and keep it to about 150 to 250 calories so it doesn't spoil "
                "your next meal.",
        "not": _PETS,
    },
    "food.breakfast": {
        "healthy:skip*|without breakfast|no breakfast|not eating breakfast|not eat breakfast": "For most healthy adults "
            "it's fine if you eat well later in the day, but breakfast helps kids, teens and anyone who gets shaky, "
            "snacks a lot or trains in the morning. If you do eat, go for protein and fiber.",
        "not": _PETS,
    },
    "food.storage": {
        "okay:freez*+rice": "Yes, cooked rice freezes well: cool it quickly, freeze it in flat portions within an hour or "
                           "two, use it within a month, and reheat it until it's steaming hot.",
        "okay:freez*+bread|loaf|loaves|bagel*|tortilla*|rolls": "Yes, bread freezes very well for up to 3 months: slice "
            "it first so you can take out what you need, wrap it tightly, and toast slices straight from frozen.",
        "okay:freez*+milk": "Yes, milk can be frozen for up to 3 months: leave room in the container for it to expand, "
                           "thaw it in the fridge and shake it well, since it may separate a little.",
        "okay:freez*+cheese": "Yes, hard and semi-hard cheeses like cheddar, mozzarella and parmesan freeze well for 3 to "
                             "6 months, best grated or in small blocks, though they turn crumbly. Soft cheeses like "
                             "brie don't freeze well.",
        "okay:freez*+egg|eggs": "Yes, but not in the shell: crack and beat them, or separate the whites and yolks, and "
                               "freeze them in a container or ice cube tray for up to a year.",
        "okay:freez*+banana*": "Yes, bananas freeze well: peel them, slice them or leave them whole, and freeze them in "
                              "a bag for up to 3 months. They're great for smoothies and banana bread.",
        "okay:freez*+soup*|stew*|chili|curry|curries|sauce*": "Yes, soups, stews, chili and sauces freeze very well for "
            "2 to 3 months: cool them quickly, freeze them in portions with some space at the top, and reheat until "
            "steaming. Creamy soups may separate a little.",
        "okay:freez*+pasta|noodle*|lasagna": "Yes, cooked pasta freezes well for 1 to 2 months, especially in sauce or "
                                            "baked dishes like lasagna. Cook it slightly al dente so it isn't mushy "
                                            "after reheating.",
        "okay:freez*+lettuce|salad*|cucumber*": "Not really: lettuce, cucumber and other watery salad vegetables turn "
                                               "limp and mushy after freezing, so buy smaller amounts and keep them "
                                               "in the crisper drawer instead.",
        "okay:freez*+meat|chicken|beef|pork|fish|turkey|steak*|mince|ground|sausage*|bacon": "Yes, raw meat, chicken "
            "and fish freeze well: wrap them tightly and freeze them for 3 to 12 months depending on the cut, then "
            "thaw them in the fridge, never on the counter.",
        "okay:freez*+cake*|cookie*|muffin*|brownie*|cupcake*|pastr*": "Yes, most baked goods freeze well for up to 3 "
            "months: wrap cooled cakes, cookies or muffins tightly, freeze cakes before frosting if you can, and thaw "
            "them at room temperature in their wrapping.",
        "okay:freez*+berr*|strawberr*|blueberr*|fruit|grapes|mango*": "Yes, most fruit freezes well: spread berries or "
            "chopped fruit on a tray to freeze, then bag them; they keep 8 to 12 months and are great for smoothies "
            "and baking.",
        "safe:expir*|best before|best by|sell by|use by|past the date|out of date": "It depends on the label: 'best "
            "before' and 'sell by' dates are about quality, so food is often fine a little after if it looks and "
            "smells right, but stick to 'use by' dates on meat, fish and dairy.",
        "not": _PETS,
    },
    "food.rice_cakes": {
        "healthy": "Yes, plain rice cakes are a light, low-fat snack at about 35 calories each, but they have little "
                   "protein or fiber, so top them with peanut butter, hummus, avocado or cottage cheese to make them "
                   "filling.",
    },
    "food.vegetarian": {
        "enough": "Yes, it's easy to get enough protein without meat: beans, lentils, tofu, tempeh, eggs, Greek yogurt, "
                  "nuts and whole grains all add up, and most adults need only about 0.8 g per kg of body weight a day.",
        "healthy": "Yes, a well-planned vegetarian diet is healthy and linked to lower rates of heart disease and type "
                   "2 diabetes. Build meals on beans, lentils, tofu, eggs, dairy, whole grains and vegetables, and "
                   "watch your iron and vitamin B12.",
        "not": _PETS,
    },
    "food.fruit": {
        "healthy": "Yes, fruit is one of the healthiest foods you can eat: it's full of fiber, vitamins and "
                   "antioxidants, and the fiber slows down its natural sugar. Aim for about two servings a day, whole "
                   "rather than juiced.",
        "not": _PETS,
    },
    "food.mexican": {
        "healthy": "It can be: beans, corn tortillas, salsa, grilled meat or fish and plenty of vegetables are all good "
                   "choices, while cheesy, fried or creamy dishes like nachos and chimichangas are better as treats.",
    },
    "food.italian": {
        "healthy": "It can be: traditional Italian cooking leans on olive oil, tomatoes, vegetables, beans and fish, the "
                   "backbone of the Mediterranean diet. Keep pasta portions moderate and go easy on cream sauces, "
                   "cheese and pizza.",
    },
    "food.japanese": {
        "healthy": "Generally, yes: Japanese food is built on fish, rice, vegetables, soy and seaweed, with small "
                   "portions and little added fat. Watch the salt in soy sauce, miso and ramen, and treat tempura and "
                   "katsu as extras.",
    },
    "food.indian": {
        "healthy": "It can be: dals, chana masala, tandoori dishes and vegetable curries are full of fiber, protein and "
                   "spices, while creamy or fried dishes like butter chicken, pakoras and buttery naan are richer, so "
                   "balance them out.",
    },
    "food.chinese": {
        "healthy": "It can be: steamed dishes, stir-fried vegetables, tofu and broth-based soups are light choices, "
                   "while deep-fried, sweet-and-sour or heavily sauced dishes add a lot of oil, sugar and salt.",
    },
    "food.bulk": {
        "cost": "No, buying in bulk usually costs less per unit, often 20 to 30% less on staples like rice, oats, "
                "beans, pasta, frozen vegetables and toilet paper. It only saves money if you use it up before it "
                "spoils, so skip bulk fresh produce.",
        "worth": "Yes, for staples you use a lot: rice, oats, beans, pasta, frozen vegetables, coffee and household "
                 "basics are usually 20 to 30% cheaper per unit in bulk. Skip perishables you can't finish, and "
                 "compare the unit price on the shelf tag.",
    },
    "cooking.budget": {
        "cost": "No, cooking at home is usually much cheaper: a homemade dinner often costs a third to a half of the "
                "same meal from a restaurant or takeout, and staples like rice, beans, eggs and pasta stretch even "
                "further.",
    },
    "cooking.meal_planning": {
        "worth": "Yes, for most people meal prep pays off: an hour or two on the weekend saves time on busy weeknights, "
                 "cuts takeout spending and food waste, and makes healthy choices easier. Start by prepping just "
                 "lunches or two dinners.",
    },
    "cooking.eggs": {
        "healthy": "Yes, eggs are very nutritious: each has about 6 g of protein plus vitamin D, B12 and choline for "
                   "around 70 calories, and for most healthy people an egg a day doesn't raise the risk of heart "
                   "disease.",
        "safe:raw|runny|undercooked|uncooked|soft boiled": "It's a small risk: raw or runny eggs can carry salmonella, "
                   "so use pasteurized eggs for raw recipes like mayo or mousse, and give fully cooked eggs to "
                   "pregnant women, young children and older adults.",
        "not": _PETS,
    },
    "cooking.bread": {
        "healthy": "Yes, bread can be part of a healthy diet, especially whole-grain bread, which has more fiber, B "
                   "vitamins and minerals than white. Pick loaves with whole wheat or whole grain as the first "
                   "ingredient and watch the portion size.",
        "hard": "Not really: a basic loaf needs only flour, water, salt and yeast, and most of the time is hands-off "
                "while the dough rises. A no-knead recipe baked in a Dutch oven is the easiest first loaf.",
        "not": _PETS,
    },
    "cooking.pasta": {
        "healthy": "Yes, in sensible portions: pasta is a low-fat, filling carb, and whole-wheat pasta adds fiber. Keep "
                   "it to about 75 g dry per person and load the sauce with vegetables and some lean protein.",
        "not": _PETS,
    },
    "cooking.rice": {
        "safe:reheat*|leftover*|left over|day old|next day|overnight": "Yes, if you cool it fast: rice can carry "
            "bacteria that survive cooking, so refrigerate leftovers within an hour or two, eat them within a day, and "
            "reheat them once until steaming hot all the way through.",
        "okay:freez*": "Yes, cooked rice freezes well: cool it quickly, pack it flat in bags or containers within an "
                      "hour or two, and use it within a month. Reheat it straight from frozen until it's steaming hot.",
        "healthy": "Yes, rice is a healthy staple: it's low in fat and easy to digest, and brown rice adds fiber, "
                   "magnesium and B vitamins. Keep portions to about a cupped handful and pair it with vegetables "
                   "and protein.",
        "not": _PETS,
    },
    "cooking.chicken": {
        "safe:pink|rare|undercooked|raw|medium": "No, chicken has to be cooked through: it's done at 74°C (165°F) in "
            "the thickest part, with clear juices and no pink. Undercooked chicken can carry salmonella and "
            "campylobacter.",
        "healthy": "Yes, chicken is a lean, healthy protein, especially skinless breast, with about 31 g of protein "
                   "per 100 g and little fat. Grill, roast or bake it rather than frying, and pair it with vegetables "
                   "and whole grains.",
        "not": _PETS,
    },
    "cooking.steak": {
        "safe:rare|pink|medium|bloody|red": "Yes, a rare or medium-rare steak is safe for most people, because "
            "bacteria sit on the surface and searing kills them. Ground beef is different: cook burgers to 71°C "
            "(160°F) all the way through.",
    },
    "cooking.cookware": {
        "safe:non stick|nonstick|teflon": "Yes, modern nonstick pans are safe for everyday cooking: don't heat them "
            "empty or above medium-high, use wooden or silicone utensils, and replace them once the coating starts to "
            "flake.",
    },
    "cooking.food_safety": {
        "safe:chicken|poultry|turkey": "No, chicken and turkey have to be cooked through: they're done at 74°C (165°F) "
            "in the thickest part, with no pink and clear juices. Undercooked poultry can carry salmonella and "
            "campylobacter.",
        "safe:thaw*|defrost*": "No, it isn't safe on the counter: thaw meat in the fridge, in cold water changed every 30 minutes, "
            "or in the microwave if you'll cook it straight away, so the outside never sits warm while the middle "
            "thaws.",
    },
    "health.meditation": {
        "works": "Yes, regular meditation is shown to lower stress and anxiety and can improve sleep and focus; even "
                 "10 minutes a day makes a difference after a few weeks. Apps like Headspace, Calm or Insight Timer "
                 "make it easy to start.",
        "healthy": "Yes, regular meditation is shown to lower stress and anxiety and can improve sleep and focus; even "
                   "10 minutes a day makes a difference after a few weeks. Apps like Headspace, Calm or Insight Timer "
                   "make it easy to start.",
        "hard": "Not really: sit comfortably, breathe normally and focus on your breath for 5 minutes, gently coming "
                "back each time your mind wanders, which is the practice itself. Guided apps like Headspace or "
                "Insight Timer help a lot at first.",
    },
    "health.stress": {
        "works:exercis*|workout*|walk*|run*|yoga|sport*|gym|swim*|bike|cycling": "Yes, exercise is one of the best "
            "stress relievers: it burns off stress hormones and releases endorphins, and even a brisk 10 to 20 minute "
            "walk helps. Aim for 30 minutes most days of anything you enjoy.",
        "healthy": "Short bursts of stress are normal and can even help you focus, but long-term stress raises blood "
                   "pressure, hurts sleep and weakens immunity. Regular exercise, slow breathing, time outdoors and "
                   "talking it through all help.",
    },
    "health.mental_health": {
        "healthy:journal*|writing|diary": "Yes, journaling can ease stress and anxiety and help you sort through your "
            "thoughts; even 10 minutes of writing a few times a week helps. Try writing about what's on your mind or "
            "three things you're grateful for.",
        "works:therap*|counsel*|cbt": "Yes, talking therapies like CBT work well for anxiety and depression, and many "
            "people feel better within 8 to 20 sessions. Your doctor can refer you, and many workplaces and schools "
            "offer free counseling.",
    },
    "health.doctor_visit": {
        "need": "Yes, a yearly checkup is a good idea for most adults: it catches problems like high blood pressure, "
                "cholesterol and diabetes early and keeps your vaccines and screenings up to date. Healthy younger "
                "adults can go every 2 to 3 years.",
    },
    "health.hydration": {
        "enough": "Yes, for most adults: about 8 glasses (2 liters) of fluid a day is a good target, a bit more in "
                  "hot weather or when you exercise. Pale yellow pee is the easiest sign you're drinking enough.",
        "need:8|eight|glasses|liters|litres": "Not exactly: 8 glasses a day is a rough guide, and food, milk, tea and "
            "coffee all count toward it. Most adults need about 2 to 3 liters of fluid a day, more in heat or "
            "exercise; pale yellow pee means you're on track.",
        "need": "Yes, most adults need about 2 to 3 liters of fluid a day, more in hot weather or when you exercise. "
                "Drink a glass with each meal and keep a bottle with you; pale yellow pee means you're getting enough.",
        "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "plant", "plants"],
    },
    "health.vitamins": {
        "need": "Most people who eat a varied diet don't, but some do: vitamin D in winter, folic acid when trying for "
                "a baby, B12 on a vegan diet, and iron or calcium if a blood test shows you're low. Ask your doctor "
                "before starting.",
        "safe": "Generally, yes, at the recommended dose, but more isn't better: high doses of vitamins A, D and E or "
                "iron can be harmful, and some supplements interact with medicines. Check with a doctor or "
                "pharmacist first.",
        "works": "They help if you're low on something: a multivitamin won't prevent disease in people who eat well, but "
                 "vitamin D, B12 or iron make a real difference when a blood test shows a deficiency.",
        "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "plant", "plants"],
    },
    "health.immune": {
        "can:cold weather|being cold|wet hair|cold air|go outside|going outside|outside|the cold|getting cold": "Not "
            "directly: colds and flu are caused by viruses, not cold air or wet hair. They spread more in winter "
            "because people crowd indoors, and cold, dry air may help the viruses survive.",
    },
    "health.sun": {
        "need": "Yes, up to 80% of UV rays get through clouds, so wear broad-spectrum SPF 30 or higher whenever you're "
                "outside for more than a few minutes, even on cloudy or cool days, and reapply every 2 hours or after "
                "swimming.",
        "safe:kid*|child*|bab*|toddler*|son|daughter": "Yes, sunscreen is safe for children over 6 months: use "
            "broad-spectrum SPF 30 or higher, ideally a mineral one with zinc oxide for sensitive skin. Keep babies "
            "under 6 months in the shade, with hats and light clothing.",
    },
    "health.dental": {
        "need:floss*": "Yes, flossing once a day cleans between your teeth where a brush can't reach, which helps "
                       "prevent gum disease and cavities there. Interdental brushes or a water flosser work well too.",
        "need:dentist*|checkup*|check up|cleaning": "Yes, a checkup and cleaning every 6 to 12 months catches "
            "cavities and gum disease early, when they're quick and cheap to fix. Your dentist will tell you how "
            "often you need to come back.",
    },
    "health.back_pain": {
        "okay:exercis*|walk*|work out|working out|gym|yoga|stretch*|run*|swim*|pilates": "Yes, gentle movement "
            "usually helps back pain more than rest: walking, swimming, yoga and easy stretches keep you loose. Skip "
            "heavy lifting until it eases, and see a doctor if it follows a fall or comes with numbness.",
    },
    "fitness.home_workout": {
        "works": "Yes, home workouts work: bodyweight moves like squats, push-ups, lunges and planks, done three times "
                 "a week with a few more reps over time, build real strength and fitness without a gym.",
        "can:get fit|build muscle|lose weight|get in shape|work out|exercise|stay fit|get strong*|tone": "Yes, you can "
            "get fit at home: bodyweight moves like squats, push-ups, lunges and planks, done three times a week with "
            "a few more reps over time, build real strength without a gym.",
    },
    "fitness.muscle": {
        "safe": "Yes, lifting weights is safe for most people when you learn good form with light weights, warm up, "
                "add weight gradually and rest each muscle group a day or two between sessions. A session or two "
                "with a trainer helps you start right.",
        "safe:teen*|kid*|child*|young*|year old*|son|daughter": "Yes, strength training is safe and good for teens "
            "when it's supervised and form comes first: start with bodyweight moves and light weights for 8 to 15 "
            "reps, and save max lifts for later. It doesn't stunt growth.",
    },
    "fitness.muscle_food": {
        "need:shake*|powder*|supplement*|whey|creatine": "No, most people get enough protein from food: aim for about "
            "1.6 g per kg of body weight a day from eggs, chicken, fish, Greek yogurt, beans and tofu. A shake is just "
            "a handy way to top up.",
    },
    "fitness.running": {
        "healthy": "Yes, running is great for your heart, lungs, bones and mood, and even 5 to 10 minutes a day lowers "
                   "the risk of heart disease. Start with walk-run intervals and build up gradually so your joints "
                   "keep up.",
        "healthy:knee*|joint*": "Yes, running doesn't wear out healthy knees: studies find recreational runners get "
            "knee arthritis less often than non-runners. Build mileage by about 10% a week, wear supportive shoes and "
            "strengthen your hips and thighs.",
        "safe:rain*|wet": "Yes, running in the rain is safe as long as there's no thunder or lightning: wear a light "
            "water-resistant layer and a cap, watch for slippery surfaces, and change into dry clothes soon after.",
        "okay:every day|daily|each day": "Yes, plenty of runners run daily, but build up to it and keep most runs "
            "easy. Beginners do best with 3 or 4 runs a week and a rest or cross-training day in between.",
    },
    "fitness.yoga": {
        "healthy": "Yes, yoga builds flexibility, strength and balance, eases stress and can help back pain. Two or "
                   "three 20 to 30 minute sessions a week are enough to feel the difference.",
        "hard": "No, yoga is easy to start at any fitness level: try a beginner or hatha class, use blocks and straps, "
                "and skip any pose that hurts. Flexibility comes from practicing, so you don't need it to begin.",
    },
    "fitness.flexibility": {
        "should:before|warm*|run*|workout*|exercis*|gym|lift*": "Yes, but keep it dynamic before exercise: 5 minutes "
            "of leg swings, arm circles and walking lunges. Save long static stretches for after your workout, when "
            "your muscles are warm.",
        "need": "Yes, stretching a few times a week keeps your joints moving freely and helps with posture and "
                "stiffness, especially as you get older. Hold each stretch for 20 to 30 seconds without bouncing.",
    },
    "fitness.recovery": {
        "okay:sore*|work out|working out|exercis*|train*|gym|lift*|run*": "Yes, light activity like walking, easy "
            "cycling or yoga actually helps soreness fade; just give the sore muscles a day or two off from hard "
            "work, or train a different muscle group. It usually eases within 2 to 3 days.",
    },
    "fitness.apps": {
        "worth": "Yes, for many people: apps like Nike Training Club (free), Strava or a couch-to-5K plan give you "
                 "structure and show your progress, which keeps you going. Try the free versions before paying for a "
                 "subscription.",
    },
    "fitness.walking": {
        "healthy": "Yes, brisk walking is real exercise: 30 minutes five days a week meets the 150-minute weekly "
                   "guideline and lowers the risk of heart disease, type 2 diabetes and depression.",
        "enough": "Yes, for general health: 150 minutes of brisk walking a week meets the activity guideline. Add two "
                  "short strength sessions a week, like squats, push-ups and lunges, to keep muscles and bones strong.",
    },
    "fitness.warmup": {
        "need": "Yes, 5 to 10 minutes of easy cardio and dynamic moves like leg swings and arm circles raises your "
                "heart rate and loosens your muscles, which helps you perform better and may lower your risk of "
                "injury.",
    },
    "fitness.hiit": {
        "safe": "Generally, yes, for healthy people who build up to it: start with one or two short sessions a week, "
                "like 20 seconds hard and 40 seconds easy, and keep good form. Check with a doctor first if you have "
                "heart problems.",
    },
    "fitness.weight_loss": {
        "can:without exercis*|no exercise|without working out|without the gym|without going to the gym|just diet*"
        "|only diet*|by diet*": "Yes, diet matters most for weight loss: a steady deficit of about 500 calories a "
            "day loses roughly 0.5 kg (1 lb) a week. Exercise still helps you keep it off and protects muscle, so add "
            "walking if you can.",
    },
    "sleep.snoring": {
        "safe": "Usually, yes: occasional snoring is common and harmless, especially with a cold or after alcohol. "
                "Loud snoring every night with gasping, pauses in breathing or daytime sleepiness can mean sleep "
                "apnea, so see a doctor about that.",
    },
}
