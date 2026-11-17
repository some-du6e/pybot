"""Late starters: "Is 30 too old to start soccer?", "Can adults learn to ice skate?", "I'm 50, can
I still take up golf?". Each entry extends the sport with the same id (no "names": see
pybot/modules/sports.py) with a `late_start` cell. The module puts "No, " before the cell for a
too-old ask and "Yes, " for another yes/no ask, so every cell opens with a common lowercase-safe
word, never a name."""

SPORTS = [
    {"id": "soccer",
     "late_start": "plenty of adults start soccer in their 30s and 40s. Look for adult beginner sessions or small-sided "
                   "recreational leagues, and build your running fitness first, since that's the hardest part; ball "
                   "skills come quickly with regular touches against a wall."},
    {"id": "basketball",
     "late_start": "lots of adults pick up basketball later through pickup games, rec leagues and adult clinics. Work on "
                   "ball handling and form shooting close to the hoop, and build up slowly, since sudden jumps and cuts "
                   "are hard on untrained ankles and knees."},
    {"id": "tennis",
     "late_start": "tennis is one of the easiest sports to start later, and many people take it up in their 40s, 50s or "
                   "beyond. Book a few adult beginner lessons, join social or league play at your level, and try "
                   "doubles, which needs less running."},
    {"id": "golf",
     "late_start": "golf is one of the most popular sports to start late, and many players take it up in their 40s, 50s "
                   "or after retiring. Take a few lessons on grip, stance and swing, practice at the range and on a "
                   "par-3 course, and handicaps let you play with anyone."},
    {"id": "swimming",
     "late_start": "adults learn to swim all the time. Most pools run adult beginner lessons in small groups, starting "
                   "with floating, breathing and kicking before strokes, and many nervous non-swimmers are swimming "
                   "laps within a few months."},
    {"id": "figure_skating",
     "late_start": "lots of adults learn to skate. Most rinks run adult learn-to-skate classes, and with a lesson a week "
                   "plus some practice at public sessions, most people are gliding, stopping and turning within a couple "
                   "of months; bend your knees and wear a helmet at first."},
    {"id": "gymnastics",
     "late_start": "adult gymnastics classes are common now, teaching basics like rolls, handstands, cartwheels and bar "
                   "work. You won't be doing elite skills, but strength, flexibility and body control improve quickly "
                   "at any age."},
    {"id": "martial_arts",
     "late_start": "most dojos have adults starting from scratch in their 30s, 40s and later, and karate, judo, "
                   "Brazilian jiu-jitsu and taekwondo all run adult classes. Progress through the belts comes from "
                   "showing up consistently, not from age."},
    {"id": "boxing",
     "late_start": "plenty of adults start boxing for fitness in their 30s, 40s and 50s. Boxing gyms run beginner "
                   "classes where you learn the stance, footwork and basic punches on bags and pads, with no sparring "
                   "unless you want it."},
    {"id": "hockey",
     "late_start": "adult hockey is full of late starters, with learn-to-play programs and non-checking rec leagues. "
                   "Learn to skate first, since skating is the hardest part, then add stick handling and passing."},
    {"id": "skiing",
     "late_start": "adults learn to ski all the time, and three or four days of lessons are usually enough to link "
                   "turns on green runs. Book lessons rather than learning from friends, and rent gear at first."},
    {"id": "snowboarding",
     "late_start": "adults learn to snowboard all the time, though the first two or three days mean a lot of falling. "
                   "Take lessons, wear wrist guards and padded shorts, and most people are linking turns by the third "
                   "day."},
    {"id": "surfing",
     "late_start": "many people learn to surf in their 30s, 40s and later. Take lessons on a big soft-top board at a "
                   "gentle beach break and build paddling fitness by swimming; riding unbroken waves takes a few months "
                   "of regular sessions."},
    {"id": "climbing",
     "late_start": "climbing gyms are full of people who began in their 30s, 40s and 50s, and technique and footwork "
                   "matter more than strength. Take an intro class, start on easy routes and rest your fingers between "
                   "sessions."},
    {"id": "volleyball",
     "late_start": "adult rec leagues and drop-in volleyball welcome beginners, and passing, setting and serving come "
                   "quickly with practice. Try a beginner clinic first, or grass and beach volleyball for a more social "
                   "start."},
    {"id": "baseball",
     "late_start": "adult baseball and slow-pitch softball leagues are full of late starters. Practice throwing and "
                   "catching with a partner, use batting cages for hitting, and warm your arm up well before games."},
    {"id": "track",
     "late_start": "plenty of people start running in their 40s, 50s and beyond, and races score masters runners in age "
                   "groups. Begin with walk-run intervals three times a week and add about 10% a week."},
    {"id": "marathon",
     "late_start": "many marathoners run their first one in their 40s or 50s. Give yourself a year of regular running, "
                   "then follow a 16 to 20 week plan; age groups at big marathons go past 80."},
    {"id": "cycling",
     "late_start": "cycling is one of the easiest sports to start later because it's low-impact, and plenty of people "
                   "start in their 50s and 60s. Get a bike that fits, start with short flat rides, and join a beginner "
                   "group ride when you're ready."},
    {"id": "pickleball",
     "late_start": "pickleball is famously friendly to late starters, and many players pick it up in their 50s, 60s and "
                   "70s. The small court, light paddle and underhand serve make the basics easy to learn in an "
                   "afternoon."},
    {"id": "skateboarding",
     "late_start": "plenty of adults learn to skate in their 30s and 40s. Start on a cruiser or a wider deck in a flat, "
                   "smooth spot, wear a helmet and wrist guards, and learn to push, turn and fall safely before trying "
                   "tricks."},
]
