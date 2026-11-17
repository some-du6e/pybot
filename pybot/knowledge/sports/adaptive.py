"""Sports for people with disabilities: "What sports can people in wheelchairs play?", "I'm looking for
adaptive sports for my son, who is blind. What options are there?". The Paralympics themselves are an
event row in events.py."""

ENTRIES = [
    {"id": "sports.adaptive",
     "any": ["adaptive sport*", "disability sport*", "para sport*", "parasport*", "wheelchair sport*", "disabled athlete*",
             "athletes with disabilit*", "sports for disabled", "sport for disabled", "with a disability", "with disabilit*",
             "wheelchair*", "blind", "visually impaired", "amputee*"],
     "also": [["sport", "sports", "athlete", "athletes", "play", "compete", "team", "teams", "league", "leagues",
               "activities", "exercise", "active"]],
     "not": ["ramp", "ramps", "parking", "bus", "train", "taxi", "uber", "lyft", "ride", "rides", "seats", "tickets"],
     "weight": 0.2,   # a disability and a sport word are two strong signals; trends' popular-sports list took these
     "answers": ["Popular adaptive sports include wheelchair basketball, tennis and rugby, para swimming, sitting "
                 "volleyball, boccia, goalball for blind and visually impaired players, para cycling on handcycles and "
                 "tandems, adaptive skiing and sled hockey. Local adaptive sports programs, Special Olympics for people "
                 "with intellectual disabilities, and your national Paralympic committee can point you to clubs nearby."]},
]
