"""Melatonin for children and teens. Adult melatonin asks are sleep.melatonin in aspects.py, which
stays out of messages about kids (sleep_aspects.NOT)."""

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
]
