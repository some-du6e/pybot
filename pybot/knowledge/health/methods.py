"""Health: one way to de-stress at a time, for a stressed user who names a method to try:
gardening, a warm bath, gratitude, a pet, acupuncture, books about stress, stress toys, art and
crafts, reading, a vacation, a spa day, a cold shower, laughter, volunteering, a sauna
and gentle stretching. Each entry needs a stress or relaxation word (`also`), so
gardening or reading on its own stays with its own area; a yes/no ask ("would a pet help?") gets
the verdict first.

Yoga, exercise, tai chi, dancing, meditation, music, calming teas and relaxing hobbies in general have
entries or list rows of their own (fitness.*, sports, health.meditation.*, music.relaxing,
food.drinks.tea_for, hobby.relaxing)."""

from ._shared import KIDS, OTHER_SENSE, PETS, STRESS_WORDS, has, is_verdict_ask

CALM = STRESS_WORDS + ["relax*", "calm*", "unwind*", "destress", "de stress", "soothing", "stress relief",
                   "mental health", "self care", "wind down"]


def _verdict(yes, how):
    """An answer that opens with the verdict for a yes/no ask ("would a pet help?", "do you think a
    vacation would help?") and with the how-to otherwise."""
    def answer(turn, ctx):
        return yes if is_verdict_ask(turn) else how
    return answer


def _cold(turn, ctx):
    # senses.py blanks "cold" before shower, plunge and water for health topics (there it means the
    # illness), so the entry matches "shower" or "plunge" and checks the plain text here.
    if not has(turn, "cold shower", "cold showers", "cold plunge", "cold plunges", "ice bath", "ice baths",
               "cold exposure", "cold water"):
        return ""
    return ("It can: a short cold shower sets off a burst of adrenaline followed by a calm, alert feeling, and some "
            "studies link regular cold exposure to lower stress and better mood. Start with 30 seconds of cold at the "
            "end of a warm shower and build up to 2 minutes, and skip it if you have a heart condition.")


ENTRIES = [
    {"id": "health.method.gardening",
     "any": ["gardening", "garden", "plants", "planting", "grow vegetables", "growing vegetables", "houseplants"],
     "also": [CALM],
     "not": PETS + KIDS + OTHER_SENSE + ["garden party", "olive garden", "garden center near", "beer garden",
                                         "my plants", "my plant", "plant is", "plants are", "leaves", "wilt*",
                                         "droop*", "heat stress", "water stress", "overwater*", "yellow*", "pests"],
     "answers": [_verdict(
         "Yes, gardening is great for stress: fresh air, gentle movement and caring for something growing all calm "
         "the mind, and studies find even half an hour of it lowers stress hormones. Start small with a few pots of "
         "easy plants like basil, mint, cherry tomatoes or marigolds.",
         "Start small: a few pots of easy plants like basil, mint, cherry tomatoes or marigolds on a sunny windowsill "
         "or balcony, good potting soil, and a few minutes of watering and checking on them each day. That routine, "
         "with fresh air and your hands in the soil, is what makes gardening so calming.")],
     "ask": ""},

    {"id": "health.method.bath",
     "any": ["warm bath", "hot bath", "a bath", "bubble bath", "bath bomb*", "epsom salt*", "soak in the tub",
             "bath to relax", "relaxing bath", "long bath", "baths"],
     "also": [CALM],
     "not": PETS + KIDS + ["bathroom", "bath towel*", "bath mat*", "bathtub stain*", "clean the bath", "baby"],
     "answers": [_verdict(
         "Yes, a warm bath is a simple way to relax: the warmth loosens tight muscles and slows your breathing, and "
         "an hour or two before bed it helps you sleep too. Soak for 15 to 20 minutes with the lights low, your phone "
         "in another room, and some Epsom salts or a few drops of lavender oil.",
         "Make it a 15 to 20 minute soak in warm, not hot, water, with the lights low and your phone in another room. "
         "Add Epsom salts or a few drops of lavender oil, put on calm music, and have a glass of water afterward. An "
         "hour or two before bed, it helps you sleep as well.")],
     "ask": ""},

    {"id": "health.method.gratitude",
     "any": ["gratitude", "grateful", "thankful", "count my blessings", "counting my blessings"],
     "also": [CALM + ["happier", "positive", "mood", "practice", "practise", "practicing", "start"]],
     "not": ["what is a gratitude journal", "what is gratitude journaling", "thank you note*", "thank you card*",
             "thanksgiving", "thank my", "thank someone", "thank them", "speech", "wedding", "toast"],
     "answers": [_verdict(
         "Yes, studies link a regular gratitude practice to better mood, less stress and better sleep. Each evening, "
         "write down three specific things that went well or that you're thankful for, and why they mattered; it "
         "takes five minutes, and specific beats general.",
         "Each evening, write down three specific things that went well or that you're grateful for, like a friend's "
         "text or a good coffee, and why they mattered. It takes five minutes, and specific beats general. Telling "
         "someone you appreciate them, out loud or in a note, gives an even bigger boost.")],
     "ask": ""},

    {"id": "health.method.pet",
     "any": ["get a pet", "getting a pet", "a pet", "get a dog", "getting a dog", "a dog help", "get a cat",
             "getting a cat", "pet help", "pets help", "pet therapy", "therapy animal*",
             "emotional support animal*", "adopt a pet", "adopting a pet"],
     "also": [CALM + ["lonely", "loneliness", "depress*"]],
     "not": ["my dog", "my cat", "my pet", "my puppy", "my kitten", "dog is", "cat is", "pet is", "for my dog",
             "for my cat", "pet store", "pet insurance", "vet", "stray", "wild animal*", "scared animal*"],
     "answers": [_verdict(
         "Yes, it can: stroking a dog or cat lowers stress hormones and blood pressure, a dog gets you out walking "
         "every day, and pets are wonderful company. Just make sure you have the time, space and money first, since "
         "a pet that's hard to care for adds stress; fostering or shelter volunteering is a good trial run.",
         "A pet can really help: stroking a dog or cat lowers stress hormones and blood pressure, a dog gets you out "
         "walking every day, and pets are wonderful company. Make sure you have the time, space and money first, and "
         "try fostering or volunteering at a shelter if you're unsure.")],
     "ask": ""},

    {"id": "health.method.acupuncture",
     "any": ["acupuncture", "acupuncturist*", "acupressure"],
     "not": PETS + ["what is acupuncture", "pregnan*", "fertility"],
     "weight": 0.05,
     "answers": ["It may help a little: some studies find acupuncture eases stress and anxiety, though the evidence is "
                 "mixed and part of the benefit may come from simply lying still and relaxing for an hour. It's safe "
                 "with a licensed practitioner, so it's fine to try alongside the proven basics like exercise, good "
                 "sleep and slow breathing."],
     "ask": ""},

    {"id": "health.method.books",
     "any": ["book", "books", "a good read", "reading list"],
     "also": [["about stress", "on stress", "for stress", "about anxiety", "on anxiety", "for anxiety",
               "managing stress", "manage stress", "dealing with stress", "stress management", "about burnout",
               "on burnout", "about mindfulness", "on mindfulness", "about mental health", "on mental health",
               "about meditation", "on meditation", "self help", "about worry", "about overthinking",
               "on overthinking"]],
     "not": PETS + KIDS + ["book a", "book an", "booked", "booking", "appointment", "massage", "spa", "flight*",
                           "hotel*", "facebook", "notebook", "coloring book*", "colouring book*", "bookshelf",
                           "textbook*", "exam*", "study*", "school", "book club"],
     "weight": 0.05,
     "answers": ["Good ones are Burnout by Emily and Amelia Nagoski, on how to complete the stress cycle; Why Zebras "
                 "Don't Get Ulcers by Robert Sapolsky, on the science of stress; Feeling Good by David Burns, a CBT "
                 "classic for anxiety and low mood; and Wherever You Go, There You Are by Jon Kabat-Zinn, a gentle "
                 "start with mindfulness."],
     "ask": ""},

    {"id": "health.method.toys",
     "any": ["stress ball*", "stress toy*", "fidget*", "stress relief toy*", "stress relieving toy*", "squishy",
             "squishies", "fidget spinner*", "worry stone*", "therapy putty", "desk toy*", "zen garden*"],
     "not": PETS + ["meditat*", "kid", "kids", "child", "children", "toddler", "baby", "my son", "my daughter",
                    "adhd"],
     "weight": 0.05,
     "answers": [_verdict(
         "They can help a bit: squeezing a stress ball tenses and releases your hand muscles, a mini version of "
         "progressive muscle relaxation, and gives nervous energy somewhere to go. They work best as a quick reset in "
         "a tense moment, together with a few slow breaths.",
         "Popular picks are a squeezable stress ball, fidget toys like a fidget cube, spinner or pop-it, a smooth "
         "worry stone, therapy putty, and a small Zen sand garden for your desk. Squeezing something firm for a few "
         "seconds and letting go works like a mini muscle-relaxation exercise.")],
     "ask": ""},

    {"id": "health.method.art",
     "any": ["coloring", "colouring", "coloring book*", "colouring book*", "drawing", "painting", "doodl*",
             "art", "arts and crafts", "crafts", "crafting", "knitting", "knit", "crochet*", "sketching", "pottery"],
     "also": [CALM],
     "not": PETS + KIDS + ["wall*", "house", "room", "kitchen", "cabinet*", "ceiling", "fence", "nail*",
                           "art therap*", "museum*", "gallery", "galleries", "art class near", "martial art*",
                           "state of the art", "art of"],
     "answers": [_verdict(
         "Yes, art is a great way to switch off: coloring, drawing, painting or knitting keep your hands busy and your "
         "mind on one simple thing, which calms you much like meditation. Start with an adult coloring book or a "
         "beginner watercolor set and give it 20 minutes without judging the result.",
         "Start with something simple: an adult coloring book and colored pencils, a beginner watercolor set or a "
         "basic knitting kit. Give it 20 minutes without worrying about the result; keeping your hands busy and your "
         "mind on one simple thing calms you much like meditation.")],
     "ask": ""},

    {"id": "health.method.reading",
     "any": ["reading", "read a book", "reading a book", "read more", "read before bed"],
     "also": [CALM],
     "not": PETS + KIDS + ["news", "the news", "reading the news", "emails", "email", "speed reading", "reading glasses",
                           "blood pressure reading*", "meter reading*", "reading level*", "reading list for school",
                           "teach reading", "learn to read", "dyslexia", "exam*", "study*", "textbook*",
                           "out loud", "aloud", "class", "presentation*"],
     "answers": [_verdict(
         "Yes, reading is one of the easiest ways to unwind: getting absorbed in a story pulls your mind off your "
         "worries and slows your breathing within minutes. Pick a gripping novel rather than news or work, put your "
         "phone in another room, and read for 20 minutes, ideally before bed.",
         "Pick a gripping novel rather than news or work, put your phone in another room, and read for 20 minutes, "
         "ideally before bed. Getting absorbed in a story pulls your mind off your worries and slows your breathing "
         "within minutes.")],
     "ask": ""},

    {"id": "health.method.vacation",
     "any": ["vacation", "a vacation", "holiday", "a holiday", "a trip", "getaway", "a getaway", "staycation",
             "go away for", "travel*"],
     "also": [CALM],
     "not": PETS + KIDS + ["the holidays", "holiday season", "christmas", "thanksgiving", "packing", "pack",
                           "budget", "where should i go", "destination*", "flight*", "flying", "plane", "airport",
                           "jet lag", "after my vacation", "after vacation", "back from", "back to work",
                           "time off", "day off", "mental health day", "travel insurance", "visa*", "passport*",
                           "solo", "weather", "rain", "forecast", "storm*", "planning a trip", "plan a trip"],
     "answers": [_verdict(
         "Yes, a real break helps: studies find stress drops during a vacation and the benefit lasts a few weeks "
         "afterward, longer if you fully switch off from work email. Even a long weekend somewhere quiet or a "
         "staycation with no chores counts; plan it so the trip itself isn't stressful, and keep your first day back "
         "light.",
         "Pick somewhere easy to reach and slow-paced, like a beach, a lake or a cabin, so the trip itself isn't "
         "stressful, and switch off work email while you're away. Even a long weekend or a staycation with no chores "
         "helps, and the calm lasts a few weeks after you're back.")],
     "ask": ""},

    {"id": "health.method.spa",
     "any": ["spa", "spa day", "spa treatment*", "facial", "facials", "day spa"],
     "also": [CALM + ["treat myself", "pamper*"]],
     "not": PETS + KIDS + ["near me", "nearby", "price*", "cost*", "how much", "gift card*", "pool", "hot tub*"],
     "answers": ["A spa day is a lovely reset: most places offer a massage, facial or body treatment plus time in a "
                 "sauna, steam room or pool, so arrive 30 to 60 minutes early to use the facilities. For stress, book "
                 "a 60-minute Swedish or aromatherapy massage, leave your phone in the locker and drink plenty of "
                 "water."],
     "ask": ""},

    {"id": "health.method.cold_shower",
     "any": ["shower", "showers", "plunge", "plunges", "ice bath*", "cold exposure"],
     "also": [CALM + ["help", "helps", "good", "benefit*"]],
     "not": PETS + KIDS + ["pipe*", "heater", "water heater", "no hot water", "plumb*", "injur*", "sore muscle*",
                           "after a workout", "after workouts", "drink*"],
     "weight": 0.05,
     "answers": [_cold],
     "ask": ""},

    {"id": "health.method.laughter",
     "any": ["laugh", "laughing", "laughter", "comedy", "comedies", "funny", "humor", "humour"],
     "also": [CALM],
     "not": PETS + KIDS + ["tell me a joke", "tell a joke", "know any jokes", "joke", "jokes", "speech", "toast",
                           "wedding", "laughing at me", "laugh at me", "laughed at"],
     "answers": ["Yes, laughter really helps: a good laugh lowers stress hormones, relaxes your muscles and lifts your "
                 "mood for a while afterward. Put on a comedy you love, watch some stand-up, or call the friend who "
                 "always makes you laugh; even a few minutes works."],
     "ask": ""},

    {"id": "health.method.volunteering",
     "any": ["volunteer", "volunteering", "volunteer work", "help others", "helping others"],
     "also": [CALM + ["happier", "purpose", "lonely", "depress*", "feeling down"]],
     "not": PETS + KIDS + ["resume", "abroad", "college application*", "school", "court ordered"],
     "answers": ["Yes, volunteering is good for your mental health: helping others lowers stress, lifts your mood and "
                 "brings purpose and new friends, and studies link it to less depression. Start with a couple of "
                 "hours a week at something you care about, like a food bank, an animal shelter or a library; "
                 "VolunteerMatch lists openings near you."],
     "ask": ""},

    {"id": "health.method.sauna",
     "any": ["sauna", "saunas", "steam room*", "hot tub", "hot tubs", "jacuzzi"],
     "also": [CALM + ["help", "helps", "good", "benefit*"]],
     "not": PETS + KIDS + ["buy", "install*", "clean*", "price*", "cost*", "chemical*", "chlorine", "pregnan*"],
     "weight": 0.05,
     "answers": ["Yes, a sauna is deeply relaxing: the heat loosens tight muscles, and afterward most people feel calm "
                 "and sleep better. Keep sessions to 10 to 20 minutes, drink water before and after, cool off in "
                 "between, and skip it if you've been drinking, are pregnant or have heart problems."],
     "ask": ""},

    {"id": "health.method.stretching",
     "any": ["stretch", "stretches", "stretching", "tight shoulders", "shoulders are tight", "neck is tight",
             "tight neck", "neck tension", "shoulder tension", "tense shoulders", "stiff neck", "knots in my shoulders",
             "knot in my shoulder"],
     "also": [CALM + ["release tension", "relieve tension", "tension", "before bed", "bedtime"]],
     "not": PETS + KIDS + ["after a workout", "before a workout", "after my workout", "before my workout",
                           "before running", "after running", "warm up", "cool down", "hamstring*", "splits",
                           "flexib*", "injur*", "pain", "pregnan*", "stretch marks", "surface tension",
                           "stretched too thin", "stretched thin"],
     "weight": 0.05,
     "answers": ["Try these slow, gentle stretches, holding each for 30 seconds and breathing out long: ear-to-shoulder "
                 "neck tilts, shoulder rolls, a doorway chest stretch, child's pose, a seated forward fold and legs up "
                 "the wall. Ten minutes in the evening releases the neck and shoulder tension stress builds up, and "
                 "helps you sleep."],
     "ask": ""},
]
