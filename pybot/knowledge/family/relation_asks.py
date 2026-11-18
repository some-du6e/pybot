"""Everyday family asks by relation that had no entry, so they fell to the generic `family.general` tip
("Small, regular rituals keep families close...") or to a near-miss entry: parents or in-laws who drop by
unannounced, an adult child moving back home (the parent's side and the child's side), maid of honor and
best man duties, saying sorry to your kids, how often to call or visit parents, phones at the dinner
table, bringing a partner to a family gathering, gentle parenting, and an aging parent who may need to
stop driving. Rainy-day asks for the whole family are `family.kids.indoor_day` (home_asks.py).
"""

from .words import GRAND, INLAW, KIDS, PARENTS, RELATIVES

_ADULT_CHILD = ["adult son", "adult daughter", "adult child", "adult children", "adult kid", "adult kids",
                "grown son", "grown daughter", "grown up son", "grown up daughter", "grown child", "grown children",
                "grown kid", "grown kids", "my son", "my daughter", "our son", "our daughter", "my kid", "our kid",
                "my stepson", "my stepdaughter", "year old son", "year old daughter", "year old kid",
                "year old child"]
_DUTIES = ["duties", "duty", "responsibilit*", "what do i do", "what do i have to do", "what do i need to do",
           "what does a", "what does the", "what is expected", "expected of me", "expected to", "my role",
           "the role", "supposed to do", "in charge of", "what to do", "asked to be", "asked me to be",
           "how to be a good", "how do i be a good", "how can i be a good", "first time being", "never been a",
           "help the bride", "help the groom"]
_LOOKS = ["speech*", "toast*", "wear", "wearing", "outfit*", "shoe*", "gift*", "hair", "makeup", "suit", "suits",
          "tux*", "dress", "dresses"]


def _new_partner(turn, ctx):
    rest = ("give your partner a quick who's-who of the relatives and any topics to steer clear of, introduce "
            "them around early so they're never left standing alone, and agree on a time to leave. If it's their "
            "first time meeting everyone, a smaller get-together with your parents beforehand makes the big day "
            "easier.")
    if turn.qtype == "yesno":
        return ("Usually yes, as long as you check with the host first and it isn't a family-only event. Then "
                + rest)
    return "Check with the host first so nobody is surprised, then " + rest


ENTRIES = [
    {"id": "family.visits.drop_ins",
     "any": ["drop by", "drops by", "dropping by", "dropped by", "drop in on", "drops in on", "pop over",
             "pops over", "popping over", "pop in", "pops in", "popping in", "unannounced", "without calling",
             "without texting", "without warning", "without notice", "without asking first", "uninvited",
             "come over too often", "comes over too often", "visit too often", "visits too often",
             "come over every day", "comes over every day", "over all the time", "here all the time", "text first",
             "text before coming", "call before coming", "call ahead", "check with us first", "give us notice",
             "give us a heads up"],
     "also": [INLAW + PARENTS + GRAND + RELATIVES + ["his parents", "her parents", "their parents"]],
     "not": ["blood", "pressure", "sugar", "temperature", "price*", "grade*", "weight", "school", "class",
             "practice", "game", "games"],
     "answers": ["Agree with your partner first on what you want, like a text before anyone comes over, and let "
                 "the one whose family it is raise it kindly: 'We love seeing you, but please check with us first "
                 "so we're home and ready.' Offer a regular time instead, such as Sunday lunch, so they still feel "
                 "welcome, and stay friendly but consistent when they forget."],
     "ask": ""},

    {"id": "family.adult_child.moved_back",
     "any": ["moved back home", "moving back home", "move back home", "moves back home", "moved back in",
             "moving back in", "move back in", "moves back in", "came back home to live", "still lives at home",
             "still living at home", "still lives with us", "living with us again", "back home with us",
             "boomerang"],
     "also": [_ADULT_CHILD],
     "not": ["my parents", "my mom", "my dad", "my mum", "my mother", "my father", "abroad", "overseas",
             "hospital", "rehab", "his dad", "his mom", "her dad", "her mom", "his father", "his mother",
             "her father", "her mother", "custody", "my ex", "ex husband", "ex wife"],
     "answers": ["Sit down in the first week, before habits set in, and agree on three things: roughly how long "
                 "they'll stay and what they're working toward, what they'll contribute, like modest rent, "
                 "groceries or set chores, and the house basics, such as guests, noise and a heads-up when they'll "
                 "be out late. Treat them as an adult housemate rather than a teenager, and check in after a month "
                 "or two."],
     "ask": ""},
    {"id": "family.adult_child.moving_back_in",
     "any": ["move back in with my parents", "moving back in with my parents", "moved back in with my parents",
             "move back in with my mom", "moving back in with my mom", "moved back in with my mom",
             "move back in with my dad", "moving back in with my dad", "moved back in with my dad",
             "move back in with my mum", "moving back in with my mum", "live with my parents again",
             "living with my parents again", "move back home", "moving back home", "moved back home"],
     "also": [PARENTS + ["save money", "saving money", "rent", "graduat*", "college", "university", "job",
                         "make it work", "house rules", "at home again"]],
     "not": _ADULT_CHILD + ["abroad", "overseas", "country", "expat*", "visa", "hospital", "rehab"],
     "answers": ["Go in with a plan and a rough timeline, and share it: what you're saving for or working toward and "
                 "when you hope to move out. Offer some rent or cover groceries, do regular chores without being "
                 "asked, and agree early on the basics, like guests, quiet hours and a heads-up when you'll be late. "
                 "Acting like a good housemate keeps it from sliding back into parent and teenager."],
     "ask": ""},

    {"id": "family.wedding.maid_of_honor",
     "any": ["maid of honor", "matron of honor", "maid of honour", "matron of honour", "maid of honor's",
             "matron of honor's", "chief bridesmaid", "head bridesmaid"],
     "also": [_DUTIES],
     "not": _LOOKS + ["best man"],
     "answers": ["You're the bride's right hand: help with dress shopping and planning when she asks, lead the "
                 "bridesmaids, and organize the bridal shower and bachelorette, usually with the costs shared. On "
                 "the day, help her get ready, keep an emergency kit handy, hold her bouquet during the vows, sign "
                 "the marriage license as a witness if asked, and give a short toast at the reception."],
     "ask": ""},
    {"id": "family.wedding.best_man",
     "any": ["best man", "best man's"],
     "also": [_DUTIES],
     "not": _LOOKS + ["maid of honor", "matron of honor", "maid of honour", "bridesmaid*", "for the job",
                      "for this job", "for the role"],
     "answers": ["Your job is to back up the groom and keep the groomsmen on track: help plan the bachelor party, "
                 "make sure everyone gets fitted and knows the schedule, and look after the rings until the "
                 "ceremony. On the day, get the groom dressed and there on time, sign the marriage license as a "
                 "witness if asked, and give a short, warm toast at the reception, ideally under three minutes."],
     "ask": ""},

    {"id": "family.parenting.saying_sorry",
     "any": ["apologize to my", "apologise to my", "apologizing to my", "apologising to my", "apologize to your",
             "apologise to your", "apologize to our", "apologize to kids", "apologize to children",
             "apologizing to kids", "apologizing to children", "apologise to kids", "apologise to children",
             "say sorry to my", "saying sorry to my", "say sorry to your", "say sorry to kids", "say sorry to our",
             "admit mistakes", "admit my mistakes", "admitting mistakes", "admitting my mistakes",
             "admit i was wrong", "admit when i am wrong", "admit when i was wrong", "admit that i was wrong",
             "admit when you are wrong", "admit you were wrong", "admit to my kids", "admit to my children",
             "lost my temper with", "yelled at my", "snapped at my", "shouted at my", "screamed at my",
             "should i apologize", "should i apologise", "should i say sorry", "how do i apologize",
             "how do i apologise", "how should i apologize", "how can i apologize", "apologize to their kids",
             "apologize to their children", "apologise to their kids", "say sorry to their kids",
             "say sorry to their children", "parents apologize", "parents apologise", "parents say sorry"],
     "also": [KIDS],
     "not": ["teacher", "student*", "coach", "boss", "coworker*", "employee*", "dog", "dogs", "puppy", "get my",
             "make my", "teach", "teaching", "him to", "her to", "them to", "never apologiz*", "refuses",
             "refuse to", "will not apologiz*", "other parent", "other parents", "neighbor*", "neighbour*",
             "other kid", "other child", "his parents", "her parents", "their parents"],
     "answers": ["Saying sorry to your kids is one of the best things you can model. Keep it short and specific, "
                 "like 'I'm sorry I yelled. I was frustrated, but that wasn't okay,' then say what you'll do next "
                 "time, with no 'but you' that hands the blame back. It doesn't cost you authority; it shows them "
                 "mistakes can be repaired and that they can come to you when they mess up too."],
     "ask": ""},

    {"id": "family.parents.how_often_contact",
     "any": ["how often should i call", "how often should i visit", "how often should i see",
             "how often should i text", "how often should i check on", "how often should i check in",
             "how often should we visit", "how often should we call", "how often should we see",
             "how often do people call", "how often do people visit", "how often do most people call",
             "how often do you call", "how often to call", "how often to visit", "how often should adult children",
             "how often should grown", "do not call enough", "do not visit enough", "do not call them enough",
             "do not visit them enough", "call my parents more", "visit my parents more", "call my mom more",
             "call my dad more", "call my mum more"],
     "also": [PARENTS + GRAND + INLAW + ["family", "families"]],
     "not": ["doctor", "dentist", "vet", "therapist", "teacher", "boss"],
     "answers": ["There's no right number; a steady rhythm matters more than long calls. Many people call their "
                 "parents once or twice a week and visit monthly or around holidays, depending on distance. Pick a "
                 "regular slot, like a Sunday call, send quick texts or photos in between, and ask them what they'd "
                 "like, since some love a daily check-in and others are happy with less."],
     "ask": ""},

    {"id": "family.meals.phones_at_table",
     "any": ["phone", "phones", "cell phone", "cell phones", "cellphone", "cellphones", "screen", "screens",
             "device", "devices", "tablet", "tablets", "ipad", "ipads", "texting", "scrolling"],
     "also": [["dinner", "dinners", "dinner table", "dinnertime", "dinner time", "mealtime", "mealtimes",
               "meal time", "meal times", "family meal", "family meals", "while we eat", "while eating",
               "during meals", "eating together", "breakfast table", "kitchen table"]],
     "not": ["recipe*", "app", "apps", "order*", "deliver*", "cook*", "reservation*", "book a table",
             "restaurant*", "date", "interview", "meeting", "office", "charger", "charging", "case", "buy",
             "upgrade", "screen protector", "cracked", "broke", "broken", "dropped", "spilled", "water"],
     "answers": ["Make it a house rule for everyone, parents included: phones go in a basket or another room when "
                 "the food hits the table, and anyone can check them after. Explain why, keep it to meals so it "
                 "feels fair, and make dinner worth staying for with easy questions like the best and worst part "
                 "of everyone's day. Letting them pick the music or the menu now and then helps too."],
     "ask": ""},

    {"id": "family.gathering.new_partner",
     "any": ["bring my boyfriend", "bring my girlfriend", "bring my partner", "bring my new boyfriend",
             "bring my new girlfriend", "bring my new partner", "bringing my boyfriend", "bringing my girlfriend",
             "bringing my partner", "bringing my new boyfriend", "bringing my new girlfriend",
             "bringing my new partner", "bring my fiance", "bring my fiancee", "bringing my fiance",
             "bringing my fiancee", "bring a date", "bringing a date", "invite my boyfriend",
             "invite my girlfriend", "invite my partner", "inviting my boyfriend", "inviting my girlfriend",
             "inviting my partner"],
     "also": [["reunion", "family", "christmas", "thanksgiving", "easter", "holiday", "holidays", "gathering",
               "get together", "barbecue", "bbq", "cookout", "relatives", "my parents", "grandma", "grandpa",
               "grandparents", "passover", "hanukkah", "diwali", "eid"]],
     "not": ["wedding*", "funeral*", "prom", "office", "work", "company party"],
     "answers": [_new_partner],
     "ask": ""},

    {"id": "family.parenting.gentle",
     "any": ["gentle parenting", "gentle parent", "gentle parents", "positive parenting", "respectful parenting",
             "peaceful parenting", "conscious parenting", "gentle discipline"],
     "answers": ["Gentle parenting means staying calm and connected while still holding limits: you name the "
                 "feeling ('You're upset we have to leave'), explain the rule and follow through without yelling, "
                 "threats or punishments. Done well it isn't permissive, because the limits stay firm and only the "
                 "tone changes; that warm-but-firm mix is the authoritative style research links to confident, "
                 "well-behaved kids."],
     "ask": ""},

    {"id": "family.aging_parent.driving",
     "any": ["stop driving", "give up driving", "giving up driving", "quit driving", "give up the car",
             "giving up the car", "give up their car", "give up his car", "give up her car", "give up the keys",
             "giving up the keys", "take away the keys", "take away his keys", "take away her keys",
             "take away their keys", "take the keys", "taking the keys", "keys away", "unsafe driver",
             "unsafe to drive", "not safe to drive", "still safe to drive", "should not be driving",
             "should not drive anymore", "driving anymore", "too old to drive", "too old for driving"],
     "also": [PARENTS + GRAND + ["elderly", "aging", "ageing", "older relative", "senior", "seniors", "in his 80s",
                                 "in her 80s", "in his 90s", "in her 90s", "dementia", "alzheimer*", "eyesight",
                                 "vision"]],
     "not": ["weather", "storm", "snow", "ice", "icy", "fog", "teen", "teens", "teenager*", "learner", "permit",
             "driving test", "lesson*", "drunk", "drinking", "alcohol", "uber", "lyft", "truck driver",
             "bus driver", "so fast", "too fast", "speeding", "aggressive*", "road rage", "texting", "phone"],
     "answers": ["Raise it early and privately, as a worry rather than a verdict: mention specific things you've "
                 "noticed, like near misses, new dents or getting lost on familiar routes, and ask how driving "
                 "feels to them. Suggest a driving assessment through their doctor or an occupational therapist so "
                 "it isn't only your call, and line up other ways to get around, like family rides, ride-hailing or "
                 "senior shuttles, so they keep their independence."],
     "ask": ""},
]
