"""Work: breaks during the workday. How long and how often to take them, relaxing or meditating
on a break, creative and hobby ideas, games with coworkers, and short walks.

A general "what can I do on my lunch break" list is the examples row work.break_activities;
desk stretches are fitness.stretch.desk, power naps sleep.nap_length, snacks food.healthy_snacks.
"Break" also means breaking a habit or a bone and spring break, so each entry needs a break
phrase from BREAK, not the bare word."""

from ._people import COWORKER, FAMILY, SCHOOL, SPORT

BREAK = ["lunch break*", "coffee break*", "short break*", "quick break*", "work break*", "my break", "my breaks",
         "our break", "our breaks", "a break at work", "breaks at work", "break at work", "breaks during work",
         "break during work", "break time", "breaktime", "rest break*", "15 minute break*", "10 minute break*",
         "5 minute break*", "30 minute break*", "breaks in my workday", "breaks during the workday",
         "break from my desk", "breaks from my desk", "take a break", "taking a break", "take breaks", "taking breaks"]
NOT_BREAK = SCHOOL + ["spring break", "winter break", "summer break", "fall break", "christmas break", "break up",
                      "breakup", "broke up", "break a habit", "broken", "break in", "break into", "breakfast",
                      "heartbreak", "jailbreak", "tie break*", "commercial break"]

ENTRIES = [
    {"id": "work.break.how_long",
     "any": ["how long", "how often", "how many", "how much time", "enough breaks", "entitled to", "allowed",
             "legally", "by law", "required", "supposed to take", "should i take"],
     "also": [BREAK + ["breaks", "a break"], ["at work", "for work", "my work", "job", "shift", "shifts", "workday",
                                              "work day", "office", "desk", "employer", "boss", "manager", "hour shift"]],
     "not": NOT_BREAK + FAMILY + ["how long does it take", "how many calories", "workout", "between sets",
                                  "gym", "running", "study", "studying"],
     "weight": 0.1,
     "answers": ["A short break of 5 to 10 minutes every hour or so keeps you sharp, and a typical workday adds a 30 to "
                 "60 minute lunch; many places also give a paid 10 to 15 minute rest break per 4 hours. Legal minimums "
                 "vary by country and state, so check your contract or employee handbook. Do you work shifts or a "
                 "regular office day?"]},
    {"id": "work.break.relax",
     "any": ["relax*", "recharge*", "destress", "de stress", "reduce stress", "stress relief", "relieve stress",
             "calm down", "reset", "refresh*", "unwind", "clear my head", "clear my mind", "less stressed",
             "rejuvenat*", "energiz*", "more energy", "less tired", "feeling tired", "re energize"],
     "also": [BREAK],
     "not": NOT_BREAK + FAMILY + ["vacation", "weekend", "nap"],
     "weight": 0.1,
     "answers": ["Step outside for a 5 to 10 minute walk, try box breathing (in for 4, hold for 4, out for 4, hold for "
                 "4), stretch your neck and shoulders, or close your eyes and listen to one favorite song. Leaving your "
                 "phone and email alone is what makes it a real break. How long are your breaks usually?"]},
    {"id": "work.break.meditation",
     "any": ["meditat*", "mindful*", "breathing exercise*", "breathwork", "deep breathing"],
     "also": [BREAK],
     "not": NOT_BREAK + FAMILY,
     "weight": 0.15,
     "answers": ["Try a 5-minute breathing break: sit comfortably, close your eyes, breathe in for 4 counts and out for "
                 "6, and gently bring your attention back whenever your mind wanders. Free apps like Insight Timer, "
                 "Headspace or Calm have short guided sessions you can do at your desk or in a quiet room. Do you have "
                 "a quiet spot you can use?"]},
    {"id": "work.break.creative",
     "any": ["creative", "creativity", "hobby", "hobbies", "art", "arts", "craft*", "draw*", "doodl*", "sketch*",
             "journal*", "knit*", "crochet*", "write", "writing", "poetry", "read", "reading", "music", "instrument",
             "photography", "something fun", "something different", "learn something", "learning"],
     "also": [BREAK],
     "not": NOT_BREAK + FAMILY + ["read that", "i read", "eat", "eating", "lunch ideas", "pack", "food", "snack*"],
     "weight": 0.15,
     "answers": ["Pick something small and absorbing that fits in a bag: sketching or doodling, journaling, a crossword "
                 "or sudoku, a few chapters of a novel, knitting or crochet, or a language lesson on Duolingo. Even 15 "
                 "minutes of something creative gives your mind a real rest from work. What kinds of creative things "
                 "do you enjoy?"]},
    {"id": "work.break.games",
     "any": ["game", "games", "puzzle*", "quiz*", "trivia", "cards", "card game*", "board game*", "ping pong",
             "table tennis", "foosball", "darts"],
     "also": [BREAK, COWORKER + ["at work", "office", "my team", "our team", "the team", "colleague"]],
     "not": NOT_BREAK + FAMILY + [w for w in SPORT if w not in ("game", "games")],
     "weight": 0.2,
     "answers": ["Quick games that fit a break are the daily Wordle or a crossword solved together, a trivia app, card "
                 "games like Uno or rummy, chess, darts, and table tennis or foosball if there's room. Keep each round "
                 "under 15 minutes so anyone can join in. How many people usually take breaks together?"]},
    {"id": "work.break.walks",
     "any": ["walk", "walks", "walking", "stroll*", "step outside", "go outside", "going outside", "fresh air"],
     "also": [BREAK],
     "not": NOT_BREAK + FAMILY + ["dog", "dogs", "walk to work", "walking to work", "walk my dog"],
     "weight": 0.1,
     "answers": ["A brisk 5 to 10 minute walk is one of the best break activities: it gets your blood moving after "
                 "sitting, eases a stiff back and shoulders, and lifts your mood and focus for the next hour, while "
                 "daylight helps you sleep better at night. A loop around the block or a few flights of stairs both "
                 "count. Is there somewhere pleasant to walk near your work?"]},
]
