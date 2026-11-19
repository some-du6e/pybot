"""What water temperature to wash wool in (task #977), asked on its own or after hand-washing tips
("I want to hand-wash my cashmere sweater." -> "What water temperature should I use?")."""

ENTRIES = [
    {"id": "fashion.wool.wash_temperature",
     "any": ["wool", "woolen", "woollen", "wools", "cashmere", "merino", "sweater", "sweaters", "jumper", "jumpers"],
     "also": [["water temp*", "what temp*", "what temperature", "how hot", "how warm", "how cold", "cold water",
               "warm water", "hot water", "degrees", "which temperature", "what setting"]],
     "not": ["dryer", "iron", "ironing", "steam*", "store", "storing", "moth*", "weather", "outside", "wear it",
             "wear them"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Wash wool in cool to barely warm water, 30 C (85 F) at the most, and rinse at that same temperature: "
                 "hot water, sudden changes and rubbing are what shrink and felt it. A machine's wool or hand-wash "
                 "cycle at 30 C is fine too."]},
]
