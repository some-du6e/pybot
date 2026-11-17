"""Health: meditation and mindfulness, aspect by aspect. How long to meditate, how soon it works,
the best time of day, a wandering mind, getting sleepy, restlessness, how to sit, whether it
really works, guided meditation, body scan, loving-kindness, walking meditation, and how to
practice mindfulness day to day and what it does for you.

"How do I start meditating?" is left to the topic fallback's tip (health.meditation), which
already answers it well; list asks ("what types of meditation are there?", "what are the
benefits of meditation?") belong to the examples rows in knowledge/lists/health.py, meditation
apps to technology.apps.meditation, and meditation at work to work.stress.mindfulness."""

from ._shared import MEDITATE, SLEEP, has, is_yesno

WORKPLACE = ["at work", "my job", "workplace", "office", "coworker*", "colleague*", "my boss", "workday",
             "work day", "at my desk"]


def _works(turn, ctx):
    if turn.qtype == "list":
        return ""
    if has(turn, *SLEEP):
        return ("Yes, it can: a 10-minute body scan or a guided sleep meditation in bed slows your breathing and "
                "quiets a racing mind, and studies find regular mindfulness practice improves sleep quality. Calm and "
                "Headspace both have sessions made for falling asleep.")
    if turn.qtype in ("explain", "why", "howto"):
        return ("Meditation calms the body's stress response: slow, focused breathing switches on the \"rest and "
                "digest\" side of your nervous system, lowering your heart rate and stress hormones, and with practice "
                "you get better at noticing anxious thoughts without getting swept up in them. Ten minutes a day "
                "for a few weeks makes a real difference.")
    return ("Yes, the research is solid: regular meditation lowers stress and anxiety, can bring down blood pressure, "
            "and improves sleep and focus. You don't need much, either: 10 minutes a day for a few weeks is usually "
            "enough to notice a difference, and apps like Headspace or Insight Timer make it easy to start.")


def _benefits(turn, ctx):
    if turn.qtype == "list":
        return ""  # "What are the benefits of meditation?": the examples row health.benefits_meditation
    return ("It lowers stress and anxiety, sharpens focus, helps you sleep and makes you less reactive when things "
            "go wrong, and regular practice can bring down blood pressure. Eight-week courses like MBSR have the "
            "strongest research behind them, but even 10 minutes a day helps within a few weeks.")


def _mindful(turn, ctx):
    if turn.qtype == "list":
        return ("Simple mindfulness exercises are mindful breathing (follow ten slow breaths), a body scan from toes "
                "to head, eating one meal without screens, a mindful walk where you notice each step, the 5-4-3-2-1 "
                "senses check, and a three-breath pause before you pick up your phone.")
    return ("Pick one daily thing to do with full attention, like your first sip of coffee, brushing your teeth or a "
            "short walk, and notice the sights, sounds and sensations instead of your thoughts. Add a 5-minute "
            "breathing practice each morning, and when you feel rushed, pause for three slow breaths. Apps like "
            "Headspace or Insight Timer have short beginner courses.")


ENTRIES = [
    {"id": "health.meditation.how_long",
     "any": ["how long", "how many minutes", "how much time", "minutes a day", "minutes per day", "minutes each day",
             "how often", "how many times", "long enough"],
     "also": [MEDITATE],
     "not": WORKPLACE + ["take", "takes", "taking", "until", "before i see", "before i notice", "results",
                         "app*", "course*", "retreat*", "class*", "been meditating", "have meditated"],
     "answers": ["Five to ten minutes a day is plenty to start, and doing it daily matters more than doing it for "
                 "long. Once that feels easy, build up to 15 or 20 minutes; most of the stress benefits seen in "
                 "studies come from about 10 to 20 minutes a day kept up for several weeks."],
     "ask": ""},

    {"id": "health.meditation.results",
     "any": ["how long does it take", "how long will it take", "how long until", "how long before", "how soon",
             "how quickly", "results", "see the benefits", "see benefits", "notice a difference",
             "notice any difference", "see a difference", "start working", "starts working", "start to work",
             "starts to work", "kick in", "take effect", "for meditation to work", "for mindfulness to work",
             "for it to work", "not working", "is not working", "does not work for me", "no difference"],
     "also": [MEDITATE],
     "not": WORKPLACE + ["app*", "how long should", "minutes a day", "class*", "course*"],
     "answers": ["Many people feel a little calmer after the first session, but the bigger changes come with regular "
                 "practice: studies of 8-week courses like MBSR find clear drops in stress and anxiety with about 10 "
                 "to 20 minutes a day. It usually starts to feel easier and more natural after two or three weeks."],
     "ask": ""},

    {"id": "health.meditation.best_time",
     "any": ["best time", "what time", "time of day", "morning or night", "morning or evening", "night or morning",
             "evening or morning", "in the morning or", "when should i", "when is the best", "when is it best"],
     "also": [MEDITATE],
     "not": WORKPLACE,
     "answers": ["Morning works best for most people: you're less likely to skip it and it sets a calm tone for the "
                 "day, so try it right after you wake up, before checking your phone. Really, though, the best time "
                 "is whenever you'll do it consistently, and a short session before bed helps if stress keeps you "
                 "awake."],
     "ask": ""},

    {"id": "health.meditation.wandering",
     "any": ["mind wander*", "mind keeps wandering", "thoughts wander", "can not focus", "can not concentrate",
             "hard to focus", "hard to concentrate", "trouble focusing", "trouble concentrating", "get distracted",
             "keep getting distracted", "distracted", "can not clear my mind", "clear my mind", "empty my mind",
             "stop thinking", "too many thoughts", "thoughts keep", "keep thinking", "racing thoughts", "mind races",
             "mind is racing", "busy mind", "can not quiet my mind", "quiet my mind", "doing it wrong",
             "doing it right"],
     "also": [MEDITATE],
     "answers": ["That's completely normal: a wandering mind isn't failing at meditation, noticing it and coming back "
                 "is the exercise itself, like a rep at the gym. Each time, gently note \"thinking\" and return to "
                 "your breath without judging yourself. Counting breaths from 1 to 10 and starting over, or "
                 "following a guided session, makes it easier."],
     "ask": ""},

    {"id": "health.meditation.sleepy",
     "any": ["fall asleep when", "fall asleep while", "fall asleep during", "falling asleep during",
             "falling asleep while", "falling asleep when", "fell asleep during", "fell asleep while", "sleepy when",
             "sleepy during", "sleepy while", "doze off", "dozing off", "nod off", "nodding off",
             "keep falling asleep", "always fall asleep", "get sleepy", "makes me sleepy", "makes me tired", "drowsy"],
     "also": [MEDITATE],
     "answers": ["It's common and not a bad sign, just your body telling you it's short on rest. To stay alert, sit "
                 "upright instead of lying down, meditate earlier in the day or after a bit of movement, and keep "
                 "your eyes slightly open with your gaze resting on the floor. If you meditate in bed to fall asleep, "
                 "though, drifting off is the goal."],
     "ask": ""},

    {"id": "health.meditation.sit_still",
     "any": ["sit still", "restless", "fidget*", "can not sit", "hate sitting", "sitting still", "antsy", "too hyper"],
     "also": [MEDITATE],
     "answers": ["Try meditation that moves: walking meditation, where you pay attention to each step, or yoga and tai "
                 "chi all count. You can also start with just 2 or 3 minutes, sit in a chair instead of on the floor, "
                 "or follow a guided session that gives your mind something to do. The restlessness usually fades "
                 "after a week or two."],
     "ask": ""},

    {"id": "health.meditation.posture",
     "any": ["sit cross legged", "cross legged", "posture", "position", "positions", "lie down", "lying down",
             "on a chair", "in a chair", "cushion", "eyes open", "eyes closed", "close my eyes", "my hands",
             "how should i sit", "how do i sit", "how to sit", "lotus"],
     "also": [MEDITATE],
     "not": ["sit still", "restless", "fall asleep", "falling asleep"],
     "answers": ["Any position works if you're comfortable and alert: a chair with your feet flat on the floor, a "
                 "cushion on the floor, or lying down if you won't nod off. Keep your back fairly straight but "
                 "relaxed, rest your hands on your thighs or in your lap, and either close your eyes or let your "
                 "gaze rest softly on the floor in front of you."],
     "ask": ""},

    {"id": "health.meditation.works",
     "any": ["does meditation", "can meditation", "will meditation", "would meditation", "is meditation",
             "meditation really", "meditation actually", "meditating really", "meditating actually",
             "heard meditation", "heard that meditation", "does meditating", "can meditating", "will meditating",
             "would meditating", "is meditating", "is mindfulness", "does mindfulness", "can mindfulness",
             "mindfulness really", "mindfulness actually", "heard mindfulness", "heard that mindfulness",
             "meditation help*", "meditation work*", "meditation reduce*", "meditation good for", "worth meditating",
             "meditation worth", "meditation a waste", "how does meditation", "how does mindfulness"],
     "not": WORKPLACE + ["how long", "how often", "best time", "app*", "what is meditation", "what is mindfulness",
                         "fall asleep when", "fall asleep while", "sleepy", "wander*", "posture", "sit", "type*",
                         "kind*", "class*", "music", "kids", "children", "students", "dog*", "benefit*",
                         "religio*", "buddhis*", "pray*"],
     "answers": [_works],
     "ask": ""},

    {"id": "health.meditation.benefits",
     "any": ["benefit*", "advantage*", "good for", "pros", "what does it do", "what can it do", "how can it help",
             "how will it help", "why should i"],
     "also": [MEDITATE],
     "not": WORKPLACE + ["kids", "children", "students", "school", "app*", "music", "dog*", "cat*"],
     "answers": [_benefits],
     "ask": ""},

    {"id": "health.meditation.guided",
     "any": ["guided meditation*", "guided session*", "guided practice*", "meditation recording*",
             "meditation video*", "meditation podcast*", "guided mindfulness"],
     "not": ["app*", "kids", "children"],
     "answers": ["Guided meditation is where a teacher or recording talks you through the session, telling you where "
                 "to put your attention, like your breath, your body or a calming scene, so you don't have to know "
                 "what to do. It's the easiest way to start: Insight Timer has thousands of free ones, and Headspace, "
                 "Calm and YouTube have plenty of 5 to 10 minute sessions."],
     "weight": 0.05,
     "ask": ""},

    {"id": "health.meditation.body_scan",
     "any": ["body scan*"],
     "not": ["airport*", "security", "mri", "ct scan*", "x ray*", "scanner*"],
     "answers": ["In a body scan you move your attention slowly through your body, from your toes up to the top of "
                 "your head, noticing sensations like warmth, tingling or tension without trying to change them. "
                 "Lie or sit comfortably and take 10 to 20 minutes; it's great for releasing tension, and many people "
                 "use it to fall asleep."],
     "weight": 0.05,
     "ask": ""},

    {"id": "health.meditation.loving_kindness",
     "any": ["loving kindness", "metta", "compassion meditation", "self compassion meditation"],
     "answers": ["In loving-kindness (metta) meditation you silently repeat kind wishes like \"May I be happy, may I "
                 "be healthy, may I be at ease\", first for yourself, then for someone you love, someone neutral, "
                 "someone difficult and finally everyone. Ten minutes a day builds warmth and eases "
                 "self-criticism, and Insight Timer has free guided versions."],
     "weight": 0.05,
     "ask": ""},

    {"id": "health.meditation.walking",
     "any": ["walking meditation", "meditate while walking", "meditating while walking", "meditative walk*",
             "mindful walk*", "mindful walking", "walk mindfully"],
     "answers": ["Walk slowly somewhere quiet, like a hallway or a park path, and put your attention on the feeling of "
                 "each step: heel, ball, toes, and the shift of weight from one foot to the other. When your mind "
                 "wanders, bring it back to your feet. Ten minutes is a good start, and it's a great option if "
                 "sitting still is hard."],
     "weight": 0.05,
     "ask": ""},

    {"id": "health.mindfulness.practice",
     "any": ["mindful*"],
     "also": [["start", "begin", "practice", "practise", "practicing", "practising", "get started", "every day",
               "daily", "day to day", "how do i", "how can i", "how to", "tips", "be more", "more mindful", "learn",
               "get into", "try", "incorporate", "routine", "habit", "exercise*", "activit*", "ideas", "simple",
               "where do i"]],
     "not": WORKPLACE + ["eating", "eat", "food", "meal*", "kid*", "child*", "student*", "class*", "classroom",
                         "school", "benefit*", "advantage*", "what is mindfulness", "app*", "difference", "vs",
                         "versus", "walk*", "parent*", "spending", "shopping", "money", "drinking", "alcohol"],
     "answers": [_mindful],
     "ask": ""},
]
