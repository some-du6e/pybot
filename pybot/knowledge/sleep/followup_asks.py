"""Whether waking to an alarm or naturally is better, a second question after alarm-sound or
morning-routine answers (task #751). Also answers the same ask as a first message."""

ENTRIES = [
    {"id": "sleep.wake.alarm_or_natural",
     "any": ["naturally", "without an alarm", "without alarm", "no alarm", "natural waking", "wake up natural*",
             "waking up natural*", "body clock wake*"],
     "also": [["wake", "waking", "wakes", "woke", "get up", "getting up", "alarm", "alarms"]],
     "not": ["baby", "babies", "toddler*", "kid", "kids", "child", "children", "teen*", "dog", "cat"],
     "answers": ["Waking naturally is better when you can: it means you've had enough sleep and surfaced at the end "
                 "of a sleep cycle, so you feel less groggy. Most people still need an alarm on workdays, so the "
                 "trick is a steady bedtime early enough that you often wake just before it, and a gentle or "
                 "gradual alarm, or a sunrise lamp, rather than a loud buzzer."]},
]
