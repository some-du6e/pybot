"""Health: vitamins and minerals by nutrient and aspect. For each nutrient in NUTRIENTS, the signs you're
low ("What are the signs of B12 deficiency?") and, for B12, iron and calcium, which foods supply it
("Which foods are high in iron?"); food sources of the other vitamins and minerals are the school
table school.nutrition.nutrient_foods. Plus when to take vitamins, choosing a multivitamin,
gummy vitamins, getting everything from food, and B12 on a vegan diet.

What a nutrient does ("What does vitamin C do?") is the glossary's, whether to take one ("Should I
take vitamin D?") the verdicts', and lists of vitamins or of vitamins for older adults the examples
rows'. Fiber and protein foods have entries in school/ and food/.
"""

from ._shared import PETS, is_yesno

# name: (the words that name it, foods that supply it, signs you're low). Foods are None where the
# school table school.nutrition.nutrient_foods already answers "which foods are high in X?".
NUTRIENTS = {
    "vitamin_d": (
        ["vitamin d", "vitamin d3", "vitamin d2", "vit d"],
        None,
        "Low vitamin D often has no clear signs, but it can show up as tiredness, aching bones or muscles, muscle "
        "weakness, getting sick often and low mood, especially in winter. A simple blood test confirms it, and a "
        "daily supplement of 10 to 25 mcg (400 to 1,000 IU) usually fixes it within a few months."),
    "vitamin_c": (
        ["vitamin c", "vit c", "ascorbic acid"],
        None,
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
        None,
        "Low potassium causes muscle weakness and cramps, tiredness, constipation and, when severe, an irregular "
        "heartbeat. It usually comes from vomiting, diarrhea or water pills rather than diet, so see a doctor for a "
        "blood test if you suspect it."),
    "magnesium": (
        ["magnesium"],
        None,
        "Low magnesium can cause muscle cramps and twitches, tiredness, weakness, poor sleep and, when severe, an "
        "irregular heartbeat. It's more common with heavy drinking, diabetes and some medicines; a doctor can check "
        "it with a blood test."),
    "zinc": (
        ["zinc"],
        None,
        "Low zinc can mean getting sick often, slow-healing wounds, hair loss, a dulled sense of taste or smell and "
        "a poor appetite. It's uncommon with a varied diet and more likely in vegans and people with digestive "
        "conditions."),
    "folate": (
        ["folate", "folic acid", "vitamin b9"],
        None,
        "Low folate causes tiredness, weakness, pale skin, a sore tongue and irritability, and in pregnancy it "
        "raises the risk of birth defects, which is why 400 mcg of folic acid a day is advised before and during "
        "pregnancy."),
    "vitamin_a": (
        ["vitamin a", "beta carotene"],
        None,
        "Low vitamin A first shows up as poor night vision and dry eyes, along with dry skin and more infections. "
        "It's rare in countries with a varied diet."),
    "vitamin_k": (
        ["vitamin k", "vitamin k2"],
        None,
        "Low vitamin K is rare in adults, but it shows up as easy bruising and bleeding, like nosebleeds, bleeding "
        "gums or heavy periods. Newborns get a vitamin K shot at birth for this reason."),
    "vitamin_e": (
        ["vitamin e"],
        None,
        "Low vitamin E is rare and usually comes from conditions that block fat absorption; it can cause muscle "
        "weakness, numbness and vision problems."),
    "omega_3": (
        ["omega 3", "omega 3s", "omega threes", "omega 3 fatty acids", "fish oil"],
        None,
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
        if foods:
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
                    "not": NOT_NUTRIENT + ["too much", "overdose", "side effect*"],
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
    {"id": "health.supplements.regulated",
     "any": ["regulated", "regulate", "regulation*", "fda", "approve", "approved", "approval", "third party tested",
             "tested for", "trustworthy", "trust the label", "what is in them", "contain what", "what the label says",
             "safety tested", "checked for safety", "legit"],
     "also": [["supplement*", "vitamin*", "multivitamin*", "fish oil", "probiotic*", "herbal", "protein powder*"]],
     "not": PETS + ["food", "foods", "kid*", "child*", "blood sugar", "regulate my"],
     "weight": 0.1,
     "answers": ["Only loosely: in the US the FDA doesn't approve supplements before they're sold, so makers are "
                 "responsible for their own safety and labels, and tests regularly find products with more, less or "
                 "different ingredients than claimed. Look for a USP Verified, NSF Certified or ConsumerLab seal, "
                 "which means an independent lab checked the contents, and be wary of big health claims."],
     "ask": ""},
    {"id": "health.supplements.interactions",
     "any": ["interact*", "interfere*", "mix with", "combine with", "with my medication*", "with my medicine*",
             "with my meds", "with my prescription*", "with medication*", "with medicines", "with blood thinner*",
             "with birth control", "safe to take with", "take them with", "take it with my"],
     "also": [["supplement*", "vitamin*", "multivitamin*", "fish oil", "herbal", "st john", "turmeric", "calcium",
               "iron", "magnesium", "melatonin", "ginkgo", "probiotic*"]],
     "not": PETS + ["food", "foods", "coffee", "alcohol", "grapefruit", "kid*", "child*"],
     "answers": ["Yes, some do. St John's wort weakens birth control, antidepressants and many other drugs; vitamin K "
                 "and high-dose fish oil, ginkgo or turmeric affect blood thinners like warfarin; and calcium, iron "
                 "and magnesium block thyroid pills and some antibiotics taken at the same time. Show your pharmacist "
                 "or doctor everything you take, supplements included, before starting something new."],
     "ask": ""},
    {"id": "health.supplements.blood_thinners",
     "any": ["blood thinner", "blood thinners", "warfarin", "coumadin", "eliquis", "xarelto", "apixaban",
             "rivaroxaban", "anticoagulant*", "clopidogrel", "plavix"],
     "also": [["supplement*", "vitamin*", "multivitamin*", "fish oil", "omega 3*", "omega*", "turmeric", "ginkgo",
               "garlic pill*", "garlic supplement*", "herbal", "st john*", "green tea extract", "cod liver oil"]],
     "not": PETS,
     "weight": 0.05,
     "answers": ["Possibly, so ask your pharmacist or doctor before taking your next dose of either. Vitamin K "
                 "counteracts warfarin, so your intake has to stay steady or stop, and fish oil, vitamin E, "
                 "turmeric, ginkgo and garlic pills can all add to the bleeding risk of any blood thinner. Newer "
                 "drugs such as Eliquis and Xarelto aren't affected by vitamin K, but the bleeding risk still "
                 "counts."],
     "ask": ""},
    {"id": "health.vitamins.vegetarian",
     "any": ["vegetarian", "vegetarians", "vegan", "vegans", "plant based", "do not eat meat", "does not eat meat",
             "stopped eating meat", "gave up meat", "no meat"],
     "also": [["supplement*", "vitamin*", "multivitamin*", "deficien*", "nutrient*", "iron", "missing out",
               "lacking", "enough protein and", "what should i take", "what should she take", "what should he take"]],
     "not": PETS + ["b12", "b 12", "recipe*", "meal*", "restaurant*", "protein powder*"],
     "answers": ["Iron, B12, vitamin D, zinc and omega-3s are the usual gaps on a meat-free diet, and a shortage of "
                 "iron or B12 often shows up as tiredness, especially in teenage girls, who also lose iron through "
                 "periods. A quick blood test tells you which one, if any, is low; B12 is the supplement most "
                 "vegetarians end up needing, and iron goes further when beans, lentils, tofu or fortified cereal "
                 "are eaten with vitamin C."],
     "ask": ""},
    {"id": "health.vitamins.vitamin_d_dose",
     "any": ["vitamin d", "vit d", "vitamin d3", "d3"],
     "also": [["how much", "dose", "dosage", "iu", "mcg", "should i take", "do i need", "need to take", "winter",
               "supplement*", "worth taking", "pill*", "every day", "daily"]],
     "not": PETS + ["too much", "overdose", "overdo*", "toxic*", "dangerous", "harmful", "upper limit", "how much is too",
                    "foods", "food", "eat", "deficien*", "low vitamin d",
                    "symptom*", "sign*", "kid*", "child*", "baby", "babies", "infant*", "with k2", "and k2"],
     "weight": 0.1,
     "answers": ["Most adults need 600 IU (15 mcg) of vitamin D a day, or 800 IU (20 mcg) after 70, and a supplement "
                 "makes sense in winter or if you get little sun, since food rarely covers it. Many doctors suggest "
                 "1,000 to 2,000 IU of D3 a day, taken with a meal; a blood test shows whether you need more."],
     "ask": ""},
    {"id": "health.vitamins.vitamin_d_too_much",
     "any": ["vitamin d", "vit d", "vitamin d3", "d3"],
     "also": [["too much", "overdose", "overdo*", "toxic*", "toxicity", "dangerous", "harmful", "upper limit", "how much is too"]],
     "not": PETS,
     "weight": 0.05,
     "answers": ["Yes, though it's hard to do by accident: the safe upper limit for adults is 4,000 IU (100 mcg) a day, "
                 "and toxicity usually comes from 10,000 IU or more for months. Too much raises blood calcium, causing "
                 "nausea, weakness, thirst, frequent peeing and eventually kidney stones, so stick to the label dose "
                 "unless your doctor prescribes more."],
     "ask": ""},
    {"id": "health.nutrient.calcium.no_dairy",
     "any": ["lactose intolerant", "lactose intolerance", "lactose", "no dairy", "dairy free", "without dairy",
             "without milk", "avoid dairy", "can not have dairy", "can not drink milk", "do not drink milk",
             "milk allergy", "allergic to milk", "allergic to dairy"],
     "also": [["calcium"]],
     "not": PETS + ["kid*", "child*", "toddler*", "baby", "babies", "infant*", "vegan", "vegans", "plant based"],
     "weight": 0.1,
     "answers": ["Lactose-free milk has just as much calcium as regular milk, and aged cheeses like cheddar or Parmesan "
                 "and yogurt are naturally low in lactose, so many people handle them fine. Beyond dairy, fortified soy "
                 "or almond milk and orange juice, tofu made with calcium sulfate, sardines or salmon canned with their "
                 "soft bones, kale, bok choy and almonds all count toward the 1,000 mg most adults need."],
     "ask": ""},
    {"id": "health.supplements.probiotics",
     "any": ["probiotic", "probiotics"],
     "not": PETS + ["what are probiotics", "what is a probiotic", "what are probiotic", "foods", "food", "yogurt",
                    "kefir", "fermented", "kid*", "child*", "baby", "babies", "infant*", "with antibiotics",
                    "interact*", "best time", "when to take", "morning or night"],
     "answers": ["For most healthy people they're not essential: the evidence is good mainly for preventing diarrhea "
                 "from antibiotics and for some cases of IBS, and benefits depend on the strain. Fermented foods like "
                 "yogurt with live cultures, kefir, sauerkraut and kimchi are an easy start; if you try a supplement, "
                 "give it about four weeks and stop if you notice no difference."],
     "ask": ""},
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
