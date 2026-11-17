"""Family celebrations: anniversary gifts by year, retirements, showers, holidays, birthdays, reunions."""

import re

from .words import GRAND

# Traditional (US) anniversary themes: year -> (theme, modern theme, gift ideas for the traditional theme).
GIFTS = {
    1: ("paper", "clocks", "a framed print of a meaningful place, concert tickets or a book of love letters"),
    2: ("cotton", "china", "soft bedding, cotton robes or a picnic blanket"),
    3: ("leather", "crystal or glass", "a leather wallet, bag, watch strap or journal"),
    4: ("fruit and flowers", "appliances", "a bouquet, a fruit basket or a fruit tree to plant"),
    5: ("wood", "silverware", "a carved keepsake box, an engraved cutting board or a tree to plant"),
    6: ("iron", "wood", "a cast-iron skillet or iron garden art"),
    7: ("wool or copper", "desk sets", "a cozy wool blanket or copper mugs"),
    8: ("bronze", "linen and lace", "bronze bookends or a small sculpture"),
    9: ("pottery", "leather", "a handmade vase or a pottery class together"),
    10: ("tin or aluminum", "diamond jewelry", "a tin keepsake box or an engraved aluminum print"),
    11: ("steel", "fashion jewelry", "a steel watch or good kitchen knives"),
    12: ("silk", "pearls", "silk pajamas, a scarf or a tie"),
    13: ("lace", "textiles", "a lace table runner or lace lingerie"),
    14: ("ivory", "gold jewelry", "ivory-colored jewelry or decor (never real ivory)"),
    15: ("crystal", "watches", "crystal glasses or a crystal vase"),
    20: ("china", "platinum", "a fine china set or a tea set"),
    25: ("silver", "silver", "a silver photo frame, engraved silver jewelry or a silver keepsake box"),
    30: ("pearl", "diamond", "pearl earrings or a pearl necklace"),
    35: ("coral", "jade", "coral or jade jewelry"),
    40: ("ruby", "ruby", "ruby jewelry or ruby-red glassware"),
    45: ("sapphire", "sapphire", "a sapphire ring or pendant"),
    50: ("gold", "gold", "a gold locket, watch or engraved keepsake"),
    55: ("emerald", "emerald", "emerald jewelry"),
    60: ("diamond", "diamond", "diamond jewelry or a diamond-cut crystal keepsake"),
    65: ("blue sapphire", "blue sapphire", "a blue sapphire pendant"),
    70: ("platinum", "platinum", "a platinum keepsake or jewelry"),
    75: ("diamond and gold", "diamond and gold", "gold or diamond jewelry"),
}
_WORDS = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8,
          "ninth": 9, "tenth": 10, "eleventh": 11, "twelfth": 12, "thirteenth": 13, "fourteenth": 14,
          "fifteenth": 15, "twentieth": 20, "twenty fifth": 25, "thirtieth": 30, "thirty fifth": 35,
          "fortieth": 40, "forty fifth": 45, "fiftieth": 50, "fifty fifth": 55, "sixtieth": 60, "sixty fifth": 65,
          "seventieth": 70, "seventy fifth": 75}
_YEAR_RX = re.compile(r"\b(?:(\d{1,2})(?:st|nd|rd|th)?(?: year| years)?|(" + "|".join(sorted(_WORDS, key=len, reverse=True))
                      + r"))(?: wedding)? anniversar")
_THEIR = re.compile(r"\b(?:parents|grandparents|mom and dad|mum and dad|their|they|friends|couple|sister|brother"
                    r"|aunt|uncle|in laws|cousin|boss|coworker|neighbors?)\b")


REUNION_ACTIVITIES = ("Family reunion favorites are a big group photo, a family tree wall where everyone adds names, "
                      "lawn games like cornhole and tug-of-war, family history trivia, a potluck cook-off, and a "
                      "scavenger hunt for the kids. A memory table with old photos gets the older generation sharing "
                      "stories.")
ELDER_BIRTHDAY = ("For a big birthday like this, a relaxed family lunch or afternoon party works better than a late "
                  "night: invite old friends, decorate with photos from each decade, and set out a memory book where "
                  "guests write favorite stories. A video of messages from relatives far away, their favorite music "
                  "and a cake from a family recipe make it really personal.")


def _ordinal(n):
    suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return "%d%s" % (n, suffix)


def anniversary_year(text):
    """The anniversary year a message names ("our 10th anniversary", "fortieth anniversary"), or 0."""
    m = _YEAR_RX.search(text)
    if not m:
        return 0
    return int(m.group(1)) if m.group(1) else _WORDS[m.group(2)]


def anniversary_gift(turn, ctx):
    year = anniversary_year(turn.text)
    if year not in GIFTS:
        return ("Traditional anniversary gifts follow the year: paper for the 1st, cotton for the 2nd, leather for "
                "the 3rd, wood for the 5th, tin for the 10th, crystal for the 15th, china for the 20th, silver for "
                "the 25th, pearl for the 30th, ruby for the 40th and gold for the 50th. A gift on the theme plus a "
                "heartfelt note always lands well.")
    theme, modern, ideas = GIFTS[year]
    whose = "their" if _THEIR.search(turn.text) else "your"
    text = "The traditional %s anniversary gift is %s, so %s makes a thoughtful choice." % (_ordinal(year), theme, ideas)
    if modern != theme:
        text += " The modern list suggests %s instead." % modern
    return text + " Adding something personal, like a photo book of %s years together, makes it extra special." % whose


_LITTLE_GRAD = re.compile(r"\b(?:kindergarten|preschool|pre k|pre school|prek|nursery|daycare|5th grade|fifth grade"
                          r"|8th grade|eighth grade|elementary|middle school)\b")


def _graduation_party(turn, ctx):
    # "What are some ways to celebrate?" is a list ask: the examples row family.graduation answers it.
    if turn.qtype == "list":
        return ""
    if _LITTLE_GRAD.search(turn.text):
        return ("Congratulations to your little graduate! Keep it simple and fun: a special breakfast or dinner at "
                "their favorite restaurant, cap-and-gown photos, a small party or picnic with classmates and a cake, "
                "or a trip to the zoo or ice cream shop. A keepsake like a book signed by their teacher makes the day "
                "feel big.")
    return ("Congratulations to your graduate! Popular ways to celebrate are a party or open house with family and "
            "friends, dinner at their favorite restaurant, a cap-and-gown photo shoot, a trip together, and a memory "
            "book of notes and advice from loved ones. Cash or money toward college or a first apartment is the "
            "most common gift.")


ENTRIES = [
    {"id": "family.celebrate.anniversary_gift",
     "any": ["gift*", "present*", "traditional", "theme", "symbol*", "what do you get", "what to get",
             "what should i get", "what should we get", "what can i get", "what can we get"],
     "also": [["anniversar*"]],
     "answers": [anniversary_gift]},
    {"id": "family.celebrate.retirement",
     "any": ["retire", "retires", "retired", "retiring", "retirement"],
     "also": [["celebrat*", "party", "parties", "gift*", "present*", "ideas", "surprise", "honor", "send off",
               "mark the", "special"]],
     "not": ["plan for retirement", "save for", "saving", "savings", "401k", "ira", "pension", "invest*",
             "retirement account*", "retirement fund*", "early retirement", "afford"],
     "answers": ["Popular ideas are a retirement party or dinner with family and old coworkers, a slideshow or "
                 "memory book of their career with notes from colleagues, and a 'what's next' theme around their "
                 "hobbies. Great gifts start the new chapter: golf or cooking lessons, a travel voucher, gardening "
                 "tools, or an experience they've always wanted."]},
    {"id": "family.celebrate.baby_shower_gift",
     "any": ["gift*", "present*", "bring", "what to get", "what should i get", "what can i get", "buy"],
     "also": [["baby shower*", "mom to be", "parents to be", "expecting a baby", "new baby", "newborn*",
               "new parents", "new mom", "having a baby"]],
     "not": ["new baby brother", "new baby sister", "sibling", "toddler", "big brother", "big sister"],
     "answers": ["The safest pick is something from the registry. Practical favorites are a baby carrier, swaddles, "
                 "a white-noise machine, a bundle of diapers and wipes in bigger sizes, board books to start the "
                 "baby's library, or a meal-delivery gift card for the tired first weeks. Clothes in 6 to 12 month "
                 "sizes get used longest."]},
    {"id": "family.celebrate.baby_shower_plan",
     "any": ["baby shower*"],
     "also": [["plan*", "host*", "throw*", "organiz*", "ideas", "games", "theme*", "how do i", "what do i need",
               "decorat*", "food", "tips"]],
     "not": ["gift*", "present*", "wear", "outfit*", "dress"],
     "answers": ["Hold it about 4 to 8 weeks before the due date, check the date and guest list with the "
                 "parents-to-be, and pick a simple theme. Classic elements are light food and cake, two or three "
                 "games like guess the baby food or baby photo matching, a gift opening, and a station where guests "
                 "write advice cards. Put the registry link on the invitation."]},
    {"id": "family.celebrate.engagement",
     "any": ["gift*", "present*", "celebrat*", "party", "what to get", "what should i get", "what can i get",
             "congratulate", "do for them"],
     "also": [["engaged", "engagement"]],
     "not": ["ring", "rings", "proposal", "propose", "photos", "photoshoot"],
     "answers": ["Nice engagement gifts are a bottle of champagne with engraved glasses, a framed print of the place "
                 "they got engaged, a wedding planning book, a date-night experience, or something for their home. "
                 "Keep it modest, around $25 to $75, since the wedding gift comes later, and an engagement dinner "
                 "or small party with family is a lovely way to celebrate."]},
    {"id": "family.celebrate.thanksgiving",
     "any": ["hosting thanksgiving", "host thanksgiving", "hosting thanksgiving dinner", "thanksgiving dinner",
             "thanksgiving for", "thanksgiving at my", "thanksgiving at our", "first thanksgiving"],
     "not": ["recipe*", "side dish*", "sides", "dessert*", "pie", "pies", "stuffing", "gravy", "cranberr*",
             "traditions", "history"],
     "answers": ["Plan the menu a week ahead and make sides and desserts the day before, so the big day is mostly "
                 "roasting and reheating. Thaw a frozen turkey in the fridge, a day for every 4 to 5 pounds, and "
                 "roast at 325°F until the thigh reads 165°F. Let guests bring a dish, set the table the night "
                 "before, and keep snacks out so nobody hovers in the kitchen."]},
    {"id": "family.celebrate.holiday_hosting",
     "any": ["hosting christmas", "host christmas", "christmas dinner", "christmas at my", "christmas at our",
             "holiday dinner", "hosting the holidays", "host the holidays", "hosting easter", "easter dinner",
             "hosting a holiday", "host a holiday", "holiday meal", "hosting the family", "host the family",
             "hosting my family", "host my family", "hosting family", "hosting the whole family"],
     "not": ["recipe*", "side dish*", "dessert*", "traditions", "gift*", "thanksgiving"],
     "answers": ["Make a plan and a timeline: pick one main, like a roast, ham or turkey, prep sides and desserts a "
                 "day ahead, and let guests bring a dish or drinks. Set the table the night before, keep snacks and "
                 "drinks out so people don't crowd the kitchen, and plan one relaxed activity after the meal, like "
                 "a walk, a game or a movie."]},
    {"id": "family.celebrate.mothers_day",
     "any": ["mother's day", "mothers day", "mother day", "mom's day", "mum's day", "mothering sunday"],
     "not": ["history", "when is", "date"],
     "answers": ["Give her a day off: breakfast in bed or brunch, a handwritten card about what she means to you, "
                 "and something she loves, like a garden visit, a picnic, a spa treatment or a movie. Thoughtful "
                 "gifts are flowers, a framed family photo, a cozy robe or a class you take together. In the US it's "
                 "the second Sunday in May."]},
    {"id": "family.celebrate.fathers_day",
     "any": ["father's day", "fathers day", "father day", "dad's day"],
     "not": ["history", "when is", "date"],
     "answers": ["Cook his favorite breakfast or fire up the grill, then do something he loves, like golf, fishing, "
                 "a hike, a ballgame or a movie marathon. Good gifts are a personalized keepsake, grilling tools, a "
                 "new gadget, tickets to a game, or a card from the kids saying what they love about him. In the US "
                 "it's the third Sunday in June."]},
    {"id": "family.celebrate.grandparents_day",
     "any": ["grandparents day", "grandparent's day", "grandparents' day", "grandparent day"],
     "answers": ["In the US, National Grandparents Day is the first Sunday after Labor Day in September. Lovely ways "
                 "to celebrate are a visit or video call, a meal of their favorite recipes, a card or drawing from "
                 "the grandkids, a framed family photo, or asking them to share stories from their childhood while "
                 "you record them."]},
    {"id": "family.celebrate.big_birthday_elder",
     "any": ["80th", "85th", "90th", "95th", "100th", "eightieth", "ninetieth", "hundredth", "turning 80",
             "turning 85", "turning 90", "turning 95", "turning 100", "be 90", "be 80", "be 100"],
     "also": [["birthday*", "celebrat*", "party", "turning", "be 90", "be 80", "be 100"]],
     # "It's going to be 90 degrees today", "to be 100 percent sure": a number, not an age.
     "not": ["anniversar*", "degree*", "percent", "fahrenheit", "celsius", "temperature*", "forecast", "mph",
             "miles", "pounds", "dollars"],
     "answers": [ELDER_BIRTHDAY]},
    {"id": "family.celebrate.big_birthday",
     "any": ["30th", "40th", "50th", "60th", "70th", "75th", "thirtieth", "fortieth", "fiftieth", "sixtieth",
             "seventieth", "turning 30", "turning 40", "turning 50", "turning 60", "turning 70", "turning 75"],
     "also": [["birthday*", "celebrat*", "party", "turning"]],
     "not": ["anniversar*", "reunion*", "80th", "90th", "100th"],
     "answers": ["For a milestone birthday, popular ideas are a surprise dinner or party with old friends, a slideshow "
                 "of photos from each decade, a weekend trip, or an experience they've always wanted, like a "
                 "hot-air balloon ride, a concert or a cooking class. Asking guests to write a memory or a wish for "
                 "a keepsake book makes it really personal."]},
    {"id": "family.celebrate.reunion_plan",
     "any": ["family reunion*", "reunion*"],
     "also": [["plan*", "organiz*", "get started", "start", "tips", "how do i", "where do i", "host*", "first",
               "put together", "set up"]],
     "not": ["school reunion", "class reunion", "high school", "college", "classmates", "activit*", "games"],
     "answers": ["Start 6 to 12 months out: poll relatives for a date, set a budget, and pick an easy venue like a "
                 "park pavilion, a relative's backyard or a rented lodge. Make the food a potluck or a catered "
                 "barbecue, plan a few activities like a big family photo and lawn games, and share details in a "
                 "group chat."]},
    {"id": "family.celebrate.reunion_frequency",
     "any": ["how often", "how frequently", "every year", "annual", "yearly", "every few years"],
     "also": [["reunion*"]],
     "not": ["school reunion", "class reunion", "high school", "college", "classmates"],
     "answers": ["Many families hold a smaller reunion every year, often over a summer weekend or a holiday, while "
                 "big extended-family reunions usually happen every two to five years because they take more "
                 "planning and travel. A regular pattern, like every other July, makes it easier for everyone to "
                 "save the date."]},
    {"id": "family.celebrate.reunion_activities",
     "any": ["activit*", "games", "things to do", "fun ideas", "entertain*", "icebreaker*"],
     "also": [["reunion*"]],
     "not": ["school reunion", "class reunion", "high school", "college", "classmates"],
     "answers": [REUNION_ACTIVITIES]},
    {"id": "family.celebrate.graduation_gift",
     "any": ["gift*", "present*", "what to get", "what should i get", "what can i get", "how much money",
             "how much should i give", "how much to give"],
     "also": [["graduat*", "grad"]],
     "answers": ["Cash is the most popular graduation gift, usually $25 to $100 from relatives, and it's always "
                 "welcome. Thoughtful extras are a quality backpack or laptop bag, dorm or first-apartment "
                 "essentials, a personalized keepsake with their school and year, a nice watch, or an experience "
                 "like concert tickets, with a card full of advice."]},
    {"id": "family.celebrate.graduation_party",
     "any": ["celebrat*", "a party", "throw a party", "throw him a party", "throw her a party", "open house",
             "mark the occasion", "do something special", "make it special", "make the day special"],
     "also": [["graduat*", "commencement", "grad party", "grad parties", "finishing high school", "finished high school",
               "finishing college", "finished college", "finishing university", "finished university",
               "finishing her degree", "finishing his degree", "finished her degree", "finished his degree",
               "completing high school", "completed high school", "finished her phd", "finished his phd",
               "finishing her phd", "finishing his phd"]],
     "not": ["gift*", "present*", "speech*", "toast", "card*", "wear", "outfit*", "dress", "cap and gown", "tassel",
             "invitation*", "budget", "how much"],
     "answers": [_graduation_party]},
    {"id": "family.celebrate.wedding_gift",
     "any": ["gift*", "present*", "what to get", "what should i get", "what can i get", "how much money",
             "how much should i give", "how much to give", "how much to spend"],
     "also": [["wedding", "getting married", "get married", "marrying", "bride", "groom", "newlyweds"]],
     "not": ["anniversar*", "engag*", "shower", "bridesmaid*", "groomsm*", "best man", "maid of honor",
             "flower girl", "favors"],
     "answers": ["The safest choice is something from the couple's registry, or cash or a check in a card, which "
                 "most couples love; close relatives often give $100 to $200. For a personal touch, add a framed "
                 "print of their venue, a cookbook of family recipes or a nice bottle to open on their first "
                 "anniversary."]},
    {"id": "family.celebrate.wedding_speech",
     "any": ["speech", "toast", "speeches", "toasts"],
     "also": [["wedding*", "maid of honor", "matron of honor", "best man", "bride", "groom", "rehearsal dinner",
               "reception", "getting married"]],
     "answers": ["Keep it to 2 to 4 minutes: introduce yourself, share one or two short, warm stories that show who "
                 "they are, say something kind about their partner and the two of them together, and finish by "
                 "raising a glass to the couple. Skip inside jokes and exes, write it out, and practice it aloud a "
                 "few times."]},
    {"id": "family.celebrate.remember_birthdays",
     "any": ["remember birthdays", "remember their birthdays", "remember all their birthdays", "remember everyone's",
             "keep track of birthdays", "keep track of everyone's birthday*", "forget birthdays",
             "forgetting birthdays", "birthday reminders", "track birthdays"],
     "answers": ["Put every birthday in one calendar with a yearly repeat and a reminder a week ahead, like Google "
                 "Calendar or a birthday app, so there's time to send a card. A family group chat where everyone "
                 "posts wishes, or a printed birthday calendar on the fridge, helps the whole family remember."]},
    {"id": "family.celebrate.holidays_special",
     "any": ["make the holidays special", "make holidays special", "holidays special", "holiday special",
             "special holiday", "memorable holiday", "holidays memorable", "holidays more fun", "holiday fun",
             "make christmas special", "christmas special", "make christmas magical", "holidays magical",
             "holiday spirit"],
     "not": ["vacation", "trip", "flight", "hotel", "beach", "travel*"],
     "answers": ["Small traditions make holidays feel special: baking a family recipe together, a cozy movie night "
                 "in matching pajamas, a drive to see the lights, letters to each other or a gratitude jar, and "
                 "volunteering or giving to a family in need. Letting everyone pick the one thing they most want to "
                 "do keeps it fun rather than stressful."]},
    {"id": "family.meals.benefits",
     "any": ["benefit*", "important", "importance", "why should", "good for", "advantages", "matter", "worth it",
             "how often"],
     "also": [["family dinner*", "family meal*", "eating together", "eat together", "dinner together",
               "meals together", "eat as a family", "eating as a family", "dinner as a family"]],
     "answers": ["Regular family meals are linked to better grades, healthier eating, a bigger vocabulary in young "
                 "kids, and lower rates of risky behavior and low mood in teens. They also give everyone a daily "
                 "check-in. Three or four meals a week, at any time of day and with phones away, brings most of the "
                 "benefit."]},
    {"id": "family.celebrate.grandparent_birthday",
     "any": ["birthday*"],
     "also": [GRAND, ["celebrat*", "party", "ideas", "plan*", "special", "surprise"]],
     "not": ["gift*", "present*", "cake*", "card"],
     "answers": ["A relaxed family lunch or afternoon party suits most grandparents best: gather the family, "
                 "decorate with photos from through the years, and have the grandkids make cards or a banner. A "
                 "video of messages from relatives far away, their favorite meal and a memory book where everyone "
                 "writes a favorite story make it really personal."]},
]
