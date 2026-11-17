"""Health: what stress does to the body, and eating and drinking under stress. Whether stress
harms your health, stress headaches, a stress-upset stomach, stress eating, foods that help, and
a drink to unwind.

Each entry needs a stress word (`also`), so a headache or stomach ache alone stays with the
symptom entries. Stress and sleep belong to the sleep entries (docs/health.md)."""

from ._shared import KIDS, OTHER_SENSE, PETS, SLEEP, has, is_yesno

STRESS = ["stress", "stressed", "stressful", "stressed out", "anxious", "anxiety", "overwhelm*", "worried",
          "worrying", "nervous", "tense"]


def _effects(turn, ctx):
    lead = "Yes, long-term stress" if is_yesno(turn) else "Long-term stress"
    return (lead + " takes a real toll: it can raise your blood pressure, weaken your immune system so you catch "
            "more colds, and cause headaches, stomach problems, muscle tension and poor sleep. Short bursts are "
            "normal and harmless, so the key is giving your body time to recover with exercise, sleep, time outdoors "
            "and slow breathing.")


def _headache(turn, ctx):
    lead = "Very likely: stress" if is_yesno(turn) else "Stress"
    return (lead + " is one of the most common causes of tension headaches, which feel like a tight band around "
            "your head, because it tightens the muscles in your neck, shoulders and scalp. Gentle neck stretches, a "
            "warm compress, water, regular meals and screen breaks help, plus ibuprofen or paracetamol if needed. "
            "See a doctor if they're severe or happen most days.")


def _stomach(turn, ctx):
    lead = "Yes, very likely: your" if is_yesno(turn) else "Your"
    return (lead + " gut and brain are closely linked, so stress often shows up as stomach aches, nausea, cramps, "
            "heartburn or a dash to the bathroom. Smaller, regular meals, less coffee, alcohol and greasy food, and "
            "slow belly breathing help settle it. See a doctor if the pain is severe, keeps coming back or comes "
            "with weight loss.")


def _alcohol(turn, ctx):
    lead = "Now and then, yes, but " if is_yesno(turn) else ""
    body = ("alcohol is a poor stress reliever: it calms you for an hour or two, then disrupts your sleep and can "
            "leave you more anxious the next day, and drinking to cope easily becomes a habit. A walk, a warm bath, "
            "herbal tea or a call with a friend work better, so keep alcohol to the occasional glass.")
    return lead + body if lead else body[0].upper() + body[1:]


ENTRIES = [
    {"id": "health.stress.effects",
     "any": ["make you sick", "make me sick", "making me sick", "made me sick", "affect my health",
             "affect your health", "affects your health", "affecting my health", "bad for your health",
             "bad for my health", "harm your health", "hurt your health", "effects of stress", "effect of stress",
             "stress affect", "stress affects", "stress do to", "stress does to", "physical effects",
             "health effects", "affect your body", "affect my body", "do to your body", "do to my body",
             "bad for you", "bad for me", "dangerous", "harmful", "make you ill", "make me ill",
             "weaken your immune", "immune system"],
     "also": [STRESS],
     "not": OTHER_SENSE + PETS + KIDS + SLEEP + ["headache*", "migraine*", "stomach*", "tummy", "nausea", "gut",
                                                 "eat*", "food*", "heart rac*", "racing heart", "heart pound*",
                                                 "palpitation*", "hair", "skin", "acne", "weight", "period*",
                                                 "pregnan*", "baby", "alcohol", "drink*", "wine", "smok*",
                                                 "caffeine", "coffee", "exercise", "workout*", "test anxiety",
                                                 "exam*", "driv*", "fly", "flying", "travel*"],
     "answers": [_effects],
     "ask": ""},

    {"id": "health.stress.headaches",
     "any": ["headache*", "migraine*", "head hurts", "head aches", "head is pounding", "tension headache*"],
     "also": [STRESS],
     "not": OTHER_SENSE + PETS + KIDS + ["what is a migraine", "medication", "aura", "pregnan*"],
     "weight": 0.05,
     "answers": [_headache],
     "ask": ""},

    {"id": "health.stress.stomach",
     "any": ["stomach*", "tummy", "nausea", "nauseous", "digestion", "digestive", "upset stomach",
             "butterflies in my stomach", "ibs", "bloating", "bloated", "diarrhea", "heartburn", "indigestion",
             "feel sick to my stomach", "knot in my stomach", "knots in my stomach"],
     "also": [STRESS],
     "not": OTHER_SENSE + PETS + KIDS + ["food poisoning", "pregnan*", "flu", "virus", "bug", "ate something",
                                         "eat*", "food*", "diet", "gut health", "probiotic*", "stomach flu",
                                         "flat stomach", "stomach fat", "abs", "crunches", "sleep on my stomach",
                                         "sleeping on my stomach"],
     "weight": 0.05,
     "answers": [_stomach],
     "ask": ""},

    {"id": "health.stress.eating",
     "any": ["stress eat*", "emotional eat*", "eat when i am stressed", "eat when stressed", "eating when stressed",
             "eat when i am anxious", "eat when i am sad", "comfort eat*", "binge eat*", "overeat*",
             "eating too much", "eat too much", "keep snacking", "snacking too much", "snack too much", "snacking",
             "junk food", "cravings", "crave sugar", "craving sugar", "craving junk", "eat my feelings"],
     "also": [STRESS + ["emotional*", "bored", "boredom", "sad", "upset", "feelings"]],
     "not": PETS + KIDS + ["healthy snack*", "snack ideas", "what snacks", "which snacks", "recipe*", "party",
                           "what should i eat", "what to eat", "what can i eat", "what foods", "which foods",
                           "best foods", "good foods", "foods that",
                           "pregnan*", "my husband", "my wife", "my partner"],
     "weight": 0.05,
     "answers": ["Pause before you eat and ask whether you're hungry or just stressed. If it's stress, wait ten minutes "
                 "and do something else first, like a short walk, a glass of water or texting a friend. Keep "
                 "tempting snacks out of easy reach, stock easy swaps like fruit, nuts or yogurt, and eat regular "
                 "meals, since getting too hungry makes cravings worse."],
     "ask": ""},

    {"id": "health.stress.foods",
     "any": ["foods that help", "foods that reduce", "foods for stress", "foods to reduce", "foods that relieve",
             "food for stress", "foods help with stress", "foods for anxiety", "foods that calm", "calming foods",
             "eat to reduce stress", "eat to feel less stressed", "what should i eat", "what can i eat",
             "diet for stress", "drinks that help", "drinks for stress", "foods help", "food help", "foods can help",
             "any foods", "foods or drinks", "best foods", "foods to eat", "food to eat", "good foods"],
     "also": [STRESS + ["relax*", "calm*", "mood"]],
     "not": PETS + KIDS + OTHER_SENSE + ["stress eat*", "snacking", "binge*", "overeat*", "sleep", "bedtime",
                                         "before bed", "workout", "exercise", "muscle", "weight", "pregnan*",
                                         "headache*", "stomach*", "nausea", "exam*", "test", "study*"],
     "weight": 0.05,
     "answers": ["No food cures stress, but some help steady your mood: oily fish like salmon, leafy greens, nuts and "
                 "seeds for magnesium, oats and other whole grains, berries, yogurt and a little dark chocolate. "
                 "Chamomile tea is calming, and cutting back on caffeine, sugar and alcohol helps more than any single "
                 "superfood."],
     "ask": ""},

    {"id": "health.stress.alcohol",
     "any": ["alcohol", "glass of wine", "a drink", "drink wine", "drinking wine", "drink beer", "a beer",
             "drinking alcohol", "drink alcohol", "a few drinks", "have a drink", "having a drink", "wine to relax",
             "drink to relax", "drinking to relax", "drink to unwind", "drinking to cope", "drink to cope"],
     "also": [STRESS + ["relax*", "unwind*", "calm*", "take the edge off", "cope", "coping"]],
     "not": PETS + KIDS + ["water", "tea", "coffee", "smoothie*", "juice", "milk", "pair*", "recipe*", "cocktail recipe*",
                           "party", "wedding", "pregnan*", "driving", "drive", "medication", "rubbing alcohol"],
     "weight": 0.05,
     "answers": [_alcohol],
     "ask": ""},
]
