"""Pilates asks beyond what it is and mat vs reformer: how soon it shows results, what it does for you,
how often to go, how to start and what you need. Extends the "pilates" row in exercise.py (cells fill
gaps only; facts match the ask clause first). Format in pybot/modules/sports.py."""

SPORTS = [
    {"id": "pilates",
     "facts": [
         ([r"(see|notice|get|getting|show|shows|feel) (\w+ ){0,2}(results|a difference|changes|any change)",
           r"how (long|soon|quickly|fast) (\w+ ){0,5}(results|difference|change|changes|work|works|working|tone|toned)",
           r"how long (until|till|before|to|does it take to) (\w+ ){0,3}(see|notice|feel)",
           r"when (will|would|do|does|should|can|might) (\w+ ){0,3}(see|notice|feel|start seeing|start to see)"],
          "Most people feel stronger and stand taller within about 10 sessions, and see visible changes in core "
          "strength and tone after two to three months of two or three classes a week. Joseph Pilates promised "
          "that in 10 sessions you feel the difference, in 20 you see it, and in 30 you have a new body."),
     ],
     "benefits": "Pilates builds deep core strength, which supports your back and improves posture, and it adds "
                 "flexibility, balance and body control with low-impact moves that are easy on the joints. "
                 "Physical therapists use it for back-pain rehab, and dancers and athletes use it to prevent injuries.",
     "frequency_train": "Two or three sessions a week is the sweet spot: enough to build core strength and see changes "
                        "within a couple of months, with a rest day between. Since it's low impact, short 15 to 20 minute "
                        "mat routines on other days are fine too.",
     "beginner": "Start with a beginner mat class or an intro reformer session, where the instructor teaches the "
                 "basics first: breathing, a neutral spine and engaging your core. Move slowly and with control "
                 "rather than fast, and expect the first few classes to feel harder than they look.",
     "equipment": "For mat Pilates you need only a mat a little thicker than a yoga mat and fitted, comfortable "
                  "clothes, plus optional small props like a Pilates ring, resistance band or soft ball. Studio "
                  "classes use machines like the reformer, a sliding carriage with springs, which the studio provides.",
     },
]
