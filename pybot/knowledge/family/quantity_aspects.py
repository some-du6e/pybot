"""How long and how far ahead for family how-tos (task #942): how long a child's bedtime routine
should last and how far ahead to plan a family reunion and send its invitations. Each entry needs
the quantity ask and the topic, so it answers the question asked on its own and the follow-up to
a first answer ("My 4-year-old fights bedtime, any tips?" then "How long should the routine
last?"), which the contextual layer reads with the earlier message in front."""

KIDS = ["son", "sons", "daughter", "daughters", "kid", "kids", "child", "children", "toddler", "toddlers",
        "preschooler", "preschoolers", "little one", "little ones", "year old", "year olds", "boy", "girl", "baby",
        "babies", "twins", "infant"]

ENTRIES = [
    {"id": "family.bedtime.routine_length",
     "any": ["routine", "routines", "wind down", "winding down", "bedtime ritual"],
     "also": [["how long", "how many minutes", "how much time"],
              ["bedtime", "bed time", "night time", "nighttime", "sleep", "bed", "evening"], KIDS],
     "not": ["morning", "school morning", "workout", "skincare", "skin care", "dog", "dogs", "puppy", "cat", "cats"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Aim for 20 to 30 minutes from start to lights out: bath, pajamas and teeth, then a couple of short "
                 "books and a song with the lights low. Start at the same time every night so the steps themselves "
                 "tell your child that sleep is coming, and keep screens off for the hour before."]},

    {"id": "family.reunion.planning_lead_time",
     "any": ["reunion", "reunions"],
     "also": [["how far ahead", "how far in advance", "how many months", "how many weeks", "how early", "how soon",
               "how long before", "how long in advance", "how much notice", "in advance", "ahead of time",
               "months ahead", "weeks ahead", "when should i send", "when to send", "when should we send",
               "when do i send", "save the date", "save the dates", "when should i start", "when to start planning"]],
     "not": ["school reunion", "class reunion", "high school", "college reunion", "band reunion", "reunion tour"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Start planning a family reunion 9 to 12 months ahead, especially if relatives will travel or you want "
                 "a venue for a big group. Send save-the-dates about 6 months out and invitations 2 to 3 months before, "
                 "with an RSVP date about a month ahead so you can book food and space."]},
]
