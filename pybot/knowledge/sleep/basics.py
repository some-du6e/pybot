from ..pets.words import PET

_PETS = PET + ["hamster*", "guinea pig*", "rabbit*", "bunny", "bunnies", "parrot*", "budgie*", "ferret*", "my bird",
               "pet bird*"]

ENTRIES = [
    {"id": "sleep.nap_length",
     "any": ["nap", "naps", "napping", "power nap"],
     "answers": ["A power nap of 10 to 20 minutes is the sweet spot: long enough to feel refreshed, short enough "
                 "that you wake up before deep sleep and avoid grogginess. Try to nap before mid-afternoon so it "
                 "doesn't push back your bedtime."]},
    {"id": "sleep.hours_needed",
     "any": ["how many hours", "how much sleep", "enough sleep", "hours of sleep"],
     "also": [["sleep*", "slept", "asleep", "bed", "bedtime", "nap*"]],  # "how many hours" alone is study or gym time
     "weight": -0.1,
     "not": _PETS,  # "How much sleep does my pet need?" (pybot/knowledge/pets/pet_wellbeing.py)  # the group is a gate, not extra evidence: keeps the score it had without one
     "answers": ["Most adults need 7 to 9 hours of sleep a night. Teens need 8 to 10 and school-age children "
                 "9 to 12. If you regularly need an alarm to drag you out of bed or feel tired by mid-morning, "
                 "you are probably not getting enough."]},
    {"id": "sleep.bedroom_environment",
     "any": ["bedroom environment", "bedroom", "room for sleep"],
     "also": [["sleep", "sleeping", "asleep", "bedtime"]],
     "answers": ["Keep the bedroom cool (around 18 C or 65 F), dark and quiet: blackout curtains, an eye mask or "
                 "earplugs help, and a fan or white-noise machine can cover sudden sounds. Keep screens out of "
                 "bed and save the bed for sleep so your brain links it with rest."]},
    {"id": "sleep.fall_asleep_faster",
     "any": ["fall asleep faster", "trouble sleeping", "can not sleep", "hard to fall asleep", "insomnia",
             "trouble falling asleep", "can not fall asleep", "can not seem to fall asleep", "difficulty sleeping",
             "hard time sleeping", "hard time falling asleep", "problems sleeping", "struggling to sleep",
             "not sleeping well", "sleeping badly", "sleeping poorly", "sleepless nights",
             "toss and turn", "tossing and turning"],
     # someone else's sleep: the parenting and pet entries own it
     "not": ["baby", "babies", "newborn*", "infant*", "toddler*", "dog", "dogs", "puppy", "puppies", "cat", "cats",
             "kitten*", "hamster*", "rabbit*", "parrot*"],
     "weight": -0.1,
     "answers": ["Go to bed and get up at the same time every day, stop caffeine after early afternoon, and put "
                 "screens away an hour before bed. If you can't fall asleep within about 20 minutes, get up and do "
                 "something calm in dim light until you feel sleepy."]},
]
