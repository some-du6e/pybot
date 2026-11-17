"""Health: relaxation methods for stress, one at a time. How to do progressive muscle relaxation,
one quick technique when the user asks for a single one, aromatherapy and calming oils, the
best massage for stress, weighted blankets, and time in nature.

"What are some relaxation techniques?" asks for a list and belongs to the examples row
health.relaxation; "what is progressive muscle relaxation?" to the glossary. Massage guns and
sore muscles are fitness recovery, essential oils around pets are pet safety."""

from ._shared import KIDS, PETS, STRESS_WORDS, is_yesno

CALM = STRESS_WORDS + ["relax*", "calm*", "unwind*", "sooth*", "mood", "tension", "de stress", "destress"]


def _aroma(turn, ctx):
    if is_yesno(turn) and turn.wordset & {"help", "helps", "work", "works", "really", "actually", "effective"}:
        return ("It can help a little: lavender has the best evidence, with studies finding its scent modestly eases "
                "anxiety and improves sleep, and it works best alongside things like slow breathing and exercise. "
                "Bergamot, chamomile and ylang-ylang are other calming choices; a few drops in a diffuser is enough.")
    return ("Lavender is the best-studied calming oil, and bergamot, chamomile, ylang-ylang and frankincense are "
            "popular too. Add 3 to 5 drops to a diffuser, or mix a couple of drops into a tablespoon of a carrier oil "
            "like almond oil for a massage. Never swallow essential oils, and keep them away from cats.")


def _massage(turn, ctx):
    if is_yesno(turn) and not turn.wordset & {"which", "what", "type", "kind"}:
        return ("Yes, a good massage lowers stress hormones and heart rate and loosens the tight neck and shoulder "
                "muscles stress leaves behind, and the calm often lasts the rest of the day. A Swedish massage, with "
                "long, gentle strokes, is the classic choice for relaxation; book 60 minutes if you can.")
    return ("Swedish massage is the best choice for stress: long, flowing strokes at gentle to medium pressure that "
            "relax your whole body. Hot stone and aromatherapy massages are even more soothing, while deep tissue is "
            "better for stubborn knots than for unwinding. A 60-minute session gives you time to really let go.")


def _blanket(turn, ctx):
    lead = "Yes, it can for many people" if is_yesno(turn) else "Weighted blankets can help"
    return (lead + ": the gentle, even pressure has a calming effect, like a firm hug, and studies find they ease "
            "anxiety and improve sleep for some people. Choose one about 10% of your body weight, roughly 15 pounds "
            "(7 kg) for a 150-pound adult, and keep them away from babies and toddlers.")


def _nature(turn, ctx):
    lead = "Yes, it really helps: " if is_yesno(turn) else ""
    body = ("Time in nature is one of the simplest stress relievers: about 20 minutes in a park or green space "
            "measurably lowers stress hormones, and people who spend 2 hours a week outdoors report better health "
            "and wellbeing. Leave your phone in your pocket and notice the sounds, smells and colors around you.")
    return lead + (body[0].lower() + body[1:] if lead else body)


ENTRIES = [
    {"id": "health.relax.pmr",
     "any": ["progressive muscle relaxation", "progressive relaxation", "pmr", "tense and release", "tense and relax",
             "tensing and relaxing", "tensing and releasing", "muscle relaxation technique*",
             "muscle relaxation exercise*"],
     "not": ["what is progressive muscle relaxation", "what is pmr", "what is progressive relaxation",
             "what does pmr"],
     "answers": ["Sit or lie comfortably and work through your body one muscle group at a time: tense the muscles "
                 "hard for about 5 seconds as you breathe in, then let go all at once as you breathe out and notice "
                 "the difference for 10 to 15 seconds. Start with your feet, move up through your legs, stomach, "
                 "hands, arms and shoulders, and finish with your face. A full round takes 10 to 15 minutes."],
     "weight": 0.05,
     "ask": ""},

    {"id": "health.relax.one_technique",
     "any": ["a relaxation technique", "a quick relaxation technique", "a simple relaxation technique",
             "a good relaxation technique", "an easy relaxation technique", "one relaxation technique",
             "a technique to relax", "a technique to calm down", "a quick way to relax", "a fast way to relax",
             "a quick way to calm down", "a quick way to destress", "a quick way to de stress",
             "quickest way to relax", "fastest way to relax", "quickest way to calm down", "fastest way to calm down",
             "quick relaxation technique", "quick relaxation exercise", "a relaxation exercise",
             "a quick relaxation exercise", "quick stress relief", "instant stress relief", "quick stress reliever"],
     "not": PETS + KIDS + ["bed", "bedtime", "sleep", "asleep"],
     "answers": ["Try the physiological sigh: breathe in fully through your nose, top it up with a second short "
                 "sniff, then let it all out slowly through your mouth. Two or three rounds calm you within a minute, "
                 "and a Stanford study found five minutes a day of it lifted mood more than mindfulness meditation."],
     "ask": ""},

    {"id": "health.relax.aromatherapy",
     "any": ["aromatherapy", "essential oil*", "lavender oil", "calming scent*", "relaxing scent*", "calming smell*",
             "relaxing smell*", "scents for stress", "scents for relaxation", "scents for anxiety"],
     "also": [CALM + ["aromatherapy", "help", "helps", "work", "works", "good", "best", "which", "what", "try"]],
     "not": PETS + KIDS + ["clean*", "laundry", "skin", "skincare", "hair", "acne", "bug*", "mosquito*", "insect*",
                           "candle making", "make candles", "soap", "perfume*", "cologne*", "car", "engine",
                           "cooking", "recipe*", "cake", "baking"],
     "answers": [_aroma],
     "ask": ""},

    {"id": "health.relax.massage",
     "any": ["massage", "massages"],
     "also": [CALM + ["type of", "kind of", "which", "best", "would", "help"]],
     "not": PETS + KIDS + ["massage gun*", "foam roll*", "sore muscle*", "after a workout", "after my workout",
                           "after workouts", "chair*", "become a massage therapist", "massage school", "price*",
                           "cost*", "how much", "tip", "tipping", "near me", "nearby", "pregnan*", "injur*",
                           "kale", "cooking", "recipe*"],
     "answers": [_massage],
     "ask": ""},

    {"id": "health.relax.weighted_blanket",
     "any": ["weighted blanket*"],
     "not": ["make a weighted blanket", "sew", "sewing", "wash", "washing", "clean"],
     "answers": [_blanket],
     "weight": 0.05,
     "ask": ""},

    {"id": "health.relax.nature",
     "any": ["nature", "green space*", "forest*", "the woods", "in the park", "to the park", "a park", "outdoors",
             "fresh air", "time outside", "go outside", "going outside", "get outside", "getting outside",
             "spend time outside", "spending time outside"],
     "also": [STRESS_WORDS + ["mental health", "mood", "wellbeing", "well being"]],
     "not": PETS + KIDS + ["camping", "trip*", "travel*", "vacation*", "holiday*", "documentar*", "photograph*",
                           "driving", "drive", "traffic", "commute", "national park*", "theme park*",
                           "parking", "nature of", "human nature", "second nature", "my nature", "by nature",
                           "forest fire*", "wildfire*", "deforestation", "rainforest*"],
     "answers": [_nature],
     "ask": ""},
]
