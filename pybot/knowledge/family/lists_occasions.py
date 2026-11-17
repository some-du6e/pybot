"""Family list rows for traditions, celebrations, parties and gifts (see lists.py for how they rank)."""

from .celebrations import ELDER_BIRTHDAY, anniversary_gift
from .relationships import GRANDPARENT_GIFTS
from .words import GRAND, GRANDKIDS, KIDS

_ABROAD = ["culture", "cultures", "country", "countries", "world", "around the globe"]

LISTS = [
    # ---- traditions
    {"id": "family.birthday_traditions",
     "any": ["family tradition", "family traditions", "tradition", "traditions", "ritual*"],
     "also": [["birthday*"]],
     "not": _ABROAD,
     "weight": 0.03,
     "answers": ["Popular birthday traditions are breakfast in bed or their favorite meal, decorating their door or "
                 "chair while they sleep, a special birthday plate or crown, a yearly photo or height mark on the "
                 "wall, letting the birthday person pick the day's activity, and cake with candles and a wish. A "
                 "letter from the parents every year makes a lovely keepsake."]},
    {"id": "family.world_birthday_traditions",
     "any": ["birthday tradition", "birthday traditions", "tradition", "traditions", "custom*"],
     "also": [["birthday*"], _ABROAD + ["other countries", "different countries"]],
     "weight": 0.03,
     "answers": ["Birthday traditions around the world include longevity noodles in China, seaweed soup in Korea, a "
                 "piñata and the song 'Las Mañanitas' in Mexico, an ear tug for each year in Brazil, a buttered nose "
                 "for luck in Atlantic Canada, a flag flown outside the house in Denmark, and a dusting of flour in "
                 "Jamaica."]},
    {"id": "family.thanksgiving_traditions",
     "any": ["family tradition", "family traditions", "tradition", "traditions", "ritual*", "custom*"],
     "also": [["thanksgiving"]],
     "not": _ABROAD + ["history", "origin*"],
     "weight": 0.03,
     "answers": ["Favorite Thanksgiving traditions are cooking the meal together, going around the table to share "
                 "what you're thankful for, watching the Macy's parade and football, a turkey trot run in the "
                 "morning, breaking the wishbone, a gratitude tablecloth everyone signs, and volunteering at a food "
                 "bank. Leftover sandwiches the next day count too."]},
    {"id": "family.summer_traditions",
     "any": ["family tradition", "family traditions", "tradition", "traditions"],
     "also": [["summer"]],
     "not": _ABROAD,
     "weight": 0.03,
     "answers": ["Fun summer family traditions are a first-day-of-summer bucket list, a yearly camping or beach trip, "
                 "outdoor movie nights, a Fourth of July barbecue with fireworks, berry or peach picking, an ice "
                 "cream crawl, and a summer reading challenge with a prize at the end."]},
    {"id": "family.wedding_traditions",
     "any": ["family tradition", "family traditions", "tradition", "traditions", "custom*"],
     "also": [["wedding*", "bride", "brides", "marriage", "married"]],
     "not": _ABROAD + ["anniversar*"],
     "weight": 0.03,
     "answers": ["Common wedding traditions are something old, something new, something borrowed and something "
                 "blue, the bride being walked down the aisle, exchanging vows and rings, the first kiss and first "
                 "dance, toasts from the best man and maid of honor, cutting the cake together, and tossing the "
                 "bouquet. Many couples add a family tradition too, like a relative's veil."]},

    # ---- celebrations and parties
    {"id": "family.family_celebrations",
     "any": ["family celebrations", "family holidays", "holidays do families", "holidays families celebrate",
             "celebrations do families", "occasions families celebrate"],
     "not": ["surprise", "party", "parties", "idea*", "tradition*", "plan*", "ways to", "how to", "gift*",
             "vacation*", "trip*", "travel*", "destination*", "where to go", "places", "make the", "special",
             "stress*", "tips", "survive", "cope"],
     "answers": ["Common family celebrations in the US are birthdays, Thanksgiving, Christmas or Hanukkah, Easter, the "
                 "Fourth of July with barbecues and fireworks, Mother's and Father's Day, graduations, weddings, "
                 "anniversaries and baby showers, plus family reunions. Many families also mark religious milestones "
                 "like baptisms, first communions or bar and bat mitzvahs."]},
    {"id": "family.first_birthday",
     "any": ["first birthday*", "1st birthday*", "turning one", "turns one", "turning 1", "baby's birthday",
             "baby's first birthday"],
     "not": ["gift*", "present*", "cake recipe*"],
     "weight": 0.04,
     "answers": ["First birthdays are usually small and short, planned around nap time: close family, a simple theme, "
                 "a smash cake for the baby to dig into, a photo board of each month of the first year, and a guest "
                 "book or time capsule of wishes for their future. Many cultures add a tradition, like the Korean "
                 "doljanchi, where the baby picks an object said to predict their future."]},
    {"id": "family.elder_birthday",
     "any": ["birthday*"],
     "also": [GRAND + ["80th", "85th", "90th", "95th", "100th", "turning 80", "turning 85", "turning 90",
                       "turning 95", "turning 100", "elderly"]],
     "not": ["gift*", "present*", "cake*", "card", "cards", "anniversar*", "retir*"] + GRANDKIDS,
     "weight": 0.03,
     "answers": [ELDER_BIRTHDAY]},
    {"id": "family.teen_birthday",
     "any": ["birthday*", "party idea*"],
     "also": [["sweet 16", "sweet sixteen", "13th", "14th", "15th", "16th", "17th", "18th", "turning 13", "turning 14",
               "turning 15", "turning 16", "turning 17", "turning 18", "turns 13", "turns 14", "turns 15", "turns 16",
               "turns 17", "13 year old", "14 year old", "15 year old", "16 year old", "17 year old", "teen", "teens",
               "teenager", "teenagers", "teenager's", "teen's", "teenage", "tween", "tweens"]],
     "not": ["gift*", "present*", "cake*", "card"],
     "weight": 0.03,
     "answers": ["Teens usually love a small party with close friends: a pizza and movie night, a sleepover, an "
                 "escape room, laser tag, bowling or a trampoline park, or a trip to a theme park or concert. For a "
                 "sweet 16, a nice dinner out or a themed party feels grown-up, and the best plan is the one they "
                 "help choose."]},
    {"id": "family.kids_party_games",
     "any": ["party games", "games"],
     "also": [["birthday*", "party", "parties", "sleepover*"], KIDS],
     "not": ["drinking", "adult*", "bachelorette", "bachelor", "baby shower*", "wedding*", "office", "work",
             "video game*", "online"],
     "answers": ["Classic kids' party games are musical chairs, freeze dance, a treasure hunt, pin the tail on the "
                 "donkey, sack or relay races, hot potato, a piñata and Simon Says. For ages 8 to 12, add "
                 "minute-to-win-it challenges, a water balloon toss, charades or a karaoke contest, with small "
                 "prizes for everyone."]},
    {"id": "family.achievement",
     "any": ["achievement*", "accomplishment*", "promotion", "good grades", "report card", "big win", "success"],
     "also": [["celebrat*", "reward", "recogniz*", "mark", "honor"]],
     "weight": 0.03,
     "answers": ["Celebrate with their favorite dinner, at home or out, a card or banner from the family, a small "
                 "cake, calls or video messages from relatives, a framed photo of the moment, or a day doing "
                 "something they love. Saying exactly what you're proud of, like the effort they put in, means the "
                 "most."]},

    # ---- gifts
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
]
