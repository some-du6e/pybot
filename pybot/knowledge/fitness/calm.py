"""Mind-body asks with a narrow aspect: a few quick yoga poses to unwind before bed, one breathing
exercise right before a stressful moment (a presentation, an interview, a race), and how to
visualize a workout or game. The broad entries (yoga.py's sleep routine, health/breathing.py's
guided exercise, the sports-psychology definition) keep the general asks."""

_EVENT = ["presentation", "presentations", "interview", "interviews", "exam", "exams", "test", "speech", "speeches",
          "meeting", "meetings", "game", "games", "match", "race", "recital", "performance", "perform", "audition",
          "pitch", "public speaking", "talk", "competition", "tryout", "tryouts", "flight", "date", "big day"]


def _visualize(turn, ctx):
    words = turn.wordset
    if words & {"game", "games", "match", "race", "competition", "tryout", "tryouts", "meet", "shot", "serve"}:
        return ("The night before and again before warm-up, close your eyes and play 3 to 5 minutes of the game in "
                "first person: your first touches, a few key plays going right, and calmly bouncing back from a "
                "mistake. Include the crowd noise, the feel of the ball and your breathing, at real-time speed.")
    return ("Sit somewhere quiet for 3 to 5 minutes before you train and run the workout in first person, as if "
            "you're inside it: setting up for your first lift, the bar in your hands, clean reps, and the last hard "
            "set going up smoothly. Picture yourself handling a tough rep calmly too, and keep it at real-time "
            "speed rather than skipping ahead.")


ENTRIES = [
    {"id": "fitness.yoga.bedtime_poses",
     "any": ["before bed", "before bedtime", "at bedtime", "bedtime", "before sleep", "before sleeping",
             "before i sleep", "before going to sleep", "in bed", "unwind", "wind down", "help me sleep",
             "help with sleep", "fall asleep", "sleep better", "racing mind", "mind is racing", "mind races",
             "mind is always racing"],
     "also": [["yoga"],
              ["pose", "poses", "stretch", "stretches", "routine", "sequence", "which", "what", "flow"]],
     "not": ["dog", "dogs", "cat", "cats", "baby", "toddler", "kids", "pregnan*", "after yoga", "eat", "eating",
             "food", "coffee"],
     "answers": ["In ten minutes, try a seated forward fold, a reclined butterfly (soles together, knees falling open) "
                 "and legs up the wall, staying 2 or 3 minutes in each. Breathe in for 4 counts and out for 8 as you "
                 "hold them: the long exhale is what slows a racing mind."],
     "ask": ""},

    {"id": "fitness.calm.breathing_before_event",
     "any": ["breathing exercise*", "breathing technique*", "breathing trick*", "breathing method*",
             "way to breathe", "how to breathe", "deep breathing", "deep breath*", "breathe", "breathing"],
     "also": [["before", "right before", "beforehand", "just before", "ahead of", "prior to", "pre"],
              _EVENT + ["nervous", "nerves", "anxious", "anxiety", "panic", "jitters", "stage fright", "calm down"]],
     "not": ["dog", "dogs", "cat", "cats", "baby", "asthma", "short of breath", "shortness of breath", "swim*",
             "singing", "sing", "plank*", "lifting", "squat*", "running", "run", "chest pain", "cpr",
             "breathing test", "breath test", "breathalyzer", "sleep", "bed", "bedtime"],
     "answers": ["Try the physiological sigh: two breaths in through your nose, the second topping up the first, then "
                 "one long, slow breath out through your mouth. Five or six rounds, about a minute, calms your heart "
                 "rate quickly, and you can do it unnoticed in a hallway or at your desk. Box breathing (in 4, hold "
                 "4, out 4, hold 4) works well too."],
     "ask": ""},

    {"id": "fitness.mind.visualize_how",
     "any": ["visualiz*", "visualis*", "mental imagery", "mental rehearsal", "mentally rehearse", "picture my",
             "picture the", "imagine my", "visualization"],
     "also": [["how", "how do i", "how should i", "how exactly", "steps", "exactly", "technique", "tips", "properly",
               "the right way", "actually helps", "work"],
              ["gym", "workout", "workouts", "session", "lift", "lifts", "lifting", "training", "sets", "game",
               "games", "match", "race", "competition", "tryout", "tryouts", "meet", "practice", "run", "shot",
               "serve", "athlete", "athletes", "sport", "sports"]],
     "not": ["data", "chart", "charts", "graph", "graphs", "python", "excel", "spreadsheet", "dashboard",
             "vision board", "manifest*", "wedding", "house", "home", "room", "dog", "dogs"],
     "answers": [_visualize],
     "ask": ""},
]
