"""Sleep habit topics that people ask yes/no questions about: naps, screens in bed, melatonin,
sleeping in. Format in pybot/topics/__init__.py; yes/no cells in pybot/topics/verdicts/."""

TOPICS = [
    {"id": "sleep.naps",
     "any": ["nap", "naps", "napping", "power nap*", "siesta*", "nap time"],
     "not": ["baby", "babies", "toddler*", "newborn*", "infant*", "kitten*", "puppy", "puppies"],
     "tip": "Keep naps to 10 to 20 minutes and before about 3 p.m., so you wake up refreshed and still sleep well at "
            "night. If you have time for a longer one, about 90 minutes gives you a full sleep cycle.",
     "yesno": {
         "okay": "Yes, a short nap is fine and can boost your alertness and mood: keep it to 10 to 20 minutes, and nap "
                 "before about 3 p.m. so it doesn't keep you up at night.",
         "healthy": "Yes, short naps of 10 to 20 minutes improve alertness, mood and memory. Long or late naps can leave "
                    "you groggy and make it harder to fall asleep at night, so keep them short and early.",
     },
     "ask": "How are you sleeping at night?"},
    {"id": "sleep.screens",
     "any": ["phone in bed", "phone before bed", "phone at night", "screens before bed", "screen time before bed",
             "screens at night", "tv on", "with the tv", "television on", "fall asleep to the tv", "falling asleep to the tv",
             "sleep with my phone", "phone next to my bed", "scrolling in bed", "scroll in bed", "tablet before bed"],
     "tip": "Put screens away 30 to 60 minutes before bed, turn on night mode if you do use them, and charge your phone "
            "outside the bedroom. A book, a podcast or white noise makes an easier wind-down.",
     "yesno": {
         "okay": "Not really: screens before bed keep your brain alert and their light delays melatonin, so you fall "
                 "asleep later and sleep more lightly. Try putting them away 30 to 60 minutes before bed and charging "
                 "your phone outside the bedroom.",
     },
     "ask": "What time do you usually put the screens away?"},
    {"id": "sleep.melatonin",
     "any": ["melatonin"],
     "tip": "Melatonin works best in small doses, 0.5 to 3 mg about an hour before bed, mainly for jet lag or shifting "
            "your sleep schedule. For everyday sleep, a regular bedtime, a dark room and less screen time help more.",
     "yesno": {
         "safe": "Generally, yes, for short-term use: 0.5 to 3 mg about an hour before bed helps with jet lag and shift "
                 "work and isn't habit-forming. Check with a doctor before giving it to children or taking it for "
                 "months.",
         "works": "It helps some people: melatonin shifts your body clock, so it works best for jet lag, night shifts or "
                  "a late sleep schedule and less for general insomnia. Small doses, 0.5 to 3 mg an hour before bed, "
                  "are enough.",
     },
     "ask": "Is it for jet lag or for falling asleep in general?"},
    {"id": "sleep.sleeping_in",
     "any": ["sleep in on", "sleeping in on", "sleep in late", "sleeping in late", "sleep in until", "sleep late",
             "sleeping late", "lie in", "lie ins", "catch up on sleep", "catching up on sleep", "sleep debt",
             "oversleep*", "sleep until noon", "sleep in on weekends"],
     "not": ["baby", "babies", "toddler*", "newborn*", "infant*", "kid", "kids", "puppy", "puppies", "kitten*"],
     "tip": "Try to wake within about an hour of your usual time, even on weekends, so your body clock stays steady. "
            "If you're short on sleep, an earlier bedtime or a short early-afternoon nap helps more than a long lie-in.",
     "yesno": {
         "okay": "An extra hour now and then is fine, but sleeping in much longer shifts your body clock and makes "
                 "Monday mornings harder. Keep your wake-up time within about an hour, and go to bed earlier if "
                 "you're catching up.",
     },
     "ask": "What time do you usually wake up on weekdays?"},
]
