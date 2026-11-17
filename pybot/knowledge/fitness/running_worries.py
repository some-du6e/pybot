"""Running worries: boredom, where to run, feeling self-conscious, little time, being overweight,
the dark, rain, music, surfaces, a beginner plan and calories.

"I want to start running, but I get bored so easily" names the sport, so the sports module's
running row answers it at 0.80 to 0.82 and would give the walk-run primer; these answers are also
its `skills_first` rows in pybot/knowledge/sports/running_more.py, which imports them from here.
The entries answer the other phrasings ("How can I make running less boring?", "Is it safe to run
at night?"), which name no sport cue. Every entry needs RUN in an `also` group (see running.py).

ASTHMA, SORE, APP and MOTIVATED are for the running row only: "Can I run with asthma?" is
sports.asthma's, soreness is exercise_science.py's, apps are technology's and motivation the
topic tip's (docs/fitness.md).
"""

from ._shared import is_yesno
from .running import RUN

BORED = ("Mix it up so your runs don't feel the same: try new routes, parks or trails, listen to music, a podcast "
         "or an audiobook, or run with a friend or a local club. Giving each run a purpose helps too, like short "
         "speed bursts one day and an easy longer run another, and signing up for a fun 5K a couple of months away "
         "gives you something to aim for.")

MOTIVATED = ("Pick a goal with a date, like a beginner 5K or a parkrun about eight weeks away, and put three short "
             "runs a week in your calendar like appointments. Lay out your kit the night before, follow a plan like "
             "Couch to 5K so every run has a clear job, and find a running buddy or group to keep you accountable. "
             "Logging each run in an app shows how far you've come.")

WHERE = ("Look for traffic-free places: parks, greenways, riverside or canal paths, or a school or college track, "
         "which is often open to the public outside school hours. Strava and MapMyRun show the routes local runners "
         "use. If you have to run on the road, face oncoming traffic, wear something bright and go early, when the "
         "streets are quieter.")

SHY = ("Almost every new runner feels that way, and most people you pass are busy with their own day, not watching "
       "you. Start somewhere quieter, like a park loop early in the morning or a treadmill, wear clothes you feel "
       "comfortable in and put on some music. A beginner group helps a lot, since everyone there is new too, and "
       "the feeling fades within a few weeks.")

TIME = ("You don't need long runs to get fitter: 20 to 30 minutes three times a week is plenty for a beginner, and "
        "even a 15-minute run on a busy day counts. Run straight from your front door to save travel time, put the "
        "runs in your calendar like meetings, and lay out your kit the night before so a morning or lunchtime run is "
        "easy to start.")

ASTHMA = ("Most people with asthma can run safely, and plenty of elite runners have it, including former marathon "
          "world record holder Paula Radcliffe. Check with your doctor first and keep your inhaler with you, since "
          "many people take a puff about 15 minutes before running. Warm up slowly for 10 minutes, start with "
          "walk-run intervals, and on cold, dry or high-pollen days run indoors or wear a buff over your mouth.")

HEAVY = ("You can start running at any size; just build up more gently. Begin with brisk 30-minute walks, then "
         "walk-run intervals like 30 to 60 seconds of easy jogging and 2 minutes of walking, three times a week on "
         "flat, even ground. Get cushioned shoes fitted at a running store, mix in low-impact cardio like cycling or "
         "swimming, and check with your doctor first if you have joint or heart problems.")

SORE = ("Sore legs for a day or two after your first runs are normal: it's delayed-onset muscle soreness, and it "
        "fades as your body adapts, usually within two or three weeks. Keep a rest day between runs, go for an easy "
        "walk, stretch gently or use a foam roller, and keep your pace easy. Sharp pain, swelling or pain that gets "
        "worse as you run is different, so rest and have it checked.")

DARK = ("Make sure drivers can see you: wear bright or reflective clothing plus a headlamp or clip-on lights, and "
        "stick to well-lit routes you already know. Run facing traffic where there's no sidewalk, keep one earbud "
        "out or the volume low, carry your phone, and tell someone your route and when you'll be back.")

RAIN = ("Running in the rain is fine as long as there's no thunder or lightning. Wear a light water-resistant jacket "
        "and a cap with a brim to keep rain off your face, synthetic clothes and socks rather than cotton, and some "
        "anti-chafe balm. Watch for slippery leaves and painted road lines, and stuff your wet shoes with newspaper "
        "afterward so they dry.")

MUSIC = ("Music makes running feel easier for most people, and upbeat songs at about 150 to 180 beats per minute "
         "help you keep a steady rhythm; Spotify and Apple Music have running playlists sorted by tempo. Outdoors, "
         "keep the volume low or use open-ear headphones so you can still hear traffic, cyclists and other people.")

SURFACE = ("Softer surfaces like grass, dirt trails and a rubber track are easier on your legs, while roads and "
           "pavement are firm and even, so mixing them is best. Grass, trails and sand also build ankle and calf "
           "strength but hide dips and roots, so ease in and watch your footing, and on hard ground, asphalt roads "
           "are a little kinder than concrete sidewalks.")

PLAN = ("A simple beginner plan is three runs a week on non-consecutive days, like Monday, Wednesday and Saturday. "
        "In week one, alternate 1 minute of jogging with 2 minutes of walking for 20 to 30 minutes, then lengthen "
        "the jogging and shorten the walking a little each week. Couch to 5K follows this pattern and gets most "
        "people running 30 minutes nonstop in about nine weeks.")

# Only the running row uses this one: "What's the best running app?" is technology's (apps.py).
APP = ("Start with a Couch to 5K app, like the free NHS Couch to 5K, which talks you through three walk-run "
       "sessions a week for nine weeks until you can run for 30 minutes. Nike Run Club is also free, with guided "
       "runs and beginner plans, and Strava is the favorite for logging runs, mapping routes and finding local "
       "clubs. You don't need a running watch at first: your phone does the job.")

CALORIES = ("Running burns roughly 100 calories per mile (about 60 per kilometer) for a 150-pound (68 kg) person, so "
            "a 30-minute run at an easy pace burns about 250 to 400 calories. You burn more if you're heavier or run "
            "faster or uphill, and a fitness tracker gives a rough estimate from your weight and heart rate.")


def _yes(text):
    """The answer, opened with "Yes, " when the message is a yes/no ask ("Can I run with asthma?")."""
    def answer(turn, ctx):
        return "Yes, " + text[:1].lower() + text[1:] if is_yesno(turn) else text
    return answer


_PEOPLE = ["dog", "dogs", "puppy", "kid", "kids", "child", "children", "son", "daughter", "toddler", "baby"]

ENTRIES = [
    {"id": "fitness.running.bored",
     "any": ["bored", "boring", "boredom", "monotonous", "tedious", "dull", "more fun", "more interesting",
             "more enjoyable", "less boring", "same route", "same old route", "spice up", "spice it up"],
     "also": [RUN],
     "not": _PEOPLE + ["errand*", "meeting", "meetings", "class", "lecture", "game", "match"],
     "answers": [BORED]},

    {"id": "fitness.running.where",
     "any": ["where should i run", "where can i run", "where to run", "where do i run", "where should i jog",
             "where can i jog", "where to jog", "places to run", "place to run", "safe place to run",
             "safe places to run", "traffic", "busy road", "busy roads", "no sidewalk", "no sidewalks",
             "no pavement", "no pavements", "routes to run", "route to run"],
     "also": [RUN],
     "not": ["traffic light*", "traffic jam*", "website traffic", "web traffic", "commute", "commuting", "car",
             "drive", "driving", "dark", "at night", "night"],
     "answers": [WHERE]},

    {"id": "fitness.running.self_conscious",
     "any": ["self conscious", "embarrass*", "intimidat*", "people staring", "people will stare", "people stare",
             "people watching me", "people will see", "people see me", "people judging", "judge me", "judging me",
             "laugh at me", "look silly", "look stupid", "look ridiculous", "look foolish", "look weird",
             "in public", "too shy", "so shy"],
     "also": [RUN],
     "answers": [SHY]},

    {"id": "fitness.running.short_on_time",
     "any": ["no time", "do not have time", "do not have much time", "do not have enough time",
             "do not have a lot of time", "not much time", "busy schedule", "busy life", "short on time",
             "only have 10 minutes", "only have 15 minutes", "only have 20 minutes", "only have 30 minutes",
             "only have half an hour", "only have a few minutes", "how long does a run need to be",
             "how long does a run have to be", "is a short run", "is a quick run", "short runs worth",
             "find the time", "find time"],
     "also": [RUN],
     "not": ["race", "marathon", "5k", "10k", "half marathon", "out of time", "lap time", "finish time"],
     "answers": [TIME]},

    {"id": "fitness.running.dark",
     "any": ["in the dark", "after dark", "at night", "night run*", "nighttime", "night time", "when it is dark",
             "when it gets dark", "before sunrise", "before dawn", "after sunset", "dark mornings",
             "dark evenings", "headlamp*", "head torch*", "reflective"],
     "also": [RUN],
     "not": _PEOPLE,
     "answers": [DARK]},

    {"id": "fitness.running.rain",
     "any": ["rain", "raining", "rainy", "rains", "wet weather", "drizzle", "drizzling", "downpour"],
     "also": [RUN],
     "not": _PEOPLE + ["rain gutter*", "rain boots", "rainwater"],
     "answers": [RAIN]},

    {"id": "fitness.running.music",
     "any": ["music", "playlist*", "song", "songs", "headphones", "earbuds", "earphones", "podcast*",
             "audiobook*", "spotify", "listen to music", "listening to music", "run with music",
             "running with music", "music while running", "music while i run", "music when i run",
             "music when running"],
     "also": [RUN],
     "not": ["festival*", "concert*", "band", "gig", "lessons", "music class*", "music school", "studio"],
     "answers": [MUSIC]},

    {"id": "fitness.running.surface",
     "any": ["grass or pavement", "pavement or grass", "grass or concrete", "concrete or grass", "grass or road",
             "road or grass", "grass or the road", "grass or asphalt", "asphalt or concrete", "concrete or asphalt",
             "trail or road", "road or trail", "surface", "surfaces", "on grass", "on the grass", "on concrete",
             "on pavement", "on the pavement", "on asphalt", "on sand", "on the sand", "on the beach",
             "softer ground", "hard ground"],
     "also": [RUN],
     "not": _PEOPLE + ["treadmill", "treadmills", "lawn", "mow*"],
     "answers": [SURFACE]},

    {"id": "fitness.running.plan",
     "any": ["beginner plan", "beginner schedule", "beginner program", "beginner running plan",
             "beginner running schedule", "beginner running program", "running plan", "running schedule",
             "running program", "jogging plan", "jogging schedule", "training plan", "training schedule",
             "weekly plan", "week by week", "plan for beginners", "plan for a beginner", "schedule for beginners",
             "schedule for a beginner", "program for beginners", "program for a beginner"],
     "also": [RUN],
     "not": ["marathon", "half marathon", "5k", "10k", "race", "races", "ultra*"],
     "answers": [PLAN]},

    {"id": "fitness.running.calories",
     "any": ["calorie*", "kcal"],
     "also": [RUN, ["burn", "burns", "burned", "burnt", "burning", "use", "uses", "much", "many"]],
     "not": ["eat", "eating", "intake", "diet", "food", "foods", "count", "counting", "deficit", "surplus"],
     "answers": [CALORIES]},

    {"id": "fitness.running.overweight",
     "any": ["overweight", "obese", "obesity", "plus size", "plus sized", "i am heavy", "i am very heavy",
             "i am quite heavy", "i am a bit heavy", "i am really heavy", "a lot of weight to lose",
             "lots of weight to lose", "carrying extra weight", "carrying a lot of weight", "bigger person",
             "heavier person", "heavy person"],
     "also": [RUN],
     "answers": [_yes(HEAVY)]},
]
