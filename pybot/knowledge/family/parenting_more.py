"""More everyday parenting: potty training, school mornings, children's screen time, bullying, an angry
teen, and finding time for family. ("Children's screen time belongs to Family", says
knowledge/technology/social_media.py, whose entries skip messages about kids.)
"""

import re

from .words import KIDS

TEENS = ["teen", "teens", "teen's", "teenager", "teenagers", "teenager's", "teenage", "adolescent", "adolescents",
         "13 year old", "14 year old", "15 year old", "16 year old", "17 year old"]
_PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "rabbit", "bunny"]

_KID_WORD = re.compile(r"\b(?:kids?|child|children|son|sons|daughters?|toddlers?|teens?|teenagers?|tweens?|"
                       r"\d+ years? olds?|little ones?|boys|girls)\b")


def _screens(turn, ctx):
    if not _KID_WORD.search(turn.text):
        return ("Agree on a few screen-free times for everyone, like meals, the first hour after school or work, and "
                "the hour before bed, and park phones in a charging basket in the kitchen. Fill the gap with things "
                "you enjoy together, such as a walk after dinner, a board game or cooking, and model it yourself, "
                "since kids copy what adults do.")
    return ("The American Academy of Pediatrics suggests no screens except video calls before about 18 months, "
            "around an hour a day of quality shows for ages 2 to 5, and steady limits after that so screens don't "
            "crowd out sleep, homework, play and exercise. Keep meals and bedrooms screen-free, switch off an hour "
            "before bed, and use controls like Apple Screen Time or Google Family Link.")


_BULLY_SIDE = re.compile(r"\b(?:is|was|has been|keeps|been) (?:bullying|a bully|mean to|picking on)\b|\bbull(?:ies|ied) "
                         r"(?:other|another|a|his|her|their)\b")


def _bullying(turn, ctx):
    if _BULLY_SIDE.search(turn.text) and not re.search(r"\b(?:being|got|getting|was|been) bullied\b", turn.text):
        return ("Stay calm, get the full story from the school and your child, and be clear that it stops and why it "
                "hurts. Look for the cause, like stress at home, wanting to fit in or being picked on themselves, "
                "help them apologize and make amends, and praise kinder ways to handle frustration. Keep in close "
                "touch with the teacher.")
    return ("Stay calm, listen, and tell them it's not their fault and you're glad they told you. Write down what "
            "happened, when and who was involved, then talk to the teacher or principal and ask about the school's "
            "anti-bullying plan. Coach them to walk away, stay near friends and tell an adult, and watch for changes "
            "in sleep, appetite or mood.")


ENTRIES = [
    {"id": "family.parenting.potty_training",
     "any": ["potty train*", "toilet train*", "potty", "use the toilet", "using the toilet", "use the potty",
             "using the potty", "out of diapers", "out of nappies", "stop wearing diapers", "pull ups", "pullups"],
     "also": [KIDS + ["toddler", "toddlers", "kid", "child", "boy", "girl", "my son", "my daughter"]],
     "not": _PETS + ["house train*", "litter*", "crate*"],
     "answers": ["Most kids are ready between about 18 months and 3 years, when they stay dry for a couple of hours "
                 "and show interest. Sit them on the potty at set times, like after waking, after meals and before "
                 "bath, switch to underwear in the day, and praise every try without scolding accidents. It usually "
                 "takes a few weeks to a few months, and nights come later."],
     "ask": "How old is your little one?"},
    {"id": "family.parenting.mornings",
     "any": ["mornings", "morning routine*", "in the morning", "the morning", "school morning*", "out the door",
             "before school", "school run", "get ready for school", "getting ready for school", "ready on time",
             "late for school", "save time in the morning"],
     "also": [KIDS],
     "not": _PETS + ["morning sickness", "wakes up", "waking up", "wake up", "woke up", "early riser*", "nap*",
                     "breakfast idea*", "breakfast recipe*", "what to make", "what should i make", "sleep*", "night*"],
     "answers": ["Do as much as you can the night before: lay out clothes, pack bags and lunches, and set the "
                 "breakfast table. Give kids a simple picture checklist (dress, breakfast, teeth, shoes), keep "
                 "screens off until they're ready, and start ten minutes earlier than feels necessary. Quick "
                 "breakfasts like overnight oats or yogurt and fruit save the most time."],
     "ask": "How old are your kids?"},
    {"id": "family.parenting.screen_time",
     "any": ["screen time", "screens", "screen", "tablet", "ipad", "too much tv", "watching tv", "watch tv",
             "video games", "youtube", "phone time", "on their phone", "on his phone", "on her phone", "on the ipad",
             "on devices", "devices", "gaming"],
     "also": [KIDS + ["family", "families", "household"]],
     "not": _PETS + ["buy", "buying", "which tablet", "best tablet", "recommend*", "suggest*", "app", "apps",
                     "educational", "show", "shows", "movie*", "game for", "games for", "good games", "fun games",
                     "best games", "popular", "fight*", "fighting", "argu*", "share", "sharing", "first phone",
                     "own phone", "a phone", "a smartphone", "social media", "eyes", "vision", "glasses", "broken",
                     "cracked", "repair*", "fix*", "charge*", "battery"],
     "answers": [_screens],
     "ask": "How old are your kids?"},
    {"id": "family.parenting.bullying",
     "any": ["bullied", "bully", "bullies", "bullying", "picked on", "picking on him", "picking on her",
             "picking on my", "pick on my", "picks on my", "mean to my",
             "being teased", "teasing him", "teasing her", "kids are mean to", "mean to him", "mean to her",
             "excluded at school", "left out at school"],
     "also": [KIDS],
     "not": _PETS + ["cyberbully*", "cyber bully*", "online", "social media", "brother", "sister", "brothers",
                     "sisters", "sibling*", "twin", "twins"],
     "answers": [_bullying],
     "ask": ""},
    {"id": "family.parenting.teen_anger",
     "any": ["angry", "anger", "mad all the time", "always mad", "temper", "tempers", "outburst*", "rage", "irritable",
             "snaps at", "yells", "yelling", "screams at", "slams doors", "slamming doors", "mood swings",
             "blows up"],
     "also": [TEENS],
     "not": _PETS + ["at school", "teacher", "coach"],
     "answers": ["Mood swings and irritability are a normal part of the teen years, driven by hormones, a "
                 "still-developing brain and stress at school or with friends. Stay calm instead of matching their "
                 "anger, talk once they've cooled off, and listen more than you lecture, while keeping clear limits "
                 "on yelling and disrespect. If it comes with withdrawal, falling grades or low mood, talk to their "
                 "doctor or a counselor."],
     "ask": ""},
    {"id": "family.time.finding",
     "any": ["time for my family", "time with my family", "family time", "time for family", "time with family",
             "time with my kids", "time for my kids", "time with the kids", "time with my children",
             "time for my children", "time together as a family"],
     "also": [["finding", "find", "make time", "making time", "enough", "more", "trouble", "busy", "no time",
               "balanc*", "juggl*", "never", "hard", "struggl*", "working mom", "working dad", "working parent*",
               "single mom", "single dad", "single parent*"]],
     "not": ["work", "works", "job", "career", "office", "boss", "quality time ideas", "screen*", "how much time",
             "divorce*", "custody"],
     "answers": ["Protect a few small rituals instead of waiting for free days: dinner together a few nights a week, a "
                 "phone-free bedtime story, a walk or bike ride after dinner, and one weekend morning kept clear for "
                 "family. Put family time in the calendar like any appointment, drop one or two extras, and do chores "
                 "together so they become time together too."],
     "ask": "How old are your kids?"},
]
