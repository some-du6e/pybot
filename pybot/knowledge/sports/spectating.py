"""Watching in person and etiquette: "I'm going to my first baseball game, what should I know?",
"What should I bring to a hockey game?", "What's the etiquette on a golf course?". Each entry
extends the sport with the same id (no "names": see pybot/modules/sports.py) with a `spectator`
cell (going to watch) and, where players ask too, an `etiquette` cell (how to behave when playing;
a sport without one falls back to its spectator cell)."""

SPORTS = [
    {"id": "baseball",
     "spectator": "A game takes about two and a half to three hours over nine innings. Get there early for batting "
                  "practice, bring a glove if you're sitting along the baselines for foul balls, stand and sing during "
                  "the seventh-inning stretch, and feel free to wander the concourse for a hot dog between innings."},
    {"id": "cricket",
     "spectator": "Check the format first: a T20 lasts about three and a half hours, a one-day match most of the day and "
                  "a Test up to five days, with lunch and tea breaks. Bring sunscreen, a hat and layers, applaud good "
                  "play from both sides, and only move to or from your seat between overs."},
    {"id": "tennis",
     "spectator": "Stay seated and quiet during points, and only move to or from your seat at the changeovers, after "
                  "every odd game. Clap when the point ends, not during the rally, skip flash photos, and bring a hat, "
                  "sunscreen and layers; at Wimbledon, strawberries and cream are the tradition.",
     "etiquette": "Call the lines on your side fairly and announce the score before you serve, wait for a point to end "
                  "before walking behind someone's court, return stray balls between points, and shake hands at the net "
                  "afterward. As a spectator, stay quiet during points and move only at changeovers."},
    {"id": "soccer",
     "spectator": "Arrive early to watch the warm-up and soak up the songs, wear the home colors in a home section "
                  "(never the away team's), and check the stadium's bag rules. A match is two 45-minute halves plus "
                  "stoppage time, about two hours with halftime."},
    {"id": "american_football",
     "spectator": "An NFL game lasts about three hours, and the parking lots open hours early for tailgating, so arrive "
                  "well before kickoff for the full experience. Check the stadium's clear-bag policy, dress for the "
                  "weather, and learn how downs work so you can follow each drive."},
    {"id": "basketball",
     "spectator": "An NBA game lasts about two and a half hours, with timeouts filled by music, contests and the kiss "
                  "cam. Arrive early to watch warm-ups, when players shoot around near the court, and check the arena's "
                  "bag policy; it's indoors, so you only need a light layer."},
    {"id": "hockey",
     "spectator": "Dress in layers, since it's cool near the ice, and get there early for warm-ups, when players skate "
                  "right by the glass. A game takes about two and a half hours with two intermissions, and you should "
                  "wait for a stoppage in play before walking to your seat."},
    {"id": "golf",
     "spectator": "At a golf tournament, stay still and silent while a player sets up and swings, keep your phone on "
                  "silent (the Masters bans phones altogether), and follow the ropes and marshals. Wear comfortable "
                  "shoes for several miles of walking, or pick a grandstand hole and watch the groups come through."},
    {"id": "formula1",
     "spectator": "A race weekend runs Friday to Sunday: practice on Friday, final practice and qualifying on Saturday, "
                  "and the race, about 90 minutes to two hours, on Sunday. Bring ear protection, sunscreen and "
                  "comfortable shoes, and pick a grandstand at a slow corner or facing a big screen for the best view."},
    {"id": "nascar",
     "spectator": "Bring ear protection, since the cars are deafening, plus sunscreen and a scanner or the app to hear "
                  "the drivers' radios. Races take about three to four hours, and fans arrive early for tailgating, the "
                  "pre-race show and driver introductions."},
    {"id": "horse_racing",
     "spectator": "Visit the paddock before each race to see the horses up close, and know that a bet can be as small "
                  "as $2. Most race days are casual, but the Kentucky Derby and Royal Ascot are famous for hats and smart "
                  "outfits; races last only a minute or two, so check the race card for post times."},
    {"id": "rugby",
     "spectator": "Rugby crowds are famously friendly, and home and away fans usually sit together. Stay quiet while a "
                  "kicker lines up a shot at goal, and expect a match of two 40-minute halves, about 100 minutes in "
                  "all."},
    {"id": "marathon",
     "spectator": "Pick two or three spots along the course and track your runner on the race app, since they'll pass in "
                  "seconds. Make a bright sign, cheer the names on bibs, and agree on a meeting point away from the "
                  "crowded finish."},
    {"id": "surfing",
     "etiquette": "The surfer closest to the peak of the wave has priority, so never drop in on someone already riding "
                  "it, and paddle wide around people riding toward you rather than through their line. Wait your turn "
                  "in the lineup, keep hold of your board, and beginners should stay off crowded breaks."},
    {"id": "skiing",
     "etiquette": "People below you on the slope have the right of way, so it's your job to avoid them. Stop only where "
                  "you're visible from above, look uphill before setting off, stay in control, and clear the lift "
                  "unloading area quickly."},
    {"id": "bowling",
     "etiquette": "The bowler on your right goes first if you step up at the same time, stay in your own lane, and wait "
                  "for the pinsetter to finish before rolling. Keep street shoes, food and drinks off the approach, since "
                  "anything sticky can make the next bowler slip."},
    {"id": "climbing",
     "etiquette": "At a climbing gym, never walk or stand under someone who's climbing, take turns on boulder problems "
                  "instead of jumping on, brush off over-chalked holds, and keep your gear out of the landing zones. "
                  "Outdoors, leave no trace and follow local access rules."},
]
