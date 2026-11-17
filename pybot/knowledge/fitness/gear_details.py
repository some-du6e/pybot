"""Narrow asks about one piece of home gear, which equipment.py's broad entries answer with a
workout: whether adjustable dumbbells are worth it, what kettlebell weight or band level to
start with, how firm an exercise ball should be, how long and how to foam roll, and whether a
beginner needs yoga blocks or a strap. Each needs the gear and the aspect, so "what can I do
with a kettlebell?" stays with equipment.py."""

_BALL = ["stability ball*", "exercise ball*", "swiss ball*", "yoga ball*", "balance ball*", "fitness ball*",
         "birthing ball*", "birth ball*", "physio ball*", "gym ball*"]

_MUSIC = ["music", "concert", "wedding", "boy band", "rock band", "jazz band", "marching band", "school band",
          "playlist", "songs", "song", "album", "braces", "orthodont*", "teeth", "hair", "watch band", "fitbit",
          "garmin", "wristband", "rubber band*", "broadband", "wifi", "frequency", "practice", "gig", "gigs",
          "drummer", "guitar", "singer", "sing", "member", "members", "gastric", "tour"]


def _kettlebell(turn, ctx):
    words = turn.wordset
    tail = (" Choose cast iron with a smooth handle wide enough for both hands, and add a heavier bell once 15 "
            "swings feel easy.")
    if words & {"woman", "women", "female", "girl", "she", "her", "wife", "mom", "mum"}:
        return ("For two-handed swings and goblet squats, an 8 kg (18 lb) kettlebell is a good first bell for a woman "
                "new to lifting, or 12 kg (26 lb) if you already train, since those moves run on your strong hips "
                "and legs." + tail)
    if words & {"man", "men", "male", "guy", "he", "him", "husband", "dad"}:
        return ("For two-handed swings and goblet squats, 16 kg (35 lb) is the classic first kettlebell for a man, or "
                "12 kg (26 lb) if you're new to lifting, since those moves run on your strong hips and legs." + tail)
    return ("For two-handed swings and goblet squats, beginners usually start at 8 to 12 kg (18 to 26 lb) for women "
            "and 12 to 16 kg (26 to 35 lb) for men, since those moves run on your strong hips and legs." + tail)


def _foam_roller(turn, ctx):
    words = turn.wordset
    text = turn.text
    if words & {"hurt", "hurts", "hurting", "painful", "pain", "supposed"}:
        return ("It should feel like a firm massage, about a 6 or 7 out of 10, not sharp pain. Ease off by putting "
                "more weight on your hands or feet, roll slowly, and breathe out on tender spots; it gets more "
                "comfortable after a week or two. Skip bones, joints and your lower back.")
    if words & {"buy", "which", "choose", "density", "textured", "smooth", "type", "kind", "soft", "firm", "size"}:
        return ("Start with a smooth, medium-density roller about 18 inches (45 cm) long: it's gentle enough for "
                "beginners and fine for legs and back. Textured or extra-firm rollers dig in deeper once you're "
                "used to it, and a short 12-inch one or a lacrosse ball is handy for travel and tight spots.")
    if "before" in text and "after" in text:
        return ("Both work. Before a workout, roll about 30 seconds on each muscle you're about to use as part of "
                "your warm-up; after it, or on rest days, go longer, 1 to 2 minutes per area, to ease tightness.")
    return ("About a minute per muscle is the sweet spot: roll slowly, roughly an inch per second, and hold tender "
            "spots for 20 to 30 seconds while you breathe out. Ten minutes covers calves, quads, hamstrings, glutes "
            "and upper back, it's fine to do daily, and keep it off bones, joints and your lower back.")


ENTRIES = [
    {"id": "fitness.gear.adjustable_dumbbells",
     "any": ["adjustable dumbbell*", "adjustable weights", "adjustable kettlebell*", "selecttech", "powerblock*",
             "dial dumbbell*", "adjustable set"],
     "also": [["worth", "buy", "buying", "get", "which", "best", "good", "vs", "versus", "or", "compared", "fixed",
               "brand", "brands", "recommend", "pricey", "expensive", "cost", "money", "invest", "investment",
               "price", "cheap", "splurge"]],
     "not": ["workout", "workouts", "exercises", "routine", "plan"],
     "answers": ["Usually, yes, for a home gym: an adjustable pair going from about 5 to 50 lb (2 to 24 kg), such as "
                 "Bowflex SelectTech or PowerBlock, costs around $300 to $400, while fixed pairs covering that range "
                 "cost well over $500 and fill a wall rack. The catch is a few seconds to change weight and a bulkier "
                 "handle, so if you only use two or three weights, buy those fixed pairs instead."],
     "ask": ""},

    {"id": "fitness.gear.kettlebell_weight",
     "any": ["kettlebell", "kettlebells", "kettle bell", "kettle bells"],
     "also": [["weight", "weights", "heavy", "heavier", "lighter", "size", "kg", "kilo", "kilos", "lb", "lbs",
               "pound", "pounds", "how much should"],
              ["what", "which", "how", "buy", "start", "starting", "get", "first", "beginner", "beginners", "choose",
               "pick"]],
     "not": ["dumbbell", "dumbbells", "barbell", "barbells", "lose weight", "losing weight", "weight loss",
             "lose some weight", "exercise", "exercises", "workout", "workouts", "moves", "routine", "how to swing",
             "how do i swing"],
     "answers": [_kettlebell],
     "ask": ""},

    {"id": "fitness.gear.band_level",
     "any": ["resistance band*", "exercise band*", "workout band*", "loop band*", "mini band*", "booty band*",
             "theraband*", "bands", "band", "pull up band*", "pull-up band*"],
     "also": [["level", "levels", "color", "colors", "colour", "colours", "colored", "coloured", "tension",
               "how strong", "how heavy", "how tight", "which band", "what band", "which one", "which resistance",
               "what resistance", "light", "medium", "heavy", "heavier", "lighter", "thickness", "thicker",
               "start with", "too easy", "too hard", "strength level", "resistance level*"],
              ["resistance", "exercise", "exercises", "workout", "workouts", "squat", "squats", "row", "rows",
               "glute*", "pull up", "pull ups", "assist*", "physio", "train", "training", "strength", "rehab",
               "curls", "bicep*", "legs", "arms"]],
     "not": _MUSIC,
     "answers": ["Start squats and rows on a medium band and keep a lighter one for shoulder and arm moves, since your "
                 "legs and back are much stronger. The right band lets you do 10 to 12 slow reps where the last couple "
                 "take real effort, and once 20 feel easy, move up. Colors differ by brand (on TheraBand, yellow is "
                 "light, red medium, green heavy), so check the listed resistance."],
     "ask": ""},

    {"id": "fitness.gear.ball_inflation",
     "any": _BALL,
     "also": [["firm", "firmness", "inflate", "inflating", "inflated", "pump", "pumped", "pump up", "pump it",
               "air", "squishy", "soft", "deflat*", "pressure", "blow up", "blow it up", "how much air", "pop",
               "popped", "burst", "leak*", "saggy", "lost air", "losing air"]],
     "not": ["dog", "dogs", "cat", "cats"],
     "answers": ["Pump it up until it's taut but still sinks an inch or two under you when you sit, with your thighs "
                 "about parallel to the floor and your feet flat. The size on the box is its full diameter, so check "
                 "it against a tape measure: a 65 cm ball should stand about 65 cm tall. New balls stretch, so fill it "
                 "to about 80% first, wait a day, then pump it to full size."],
     "ask": ""},

    {"id": "fitness.gear.foam_roller",
     "any": ["foam roll*", "foam roller*"],
     "also": [["how long", "how many minutes", "minutes", "seconds", "how often", "how much", "every day", "daily",
               "before or after", "before a workout", "after a workout", "before my", "after my", "how do i",
               "how to", "how should i", "right way", "properly", "correctly", "hurt", "hurts", "painful",
               "supposed to", "which", "buy", "choose", "density", "textured", "soft", "firm"]],
     "not": ["dog", "dogs", "cat", "cats", "paint", "painting", "pastry", "dough", "hair"],
     "answers": [_foam_roller],
     "ask": ""},

    {"id": "fitness.yoga.props",
     "any": ["yoga block*", "foam block*", "cork block*", "blocks", "yoga strap*", "strap", "straps",
             "bolster", "bolsters", "props", "yoga props", "yoga wheel*"],
     "also": [["yoga", "pose", "poses", "stretch", "stretches", "stretching", "pilates", "flexibility", "asana*"],
              ["need", "needed", "necessary", "worth", "use", "using", "used", "buy", "get", "beginner", "beginners",
               "help", "why", "what are", "point", "essential"]],
     "not": ["lego", "legos", "toy", "toys", "building blocks", "city block", "blocks away", "block out",
             "writer", "writers", "blocked", "ad block*", "phone", "website", "bra", "bag", "backpack", "watch",
             "mental block"],
     "answers": ["You can start without them, but blocks make many poses easier for beginners: rest a hand on one in "
                 "Triangle or a forward fold, or sit on one cross-legged so your hips and back relax. A pair of foam "
                 "blocks costs about $10 to $20, a strap helps when you can't reach your feet, and a stack of thick "
                 "books works meanwhile."],
     "ask": ""},
]
