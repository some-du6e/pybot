"""Yoga: first poses, yoga for stress, getting started and which style, yoga at home (videos and
apps), benefits, yoga before bed and choosing a mat. Definitions of styles and poses ("what is
vinyasa?") belong to the glossary, and "yoga vs Pilates" to the compare module."""

from ._shared import is_yesno

_POSE = ["pose", "poses", "posture", "postures", "asana", "asanas", "position", "positions"]
_STRESS = ["stress", "stressed", "stressful", "anxiety", "anxious", "relax", "relaxing", "relaxation", "calm",
           "calmer", "calming", "unwind", "tension", "tense", "overwhelmed", "mental health", "worried", "worry",
           "nerves", "burnout", "burned out", "burnt out"]


def _stress(turn, ctx):
    tail = ("Try a gentle 15 to 20 minute routine of Child's Pose, Cat-Cow, a seated forward fold and "
            "Legs-Up-the-Wall, breathing in for 4 counts and out for 6. Yoga With Adriene has free stress-relief "
            "sessions on YouTube.")
    if is_yesno(turn) or turn.qtype == "statement" or turn.wordset & {"heard", "read", "told", "says", "say"}:
        return ("Yes, it really helps: slow, steady breathing during yoga switches on your body's relaxation "
                "response, and the stretching releases the tension stress builds up in your neck, shoulders and "
                "back. " + tail)
    return ("Gentle styles work best for stress: Hatha, Yin and restorative yoga, where slow movement and long, "
            "deep breaths calm your nervous system and release tension in your neck and shoulders. " + tail)


ENTRIES = [
    {"id": "fitness.yoga.poses",
     "any": _POSE,
     "also": [["yoga"]],
     "not": ["sleep", "bed", "bedtime", "back pain", "lower back", "photo", "photos", "picture", "pictures",
             "camera", "pregnant", "pregnancy"],
     "answers": ["Child's Pose (Balasana) is the classic first pose: from all fours, lower your hips toward your "
                 "feet, walk your hands forward and let your head rest on the mat. Breathe slowly into your lower "
                 "back for 5 to 10 breaths, which settles a racing mind. Once that feels easy, add Cat-Cow and "
                 "Downward-Facing Dog, and return to Child's Pose whenever you need a break."]},

    {"id": "fitness.yoga.stress",
     "any": _STRESS + ["yoga can help", "yoga helps", "yoga help", "yoga would help", "yoga will help",
                       "yoga for stress", "yoga for anxiety", "yoga to relax", "yoga to unwind", "heard yoga",
                       "heard that yoga", "try yoga", "trying yoga"],
     "also": [["yoga"]],
     "not": _POSE + ["pilates", "dog", "dogs", "cat", "cats", "teacher", "instructor"],
     "answers": [_stress]},

    {"id": "fitness.yoga.beginner",
     "any": ["yoga"],
     "also": [["beginner", "beginners", "new to", "start", "starting", "started", "first", "never", "try",
               "trying", "get into", "getting into", "learn", "learning", "which type", "what type", "which kind",
               "what kind", "type of", "types of", "kind of", "kinds of", "style", "styles", "class", "classes",
               "how often", "tips", "advice", "how do i"]],
     "not": _POSE + _STRESS + ["pilates", "mat", "mats", "pants", "leggings", "clothes", "wear", "outfit", "bring",
                               "teacher training", "instructor", "become a", "certified", "sleep", "bed", "expect", "first class",
                               "back pain", "lower back", "home", "youtube", "video", "videos", "app", "apps",
                               "online", "benefit", "benefits", "pregnant", "pregnancy", "dog", "dogs"],
     "answers": ["Start with Hatha or a gentle, beginner-level Vinyasa class, which go slowly enough to learn the "
                 "basic poses, or Yin and restorative yoga if you mainly want to relax. Two or three 20 to 30 minute "
                 "sessions a week is plenty at first. All you need is a mat and comfortable clothes, and Yoga With "
                 "Adriene's free '30 Days of Yoga' on YouTube will guide you step by step at home."]},

    {"id": "fitness.yoga.at_home",
     "any": ["at home", "home", "youtube", "video", "videos", "app", "apps", "online", "channel", "channels"],
     "also": [["yoga"]],
     "not": _POSE + _STRESS + ["mat", "mats", "pilates", "sleep", "bed", "back pain", "teacher training",
                               "instructor", "studio", "studios", "near me", "near my"],
     "answers": ["Yoga With Adriene on YouTube is the go-to: free, friendly sessions from 10 to 40 minutes, "
                 "including a '30 Days of Yoga' series for beginners. The Down Dog app builds a new class each "
                 "time for your level and the time you have, and Glo and Alo Moves offer paid classes with top "
                 "teachers. Clear a mat-sized space, go barefoot, and start with 15 to 20 minutes a few times a "
                 "week."]},

    {"id": "fitness.yoga.benefits",
     "any": ["benefit", "benefits", "good for", "good for you", "worth it", "why do yoga", "why should i",
             "healthy", "what does yoga do", "does yoga help", "can yoga help", "will yoga help", "is yoga good"],
     "also": [["yoga"]],
     "not": _POSE + _STRESS + ["pilates", "back pain", "lower back", "sleep", "dog", "dogs", "pregnant",
                               "pregnancy"],
     "answers": ["Regular yoga improves flexibility, balance and posture, builds strength in your core, legs and "
                 "shoulders, and lowers stress through slow, deep breathing. Research also links it to less back "
                 "pain and better sleep. Two or three sessions a week is enough to notice a difference within a "
                 "month or two, and gentle styles like Hatha suit almost any age or fitness level."]},

    {"id": "fitness.yoga.sleep",
     "any": ["sleep", "sleeping", "before bed", "bedtime", "at night", "insomnia"],
     "also": [["yoga"]],
     "not": ["dog", "dogs", "cat", "cats"],
     "answers": ["A short, slow routine in the last half hour before bed works well: Child's Pose, a seated forward "
                 "fold, a reclined butterfly, a gentle supine twist on each side and Legs-Up-the-Wall, holding each "
                 "for 1 to 2 minutes while you breathe out longer than you breathe in. Finish with a few minutes in "
                 "Corpse Pose, lights low and screens away."]},

    {"id": "fitness.yoga.first_class",
     "any": ["first class", "first yoga class", "first session", "what to expect", "what should i expect",
             "what will happen", "expect"],
     "also": [["yoga"]],
     "not": ["wear", "clothes", "outfit", "bring", "teacher training", "instructor", "dog", "dogs"],
     "answers": ["Expect about 45 to 60 minutes: a few minutes of breathing, warm-up poses, standing poses, some "
                 "stretches on the floor, and a few minutes lying still in Savasana at the end. The teacher calls "
                 "out each pose, so just watch and follow, rest in Child's Pose whenever you need, and don't worry "
                 "about doing it perfectly. Arrive early and tell the teacher it's your first class."]},

    {"id": "fitness.yoga.wear",
     "any": ["wear", "wearing", "clothes", "clothing", "outfit", "what to bring", "what should i bring",
             "bring to"],
     "also": [["yoga", "pilates"]],
     "not": ["dog", "dogs", "teacher", "instructor", "brand", "brands", "buy", "pants to buy"],
     "answers": ["Wear fitted, stretchy clothes you can move in, like leggings or fitted shorts and a T-shirt or "
                 "tank that won't ride up when you fold forward. You'll be barefoot, so skip socks or bring grippy "
                 "ones. Bring water, a small towel and your own mat if you have one (most studios rent them), and "
                 "arrive 10 minutes early to tell the teacher you're new."]},

    {"id": "fitness.yoga.pilates",
     "any": ["pilates"],
     "also": [["benefit", "benefits", "good for", "good", "worth", "try", "trying", "start", "starting",
               "beginner", "beginners", "new to", "help", "helps", "what does", "should i", "reformer",
               "mat pilates", "at home", "how often"]],
     "not": ["yoga", "instructor", "teacher training", "become a", "certified", "near me", "pregnan*"],
     "answers": ["Pilates builds deep core strength, better posture and flexibility with slow, controlled, "
                 "low-impact moves, which makes it great for back health and toning without bulk. Mat classes "
                 "need only a mat, while reformer classes use a spring-loaded machine for extra resistance. Two or "
                 "three sessions a week usually shows results within a month."]},

    {"id": "fitness.yoga.mat",
     "any": ["mat", "mats"],
     "also": [["yoga", "pilates", "exercise", "workout", "workouts", "home gym"]],
     "not": ["door mat", "doormat", "bath mat", "car mat", "car mats", "mouse mat", "placemat", "place mat",
             "dog", "dogs", "cat", "cats", "clean", "cleaning", "wash", "washing", "smell", "smells"],
     "answers": ["A 4 to 6 mm mat suits most people: thick enough to cushion your knees, thin enough to stay stable "
                 "in standing poses. Look for a grippy, non-slip surface, since sweaty hands sliding in Downward Dog "
                 "is the most common complaint. The Manduka PRO and Lululemon The Mat 5mm are popular top picks, "
                 "and Gaiam and Amazon Basics mats are fine for starting out."]},
]
