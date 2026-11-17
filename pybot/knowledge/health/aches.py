"""Health: everyday aches and symptoms. A sore or stiff neck (desk or slept wrong), toothache,
sensitive teeth, dizziness, and why headaches keep coming back.

Remedies for a headache right now are the topic fallback's (health.headache) and the examples
row health.headache_remedies; stress headaches belong to health.stress.headaches, back pain to the
topic fallback, and dizziness after a run to the fitness entries.
"""

from ._shared import PETS, STRESS_WORDS

WORKOUT = ["workout*", "work out", "working out", "exercis*", "gym", "run", "running", "jog*", "lift*", "lifting",
           "training", "yoga", "swim*", "bike", "cycling", "spin class", "spinning class"]

SLEPT = ("slept", "sleeping", "woke up", "wake up", "waking up", "pillow", "pillows", "in my sleep", "this morning",
         "sleep position")


def _neck(turn, ctx):
    if turn.has_any(SLEPT):
        return ("A neck that's stiff from sleeping awkwardly usually eases within a few days. Keep it moving gently "
                "instead of holding it still, use a warm shower or heat pack for 15 minutes, and take ibuprofen if "
                "needed. To prevent it, sleep on your back or side with one pillow that keeps your head level with "
                "your spine. See a doctor if it comes with fever, a severe headache or numbness.")
    return ("Set your screen at eye level about an arm's length away, keep your shoulders relaxed and elbows near 90 "
            "degrees, and get up every 30 to 60 minutes. Gentle chin tucks, shoulder rolls and slow side-to-side "
            "neck stretches a few times a day help, and a warm compress or ibuprofen eases the ache. See a doctor if "
            "it lasts more than a few weeks or comes with numbness, tingling or weakness in your arms.")


def _headache_causes(turn, ctx):
    if turn.has_any(("screen", "screens", "computer", "laptop", "phone", "monitor", "staring")):
        return ("Very possibly: long stretches at a screen cause eye strain and neck tension, two of the most common "
                "headache triggers. Every 20 minutes look at something 20 feet away for 20 seconds, match the "
                "brightness to the room, keep the screen at eye level an arm's length away, and get up every hour. "
                "If they keep coming, get an eye test, since uncorrected vision is a frequent cause.")
    if turn.has_any(("water", "dehydrat", "dehydrated", "dehydration", "not drinking")):
        return ("Quite possibly: even mild dehydration can bring on a headache, especially in heat or after exercise. "
                "Drink a big glass of water now and keep sipping through the day until your urine is pale yellow; "
                "if the headaches continue once you're drinking enough, look at sleep, skipped meals, caffeine and "
                "screen time, and see a doctor if they're frequent or severe.")
    return ("Frequent headaches usually come from everyday triggers: not drinking enough water, skipped meals, too "
            "little sleep, caffeine wearing off, long stretches at a screen, or tension in the neck and shoulders. "
            "Afternoon ones are often dehydration, eye strain or a late lunch. Keep a short diary of when they hit, "
            "and see a doctor if they're getting worse, wake you up, or come with vision changes or a stiff neck.")


ENTRIES = [
    {"id": "health.ache.neck",
     "any": ["neck pain", "neck hurts", "neck is hurting", "stiff neck", "sore neck", "neck ache", "neck is stiff",
             "neck is sore", "crick in my neck", "neck and shoulder pain", "neck and shoulders hurt",
             "neck and shoulders are", "tech neck", "text neck", "pain in my neck"],
     "not": PETS + ["giraffe*", "guitar", "bottleneck", "turtleneck*", "neckline*", "necklace*", "tie", "pain in the neck",
                    "fever", "meningitis"],
     "answers": [_neck],
     "ask": ""},
    {"id": "health.ache.toothache",
     "any": ["toothache*", "tooth ache*", "tooth hurts", "tooth is hurting", "tooth pain", "teeth hurt", "sore tooth",
             "aching tooth", "tooth is killing me", "tooth is throbbing", "throbbing tooth", "pain in my tooth",
             "pain in my teeth"],
     "not": PETS + ["sensitive", "sensitivity", "wisdom", "braces", "whiten*", "baby teeth", "teething"],
     "answers": ["Rinse with warm salt water, floss gently around the tooth to clear any trapped food, and take "
                 "ibuprofen or paracetamol for the pain; a cold compress on your cheek helps with swelling. Avoid very "
                 "hot, cold or sugary food, and book a dentist appointment soon, urgently if your face swells, you "
                 "have a fever or the pain keeps you up at night."],
     "ask": ""},
    {"id": "health.ache.sensitive_teeth",
     "any": ["sensitive teeth", "teeth are sensitive", "teeth are so sensitive", "tooth sensitivity",
             "teeth sensitivity", "sensitive tooth", "teeth hurt when i drink", "teeth hurt when i eat",
             "hurts when i drink cold", "hurts when i eat cold", "sensitive to cold", "sensitive to hot",
             "teeth so sensitive", "tooth so sensitive", "teeth sensitive", "sensitive to sweets",
             "sensitive to sugar"],
     "also": [["teeth", "tooth", "sensitive teeth", "sensitive tooth", "tooth sensitivity", "teeth sensitivity"]],
     "not": PETS + ["skin", "eyes", "ears", "whiten*"],
     "answers": ["Switch to a toothpaste for sensitive teeth, like Sensodyne, twice a day for a few weeks, and rub a "
                 "little on the sore spot before bed. Use a soft brush with gentle strokes, go easy on acidic drinks "
                 "like soda and juice, and see your dentist if it's one tooth or it lasts, since a cavity or receding "
                 "gums can cause it."],
     "ask": ""},
    {"id": "health.ache.dizzy",
     "any": ["dizzy", "dizziness", "dizzy spells", "lightheaded", "light headed", "lightheadedness", "vertigo",
             "room is spinning", "room spins", "head is spinning", "woozy"],
     "not": PETS + WORKOUT + ["motion", "car", "boat", "cruise", "ride", "rides", "roller coaster*", "carsick*",
                              "seasick*", "plane", "flight", "flying", "heights", "high places", "faint*",
                              "passed out", "pass out", "movie", "film", "hitchcock", "song", "drunk", "alcohol",
                              "wine", "beer", "pregnan*", "dancing", "dance", "spinning around"],
     "answers": ["Sit or lie down right away so you don't fall, then sip some water and eat something if you've "
                 "skipped a meal; standing up slowly helps if it happens when you get up. Common causes are "
                 "dehydration, low blood sugar, standing up too fast, an inner ear problem or a medicine side "
                 "effect. Call 911 if it comes with chest pain, fainting, a severe headache, slurred speech or "
                 "weakness on one side."],
     "ask": ""},
    {"id": "health.ache.headache_causes",
     "any": ["headache", "headaches", "migraine", "migraines"],
     "also": [["why", "cause", "causes", "causing", "keep getting", "always get", "always have", "every day",
               "every afternoon", "every morning", "every evening", "so many", "frequent*", "often", "a lot of",
               "reason*", "trigger*", "what could", "could it be", "because of", "is it because", "from staring",
               "from screens", "from my screen", "from the computer", "from looking at"]],
     "not": PETS + WORKOUT + STRESS_WORDS + ["tension headache*", "hangover*", "alcohol", "wine", "beer", "after drinking",
                                            "drinking last night", "drinks last night", "kid*",
                                            "child*", "son", "daughter", "toddler*", "baby", "pregnan*", "period",
                                            "menstrua*", "sinus*", "allerg*", "pain in the neck", "remed*",
                                            "get rid of", "relief", "relieve", "what helps", "what can i take",
                                            "what should i take", "medicine*", "medication*"],
     "answers": [_headache_causes],
     "ask": ""},
]
