"""Health: vitamins and minerals by nutrient and aspect. For each nutrient in NUTRIENTS, which foods
supply it ("Which foods are high in iron?", "How can I get more vitamin D?") and the signs you're low
("What are the signs of B12 deficiency?"). Plus when to take vitamins, choosing a multivitamin,
gummy vitamins, getting everything from food, and B12 on a vegan diet.

What a nutrient does ("What does vitamin C do?") is the glossary's, whether to take one ("Should I
take vitamin D?") the verdicts', and lists of vitamins or of vitamins for older adults the examples
rows'. Fiber and protein foods have entries in school/ and food/.
"""

from ._shared import PETS, is_yesno

# name: (the words that name it, foods that supply it, signs you're low)
NUTRIENTS = {
    "vitamin_d": (
        ["vitamin d", "vitamin d3", "vitamin d2", "vit d"],
        "Oily fish like salmon, sardines and mackerel, egg yolks, and fortified milk, plant milks, cereals and orange "
        "juice are the main food sources, but food rarely covers it: 10 to 30 minutes of midday sun on bare arms a "
        "few times a week makes most of it, and many people take 10 to 25 mcg (400 to 1,000 IU) a day in winter.",
        "Low vitamin D often has no clear signs, but it can show up as tiredness, aching bones or muscles, muscle "
        "weakness, getting sick often and low mood, especially in winter. A simple blood test confirms it, and a "
        "daily supplement of 10 to 25 mcg (400 to 1,000 IU) usually fixes it within a few months."),
    "vitamin_c": (
        ["vitamin c", "vit c", "ascorbic acid"],
        "Bell peppers (red ones most of all), kiwis, oranges and other citrus, strawberries, broccoli, Brussels "
        "sprouts, papaya, guava and tomatoes are all rich in vitamin C, and one orange or half a red pepper covers "
        "most adults' daily 75 to 90 mg. Eat some of them raw, since cooking destroys part of it.",
        "Real deficiency (scurvy) is rare today, but low vitamin C shows up as tiredness, bleeding gums, easy "
        "bruising, slow-healing cuts, dry skin and aching joints. A serving or two a day of citrus, kiwi, berries or "
        "peppers fixes it."),
    "b12": (
        ["b12", "b 12", "vitamin b12", "vitamin b 12", "cobalamin"],
        "B12 comes almost only from animal foods: clams, liver, salmon, tuna, beef, eggs, milk, yogurt and cheese. "
        "Vegans need fortified foods like plant milks, breakfast cereals and nutritional yeast every day, or a "
        "supplement, since plants don't provide it.",
        "Low B12 causes tiredness, weakness, pale skin, a sore tongue, pins and needles in the hands and feet, and "
        "memory or mood problems. It's most common in vegans, people over 50 and people on metformin or acid "
        "reducers; a blood test confirms it, and supplements or injections fix it."),
    "iron": (
        ["iron"],
        "Red meat, liver, chicken, fish and shellfish have the most easily absorbed iron, and beans, lentils, tofu, "
        "spinach, pumpkin seeds and fortified cereals add plant iron. Eat plant sources with vitamin C, like peppers "
        "or citrus, to absorb more, and keep tea and coffee away from iron-rich meals.",
        "Low iron (anemia) shows up as tiredness, pale skin, shortness of breath, dizziness, cold hands and feet, "
        "headaches and brittle nails, and it's common in women with heavy periods, in pregnancy and in vegetarians. "
        "A blood test confirms it; don't take iron pills without one, since too much is harmful."),
    "calcium": (
        ["calcium"],
        "Milk, yogurt and cheese are the richest sources, plus fortified plant milks and orange juice, tofu set "
        "with calcium, canned sardines and salmon with the bones, almonds, kale, broccoli and bok choy. Most adults "
        "need about 1,000 mg a day, roughly three servings of dairy or fortified alternatives.",
        "Low calcium rarely causes symptoms at first, but over the years it weakens bones and raises the risk of "
        "osteoporosis and fractures; a severe lack can cause muscle cramps and tingling fingers. About 1,000 mg a "
        "day, with enough vitamin D to absorb it, protects your bones."),
    "potassium": (
        ["potassium"],
        "Bananas are famous for it, but potatoes and sweet potatoes, beans and lentils, spinach, avocados, dried "
        "apricots, yogurt, salmon, tomatoes and oranges have as much or more. Most adults need about 2,600 to 3,400 "
        "mg a day, which plenty of fruit and vegetables covers.",
        "Low potassium causes muscle weakness and cramps, tiredness, constipation and, when severe, an irregular "
        "heartbeat. It usually comes from vomiting, diarrhea or water pills rather than diet, so see a doctor for a "
        "blood test if you suspect it."),
    "magnesium": (
        ["magnesium"],
        "Pumpkin and chia seeds, almonds, cashews, spinach, black beans, edamame, whole grains like brown rice and "
        "oats, avocados, bananas and dark chocolate are all good sources. Adults need about 310 to 420 mg a day.",
        "Low magnesium can cause muscle cramps and twitches, tiredness, weakness, poor sleep and, when severe, an "
        "irregular heartbeat. It's more common with heavy drinking, diabetes and some medicines; a doctor can check "
        "it with a blood test."),
    "zinc": (
        ["zinc"],
        "Oysters are the richest source by far, followed by beef, crab, pork, chicken, beans, chickpeas, pumpkin "
        "seeds, cashews, yogurt and fortified cereals. Adults need about 8 to 11 mg a day.",
        "Low zinc can mean getting sick often, slow-healing wounds, hair loss, a dulled sense of taste or smell and "
        "a poor appetite. It's uncommon with a varied diet and more likely in vegans and people with digestive "
        "conditions."),
    "folate": (
        ["folate", "folic acid", "vitamin b9"],
        "Leafy greens like spinach, asparagus, Brussels sprouts and broccoli, beans, lentils and chickpeas, avocado, "
        "oranges, and fortified bread and cereals are good sources. Anyone who could get pregnant should also take "
        "400 mcg of folic acid a day.",
        "Low folate causes tiredness, weakness, pale skin, a sore tongue and irritability, and in pregnancy it "
        "raises the risk of birth defects, which is why 400 mcg of folic acid a day is advised before and during "
        "pregnancy."),
    "vitamin_a": (
        ["vitamin a", "beta carotene"],
        "Sweet potatoes, carrots, pumpkin, spinach, kale, red peppers, mangoes and cantaloupe give beta-carotene, "
        "which your body turns into vitamin A, while liver, eggs, milk and cheese provide it directly. A varied diet "
        "covers it, and high-dose supplements aren't needed.",
        "Low vitamin A first shows up as poor night vision and dry eyes, along with dry skin and more infections. "
        "It's rare in countries with a varied diet."),
    "vitamin_k": (
        ["vitamin k", "vitamin k2"],
        "Leafy greens like kale, spinach, collards and Swiss chard are the richest sources, followed by broccoli, "
        "Brussels sprouts, cabbage, natto and vegetable oils. If you take warfarin, keep your intake steady rather "
        "than avoiding them.",
        "Low vitamin K is rare in adults, but it shows up as easy bruising and bleeding, like nosebleeds, bleeding "
        "gums or heavy periods. Newborns get a vitamin K shot at birth for this reason."),
    "vitamin_e": (
        ["vitamin e"],
        "Sunflower seeds, almonds and hazelnuts, peanut butter, sunflower and wheat germ oils, spinach, avocado and "
        "red peppers are the best sources, and a small handful of almonds gives about half of a day's 15 mg.",
        "Low vitamin E is rare and usually comes from conditions that block fat absorption; it can cause muscle "
        "weakness, numbness and vision problems."),
    "omega_3": (
        ["omega 3", "omega 3s", "omega threes", "omega 3 fatty acids", "fish oil"],
        "Oily fish like salmon, mackerel, sardines, herring and trout are the best sources, so aim for two portions "
        "a week. For plant omega-3, eat walnuts, chia seeds, ground flaxseed, hemp seeds and soybeans.",
        "Low omega-3 has no clear symptoms of its own, though dry skin and eyes are often linked to it. If you rarely "
        "eat oily fish, a fish or algae oil supplement fills the gap."),
}

FOODS_ASK = ["food", "foods", "source", "sources", "high in", "rich in", "full of", "contain", "contains",
             "where can i get", "where do i get", "how can i get more", "how do i get more", "get more", "get enough",
             "getting enough", "eat", "eating", "naturally", "natural source*", "best way to get", "fruit", "fruits",
             "vegetable*", "diet", "meals"]

LOW_ASK = ["deficien*", "signs", "sign of", "symptom*", "low in", "low on", "not enough", "lacking", "lack of",
           "too little", "low level*", "am i low", "if i am low", "running low", "do not get enough",
           "not getting enough"]

NOT_NUTRIENT = PETS + ["shirt*", "clothes", "wrinkle*", "steam iron", "ironing", "iron a", "iron my", "golf",
                       "cast iron", "iron man", "iron maiden", "pan", "pans", "skillet*", "oxide", "sunscreen",
                       "roof*", "galvaniz*", "metal*", "faucet*", "shower*", "kettle", "limescale", "deposit*",
                       "buildup", "build up", "hard water", "plant*", "garden*", "soil", "fertiliz*", "lawn",
                       "baby", "babies", "infant*", "toddler*"]


# Asks with an entry of their own: B12 on a vegan diet is health.vitamins.vegan_b12.
EXTRA_NOT = {"b12": ["vegan", "vegans", "plant based", "vegetarian*"]}


def _entries():
    out = []
    for key, (names, foods, low) in sorted(NUTRIENTS.items()):
        out.append({"id": "health.nutrient.%s.foods" % key,
                    "any": FOODS_ASK,
                    "also": [names],
                    "not": NOT_NUTRIENT + LOW_ASK + EXTRA_NOT.get(key, []) + [
                        "what does", "what is", "too much", "overdose", "side effect*", "should i take",
                        "do i need to take", "supplement*", "pill*"],
                    "answers": [foods],
                    "ask": ""})
        out.append({"id": "health.nutrient.%s.low" % key,
                    "any": LOW_ASK,
                    "also": [names],
                    "not": NOT_NUTRIENT + ["too much", "overdose", "side effect*", "soil", "plant*"],
                    "answers": [low],
                    "ask": ""})
    return out


def _vegan_b12(turn, ctx):
    lead = "Yes: " if is_yesno(turn) else ""
    return (lead + "B12 is found almost only in animal foods, so vegans should take a supplement, about 25 to 100 mcg "
            "a day or 2,000 mcg once a week, or eat B12-fortified foods like plant milks, cereals and nutritional "
            "yeast every day. Vegetarians who eat eggs and dairy often get enough, but a yearly blood test is worth "
            "it, since low B12 develops slowly and can damage nerves.")


def _from_food(turn, ctx):
    lead = "Most people can. " if is_yesno(turn) else ""
    return (lead + "A varied diet with plenty of fruit, vegetables, whole grains, dairy or fortified alternatives "
            "and protein covers almost every vitamin and mineral, and food brings fiber that pills don't. The common "
            "gaps are vitamin D in winter, B12 for vegans and people over 50, folic acid when trying for a baby, and "
            "iron for some women; a blood test tells you if you need a supplement.")


ENTRIES = _entries() + [
    {"id": "health.vitamins.best_time",
     "any": ["best time", "what time", "time of day", "when should i take", "when to take", "when is the best",
             "morning or night", "morning or at night", "night or morning", "with food", "with a meal",
             "empty stomach", "before bed", "at night", "in the morning"],
     "also": [["vitamin*", "multivitamin*", "supplement*", "fish oil", "omega 3", "magnesium", "iron pill*",
               "iron supplement*", "calcium", "zinc", "b12", "probiotic*"]],
     "not": PETS + ["sunscreen", "sun", "sunlight", "outside", "workout*", "exercise", "baby", "babies"],
     "answers": ["With a meal is usually best, often breakfast or lunch: vitamins A, D, E and K and fish oil absorb "
                 "better with some fat, and food helps avoid an upset stomach. Iron absorbs best on an empty stomach "
                 "with vitamin C, away from calcium and coffee, and magnesium suits the evening if it relaxes you. "
                 "Most of all, pick a time you'll remember every day."],
     "ask": ""},
    {"id": "health.vitamins.choose_multivitamin",
     "any": ["what should i look for", "look for", "choose", "choosing", "pick", "best multivitamin",
             "good multivitamin", "which multivitamin", "brand", "brands", "recommend", "worth the money",
             "expensive"],
     "also": [["multivitamin*", "multi vitamin*", "a multi"]],
     "not": PETS + ["kid*", "child*", "baby", "babies", "toddler*", "dog", "cat"],
     "answers": ["Pick one made for your age and sex, since women's formulas under 50 add iron and 50-plus ones add "
                 "more B12 and vitamin D with less iron, and look for about 100% of the daily value for most "
                 "nutrients rather than mega-doses. A USP Verified or NSF seal means it contains what the label "
                 "says, and store brands like Kirkland or Nature Made work as well as pricey ones."],
     "ask": ""},
    {"id": "health.vitamins.gummies",
     "any": ["gummy", "gummies", "chewable", "chewables"],
     "also": [["vitamin*", "multivitamin*", "supplement*"]],
     "not": PETS + ["bear*", "candy", "recipe*", "make"],
     "answers": ["They work if you take them, but most gummies have fewer nutrients than tablets, often skip iron "
                 "and calcium, add 2 to 8 g of sugar per serving, and their doses are less reliable because vitamins "
                 "break down in the gummy over time. If they're what you'll actually take every day, they're fine; "
                 "just store them out of kids' reach, since they look like candy."],
     "ask": ""},
    {"id": "health.vitamins.from_food",
     "any": ["from food", "from my diet", "from diet", "from a healthy diet", "from a good diet", "from what i eat",
             "from eating", "food alone", "diet alone", "through food", "through diet", "instead of pills",
             "instead of supplements"],
     "also": [["vitamin*", "multivitamin*", "supplement*", "nutrients", "minerals"]],
     "not": PETS + ["baby", "babies", "infant*", "toddler*"],
     "answers": [_from_food],
     "ask": ""},
    {"id": "health.vitamins.vegan_b12",
     "any": ["vegan", "vegans", "plant based", "vegetarian", "vegetarians", "do not eat meat"],
     "also": [["b12", "b 12", "vitamin b12"]],
     "not": PETS,
     "answers": [_vegan_b12],
     "weight": 0.05,
     "ask": ""},
]
