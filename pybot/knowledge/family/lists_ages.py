"""Family list rows that turn on who the list is for or which occasion it names, where the general
row gave the wrong audience: kids' and teens' birthday parties (the general row suggests a
restaurant dinner with friends), teens' summer (not sprinklers and sidewalk chalk), a preschool or
kindergarten graduation (not money toward college), New Year's Eve (not the Christmas list),
costumes for a whole family, questions for parents, and volunteering together.
See lists.py for how rows rank.
"""

from .words import KIDS, PARENTS

TEENS = ["teen", "teens", "teen's", "teenager", "teenagers", "teenager's", "teenage", "tween", "tweens",
         "13 year old", "14 year old", "15 year old", "16 year old", "17 year old", "13 years old", "14 years old",
         "15 years old", "16 years old", "17 years old", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen",
         "turning 13", "turning 14", "turning 15", "turning 16", "turning 17", "turns 13", "turns 14", "turns 15",
         "turns 16", "turns 17", "13th", "14th", "15th", "16th",
         "17th", "sweet 16", "sweet sixteen", "high school*", "middle school*"]
_GROWN = ["18th", "21st", "30th", "40th", "50th", "60th", "70th", "75th", "80th", "90th", "100th", "turning 18",
          "turning 21", "turning 30", "turning 40", "turning 50", "turning 60", "turning 70", "turning 80", "adult",
          "adults", "grown up", "grown ups", "husband", "wife", "boyfriend", "girlfriend", "mom", "dad", "mum",
          "grandma", "grandpa", "grandmother", "grandfather", "coworker*", "colleague*", "boss"]
# First birthdays have their own row (family.first_birthday in lists_occasions.py).
_FIRST = ["first birthday", "1st birthday", "turning one", "turning 1", "one year old", "1 year old", "baby", "baby's",
          "babies"]
_PARTY = ["birthday*", "party", "parties", "theme*", "sleepover*"]
_AGES = ["two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"] + \
    [str(n) for n in range(2, 13)]
YOUNG = KIDS + ["twins", "twin", "twins'", "boys", "girls", "my boy", "my girl", "little boy", "little girl"] + \
    ["turning " + a for a in _AGES] + ["turns " + a for a in _AGES]
_FAMILY = ["family", "families", "family's", "my kids", "the kids", "our kids", "my children", "our children",
           "with kids", "with my kids", "with the kids", "together"]

LISTS = [
    # ---- birthdays by age
    {"id": "family.kids_birthday_parties",
     "any": ["birthday party", "birthday parties", "birthday idea*", "party idea*", "party theme*", "theme*",
             "parties", "party", "birthday*", "ways to celebrate"],
     "also": [_PARTY, YOUNG],
     "not": TEENS + _GROWN + _FIRST + ["surprise", "gift*", "present*", "cake*", "game*", "food", "foods", "snack*",
                                       "favor*", "decorat*", "invitation*", "venue*", "baby shower*",
                                       "gender reveal*", "graduat*"],
     "answers": ["Popular kids' party ideas are a theme they love, like dinosaurs, superheroes, unicorns, space or "
                 "Minecraft, a backyard party with a bounce house or water slide, a trampoline park or bowling "
                 "party, a craft or cupcake-decorating party, and a pizza-and-movie sleepover for older kids. Two "
                 "hours is plenty, with games like freeze dance, a treasure hunt and a piñata."]},
    {"id": "family.teen_birthday_parties",
     "any": ["birthday party", "birthday parties", "birthday idea*", "party idea*", "party theme*", "theme*",
             "parties", "party", "birthday*", "ways to celebrate"],
     "also": [_PARTY, TEENS],
     "not": _GROWN + ["surprise", "gift*", "present*", "cake*", "food", "foods", "snack*", "graduat*", "prom",
                      "homecoming"],
     "answers": ["Teen party favorites are a sleepover with movies, face masks or video games, bowling, laser tag, an "
                 "escape room or trampoline park, a backyard bonfire with s'mores, a karaoke or dance party, a "
                 "pool party, or a day trip with a few close friends. Let them plan it with you, since for teens "
                 "who's invited matters most."]},
    # ---- teens' summer
    {"id": "family.teen_summer",
     "any": ["summer activit*", "summer fun", "summer ideas", "things to do this summer", "things to do in summer",
             "things to do in the summer", "summer break activit*", "summer bucket list", "do this summer",
             "do over the summer", "do during the summer", "summer vacation activit*", "summer plans"],
     "also": [TEENS],
     "not": ["job*", "work", "camp*", "reading list", "school work", "homework"],
     "weight": 0.04,
     "answers": ["Good summer picks for teens are a part-time job or volunteering, a summer camp or class in "
                 "something they love, like coding, art or driving, beach days, hiking and swimming, a camping trip "
                 "or road trip, a reading or fitness challenge, and learning a skill like cooking, guitar or "
                 "photography. A loose routine with some free time keeps them from sleeping the summer away."]},
    # ---- little graduates
    {"id": "family.little_graduation",
     "any": ["graduat*", "moving up", "move up ceremony", "moving up ceremony", "promotion ceremony"],
     "also": [["kindergarten", "preschool", "pre k", "pre school", "prek", "nursery", "daycare", "elementary",
               "5th grade", "fifth grade", "8th grade", "eighth grade", "middle school", "6th grade", "sixth grade"]],
     "not": ["speech", "speeches", "dress", "outfit*", "wear"],
     "answers": ["For a little graduate, keep it simple and fun: a special breakfast or dinner at their favorite "
                 "restaurant, cap-and-gown photos, a small party or picnic with classmates and a cake, a trip to the "
                 "zoo or the ice cream shop, and a keepsake like a book signed by their teacher (Oh, the Places "
                 "You'll Go! is a classic). A small gift like a new book or toy makes the day feel big."]},
    # ---- New Year's Eve
    {"id": "family.new_years_eve",
     "any": ["tradition", "traditions", "ritual*", "custom*", "ideas", "things to do", "activit*", "ways to celebrate",
             "celebrat*", "fun things"],
     "also": [["new year's eve", "new years eve", "new year's", "new years", "nye", "new year"]],
     "not": ["dinner", "food", "foods", "recipe*", "menu", "drink*", "cocktail*", "outfit*", "wear", "dress",
             "resolution*", "chinese new year", "lunar new year", "rosh hashanah", "diwali"],
     "weight": 0.04,
     "answers": ["Fun New Year's Eve traditions are a 'noon year's' countdown with a balloon drop for little kids, "
                 "writing down wishes or resolutions to read next year, a year-in-review jar or time capsule, eating "
                 "12 grapes at midnight (a Spanish custom), banging pots and pans at the stroke of 12, a board game "
                 "marathon, and a cozy movie and snack night until the ball drops."]},
    # ---- costumes for the whole family
    {"id": "family.family_costumes",
     "any": ["costume*", "fancy dress", "dress up idea*"],
     "also": [["family", "families", "family's", "group", "group costume*", "whole family", "matching", "siblings",
               "with my kids", "with the kids", "for us", "for all of us", "mom and dad", "the four of us",
               "the three of us", "the five of us"]],
     "not": ["dog", "dogs", "pet", "pets", "cat", "baby's first", "couple*", "couples", "my boyfriend", "my girlfriend",
             "work", "office", "coworker*"],
     "answers": ["Fun family Halloween costume themes are The Incredibles, the Wizard of Oz (Dorothy, the Scarecrow, the Tin Man "
                 "and the Lion), Toy Story, the Addams Family, Peter Pan, the Flintstones, Ghostbusters, Super Mario "
                 "characters, or a zookeeper with a pack of lions and penguins. Pick a theme with enough characters "
                 "for everyone, and let the kids choose their roles first."]},
    # ---- questions for parents
    {"id": "family.parent_questions",
     "any": ["questions to ask", "things to ask", "questions for", "what to ask", "questions i can ask",
             "questions should i ask", "questions could i ask"],
     "also": [PARENTS],
     "not": KIDS + ["teacher*", "doctor*", "pediatrician*", "school*", "daycare", "nanny", "babysitter*",
                    "interview*", "grandparent*", "grandma*", "grandpa*", "in law", "in laws", "girlfriend's",
                    "boyfriend's", "partner's"],
     "weight": 0.03,
     "answers": ["Good questions for your parents are: What was your childhood like, and what did you do for fun? "
                 "How did you two meet? What was your first job? What's a family story I've never heard? What do "
                 "you wish you'd known at my age? What are you proudest of? Recording their answers on your phone "
                 "turns them into a keepsake."]},
    # ---- volunteering together
    {"id": "family.volunteering",
     "any": ["volunteer*", "community service", "give back", "giving back", "charity", "charities", "good deeds",
             "help others", "help people", "help the community", "acts of kindness"],
     "also": [_FAMILY + KIDS],
     "not": ["abroad", "overseas", "resume", "college application*", "hours for school", "job*", "work", "career*"],
     "answers": ["Great ways to volunteer as a family are serving a meal or sorting donations at a food bank, a park "
                 "or beach clean-up, walking dogs or cuddling cats at an animal shelter, visiting a nursing home "
                 "with cards or songs, and collecting coats, books or toys for a drive. Many food banks welcome kids "
                 "from about age 8, and VolunteerMatch lists local family-friendly shifts."]},
]
