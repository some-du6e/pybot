"""Send-offs for pybot/modules/wrapup.py: what to wish the user when they wrap up, by what the
conversation was about. Not a module (no MODULE).

THINGS is tried in order against the user's own messages (normalized, never the bot's replies), so
an event the user named ("a wedding", "my exam on Friday") wins over the things around it (ties,
revision). The first row that matches gives the wish, and its tip follows when the bot has not
said it already. Without a match, the area of the conversation's fallback topic picks a wish from
AREAS, and without one either a plain closing line is used.
"""

import re

from ..compose.text import pick

_BUY = re.compile(r"(?:^| )(?:buy|buying|bought|new|get a|getting a|looking for|shopping for|choose|choosing|pick|picking|"
                  r"look into|looking into|look at|looking at|consider|considering|go with|going with|decide|deciding|"
                  r"thinking of getting|thinking about getting|in the market for|shop for|compare|comparing|"
                  r"which|best|recommend|upgrade|upgrading|replace|replacing|purchase|purchasing|afford)(?= |$)")

# (pattern, wishes, tip). %s in a wish is the word the pattern matched (its "thing" group).
THINGS = [
    (r"wedding|weddings", ("Have a wonderful time at the wedding!", "Enjoy the wedding!"), None),
    (r"(?:job |an |the |my |for (?:a |an |the )?)interview|interviews", ("Good luck with the interview!",),
     "Have one or two questions of your own ready for the end."),
    (r"(?:my|a|an|the|for|on|next|big|final) (?:math |maths |science |history |english |spelling |chemistry |biology |physics |"
     r"french |spanish |driving |final |big |practice )?(?:exam|exams|test|tests|quiz|finals|midterm|midterms)",
     ("Good luck on your test!", "Best of luck with the exam!"), "A good night's sleep before it helps more than a late cram."),
    (r"(?:my|a|the) (?:presentation|speech|talk|pitch)", ("Good luck with your presentation!",), None),
    (r"(?:birthday|anniversary) (?:party|dinner|celebration|surprise|present|gift)|surprise party",
     ("I hope the celebration is a great one!", "Have a wonderful celebration!"), None),
    (r"(?:a|the|my|our|her|his|their|dinner|holiday|christmas|halloween|graduation|garden|pool|birthday) part(?:y|ies)",
     ("Have a great party!", "I hope the party is a hit!"), None),
    (r"concert|concerts|gig|festival|festivals", ("Enjoy the show!", "Have a great time at the show!"), None),
    (r"(?:a|the|school|broadway) (?:play|plays)|musical|musicals|theater|theatre|ballet|opera",
     ("Enjoy the show!", "Have a wonderful time at the show!"), None),
    (r"marathon|half marathon|5k|10k|triathlon|(?:a|the|my|first) race", ("Good luck with the race!",),
     "Take it easy for the first mile and save some energy for the finish."),
    (r"(?:the|a|my|our|their|his|her|tonight|next|big|soccer|football|basketball|baseball|hockey|tennis|rugby|volleyball|"
     r"softball|cricket|golf) (?:game|games|match|tournament|season)",
     ("Enjoy the game!", "Have fun at the game!"), None),
    (r"(?:doctor|dentist|vet)(?:'s|s)? (?:appointment|visit|checkup)|(?:medical|hospital) (?:appointment|visit)|(?:an|my|the) appointment|checkup",
     ("I hope the appointment goes well!",), None),
    (r"(?:a|my|the|our|this|tomorrow) meeting|(?:a|my|the) call with", ("I hope the meeting goes well!",), None),
    (r"(?:first )?date night|(?:a|first|second) date", ("I hope the date goes wonderfully!",), None),
    (r"(?:moving|move) (?:house|home|to|into|out|across)|new apartment|new house|new home", ("Good luck with the move!",), None),
    (r"(?:new|first) job|first day", ("Good luck with the new job!",), None),
    (r"baby|newborn|pregnant|pregnancy", ("Best of luck with the little one!",), None),
    (r"(?P<thing>laptop|computer|phone|smartphone|tablet|smartwatch|tv|television|camera|headphones|earbuds|printer|speaker|"
     r"router|mattress|bike|bicycle|car|suv|stroller|vacuum|couch|sofa|desk|chair|backpack|suitcase)(?:s|es)?",
     ("BUY",), None),
    (r"puppy|puppies", ("Enjoy your time with your puppy!", "Have fun with the new pup!"), None),
    (r"kitten|kittens", ("Enjoy your time with your kitten!",), None),
    (r"dog|dogs", ("Enjoy your time with your dog!", "Good luck to you and your dog!"), None),
    (r"cat|cats", ("Enjoy your time with your cat!", "Good luck to you and your cat!"), None),
    (r"fish|aquarium|hamster|hamsters|rabbit|rabbits|bunny|guinea pig|parrot|bird|birds|turtle|lizard|"
     r"(?:a|my|our|new|the|your|her|his) pets?",
     ("Good luck with your new companion!", "Enjoy your pet!"), None),
    (r"camping|camp|campsite|tent", ("Have a great camping trip!",), "Check the forecast the day before you head out."),
    (r"hike|hiking|trail|trails", ("Have a great hike!", "Enjoy the trail!"), "Bring more water than you think you'll need."),
    (r"beach|beaches", ("Enjoy the beach!",), "Reapply sunscreen every couple of hours."),
    (r"ski|skiing|snowboard|snowboarding", ("Have a great time on the slopes!",), None),
    (r"cruise", ("Have a wonderful cruise!",), None),
    (r"road trip", ("Have a great road trip!",), None),
    (r"flight|flights|fly|flying|airport|airports|plane|layover", ("Have a smooth flight!", "Safe travels!"), None),
    (r"trip|trips|vacation|vacations|holiday|holidays|travel|traveling|travelling|visit|visiting|honeymoon|getaway|tour|abroad",
     ("Have a wonderful trip!", "Safe travels, and have a great time!", "Enjoy the trip!"), None),
    (r"mall|shopping|groceries|grocery|sale|sales|black friday|deal|deals|coupon|coupons", ("Happy shopping!",), None),
    (r"bake|baking|cake|cakes|cookies|bread|muffins|cupcakes|pie|pies", ("Happy baking!", "Enjoy the baking!"), None),
    (r"recipe|recipes|cook|cooking|dinner|lunch|breakfast|meal|meals|dish|soup|salad|pasta|pizza|eggs|chicken|rice|"
     r"lentils|beans|vegetables|snack|snacks|dessert|smoothie|sandwich",
     ("Enjoy your meal!", "Happy cooking!", "Enjoy the food!"), None),
    (r"garden|gardening|plants|plant|tomatoes|flowers|lawn|seeds", ("Happy gardening!",), None),
    (r"insomnia|sleep|sleeping|bedtime|nap|napping|melatonin|dream|dreams|nightmare|nightmares",
     ("I hope you sleep better soon!", "Sleep well!", "I hope you feel more rested soon."), None),
    (r"tired|exhausted|fatigue|fatigued|sluggish|drained|no energy|low energy",
     ("I hope you feel more energized soon!", "I hope you get your energy back soon!"), None),
    (r"stress|stressed|anxiety|anxious|overwhelmed|burnout|burned out|burnt out",
     ("Take good care of yourself!", "Go easy on yourself, and take care!"), None),
    (r"sick|(?:a|my|the) cold|flu|fever|cough|headache|migraine|sore|pain|injury|injured|hurt|allergies|allergy",
     ("I hope you feel better soon!", "Take care, and feel better soon!"), None),
    (r"(?:go|going|went|start|started|starting|get into|getting into|took up|take up|taking up|love|enjoy|enjoys) (?:running|jogging)|"
     r"(?:a|my|morning|evening|long|first|daily) (?:run|runs|jog)|runner|runners|jogging|jog",
     ("Happy running!", "Enjoy your runs!"),
     "Build your distance slowly, about ten percent a week."),
    (r"gym|workout|workouts|exercise|exercises|exercising|training|strength|weights|lifting|cardio|fitness|yoga|pilates|"
     r"stretch|stretching|flexibility|muscle|muscles|squats|abs",
     ("Good luck with your workouts!", "Enjoy your training!"), "Listen to your body and build up gradually."),
    (r"swim|swimming|bike ride|cycling", ("Enjoy your time in the water!",), None),
    (r"(?P<thing>guitar|piano|drums|violin|ukulele|cello|flute|saxophone|trumpet)",
     ("Have fun with the %s!", "Enjoy learning the %s!"), "Ten minutes of practice a day beats one long session a week."),
    (r"sing|singing|song|songs|music|band|album|playlist|spotify",
     ("Enjoy the music!", "Happy listening!"), None),
    (r"(?P<thing>spanish|french|german|italian|japanese|chinese|mandarin|korean|portuguese|arabic|russian|english)",
     ("LANG",), None),
    (r"book|books|novel|novels|reading|read|library|author", ("Happy reading!", "Enjoy the book!"), None),
    (r"movie|movies|film|films|show|shows|series|netflix|documentary|documentaries|anime",
     ("Enjoy the movie night!", "Happy watching!"), None),
    (r"video game|video games|gaming|game|games|board game|board games|puzzle|puzzles", ("Have fun playing!",), None),
    (r"photo|photos|photography|photograph|pictures", ("Have fun taking photos!",), None),
    (r"paint|painting|draw|drawing|sketch|sketching|knit|knitting|crochet|sew|sewing|craft|crafts|woodworking|pottery|hobby|"
     r"hobbies|collection|collecting", ("Have fun with your hobby!", "Enjoy your new hobby!"), None),
    (r"snow|snowy|cold weather|freezing|winter|frost|(?:is|be|was|gets|getting|so|too|really|very) (?:cold|chilly)", ("Stay warm out there!",), None),
    (r"heat|heatwave|heat wave|hot weather|summer|humid|humidity", ("Stay cool out there!",), "Keep a water bottle with you."),
    (r"rain|rainy|storm|storms|thunderstorm|hurricane|tornado|flood|wind|windy", ("Stay safe and dry out there!",), None),
    (r"outfit|outfits|dress|dresses|suit|tie|shirt|shirts|jeans|shoes|boots|jacket|clothes|wear|wearing|style|fashion|wardrobe",
     ("You'll look great!", "Have fun putting the outfit together!"), None),
    (r"weather|forecast|temperature", ("Stay safe out there!",), None),
    (r"bus|buses|train|trains|subway|metro|commute|commuting|traffic|drive|driving|taxi|uber", ("Safe travels!",), None),
    (r"budget|budgeting|saving|savings|save money|debt|bills|money|invest|investing", ("Good luck with your budget!",), None),
    (r"homework|study|studying|school|class|classes|course|courses|college|university|exam|essay|project",
     ("Good luck with your studies!", "Best of luck with your schoolwork!"), None),
    (r"boss|coworker|coworkers|colleague|colleagues|manager|meeting|meetings|office|career|(?:at|my|from|after) work|"
     r"workplace|(?:my|a|the) job|promotion|resume",
     ("Good luck at work!", "Best of luck with work!"), None),
    (r"kids|kid|children|child|son|daughter|parents|mom|dad|mum|grandparents|grandma|grandpa|family|teen|teenager|toddler",
     ("Enjoy the time with your family!", "Best of luck to you and your family!"), None),
    (r"clean|cleaning|declutter|decluttering|organize|organizing|organise|organising|storage|closet",
     ("Good luck with the organizing!", "Happy tidying!"), None),
    (r"home (?:project|projects|improvement|renovation|decor|office|gym)|(?:my|our|the|new) (?:house|apartment|kitchen|bathroom|"
     r"bedroom|living room|garage|basement|attic|yard|backyard|patio|walls)|furniture|decor|decorating|renovation|renovating|remodel",
     ("Good luck with the home project!", "Enjoy your space!"), None),
    (r"app|apps|phone|computer|laptop|wifi|internet|password|passwords|online|software|website|email|social media",
     ("Good luck getting it all set up!", "I hope it all works smoothly!"), None),
]
THINGS = [(re.compile(r"(?:^| )(?:" + p + r")(?= |$)"), w, t) for p, w, t in THINGS]
# Knowledge conversations ("Why is the sky blue?") name things in passing (cold, winter, games), so
# only these rows, about the user's own schoolwork, apply to them.
STUDY = [row for row in THINGS if row[1] and row[1][0].startswith(("Good luck on your test", "Good luck with your presentation",
                                                                   "Good luck with your studies", "I hope the appointment",
                                                                   "I hope the meeting"))]
_KNOWLEDGE = frozenset(("school", "geo"))
_DISPLAY = {"tv": "TV", "suv": "SUV"}
_FIX = re.compile(r"(?:^| )(?:broken|broke|fix|fixing|repair|repairing|slow|cracked|dead|not working|stopped working|"
                  r"won't|will not|problem|problems|issue|issues|keeps|frozen|freezing|crashing|crashes|dropped|wet)(?= |$)")

_LANG = {"spanish": "Spanish", "french": "French", "german": "German", "italian": "Italian", "japanese": "Japanese",
         "chinese": "Chinese", "mandarin": "Mandarin", "korean": "Korean", "portuguese": "Portuguese",
         "arabic": "Arabic", "russian": "Russian", "english": "English"}

# Area of the conversation's fallback topic (its id head) when no THINGS row matched.
AREAS = {
    "travel": ("Have a wonderful trip!", "Safe travels!"), "transport": ("Safe travels!",),
    "food": ("Enjoy your meal!", "Enjoy the food!"), "cooking": ("Happy cooking!", "Enjoy your cooking!"),
    "meals": ("Enjoy your meal!",), "fitness": ("Good luck with your workouts!", "Enjoy your training!"),
    "sports": ("Have fun out there!", "Enjoy the game!"), "health": ("Take good care of yourself!",),
    "hygiene": ("Take good care of yourself!",), "sleep": ("I hope you sleep better soon!", "Sleep well!"),
    "dreams": ("Sweet dreams!",), "home": ("Good luck with the home project!",), "fashion": ("You'll look great!",),
    "ent": ("Have fun!", "Enjoy!"), "entertainment": ("Have fun!",), "leisure": ("Have fun!",),
    "music": ("Enjoy the music!",), "pets": ("Good luck with your pet!",),
    "family": ("Best of luck to you and your family!",), "work": ("Good luck at work!",),
    "edu": ("Happy learning!", "Good luck with your studies!"), "education": ("Happy learning!",),
    "school": ("Happy learning!", "Enjoy learning more about it!"), "geo": ("Happy learning!",),
    "shop": ("Happy shopping!",), "shopping": ("Happy shopping!",), "money": ("Good luck with your budget!",),
    "weather": ("Stay safe out there!",), "hobbies": ("Have fun with your hobby!",), "hobby": ("Have fun with your hobby!",),
    "tech": ("I hope it all works smoothly!",), "technology": ("I hope it all works smoothly!",),
}
CLOSE = ("If anything else comes up, just ask.", "Feel free to come back anytime you have more questions.",
         "Good luck, and have a great day!")


def _said(tip, said):
    """Whether the bot already gave this tip: most of its longer words appear in earlier replies."""
    words = [w for w in re.findall(r"[a-z]+", tip.lower()) if len(w) > 4]
    return bool(words) and sum(w in said for w in words) * 2 > len(words)


def _gear(text, m, thing, decided=False):
    """A wish about a device or purchase the user named: finding the right one when they are
    shopping for it ("a new laptop", "which mattress"), getting it working when it is broken, else ""."""
    name = _DISPLAY.get(thing, thing)
    before = text[max(0, m.start() - 40):m.start()]
    if _BUY.search(before) or re.match(r" (?:to buy|for (?:a|my) (?:gift|present))", text[m.end():]):
        return ("Enjoy your new %s!" if decided else "I hope you find the perfect %s!") % name
    if _FIX.search(text):
        return "I hope your %s is working smoothly again soon!" % name
    return ""


def sendoff(users, topic_id, rng, said="", decided=False):
    """The closing wish (plus a short tip) for a conversation whose user messages are `users`."""
    head = topic_id.split(".", 1)[0] if topic_id else ""
    for rx, wishes, tip in (STUDY if head in _KNOWLEDGE else THINGS):
        for u in users:
            m = rx.search(u)
            if m is None:
                continue
            thing = m.groupdict().get("thing")
            if wishes[0] == "BUY":
                wish = _gear(u, m, thing, decided)
                if not wish:
                    continue
            elif wishes[0] == "LANG":
                wish = "Good luck with your %s!" % _LANG.get(thing, thing.title())
            else:
                wish = pick(rng, wishes)
                if "%s" in wish:
                    wish = wish % thing
            if tip and not _said(tip, said):
                return wish + " " + tip
            return wish
    if head in AREAS:
        return pick(rng, AREAS[head])
    return pick(rng, CLOSE)
