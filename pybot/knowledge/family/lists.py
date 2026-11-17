"""Family list rows for the examples module: activities, games, books and questions. They are narrower
than the general rows in lists/family_pets.py, so "outdoor activities with the kids" gets its own answer;
a row that can only tie a general one on specificity carries a small weight. Traditions, celebrations and
gifts are in lists_occasions.py, family-life lists in lists_life.py."""

from .celebrations import REUNION_ACTIVITIES
from .household import GAME_NIGHT
from .words import GRAND, GRANDKIDS, KIDS, SIB

_FAMILY_KIDS = KIDS + ["family", "families", "together"]
_NOT_SCHOOL_REUNION = ["school reunion", "class reunion", "high school", "college", "classmates"]

LISTS = [
    # ---- activities by setting and season
    {"id": "family.indoor_activities",
     "any": ["indoor activit*", "indoor games", "indoor fun", "rainy day activit*", "rainy day ideas",
             "things to do inside", "things to do indoors", "inside activit*", "activit* indoors",
             "activit* inside", "stuck inside", "stuck indoors"],
     "also": [_FAMILY_KIDS + ["bored"]],
     "answers": ["Rainy-day favorites are building a blanket fort, an indoor scavenger hunt, baking cookies, a "
                 "craft table with paper, glue and paint, a living-room dance party, board games or a big puzzle, "
                 "and a simple science experiment like a baking soda volcano. A movie afternoon with homemade "
                 "popcorn is an easy win too."]},
    {"id": "family.outdoor_activities",
     "any": ["outdoor activit*", "outside activit*", "activit* outdoors", "activit* outside", "outdoor fun",
             "outdoor games", "things to do outside", "things to do outdoors", "outdoor things to do",
             "outdoor ideas"],
     "also": [_FAMILY_KIDS],
     "answers": ["Great outdoor activities with kids are a nature walk or easy hike with a scavenger list, bike or "
                 "scooter rides, a picnic at the park, flying a kite, a trip to the beach or a lake, sidewalk chalk "
                 "and bubbles, berry or apple picking, and stargazing on a clear night. A backyard camp-out is "
                 "always a hit."]},
    {"id": "family.summer_activities",
     "any": ["summer activit*", "summer fun", "summer ideas", "things to do this summer", "things to do in summer",
             "things to do in the summer", "summer break activit*", "summer bucket list"],
     "also": [_FAMILY_KIDS],
     "answers": ["Summer favorites for kids are swimming, bike rides, picnics and hikes, running through the "
                 "sprinkler, sidewalk chalk, catching fireflies, a backyard camp-out, berry picking, and day camps "
                 "or library reading programs. Mixing one outing a day with plenty of unstructured play keeps the "
                 "long weeks fun."]},
    {"id": "family.easter_activities",
     "any": ["activit*", "things to do", "ideas", "fun things", "traditions", "games", "crafts"],
     "also": [["easter"]],
     "weight": 0.03,
     "answers": ["Favorite Easter activities are an egg hunt, dyeing and decorating eggs, filling Easter baskets, an "
                 "egg-and-spoon race, baking hot cross buns or bunny cookies, paper bunny crafts, and a family brunch. "
                 "Hiding plastic eggs with small treats or clues inside turns the hunt into a game for older kids."]},
    {"id": "family.family_night",
     "any": ["family night", "family fun night", "things we can do at home", "things to do at home",
             "fun things to do at home", "at home activit*", "activit* at home", "weekend at home",
             "family weekend", "night in", "night at home"],
     "also": [_FAMILY_KIDS],
     "weight": 0.03,
     "answers": ["Fun family night ideas are a themed movie night with homemade popcorn, a board game or card "
                 "tournament, build-your-own pizza or taco night, a living-room camp-out in a blanket fort, karaoke "
                 "or a dance party, a big puzzle, backyard stargazing, or a family talent show."]},
    {"id": "family.day_out",
     "any": ["day out", "day trip*", "places to visit", "places to go", "family outing*", "outing*",
             "places to take"],
     "also": [_FAMILY_KIDS],
     "weight": 0.03,
     "answers": ["Popular family days out are a zoo or aquarium, a science or children's museum, a theme park or water "
                 "park, a farm with animals or fruit picking, a beach or lake, a hiking trail or nature center, a "
                 "bowling alley or trampoline park, and a picnic at a big park with a playground."]},
    {"id": "family.picnic_ideas",
     "any": ["picnic*"],
     "also": [_FAMILY_KIDS],
     "not": ["food", "foods", "eat", "snack*", "bring", "pack", "recipe*", "menu", "sandwich*", "dish*"],
     "weight": 0.03,
     "answers": ["A great family picnic has easy finger food like sandwiches, wraps, fruit, veggies with dip and "
                 "cookies, a blanket and some shade, and games like frisbee, a ball, bubbles, a kite or a nature "
                 "scavenger hunt. Pick a park with a playground or a lake, and pack wipes and a trash bag."]},
    {"id": "family.camping_activities",
     "any": ["activit*", "things to do", "games", "fun ideas"],
     "also": [["camping", "camp out", "campout", "campsite", "campground"]],
     "not": ["gear", "essential*", "pack*", "equipment", "food", "meals", "recipes"],
     "weight": 0.03,
     "answers": ["Camping favorites are a nature scavenger hunt, s'mores and stories around the campfire, stargazing "
                 "with a star app, a short hike to a lake or lookout, fishing or paddling, flashlight tag after dark, "
                 "and card games in the tent. Kids love helping pitch the tent and cook foil-packet dinners too."]},

    # ---- activities with someone
    {"id": "family.grandparent_activities",
     "any": ["things to do with my grandparent*", "things to do with grandparent*", "things to do with my grandma*",
             "things to do with my grandpa*", "things to do with the grandkids", "things to do with my grandkids",
             "things to do with my grandchildren", "activit* with grandparent*", "activit* with my grandparent*",
             "activit* with my grandkids", "activit* with grandkids", "activit* for grandparent*"],
     "answers": ["Grandparent-and-grandkid favorites are baking a family recipe, looking through old photo albums "
                 "while they tell the stories, card and board games, gardening, fishing, an easy nature walk, and a "
                 "puzzle or craft. Asking them to teach a skill from their childhood, like knitting or a card game, "
                 "makes them feel valued."]},
    {"id": "family.sibling_activities",
     "any": ["activit*", "things to do", "fun things", "games"],
     "also": [SIB],
     "weight": 0.03,
     "answers": ["Fun things for siblings to do together are building a fort or a LEGO city, baking or cooking a "
                 "meal, board and card games, co-op video games, a bike ride or hike, putting on a show or making a "
                 "movie, a backyard camp-out, and a shared project like a puzzle or a garden."]},
    {"id": "family.cousin_activities",
     "any": ["activit*", "things to do", "fun things", "games"],
     "also": [["cousin", "cousins", "cousin's"]],
     "weight": 0.03,
     "answers": ["Fun things to do with cousins are a sleepover or backyard camp-out, a video game or board game "
                 "tournament, a trip to a water park, trampoline park or bowling alley, a cousins' bake-off, a hike "
                 "or bike ride, making a funny video together, and a yearly cousins' weekend at a grandparent's "
                 "house."]},
    {"id": "family.reunion_activities",
     "any": ["activit*", "games", "things to do", "fun ideas", "entertainment", "icebreaker*", "tradition", "traditions"],
     "also": [["reunion*", "family gathering*", "get together", "get togethers", "family get together*"]],
     "not": _NOT_SCHOOL_REUNION + ["food", "foods", "dish*", "recipe*", "eat", "menu", "bring", "potluck*"],
     "weight": 0.03,
     "answers": [REUNION_ACTIVITIES]},
    {"id": "family.cook_with_kids",
     "any": ["cook with my kids", "cook with kids", "cooking with kids", "cooking with my kids", "bake with my kids",
             "baking with kids", "bake with kids", "recipes for kids to make", "kid friendly recipes",
             "recipes with kids", "cook with my children", "cook with the kids", "recipes kids can make",
             "recipes to make with kids", "recipes to make with my kids", "make with my kids", "cook with my son",
             "cook with my daughter"],
     "answers": ["Easy recipes to make with kids are homemade pizza with their own toppings, pancakes, fruit and "
                 "yogurt parfaits, banana muffins, tacos, pasta salad, no-bake energy balls, sugar cookies to "
                 "decorate, and ants on a log. Little ones can wash, stir, pour and sprinkle, and older kids can "
                 "measure, crack eggs and read the steps."]},

    # ---- games, books and questions
    {"id": "family.game_night",
     "any": ["game night", "family games", "family game*", "family board game*", "games for the family",
             "games for my family", "games for family", "games to play as a family", "games we can play together",
             "games to play together", "games"],
     "also": [["family", "families", "game night", "together", "kids", "children"]],
     "not": ["video game*", "xbox", "playstation", "nintendo", "console", "party", "parties", "birthday*",
             "outdoor", "outside", "car", "road trip", "drinking", "educational", "learning", "online", "app", "apps",
             "reunion*", "lawn", "yard", "pool", "beach", "baby shower*", "wedding*", "easter", "camping",
             "cousin*"] + SIB,
     "answers": [GAME_NIGHT]},
    {"id": "family.read_aloud_books",
     "any": ["books", "book", "read aloud*", "chapter books", "stories"],
     "also": [["as a family", "family", "families", "together", "read aloud", "read alouds"]],
     "not": ["parenting", "cookbook*", "self help", "photo book*", "recipe book*", "family tree", "audio*",
             "history", "memoir*", "therapy"],
     "weight": 0.03,
     "answers": ["Great books to read aloud as a family are Charlotte's Web, the Harry Potter series, The Wild Robot, "
                 "Matilda, Wonder, The Lion, the Witch and the Wardrobe and Percy Jackson, with picture books like "
                 "Where the Wild Things Are for little ones. A chapter a night at bedtime keeps everyone hooked."]},
    {"id": "family.conversation_starters",
     "any": ["conversation starter*", "conversation topic*", "things to talk about", "topics to talk about",
             "questions to ask", "dinner questions", "table topics", "dinner conversation*"],
     "also": [["family", "families", "kids", "children", "dinner table", "family dinner"]],
     "not": GRAND,
     "weight": 0.03,
     "answers": ["Good family dinner questions are 'What was the best and hardest part of your day?', 'What made you "
                 "laugh today?', 'If you could have any superpower, what would it be?', 'Where would you go if you "
                 "could travel anywhere?' and 'What's something kind someone did for you this week?' Letting a "
                 "different person pick the question each night keeps everyone talking."]},
    {"id": "family.grandparent_questions",
     "any": ["questions to ask", "things to ask", "questions for", "what to ask", "questions i can ask"],
     "also": [GRAND],
     "weight": 0.04,
     "answers": ["Great questions for grandparents are: What was your childhood home like? How did you meet your "
                 "partner? What was your first job? What was school like? What was the world like when you were my "
                 "age? What's the best advice you ever got? Which family recipe or tradition matters most to you? "
                 "Recording the answers makes a lovely keepsake."]},
]
