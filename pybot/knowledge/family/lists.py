"""Family list rows for the examples module: narrower than the general rows in lists/family_pets.py,
so "outdoor activities with the kids" or "Thanksgiving traditions" get their own answer. A row
that can only tie a general one on specificity carries a small weight."""

from .celebrations import ELDER_BIRTHDAY, REUNION_ACTIVITIES, anniversary_gift
from .household import GAME_NIGHT
from .relationships import GRANDPARENT_GIFTS
from .words import GRAND, GRANDKIDS, KIDS

_FAMILY_KIDS = KIDS + ["family", "families", "together"]
_NOT_SCHOOL_REUNION = ["school reunion", "class reunion", "high school", "college", "classmates"]

LISTS = [
    # ---- activities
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
    {"id": "family.grandparent_activities",
     "any": ["things to do with my grandparent*", "things to do with grandparent*", "things to do with my grandma*",
             "things to do with my grandpa*", "things to do with the grandkids", "things to do with my grandkids",
             "things to do with my grandchildren", "activit* with grandparent*", "activit* with my grandparent*",
             "activit* with my grandkids", "activit* with grandkids", "activit* for grandparent*"],
     "answers": ["Grandparent-and-grandkid favorites are baking a family recipe, looking through old photo albums "
                 "while they tell the stories, card and board games, gardening, fishing, an easy nature walk, and a "
                 "puzzle or craft. Asking them to teach a skill from their childhood, like knitting or a card game, "
                 "makes them feel valued."]},
    {"id": "family.reunion_activities",
     "any": ["activit*", "games", "things to do", "fun ideas", "entertainment", "icebreaker*"],
     "also": [["reunion*"]],
     "not": _NOT_SCHOOL_REUNION,
     "weight": 0.03,
     "answers": [REUNION_ACTIVITIES]},
    {"id": "family.game_night",
     "any": ["game night", "family games", "family game*", "games for the family", "games for my family",
             "games for family", "games to play as a family", "games we can play together", "games to play together",
             "games"],
     "also": [["family", "families", "game night", "together", "kids", "children"]],
     "not": ["video game*", "xbox", "playstation", "nintendo", "console", "party", "parties", "birthday*",
             "outdoor", "outside", "car", "road trip", "drinking", "educational", "learning", "online", "app", "apps",
             "reunion*", "lawn", "yard", "pool", "beach", "baby shower*", "wedding*"],
     "answers": [GAME_NIGHT]},
    {"id": "family.conversation_starters",
     "any": ["conversation starter*", "conversation topic*", "things to talk about", "topics to talk about",
             "questions to ask", "dinner questions", "table topics", "dinner conversation*"],
     "also": [["family", "families", "kids", "children", "dinner table", "family dinner", "my parents",
               "grandparents"]],
     "weight": 0.03,
     "answers": ["Good family dinner questions are 'What was the best and hardest part of your day?', 'What made you "
                 "laugh today?', 'If you could have any superpower, what would it be?', 'Where would you go if you "
                 "could travel anywhere?' and 'What's something kind someone did for you this week?' Letting a "
                 "different person pick the question each night keeps everyone talking."]},

    # ---- traditions and celebrations
    {"id": "family.birthday_traditions",
     "any": ["family tradition*", "tradition*", "ritual*"],
     "also": [["birthday*"]],
     "not": ["culture", "country", "countries", "world"],
     "weight": 0.03,
     "answers": ["Popular birthday traditions are breakfast in bed or their favorite meal, decorating their door or "
                 "chair while they sleep, a special birthday plate or crown, a yearly photo or height mark on the "
                 "wall, letting the birthday person pick the day's activity, and cake with candles and a wish. A "
                 "letter from the parents every year makes a lovely keepsake."]},
    {"id": "family.thanksgiving_traditions",
     "any": ["family tradition*", "tradition*", "ritual*", "custom*"],
     "also": [["thanksgiving"]],
     "not": ["culture", "country", "countries", "world", "history", "origin*"],
     "weight": 0.03,
     "answers": ["Favorite Thanksgiving traditions are cooking the meal together, going around the table to share "
                 "what you're thankful for, watching the Macy's parade and football, a turkey trot run in the "
                 "morning, breaking the wishbone, a gratitude tablecloth everyone signs, and volunteering at a food "
                 "bank. Leftover sandwiches the next day count too."]},
    {"id": "family.elder_birthday",
     "any": ["birthday*"],
     "also": [GRAND + ["80th", "85th", "90th", "95th", "100th", "turning 80", "turning 85", "turning 90",
                       "turning 95", "turning 100", "elderly"]],
     "not": ["gift*", "present*", "cake*", "card", "cards", "anniversar*", "retir*"] + GRANDKIDS,
     "weight": 0.03,
     "answers": [ELDER_BIRTHDAY]},
    {"id": "family.grandparent_gifts",
     "any": ["gift*", "present*"],
     "also": [GRAND],
     "not": ["anniversar*", "retir*", "baby", "graduat*", "wedding"],
     "weight": 0.03,
     "answers": [GRANDPARENT_GIFTS]},
    {"id": "family.anniversary_gifts",
     "any": ["anniversary gift*", "anniversary present*", "gift*", "present*"],
     "also": [["anniversar*"]],
     "weight": 0.03,
     "answers": [anniversary_gift]},
    {"id": "family.wedding_traditions",
     "any": ["family tradition*", "tradition*", "custom*"],
     "also": [["wedding*", "bride", "brides", "marriage", "married"]],
     "not": ["culture", "country", "countries", "world", "anniversar*"],
     "weight": 0.03,
     "answers": ["Common wedding traditions are something old, something new, something borrowed and something "
                 "blue, the bride being walked down the aisle, exchanging vows and rings, the first kiss and first "
                 "dance, toasts from the best man and maid of honor, cutting the cake together, and tossing the "
                 "bouquet. Many couples add a family tradition too, like a relative's veil."]},
    {"id": "family.kids_party_games",
     "any": ["party games", "games"],
     "also": [["birthday*", "party", "parties", "sleepover*"], KIDS],
     "not": ["drinking", "adult*", "bachelorette", "bachelor", "baby shower*", "wedding*", "office", "work",
             "video game*", "online"],
     "answers": ["Classic kids' party games are musical chairs, freeze dance, a treasure hunt, pin the tail on the "
                 "donkey, sack or relay races, hot potato, a piñata and Simon Says. For ages 8 to 12, add "
                 "minute-to-win-it challenges, a water balloon toss, charades or a karaoke contest, with small "
                 "prizes for everyone."]},
    {"id": "family.teen_birthday",
     "any": ["birthday*", "party idea*"],
     "also": [["sweet 16", "sweet sixteen", "13th", "16th", "18th", "turning 13", "turning 14", "turning 15",
               "turning 16", "turning 17", "turning 18", "teen", "teens", "teenager", "teenager's", "teen's",
               "tween", "tweens"]],
     "not": ["gift*", "present*", "cake*", "card"],
     "weight": 0.03,
     "answers": ["Teens usually love a small party with close friends: a pizza and movie night, a sleepover, an "
                 "escape room, laser tag, bowling or a trampoline park, or a trip to a theme park or concert. For a "
                 "sweet 16, a nice dinner out or a themed party feels grown-up, and the best plan is the one they "
                 "help choose."]},
    {"id": "family.camping_activities",
     "any": ["activit*", "things to do", "games", "fun ideas"],
     "also": [["camping", "camp out", "campout", "campsite", "campground"]],
     "not": ["gear", "essential*", "pack*", "equipment", "food", "meals", "recipes"],
     "weight": 0.03,
     "answers": ["Camping favorites are a nature scavenger hunt, s'mores and stories around the campfire, stargazing "
                 "with a star app, a short hike to a lake or lookout, fishing or paddling, flashlight tag after dark, "
                 "and card games in the tent. Kids love helping pitch the tent and cook foil-packet dinners too."]},
    {"id": "family.teen_parenting",
     "any": ["parenting strateg*", "parenting tips", "parenting advice", "strategies", "tips", "rules", "advice"],
     "also": [["teen", "teens", "teenager", "teenagers", "teen's", "teenager's", "adolescent*"],
              ["parent", "parents", "parenting", "my teen", "my teenager", "my son", "my daughter", "raising",
               "our teen", "our teenager"]],
     "answers": ["Good strategies for parenting teens are staying connected through low-pressure time, like car "
                 "rides and meals, listening more than lecturing, setting a few clear rules with agreed "
                 "consequences, and giving more freedom as they show responsibility. Know their friends, keep "
                 "phones out of bedrooms at night, and pick your battles over hair and clothes."]},
]
