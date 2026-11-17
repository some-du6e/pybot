"""Health: anxiety and worry. Overthinking and worry loops, panic attacks, grounding, calming down
in the moment, easing anxiety day to day (and naturally), social anxiety, whether nerves are
normal, and a racing heart under stress.

Anxiety words also fit exams, interviews, pets and work, which have their own entries
(education.exams.test_anxiety, work.interviews.*, pets.dogs.anxiety, work.stress.*) and score
higher there or are kept out with `not` lists. Definitions ("what is a panic attack?") belong to
the glossary, sleep asks ("my mind races at night") to the sleep entries."""

from ._shared import KIDS, OTHER_SENSE, PETS, SLEEP, STRESS_WORDS, STRESSED, has, is_yesno

HELP = ["how", "tips", "advice", "ways", "help", "what can i do", "what should i do", "any ideas", "suggest*",
        "recommend*", "manage", "managing", "cope", "coping", "deal with", "dealing with", "handle", "handling",
        "reduce", "reducing", "relieve", "ease", "calm", "get rid of", "overcome", "beat", "control", "less",
        "stop", "remed*", "treat*", "natural*", "struggl*", "trouble"]

# Nerves about a specific thing with an entry of its own.
OWN_ENTRY = ["test anxiety", "exam", "exams", "test", "tests", "interview*", "separation anxiety", "driving test",
             "public speaking", "presentation*", "speech", "first day", "new job", "stage fright", "flying",
             "fear of flying", "dentist", "gym anxiety", "sleep anxiety"]


def _anxiety(turn, ctx):
    if has(turn, "natural", "naturally", "natural remedy", "natural remedies", "home remedy", "home remedies",
           "remedy", "remedies", "herbal", "without medication", "without medicine", "without pills"):
        return ("The best-proven natural helps are regular exercise, especially brisk walks, slow breathing with a "
                "long out-breath (in for 4, out for 6), meditation or yoga, steady sleep, and cutting back on "
                "caffeine and alcohol. Chamomile tea and lavender have some evidence for mild anxiety too. If it's "
                "affecting daily life, a doctor or a CBT therapist can help.")
    return ("Start with your body, since it drives a lot of anxiety: slow breathing with a long out-breath (in for "
            "4, out for 6), regular exercise, steady sleep and less caffeine and alcohol. For the thoughts, write "
            "worries down and ask what you'd tell a friend in your place. If anxiety is getting in the way of daily "
            "life, see your doctor; CBT is the best-proven treatment.")


def _normal(turn, ctx):
    return ("Yes, completely normal: nerves before something that matters are your body gearing up, and the racing "
            "heart and butterflies usually settle once you get going. Prepare well, take a few slow breaths, and try "
            "telling yourself \"I'm excited\" rather than \"calm down\", which studies find works better. If anxiety "
            "shows up most days for no clear reason, mention it to your doctor.")


ENTRIES = [
    {"id": "health.anxiety.overthinking",
     "any": ["overthink*", "over think*", "over thinking", "ruminat*", "racing thoughts", "thoughts are racing",
             "thoughts keep racing", "mind is racing", "mind keeps racing", "mind races", "can not stop thinking",
             "can not turn my brain off", "can not switch off my brain", "can not shut my brain off",
             "can not stop worrying", "stop worrying", "worry too much", "worrying too much", "worry all the time",
             "worried all the time", "worry so much", "always worrying", "always worried", "constantly worrying",
             "constantly worried", "worry constantly", "worrying constantly", "worry about everything",
             "worried about everything", "worry nonstop", "worry a lot", "worrier", "what ifs",
             "worst case scenario*"],
     "not": SLEEP + PETS + KIDS + OTHER_SENSE + ["dream*", "nightmare*"],
     "answers": ["Give the thoughts somewhere to go: write down what's looping, sort it into what you can act on and "
                 "what you can't control, then take one small step on the first list. Set aside 15 minutes of "
                 "\"worry time\" a day and postpone worries until then. When you catch yourself spiraling, name it "
                 "and switch to something physical, like a brisk walk or slow breathing."],
     "ask": "Is it one thing on your mind, or worry about lots of things?"},

    {"id": "health.anxiety.panic_attack",
     "any": ["panic attack*", "having a panic", "panicking", "feel panicky", "feeling panicky", "get panicky",
             "start to panic", "starting to panic", "start panicking"],
     "not": PETS + KIDS + ["what is a panic attack", "what are panic attacks", "what does a panic attack",
                           "difference between", "panic buy*", "panic button", "panic room", "exam*", "test",
                           "stop panicking about"],
     "answers": ["Remind yourself it's a panic attack: it feels frightening, but it can't hurt you and usually "
                 "peaks within about 10 minutes. Breathe out slowly, in for 4 and out for 6, plant your feet and "
                 "name five things you can see. If attacks keep coming back, see your doctor, since CBT works very "
                 "well for panic, and get urgent help for any chest pain you're unsure about."],
     "weight": 0.05,
     "ask": ""},

    {"id": "health.anxiety.grounding",
     "any": ["grounding", "ground myself", "5 4 3 2 1", "54321"],
     "also": [["anxiety", "anxious", "panic*", "stress*", "technique*", "exercise*", "calm*", "overwhelm*",
               "present", "dissociat*", "spiral*", "trauma", "flashback*", "mental health", "therap*"]],
     "not": PETS + KIDS + ["electric*", "wire", "wires", "wiring", "outlet*", "circuit*", "earth wire", "grounded",
                           "punish*", "teen*", "coffee", "plug*", "socket*", "static"],
     "answers": ["Try the 5-4-3-2-1 technique: name 5 things you can see, 4 you can touch, 3 you can hear, 2 you can "
                 "smell and 1 you can taste. It pulls your attention out of anxious thoughts and back into the "
                 "room. Pressing your feet into the floor, holding something cold or describing an object in detail "
                 "work fast too."],
     "ask": ""},

    {"id": "health.anxiety.calm_down",
     "any": ["calm down", "calm myself", "calm myself down", "calm my nerves", "calm my mind", "settle my nerves",
             "settle my mind", "steady my nerves", "calm my anxiety", "calm anxiety", "stop panicking",
             "relax quickly", "relax fast"],
     "also": [STRESSED + ["quick", "quickly", "fast", "right now", "in the moment", "immediately", "instantly",
                          "angry", "mad", "upset", "heart", "racing", "nerves"]],
     "not": OWN_ENTRY + PETS + KIDS + SLEEP + OTHER_SENSE
            + ["class", "students", "customer*", "crowd", "partner", "husband", "wife", "friend", "boyfriend",
               "girlfriend", "argument*"],
     "answers": ["Make your out-breath longer than your in-breath: in through your nose for 4, out through your mouth "
                 "for 6 to 8, for a minute or two. It's the quickest way to slow your heart rate. Splashing cold "
                 "water on your face, dropping your shoulders and unclenching your jaw, or a brisk five-minute walk "
                 "also calm you fast."],
     "ask": ""},

    {"id": "health.anxiety.manage",
     "any": ["anxiety", "anxious", "anxieties", "nervous all the time", "always nervous", "constantly nervous",
             "anxious all the time", "always anxious", "constantly anxious", "anxious every day", "anxious lately",
             "anxious a lot", "anxiety lately", "anxiety every day", "so much anxiety"],
     "also": [HELP],
     "not": OWN_ENTRY + PETS + KIDS + SLEEP + OTHER_SENSE
            + ["social anxiety", "socially anxious", "panic attack*", "what is anxiety", "what causes anxiety",
               "difference between", "vs", "versus", "meditat*", "yoga", "breathing", "grounding", "therap*",
               "counsel*", "hotline*", "helpline*", "resource*", "support group*", "exercise*", "workout*", "gym",
               "music", "song*", "playlist*", "app", "apps", "book", "books", "tea", "teas", "essential oil*",
               "blanket*", "heart rac*", "racing heart", "normal", "journal*", "diary", "massage*", "aromatherapy",
               "nature", "progressive muscle", "pmr"],
     "answers": [_anxiety],
     "ask": "Is it tied to something specific, or more of a constant background worry?"},

    {"id": "health.anxiety.social",
     "any": ["social anxiety", "socially anxious", "anxious around people", "nervous around people",
             "anxious in social", "nervous in social", "anxious at parties", "nervous at parties", "awkward in social",
             "anxious meeting new people", "nervous meeting new people", "anxious talking to people",
             "nervous talking to people"],
     "not": PETS + KIDS + ["what is social anxiety", "difference between"],
     "answers": ["Start small and build up: pick low-stakes situations, like chatting with a cashier or a coworker, "
                 "and stay until the nerves ease instead of leaving early, since avoiding makes it grow. Go in with "
                 "a few questions to ask, because focusing on the other person quiets self-consciousness. If it's "
                 "holding you back, CBT for social anxiety works very well."],
     "ask": "Is it more about meeting new people, or speaking up in groups?"},

    {"id": "health.anxiety.normal",
     "any": ["normal", "okay to feel", "ok to feel", "okay to be", "ok to be"],
     "also": [["anxious", "anxiety", "nervous", "nerves", "jittery", "butterflies", "on edge"]],
     "not": PETS + KIDS + OTHER_SENSE + ["natural remed*", "naturally", "home remed*", "most common", "common cause*",
                                         "common sign*", "common symptom*", "blood pressure", "heart rate",
                                         "pulse", "test anxiety", "separation anxiety", "social anxiety"],
     "answers": [_normal],
     "ask": ""},

    {"id": "health.anxiety.heart_racing",
     "any": ["heart rac*", "racing heart", "heart pound*", "pounding heart", "palpitation*", "heart beating fast",
             "heart beats fast", "heart beating so fast", "heart is beating"],
     "also": [STRESS_WORDS + ["panic*"]],
     "not": PETS + KIDS + ["exercise*", "workout*", "running", "caffeine", "coffee", "energy drink*", "pregnan*"],
     "answers": ["A racing heart is a normal part of the stress response, since adrenaline speeds everything up, and "
                 "slow breathing with a long out-breath usually settles it within a few minutes. See a doctor if it "
                 "happens out of the blue, lasts a long time or keeps coming back, and call emergency services if it "
                 "comes with chest pain, fainting or trouble breathing."],
     "ask": ""},
]
