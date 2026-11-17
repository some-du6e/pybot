"""Yoga: first poses, yoga for stress, getting started and which style, yoga at home (videos and
apps), benefits, yoga before bed and choosing a mat. Definitions of styles and poses ("what is
vinyasa?") belong to the glossary, and "yoga vs Pilates" to the compare module."""

import re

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


_FIRST_POSE = ("Child's Pose (Balasana) is the classic first pose: from all fours, lower your hips toward your feet, "
               "walk your hands forward and let your head rest on the mat. Breathe slowly into your lower back for 5 "
               "to 10 breaths, which settles a racing mind. Once that feels easy, add Cat-Cow and Downward-Facing "
               "Dog, and return to Child's Pose whenever you need a break.")

# The goal a pose ask names ("a good pose for balance", "poses for tight hips"), first match in this
# order, tested on the ask and then the whole message; asks with no goal (stress, beginners) get Child's Pose.
_POSE_GOALS = [
    (r"\b(hardest|most difficult|toughest|advanced|challenging)\b",
     "The hardest poses include Handstand, Scorpion, Firefly, Eight-Angle Pose, Peacock and full Lotus, which "
     "take years of strength, balance and flexibility. Crow Pose is the usual first arm balance to work toward, "
     "followed by a headstand against a wall."),
    (r"\b(balance|balancing|steadier|steady|stability|wobbly|unsteady)\b",
     "Tree Pose (Vrksasana) is the go-to balance pose: stand on one leg, press the other foot into your inner "
     "calf or thigh (never the knee) and fix your eyes on one still spot for 5 to 8 breaths a side. As you get "
     "steadier, add Warrior III and Eagle Pose, and keep a wall nearby at first."),
    (r"\b(hips?|hip flexors?|glutes?|sciatica)\b",
     "Pigeon Pose is the classic hip opener: from Downward Dog, bring one knee forward behind your wrist, lay the "
     "other leg straight back and sink your hips toward the mat, with a cushion under your hip if it lifts. Low "
     "Lunge opens the hip flexors that sitting tightens, and Butterfly and Happy Baby are gentle extras; hold "
     "each for 1 to 2 minutes a side."),
    (r"\b(neck|shoulders?(?! ?stand)|upper back|traps)\b",
     "Thread the Needle is great for a stiff neck and shoulders: from all fours, slide one arm under your chest "
     "and rest that shoulder and ear on the mat for 5 to 10 breaths a side. Cat-Cow, Eagle arms, Puppy Pose and "
     "slow neck rolls while sitting cross-legged loosen the rest."),
    # "posture" alone also means a pose ("a good yoga posture for balance"), so it needs a goal frame.
    (r"\b((my|your|better|good|bad|poor|improve|improving|for|fix|fixing|correct) posture|posture (problems?|"
     r"issues?)|slouch\w*|hunch\w*|stand up straight|sit up straight)\b",
     "Mountain Pose (Tadasana) teaches good posture: stand tall with your weight even on both feet, shoulders "
     "back and down and the crown of your head lifting. Cobra and Locust strengthen the upper back that holds "
     "you upright, and Cat-Cow eases stiffness from sitting; a few minutes a day helps within weeks."),
    (r"\b(digest\w*|bloat\w*|constipat\w*|gas|upset stomach|stomach ache|stomachache|tummy)\b",
     "Gentle twists help digestion most: a Seated Spinal Twist and a Supine Twist, 5 to 10 breaths a side, plus "
     "Wind-Relieving Pose (hugging your knees to your chest) and Child's Pose. Wait 2 to 3 hours after a big "
     "meal before you practice."),
    (r"\b(core|abs|abdominals?|ab muscles|stomach muscles|flat stomach|flatter stomach|belly fat|six pack)\b",
     "Boat Pose (Navasana) is the classic core pose: sit with your knees bent, lean back with a long spine and "
     "lift your shins parallel to the floor, arms reaching forward, for 5 breaths. Plank, Side Plank and Dolphin "
     "work the rest of your core; start with 3 rounds of 20 to 30 seconds each."),
    (r"\b(strength|strong|stronger|strengthen\w*|tone|toned|toning|build muscle)\b",
     "Chair Pose (Utkatasana) and Warrior II build leg strength, Plank and Chaturanga work your arms and core, "
     "and Boat Pose fires up your abs. Hold each for 5 to 8 breaths, or try a Power or Vinyasa class, which "
     "links them into a flowing strength workout."),
    (r"\b(flexib\w*|stretch\w*|hamstrings?|tight|stiff|touch my toes)\b",
     "Downward-Facing Dog is the best all-round flexibility pose, stretching your hamstrings, calves, back and "
     "shoulders at once. Add a Standing Forward Fold, Low Lunge, Pigeon Pose and a Seated Forward Fold, holding "
     "each for 5 to 10 slow breaths and bending your knees as much as you need."),
    (r"\b(energy|energi[sz]\w*|wake me up|waking up|wake up|morning|mornings|tired|sluggish)\b",
     "Sun Salutations (Surya Namaskar) are the classic energizer: a flowing sequence of Mountain, Forward Fold, "
     "Plank, Cobra and Downward Dog, one breath per move. Five rounds take about 5 minutes and wake up your whole "
     "body, and backbends like Cobra and Bridge lift your energy too."),
]
_POSE_GOALS = [(re.compile(rx), text) for rx, text in _POSE_GOALS]
_CALM = re.compile(r"\b(stress\w*|anxi\w*|relax\w*|calm\w*|unwind|tension|overwhelmed|worr\w*|nerves)\b")


def _poses(turn, ctx):
    """The pose for the goal the ask names, else one the context names ("My hips are tight. Which pose
    should I try?"); a calming ask ("I'm tired and stressed. Which pose helps me relax?") stops there."""
    ask = turn.focus or turn.text
    for part in (ask, turn.text):
        for rx, text in _POSE_GOALS:
            if rx.search(part):
                return text
        if _CALM.search(ask):
            break
    return _FIRST_POSE


_RESULTS = re.compile(r"\b(how long (does|will|would) it take|how soon|how quickly|how long (until|before)|"
                      r"(see|notice) (results|a difference))\b")
_DAILY = re.compile(r"\b(every ?day|daily|each day)\b")
_LENGTH = re.compile(r"\b(how long (should|is|do|does)|how many minutes)\b")


def _how_often(turn, ctx):
    if _RESULTS.search(turn.text):
        return ("Most people feel calmer and less stiff within the first few sessions, and notice real gains in "
                "flexibility and balance after 4 to 8 weeks of two or three sessions a week. Touching your toes or "
                "holding harder poses can take a few months, and little and often gets you there faster than one "
                "long weekly class.")
    if _DAILY.search(turn.text):
        return ("Yes, daily yoga is safe and good for you as long as you vary it: alternate stronger flows like "
                "Vinyasa with gentle Yin or restorative days, and back off if a joint aches. Even 10 to 15 minutes "
                "a day builds flexibility faster than one long class a week.")
    if _LENGTH.search(turn.text):
        return ("For a beginner, 20 to 30 minutes is plenty: about 5 minutes of breathing and warm-up, 15 to 20 of "
                "basic poses and a few minutes resting in Savasana at the end. Most studio classes run 45 to 60 "
                "minutes, and even 10 minutes on a busy day helps.")
    return ("Two or three times a week is a great start, 20 to 30 minutes each, and you'll feel looser and calmer "
            "within a few weeks. Once that feels easy, build up to four or five sessions or a short daily flow, "
            "mixing stronger styles like Vinyasa with gentle Yin or restorative days.")


def _hot(turn, ctx):
    how = ("Drink plenty of water beforehand, eat lightly 2 hours before, wear light, sweat-wicking clothes and "
           "bring a towel and a big water bottle. Rest in Child's Pose whenever you need, and leave the room if you "
           "feel dizzy; skip it if you're pregnant or have heart problems.")
    if is_yesno(turn):
        return ("Yes, beginners can do hot yoga, but go easy: the room is heated to about 32 to 40°C (90 to 105°F), "
                "so you sweat a lot and feel more flexible than you are. " + how)
    return ("Hot yoga is done in a room heated to about 32 to 40°C (90 to 105°F), so you sweat a lot and feel more "
            "flexible than you are. " + how)


def _seniors(turn, ctx):
    tail = ("seated twists, gentle forward folds, seated Cat-Cow and standing poses holding the chair back build "
            "strength, balance and flexibility with very little risk of falling. Two or three 20 to 30 minute "
            "sessions a week help, and many community centers and SilverSneakers gyms run classes.")
    if is_yesno(turn):
        return "Yes, chair yoga is a great fit for older adults: " + tail
    return "Chair yoga and gentle Hatha are ideal for older adults: " + tail


def _not_flexible(turn, ctx):
    tail = ("Bend your knees in forward folds, use blocks and a strap to bring the floor closer, and choose a "
            "beginner or gentle Hatha class. Most people reach noticeably further within 4 to 6 weeks of two or "
            "three sessions a week.")
    if is_yesno(turn):
        return "Yes, and you don't need to be flexible to start: yoga is how you get flexible. " + tail
    return "You don't need to be flexible to start yoga: it's how you get flexible. " + tail


def _eat(turn, ctx):
    if re.search(r"\b(eat|eating|food|snack|meal) after\b", turn.text):
        return ("After yoga, drink water first, then have a light meal or snack with protein and carbs within an "
                "hour or two, like Greek yogurt with fruit, eggs on toast, a smoothie or a rice bowl with "
                "vegetables.")
    return ("Practice on a fairly empty stomach: finish a full meal 2 to 3 hours before, or have a light snack like "
            "a banana, a few nuts or a small yogurt 30 to 60 minutes before. Twists and forward folds feel awful on "
            "a full stomach, and sip water rather than gulping it during class.")


def _runners(turn, ctx):
    if is_yesno(turn):
        return ("Yes, yoga is great for runners: it loosens the hamstrings, hips and calves that running tightens, "
                "strengthens your core and ankles, and teaches steadier breathing. One or two 20 to 30 minute "
                "sessions a week on easy days help, with Low Lunge, Pigeon, Downward Dog and Reclined "
                "Hand-to-Big-Toe Pose.")
    return ("The best yoga poses for runners are Low Lunge, Pigeon, Downward Dog and Reclined Hand-to-Big-Toe Pose, "
            "which loosen the hips, hamstrings and calves that running tightens. One or two 20 to 30 minute "
            "sessions a week on easy days also strengthen your core and ankles.")


ENTRIES = [
    {"id": "fitness.yoga.poses",
     "any": _POSE,
     "also": [["yoga"]],
     "not": ["sleep", "bed", "bedtime", "back pain", "lower back", "photo", "photos", "picture", "pictures",
             "camera", "pregnant", "pregnancy"],
     "answers": [_poses]},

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
               "tips", "advice", "how do i"]],
     "not": _POSE + _STRESS + ["pilates", "mat", "mats", "pants", "leggings", "clothes", "wear", "outfit", "bring",
                               "teacher training", "instructor", "become a", "certified", "sleep", "bed", "expect", "first class",
                               "back pain", "lower back", "home", "youtube", "video", "videos", "app", "apps",
                               "online", "benefit", "benefits", "pregnant", "pregnancy", "dog", "dogs",
                               # asks with their own entries below: what you need, how often, flexibility
                               "what do i need", "what will i need", "do i need", "equipment", "gear", "props",
                               "how often", "how many times", "every day", "everyday", "daily", "how long should",
                               "not flexible", "not very flexible", "inflexible", "flexible enough", "be flexible"],
     "answers": ["Start with Hatha or a gentle, beginner-level Vinyasa class, which go slowly enough to learn the "
                 "basic poses, or Yin and restorative yoga if you mainly want to relax. Two or three 20 to 30 minute "
                 "sessions a week is plenty at first. All you need is a mat and comfortable clothes, and Yoga With "
                 "Adriene's free '30 Days of Yoga' on YouTube will guide you step by step at home."]},

    {"id": "fitness.yoga.at_home",
     "any": ["at home", "home", "youtube", "video", "videos", "online", "channel", "channels"],
     "also": [["yoga"]],
     "not": _POSE + _STRESS + ["app", "apps", "mat", "mats", "pilates", "sleep", "bed", "back pain", "teacher training",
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

    # How often, every day, how long a session and how soon it shows.
    {"id": "fitness.yoga.how_often",
     "any": ["how often", "how many times", "how many days", "how many sessions", "every day", "everyday", "daily",
             "each day", "times a week", "days a week", "how long should", "how long is", "how many minutes",
             "how much yoga", "how long does it take", "how long will it take", "how soon", "how quickly",
             "how long until", "how long before", "see results", "notice results", "see a difference",
             "notice a difference"],
     "also": [["yoga"]],
     "not": _POSE + ["pilates", "hold", "kid", "kids", "child", "children", "teacher training", "certified",
                     "certification", "cost", "price", "lose weight", "weight loss", "pregnan*", "after eating"],
     "answers": [_how_often]},

    {"id": "fitness.yoga.need",
     "any": ["what do i need", "what will i need", "what would i need", "do i need", "what equipment", "equipment",
             "gear", "what to buy", "should i buy", "need to buy", "props", "prop", "block", "blocks", "strap",
             "straps"],
     "also": [["yoga"]],
     "not": ["pilates", "wear", "clothes", "clothing", "outfit", "teacher", "instructor", "certified", "flexible",
             "flexibility", "best mat", "which mat", "thick", "thickness", "kid", "kids", "child", "children"],
     "answers": ["All you really need is a yoga mat and comfortable, stretchy clothes, since you practice barefoot. "
                 "Two foam blocks and a strap, about $20 together, make poses easier while you're less flexible, "
                 "and bring water and a small towel. Most studios lend mats and props, so try a class before "
                 "buying anything."]},

    {"id": "fitness.yoga.apps",
     "any": ["app", "apps", "application"],
     "also": [["yoga"]],
     "not": ["pilates", "teacher", "instructor", "booking", "build an app", "make an app"],
     "weight": 0.15,
     "answers": ["Down Dog is the favorite yoga app: it builds a fresh class each time for your level, length and "
                 "focus, and you can try it free. Yoga With Adriene's Find What Feels Good app suits beginners, Glo "
                 "and Alo Moves have paid classes with top teachers, and Daily Yoga has short free sessions."]},

    {"id": "fitness.yoga.hot",
     "any": ["hot yoga", "bikram", "heated yoga", "heated room", "hot room", "heated class"],
     "also": [["yoga", "bikram"]],
     "weight": 0.2,
     "answers": [_hot]},

    {"id": "fitness.yoga.weight_loss",
     "any": ["lose weight", "losing weight", "weight loss", "lose fat", "burn fat", "burn calories", "calories",
             "slim down", "get slimmer", "lose pounds", "lose some weight", "shed pounds"],
     "also": [["yoga"]],
     "not": ["pilates"],
     "weight": 0.1,
     "answers": ["Yoga can help, but gentle styles burn only about 150 to 250 calories an hour, so for weight loss "
                 "choose faster flows like Vinyasa, Power or hot yoga, around 300 to 450 an hour, three or more "
                 "times a week. It also curbs stress eating and builds muscle, so pair it with a modest calorie "
                 "deficit and daily walks."]},

    {"id": "fitness.yoga.kids",
     "any": ["kid", "kids", "child", "children", "toddler", "toddlers", "my son", "my daughter", "preschool*",
             "family"],
     "also": [["yoga"]],
     "not": ["child s pose", "childs pose", "child pose", "pregnan*", "teacher training"],
     "weight": 0.1,
     "answers": ["Keep it playful and short, about 10 to 15 minutes: animal poses like Downward Dog, Cat-Cow, Cobra "
                 "(with a snake hiss), Butterfly and Tree Pose, told as a story or played as 'yoga freeze'. Cosmic "
                 "Kids Yoga on YouTube is made for young children, and a few slow belly breaths lying down at the "
                 "end calm everyone."]},

    {"id": "fitness.yoga.seniors",
     "any": ["chair yoga", "senior", "seniors", "elderly", "older adults", "older adult", "older people",
             "older person", "aging", "retired", "retirees", "over 60", "over 65", "over 70", "in my 60s",
             "in my 70s", "in my 80s"],
     "also": [["yoga"]],
     "weight": 0.1,
     "answers": [_seniors]},

    {"id": "fitness.yoga.not_flexible",
     "any": ["not flexible", "not very flexible", "not that flexible", "inflexible", "not bendy",
             "can not touch my toes", "can not even touch my toes", "too stiff", "so stiff", "very stiff",
             "need to be flexible", "have to be flexible", "flexible enough", "be flexible"],
     "also": [["yoga"]],
     "weight": 0.15,
     "answers": [_not_flexible]},

    {"id": "fitness.yoga.eat",
     "any": ["eat before", "eat after", "eating before", "eating after", "food before", "snack before",
             "empty stomach", "full stomach", "what should i eat", "what to eat", "meal before", "eat beforehand"],
     "also": [["yoga"]],
     "weight": 0.1,
     "answers": [_eat]},

    {"id": "fitness.yoga.morning",
     "any": ["morning", "mornings", "wake up", "start my day", "start the day", "before work"],
     "also": [["yoga"]],
     "not": _POSE + ["bed", "bedtime", "night", "sleep", "pilates"],
     "weight": 0.1,
     "answers": ["A 10 to 15 minute morning flow wakes you up nicely: start with Cat-Cow and Child's Pose, do 3 to "
                 "5 Sun Salutations, then Warrior II, Triangle and a Low Lunge on each side, and finish with a "
                 "seated twist and a minute of slow breathing. Yoga With Adriene has free morning yoga videos to "
                 "follow along."]},

    {"id": "fitness.yoga.class_or_home",
     "any": ["class or", "classes or", "studio or", "or at home", "or practice at home", "or online", "or a studio",
             "or classes", "or a class", "or go to a class", "or take a class", "class vs", "classes vs",
             "class versus", "studio vs"],
     "also": [["yoga"]],
     "weight": 0.1,
     "answers": ["Take a few beginner classes first if you can: a teacher corrects your alignment and shows you "
                 "modifications, which is hard to learn from a video. Once you know the basic poses, practicing at "
                 "home with Yoga With Adriene or the Down Dog app is a cheap way to do it more often."]},

    {"id": "fitness.yoga.runners",
     "any": ["runner", "runners", "running", "marathon", "marathons", "jogging", "jogger", "joggers"],
     "also": [["yoga"]],
     "weight": 0.2,
     "answers": [_runners]},
]
