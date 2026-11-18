"""Kids' and teens' sleep asks that pybot/modules/sleep_aspects.py leaves alone (its NOT list): melatonin
for children, and how much sleep teens need. Adult melatonin asks are sleep.melatonin in aspects.py."""

KIDS = ["kid", "kids", "child", "children", "son", "daughter", "toddler*", "teen", "teens", "teenager*",
        "preteen*", "tween*", "year old", "years old", "little one", "little ones", "boy", "girl", "baby",
        "babies", "grandson", "granddaughter", "grandkid*", "stepson", "stepdaughter", "pediatric*",
        "paediatric*", "school age"]

ENTRIES = [
    {"id": "sleep.melatonin.kids",
     "any": ["melatonin"],
     "also": [KIDS],
     "not": ["dog", "dogs", "cat", "cats", "puppy", "kitten", "pet", "pets"],
     "weight": 0.2,
     "answers": ["Check with your pediatrician first: melatonin can help some children for a short time, "
                 "especially with ADHD or autism, but a steady bedtime routine, no screens in the hour before bed "
                 "and a dark room fix most kids' sleep. If the doctor agrees, children usually need just 0.5 to 1 mg "
                 "30 to 60 minutes before bed, and keep gummies out of reach, since they look like candy."]},
    {"id": "sleep.teens.need",
     "any": ["teen", "teens", "teenager*", "teenage", "adolescent*", "high schooler*", "high school student*",
             "13 year old", "13 years old", "14 year old", "14 years old", "15 year old", "15 years old", "16 year old", "16 years old", "17 year old", "17 years old", "18 year old", "18 years old", "19 year old", "19 years old"],
     "also": [["more sleep", "less sleep", "much sleep", "enough sleep", "hours of sleep", "sleep until", "sleeps until",
               "sleep till", "sleeps till", "sleeps in", "sleeping in", "sleep in", "sleep so much", "sleeps so much",
               "sleeping so much", "sleep a lot", "sleeps a lot", "lazy", "sleep all day", "sleeps all day",
               "sleeping all day", "sleeps until noon", "sleep need", "sleep needs", "need sleep", "needs sleep"]],
     "not": ["baby", "babies", "toddler*", "newborn*", "infant*", "dog", "dogs", "cat", "cats", "puppy", "melatonin"],
     "weight": 0.1,
     "qtypes": ["yesno"],
     "answers": ["Yes, really: teens need 8 to 10 hours, more than most adults, and puberty shifts their body clock "
                 "about two hours later, so they can't fall asleep early and struggle to wake for school. Long weekend "
                 "lie-ins are them catching up. A steady wake-up time, morning daylight and phones out of the bedroom "
                 "help most."]},
    {"id": "sleep.teens.need_amount",
     "any": ["teen", "teens", "teenager*", "teenage", "adolescent*", "high schooler*", "high school student*",
             "13 year old", "13 years old", "14 year old", "14 years old", "15 year old", "15 years old", "16 year old", "16 years old", "17 year old", "17 years old", "18 year old", "18 years old", "19 year old", "19 years old"],
     "also": [["more sleep", "less sleep", "much sleep", "enough sleep", "hours of sleep", "sleep until", "sleeps until",
               "sleep till", "sleeps till", "sleeps in", "sleeping in", "sleep in", "sleep so much", "sleeps so much",
               "sleeping so much", "sleep a lot", "sleeps a lot", "lazy", "sleep all day", "sleeps all day",
               "sleeping all day", "sleeps until noon", "sleep need", "sleep needs", "need sleep", "needs sleep"]],
     "not": ["baby", "babies", "toddler*", "newborn*", "infant*", "dog", "dogs", "cat", "cats", "puppy", "melatonin"],
     "weight": 0.1,
     "not_qtypes": ["yesno"],
     "answers": ["Teens need 8 to 10 hours, more than most adults, and puberty shifts their body clock "
                 "about two hours later, so they can't fall asleep early and struggle to wake for school. Long weekend "
                 "lie-ins are them catching up. A steady wake-up time, morning daylight and phones out of the bedroom "
                 "help most."]},
]

# Teens' late body clock: "My 16-year-old can't fall asleep before midnight. Is that normal?", "Why do teenagers
# stay up so late?", "How do I get my teen to go to bed earlier?"
TEENS = ["teen", "teens", "teenager*", "teenage", "adolescent*", "high schooler*", "high school student*", "13 year old",
         "13 years old", "14 year old", "14 years old", "15 year old", "15 years old", "16 year old", "16 years old",
         "17 year old", "17 years old", "18 year old", "18 years old"]
LATE = ["stay up", "stays up", "staying up", "stayed up", "up late", "up until", "up till", "night owl*", "late at night",
        "late nights", "fall asleep", "falls asleep", "falling asleep", "go to bed", "goes to bed", "going to bed",
        "get to bed", "bed earlier", "bedtime", "bedtimes", "sleep schedule", "body clock", "midnight", "1am", "2am",
        "3am", "1 am", "2 am", "3 am"]
LATE_NOT = ["baby", "babies", "toddler*", "newborn*", "infant*", "dog", "dogs", "cat", "cats", "puppy", "melatonin",
            "party", "parties", "curfew*", "driving", "drive", "car"]
LATE_TEXT = ("puberty shifts teens' body clocks about two hours later, so most can't fall asleep much before 11 p.m. or "
             "midnight, even though they still need 8 to 10 hours. Big weekend lie-ins push it later still, so a "
             "wake-up time within an hour or two of school days, morning daylight and phones out of the bedroom help "
             "most.")

ENTRIES += [
    {"id": "sleep.teens.late_clock",
     "any": TEENS, "also": [LATE], "not": LATE_NOT, "weight": 0.1, "qtypes": ["yesno"],
     "answers": ["Yes, it's normal: " + LATE_TEXT]},
    {"id": "sleep.teens.late_clock_why",
     "any": TEENS, "also": [LATE], "not": LATE_NOT, "weight": 0.1, "not_qtypes": ["yesno"],
     "answers": ["It's biology more than bad habits: " + LATE_TEXT]},
]
