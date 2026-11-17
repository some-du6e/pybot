"""Worry and prevention asks about carbon monoxide at home ("I'm worried about carbon monoxide at home. What
should I do?"). Alarm placement is home.safety.co_alarm, symptoms home.hazard.co_poisoning and a sounding
alarm home.hazard.co_alarm_sounding; this entry takes the asks those leave out, which want prevention."""

ENTRIES = [
    {"id": "home.safety.co_prevent",
     "any": ["carbon monoxide", "co poisoning", "co leak*"],
     "also": [["worried", "worry", "worries", "concerned", "scared", "afraid", "safe", "safety", "protect*",
               "prevent*", "avoid", "what should i do", "what can i do", "risk", "risks", "dangers"]],
     "not": ["car", "cars", "symptom*", "signs", "alarm is going off", "alarm went off", "alarm keeps", "beeping",
             "chirp*", "sounding", "where", "how many", "school", "science", "atom*", "molecule*", "photosynthesis"],
     "answers": ["Put a carbon monoxide alarm on every level and outside each bedroom, test it monthly and replace it "
                 "every 5 to 7 years. Have the furnace, water heater, chimney and any gas appliances checked once a "
                 "year, and never run a generator, grill or car in the garage or indoors, even with the door open. "
                 "If the alarm sounds or anyone feels headachy, dizzy or sick, get outside and call 911."]},
]
