"""Holidays and shows at school: classroom ideas for Halloween, Thanksgiving, Christmas and winter
parties, Valentine's Day, St. Patrick's Day, Easter and spring, Earth Day and Black History Month,
plus talent show acts, running a talent show and getting ready for prom. Each holiday entry needs a
school word and an ideas word, so a family's Halloween plans or a holiday recipe stay elsewhere.
"What can we do at school during the holidays?" (no holiday named) stays with the lists row
edu.school_holiday_activities; spirit week, field day and the last day are in school_life.py."""

from .words import HOWTO

SCHOOL = ["school", "schools", "class", "classes", "classroom", "classrooms", "students", "pupils", "teacher",
          "teachers", "kindergarten", "preschool", "elementary", "middle school", "high school", "homeroom",
          "pta", "pto", "first grade", "second grade", "third grade", "fourth grade", "fifth grade", "graders"]
IDEAS = HOWTO + ["idea", "ideas", "fun", "activities", "activity", "games", "game", "party", "parties",
                 "things to do", "celebrate", "celebrating", "celebration", "crafts", "craft", "plan", "planning",
                 "what are some", "what can we do", "events", "event", "lesson", "lessons", "theme", "themed"]
# Gifts and outfits are shopping and fashion asks, cooking is the food areas'.
_NOT = ["costume idea*", "what costume", "costume should", "dress up as", "what to wear", "what should i wear",
        "teacher gift*", "gift for my teacher", "gift for the teacher", "gifts for teachers", "gift for a teacher",
        "recipe", "recipes"]

ENTRIES = [
    {"id": "education.holidays.halloween",
     "any": ["halloween"],
     "also": [SCHOOL, IDEAS],
     "not": _NOT + ["trick or treat*", "haunted house near"],
     "answers": ["Classroom Halloween favorites are a costume parade, decorating pumpkins with paint or stickers "
                 "instead of carving, a mummy-wrap race with toilet paper, a 'guess what's in the box' touch game "
                 "with peeled grapes as eyeballs, paper-plate monster crafts and candy-corn counting for math. Many "
                 "schools ask for costumes that aren't scary, no masks and nut-free treats."],
     "ask": "What grade is it for?"},
    {"id": "education.holidays.thanksgiving",
     "any": ["thanksgiving"],
     "also": [SCHOOL, IDEAS],
     "not": _NOT + ["cook", "cooking", "turkey recipe", "travel"],
     "answers": ["Good Thanksgiving ideas for school are a gratitude tree where each student adds a paper leaf "
                 "saying what they're thankful for, handprint turkeys, the 'turkey in disguise' project where kids "
                 "dress up a paper turkey so it won't get eaten, a class feast with snacks families send in, and a "
                 "canned-food drive for a local food bank."],
     "ask": "What grade is it for?"},
    {"id": "education.holidays.christmas",
     "any": ["christmas", "xmas", "winter party", "winter parties", "holiday party", "holiday parties",
             "winter holiday party", "hanukkah", "festive party"],
     "also": [SCHOOL, IDEAS],
     "not": _NOT + ["break starts", "break start", "when does", "office party", "work party", "coworkers"],
     "answers": ["For a Christmas or winter class party, set up stations: cookie decorating, paper snowflakes, "
                 "ornament crafts and graham-cracker gingerbread houses. Add games like holiday bingo, pass the "
                 "parcel and a snowman-wrapping race with toilet paper, a holiday movie or read-aloud, and a gift "
                 "swap with a $5 to $10 limit. Many schools mix in Hanukkah, Diwali and Kwanzaa so every family "
                 "feels included."],
     "ask": "Is it for your own class or the whole school?"},
    {"id": "education.holidays.valentines",
     "any": ["valentine*"],
     "also": [SCHOOL, IDEAS],
     "not": _NOT + ["date night", "my boyfriend", "my girlfriend", "my husband", "my wife", "my partner"],
     "answers": ["Valentine's Day at school usually means decorated card boxes or bags and a card exchange where "
                 "everyone brings one for every classmate, so no one is left out. Fun extras are conversation-heart "
                 "math (sorting, graphing and estimating), friendship bracelets, a kindness wall of compliments "
                 "and heart crafts, plus a small party with pink snacks."],
     "ask": "What grade is it for?"},
    {"id": "education.holidays.st_patricks",
     "any": ["st patrick*", "saint patrick*", "st paddy*", "saint paddy*", "leprechaun*"],
     "also": [SCHOOL, IDEAS],
     "not": _NOT,
     "answers": ["St. Patrick's Day classics at school are a leprechaun-trap building challenge (a great STEM "
                 "project), a 'leprechaun visit' where green footprints and a tipped-over chair appear overnight, "
                 "a rainbow and pot-of-gold hunt, shamrock crafts, green snacks and graphing the shapes in a box of "
                 "Lucky Charms for math."],
     "ask": "What grade is it for?"},
    {"id": "education.holidays.easter_spring",
     "any": ["easter", "egg hunt", "egg hunts", "spring party", "spring parties", "spring celebration"],
     "also": [SCHOOL, IDEAS],
     "not": _NOT + ["spring break"],
     "answers": ["For Easter or a spring party at school, hide plastic eggs with math facts or word puzzles inside, "
                 "run an egg-drop challenge to protect a raw egg, plant seeds in cups to watch them sprout, and make "
                 "bunny or chick crafts. A spring scavenger hunt outside works for every age, and many schools call "
                 "it a spring party so all families feel included."],
     "ask": "What grade is it for?"},
    {"id": "education.holidays.earth_day",
     "any": ["earth day"],
     "also": [SCHOOL, IDEAS],
     "answers": ["For Earth Day at school, plant a tree or seeds, run a schoolyard litter pickup, build art or "
                 "robots from recycled materials, start a classroom recycling or compost bin, and weigh the class's "
                 "trash for a day to see how much could be cut. Older students can audit the school's energy use "
                 "or write to the city about a local issue."],
     "ask": "What grade is it for?"},
    {"id": "education.holidays.black_history_month",
     "any": ["black history month"],
     "also": [SCHOOL, IDEAS],
     "answers": ["Good Black History Month ideas for school are a daily spotlight on a figure like Harriet Tubman, "
                 "Mae Jemison, Garrett Morgan or Langston Hughes, a living-museum day where students present as "
                 "someone they researched, read-alouds such as 'The Undefeated' by Kwame Alexander, and a music "
                 "timeline from spirituals and jazz to Motown and hip-hop."],
     "ask": "What grade is it for?"},

    # ---- talent shows ----
    {"id": "education.show.talent_acts",
     "any": ["talent show*", "talent contest*", "talent night*"],
     "also": [IDEAS + ["act", "acts", "perform", "performing", "do for", "sign up", "signed up", "enter"]],
     "not": ["organize", "organizing", "organise", "host", "hosting", "run a", "running a", "put on a",
             "putting on a", "tv", "watch", "judges", "america's got talent"],
     "answers": ["Crowd-pleasing talent show acts are singing or lip-syncing a well-known song, a dance routine with "
                 "friends, magic tricks, a short comedy skit or stand-up, playing an instrument, juggling or yo-yo "
                 "tricks, a jump-rope or gymnastics routine, and speed-solving a Rubik's Cube. Keep it to two or "
                 "three minutes and rehearse in front of a friend first."],
     "ask": "What are you good at or enjoy doing?"},
    {"id": "education.show.talent_organize",
     "any": ["talent show*", "talent contest*", "talent night*"],
     "also": [["organize", "organizing", "organise", "host", "hosting", "run a", "running a", "put on a",
               "putting on a", "plan a", "planning a", "set up"]],
     "not": ["tv", "america's got talent"],
     "answers": ["Set the date and a sign-up deadline, cap acts at two or three minutes, and hold one short "
                 "audition or a full rehearsal so you know the running order and sound needs. Recruit an emcee, a "
                 "sound and lights helper and stagehands, and give every act a small award or certificate. Selling "
                 "tickets or snacks turns it into a fundraiser."],
     "ask": "Is it for a class or the whole school?"},

    # ---- prom ----
    {"id": "education.school.prom_tips",
     "any": ["prom", "senior prom", "junior prom", "my prom", "first prom"],
     "also": [HOWTO + ["prepare", "preparing", "ready", "checklist", "expect", "plan", "planning", "nervous",
                       "excited", "going to", "what do i need", "need to know", "bring"]],
     "not": ["dress", "dresses", "tux", "tuxedo", "suit", "suits", "outfit", "outfits", "wear", "wearing", "hair",
             "hairstyle*", "makeup", "nails", "promposal*", "ask someone", "ask her", "ask him", "to ask",
             "theme", "themes", "decorat*", "committee", "chaperon*"],
     "answers": ["Sort out the big things a few weeks ahead: tickets, your outfit (alterations take time), who "
                 "you're going with and how you're getting there. On the night, eat a real meal first, wear shoes "
                 "you can dance in or bring flats, and carry your ticket, ID, a charged phone and a little cash. "
                 "Agree on after-prom plans with friends and your parents so everyone gets home safe."],
     "ask": "Are you going with a date or a group of friends?"},
]
