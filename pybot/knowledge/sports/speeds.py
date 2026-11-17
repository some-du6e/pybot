"""How fast: "How fast do F1 cars go?", "How fast can a racehorse run?", "How fast is a pro
serve?". Each entry extends the sport with the same id (no "names": see pybot/modules/sports.py)
with a `speed` cell; a sport without one falls back to its records cell."""

SPORTS = [
    {"id": "formula1",
     "speed": "F1 cars reach about 350 km/h (220 mph) on the fastest straights, like Monza, Baku and Las Vegas, and go "
              "from 0 to 100 km/h in about 2.6 seconds. Their real edge is cornering, where downforce lets drivers pull "
              "5 to 6 g."},
    {"id": "nascar",
     "speed": "NASCAR Cup cars hit about 190 to 200 mph at the big superspeedways, Daytona and Talladega, where engine "
              "limits stop them going faster, and much less on short tracks, where braking and grip matter more."},
    {"id": "cycling",
     "speed": "Tour de France riders average about 40 to 42 km/h (25 to 26 mph) over a stage, sprinters top 70 km/h at "
              "the finish, and descents can pass 100 km/h. A fit amateur averages about 25 to 30 km/h on flat roads."},
    {"id": "track",
     "speed": "Usain Bolt reached about 44.7 km/h (27.8 mph) during his 9.58-second 100 m world record in 2009, the "
              "fastest a human has been measured running. Elite women sprinters reach about 40 km/h, and a typical "
              "jogger runs at 8 to 12 km/h."},
    {"id": "horse_racing",
     "aka": ["racehorse", "racehorses", "race horse", "race horses", "thoroughbred", "thoroughbreds"],
     "speed": "Thoroughbred racehorses gallop at about 40 to 44 mph (65 to 70 km/h) at full speed, and Quarter Horses "
              "sprinting a quarter mile are even faster, up to about 55 mph."},
    {"id": "tennis",
     "speed": "Top men serve at about 210 to 230 km/h (130 to 145 mph), and the fastest serves recorded are around 250 "
              "to 263 km/h (155 to 163 mph). Top women serve at about 175 to 200 km/h, and the fastest a little over "
              "210 km/h."},
    {"id": "baseball",
     "speed": "MLB fastballs average about 94 mph, and the fastest pitch recorded is Aroldis Chapman's 105.8 mph in "
              "2010. A hard-hit ball comes off the bat at over 100 mph, and the fastest runners cover about 30 feet a "
              "second."},
    {"id": "hockey",
     "speed": "Elite slapshots travel over 100 mph, and Zdeno Chara's 108.8 mph at the 2012 All-Star skills contest is "
              "the NHL record. The fastest skaters reach about 25 mph."},
    {"id": "badminton",
     "speed": "A badminton smash is the fastest shot in any racket sport: elite players hit over 400 km/h, and "
              "Satwiksairaj Rankireddy's 565 km/h smash in 2023 is the Guinness record. The feathers slow the shuttle "
              "sharply, so it arrives much slower."},
    {"id": "golf",
     "speed": "PGA Tour players swing the driver at about 115 mph and launch the ball at around 170 mph, while the "
              "longest hitters top 190 mph of ball speed. An average male amateur swings at about 90 to 95 mph."},
    {"id": "soccer",
     "speed": "The hardest shots fly at over 120 km/h (75 mph), and the quickest players, like Kylian Mbappe, sprint at "
              "about 36 km/h (22 mph). A typical pro covers 10 to 12 km in a match."},
    {"id": "swimming",
     "speed": "Elite sprinters swim the 100 m freestyle in about 46 to 47 seconds, roughly 8 km/h (5 mph), while a fit "
              "recreational swimmer manages about 2 to 3.5 km/h."},
    {"id": "skiing",
     "speed": "Downhill ski racers reach about 120 to 150 km/h (75 to 95 mph), and speed skiers on special straight "
              "tracks have passed 250 km/h. Recreational skiers usually cruise at 20 to 40 km/h."},
    {"id": "cricket",
     "speed": "Fast bowlers deliver at about 135 to 150 km/h (85 to 93 mph), and the fastest ball recorded is Shoaib "
              "Akhtar's 161.3 km/h (100.2 mph) in 2003."},
]
