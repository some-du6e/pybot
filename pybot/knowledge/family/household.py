"""Family life at home: calendars, meetings, quality time, game nights, photos, emergency plans, trips."""

from .words import FAMILY, GRAND, KIDS

_TOGETHER = FAMILY + KIDS + ["together"]

ENTRIES = [
    {"id": "family.household.calendar",
     "any": ["family calendar", "family schedule", "shared calendar", "family planner", "family organiz*",
             "keep track of everyone", "everyone's schedule", "family's schedule", "busy family schedule",
             "kids' schedules", "kids schedules"],
     "answers": ["Use one shared digital calendar, like Google Calendar, Apple's Family Sharing calendar or Cozi, "
                 "with a color for each person, so school events, practices and appointments show up on everyone's "
                 "phone. Add a wall calendar or whiteboard in the kitchen for younger kids, and do a 10-minute "
                 "Sunday check-in to go over the week."]},
    {"id": "family.household.meeting",
     "any": ["family meeting*", "family council", "family check in"],
     "answers": ["Keep it short and regular, about 15 to 20 minutes once a week at a set time, like Sunday after "
                 "dinner. Start with appreciations, where everyone says one nice thing about someone, then go over "
                 "the week's schedule and one or two problems to solve together, and end by planning something fun. "
                 "Let the kids take turns leading."]},
    {"id": "family.household.quality_time",
     "any": ["quality time", "spend time together", "spend more time together", "more time together",
             "family time", "bond as a family", "closer as a family", "family bonding", "bond together"],
     "also": [_TOGETHER],
     "not": GRAND + ["dog", "cat", "pet", "work", "job", "balance", "balancing", "career", "office"],
     "answers": ["Quality time is mostly regular, phone-free moments: family dinners a few nights a week, a weekly "
                 "game or movie night, bedtime chats, and weekend walks, bike rides or cooking together. Short "
                 "one-on-one dates with each child, even 20 minutes doing what they choose, make everyone feel "
                 "seen."]},
    {"id": "family.household.game_night",
     "any": ["game night", "games should we play", "games to play", "family games", "games for the family",
             "games we can play", "game to play", "games for family", "games for my family"],
     "not": ["video game*", "xbox", "playstation", "nintendo", "switch", "console", "drinking"],
     "answers": ["Great family game night picks are Uno, Ticket to Ride, Sushi Go!, Codenames, Dixit, Exploding "
                 "Kittens and Jenga, plus classics like charades or Pictionary that need no box. Choose games that "
                 "play in under 45 minutes so younger kids stay in, add snacks, and let the winner pick next week's "
                 "game."]},
    {"id": "family.household.photo_outfits",
     "any": ["wear", "wearing", "outfit*", "dress", "clothes", "color scheme", "colors", "coordinate"],
     "also": [["family photo*", "family picture*", "family portrait*", "photo shoot", "photoshoot", "family pics",
               "family session", "christmas card photo*"]],
     "answers": ["Pick a palette of two or three coordinating shades, like navy, cream and rust, instead of identical "
                 "outfits, and add texture with knits, denim or linen. Avoid big logos, busy patterns and neon, "
                 "choose the dressiest outfit first and build everyone else's around it, and wear comfortable "
                 "shoes if you'll be outdoors."]},
    {"id": "family.household.emergency_plan",
     "any": ["emergency plan", "family emergency", "disaster plan", "fire escape plan", "evacuation plan",
             "emergency preparedness", "go bag", "emergency supplies", "emergency kit"],
     "not": ["car", "road trip", "hiking", "first aid kit"],
     "answers": ["Pick two meeting places, one right outside home and one outside the neighborhood, plus an "
                 "out-of-town contact everyone can call. Write down key numbers, medical needs and two ways out of "
                 "each room, and keep a 72-hour kit with water (a gallon per person per day), food, a flashlight, "
                 "a radio, medicines and copies of documents. Practice it twice a year."]},
    {"id": "family.household.multigen_trip",
     "any": ["three generations", "3 generations", "multigenerational", "multi generational",
             "with my grandparents", "with the grandparents", "with grandparents", "with my parents and kids",
             "with my parents and my kids", "with the whole extended family", "with my extended family"],
     "also": [["trip", "vacation", "holiday", "travel*", "cruise", "getaway"]],
     "answers": ["Choose a base that works for every age, like a rental house, a cruise or an all-inclusive resort, "
                 "so everyone can come and go. Plan one main activity a day with options for different energy "
                 "levels, book ground-floor rooms or elevators for grandparents, keep the kids' nap and meal times, "
                 "and leave free time so no one gets worn out."]},
]

LISTS = [
    {"id": "family.indoor_activities",
     "any": ["indoor activit*", "indoor games", "indoor fun", "rainy day activit*", "rainy day ideas",
             "things to do inside", "things to do indoors", "inside activit*", "activit* indoors",
             "activit* inside", "stuck inside", "stuck indoors"],
     "also": [KIDS + ["family", "families", "bored"]],
     "answers": ["Rainy-day favorites are building a blanket fort, an indoor scavenger hunt, baking cookies, a "
                 "craft table with paper, glue and paint, a living-room dance party, board games or a big puzzle, "
                 "and a simple science experiment like a baking soda volcano. A movie afternoon with homemade "
                 "popcorn is an easy win too."]},
    {"id": "family.summer_activities",
     "any": ["summer activit*", "summer fun", "summer ideas", "things to do this summer", "things to do in summer",
             "things to do in the summer", "summer break activit*", "summer bucket list"],
     "also": [KIDS + ["family", "families"]],
     "answers": ["Summer favorites for kids are swimming, bike rides, picnics and hikes, running through the "
                 "sprinkler, sidewalk chalk, catching fireflies, a backyard camp-out, berry picking, and day camps "
                 "or library reading programs. Mixing one outing a day with plenty of unstructured play keeps the "
                 "long weeks fun."]},
    {"id": "family.grandparent_activities",
     "any": ["things to do with my grandparent*", "things to do with grandparent*", "things to do with my grandma*",
             "things to do with my grandpa*", "things to do with the grandkids", "things to do with my grandkids",
             "things to do with my grandchildren", "activit* with grandparent*", "activit* with my grandparent*",
             "activit* with my grandkids", "activit* with grandkids", "activit* for grandparent*"],
     "answers": ["Grandparent-and-grandkid favorites are baking a family recipe, looking through old photo albums "
                 "while they tell the stories, card and board games, gardening, fishing, an easy nature walk, and a "
                 "puzzle or craft. Asking them to teach a skill from their childhood, like knitting or a card game, "
                 "makes them feel valued."]},
]
