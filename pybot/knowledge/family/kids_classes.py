"""Classes and camps for kids (task #148): "I'm looking for music classes for my kids. What are some popular
options?" got the family-bonding fallback, art and coding classes got the career-subjects entry written for
students, and toddler swim lessons got the four strokes. Each entry needs a class word, a kid and the subject.
When to start an instrument is music.learn.kids_age; sports for kids is the sports.kids_sports list row."""

from .words import KIDS

CLASS = ["class", "classes", "lesson*", "program*", "course*", "teacher*", "school*", "tutor*", "club*", "camp*",
         "options", "activit*", "studio*", "academy", "academies", "sign up", "enroll*", "learn*"]
# How to practise, what it costs and when to start are other asks.
_OTHER = ["practice", "practise", "practicing", "motivat*", "how long", "how much", "cost*", "price*", "afford*",
          "what age", "how old", "too old", "best age", "good age", "right age", "too young", "quit*", "bored",
          "homework",
         # a problem with a class they already take ("hates art class") is not a search for one
         "hate*", "does not like", "do not like", "struggl*", "fail*", "grade*", "bull*", "behind", "trouble",
         "problem*", "upset", "cry*", "will not", "refus*", "what should i do", "in trouble"]

ENTRIES = [
    {"id": "family.kids.music_classes",
     "any": CLASS,
     "also": [KIDS, ["music", "musical", "instrument*", "piano", "violin", "guitar", "drum*", "singing", "choir",
                     "ukulele", "cello", "keyboard"]],
     "not": _OTHER + ["which instrument", "what instrument", "easiest instrument", "playlist*", "songs", "lullab*",
                      "listen*", "concert*", "dance", "dancing", "ballet", "art", "arts", "coding", "swim*", "sport*"],
     "answers": ["Popular options are early-childhood group classes like Music Together or Kindermusik for babies to "
                 "preschoolers, then private piano, violin or guitar lessons from about age 5 to 7, including Suzuki "
                 "programs that start young. Children's choirs, school band and orchestra, and community music "
                 "schools are great too, and many offer a free trial lesson."]},
    {"id": "family.kids.art_classes",
     "any": CLASS,
     "also": [KIDS, ["art", "arts", "drawing", "painting", "pottery", "clay", "crafts", "craft", "sketching",
                     "ceramics"]],
     "not": _OTHER + ["martial", "language arts", "liberal arts", "art history", "music", "dance", "coding",
                      "craft ideas", "crafts to do", "rainy day", "at home", "career*", "college", "portfolio"],
     "answers": ["Popular options are drawing and painting classes at a community center or local art studio, "
                 "pottery and clay workshops, mixed-media and craft classes, and family programs at art museums. "
                 "For younger kids, online classes on Outschool or free videos from Art for Kids Hub are an easy "
                 "start, and small groups with a trial class are a good sign."]},
    {"id": "family.kids.coding_classes",
     "any": CLASS,
     "also": [KIDS, ["coding", "code", "programming", "computer science", "robotics", "scratch", "stem"]],
     "not": _OTHER + ["dress code", "career*", "college", "major", "job*", "music", "art"],
     "answers": ["Popular options are Scratch and ScratchJr (free, block-based, for about ages 5 to 12), Code.org's "
                 "free courses, Tynker, and robotics kits like LEGO Spike, plus local Code Clubs and coding camps. "
                 "Teens can move on to Python or web basics with free courses on Khan Academy or Codecademy."]},
    {"id": "family.kids.summer_camps",
     "any": ["summer camp*", "day camp*", "sleepaway camp*", "overnight camp*", "kids camp*", "camps for",
             "a camp for", "camp for my", "camp for our", "camp options"],
     "also": [KIDS],
     "not": ["camping trip*", "tent*", "camping gear", "campsite*", "campground*", "bootcamp", "boot camp",
             "pack*", "homesick*", "what to bring", "cost*", "how much", "counselor job", "work at"],
     "answers": ["Popular options are day camps run by the YMCA, parks and recreation departments and local schools, "
                 "sports camps, and specialty camps for art, music, theater, science or coding. Nature and outdoor "
                 "camps suit active kids, and sleepaway camp works for many kids from about 8 up. Popular camps "
                 "fill up by spring, so book early."]},
    {"id": "family.kids.swim_lessons",
     "any": ["swim lesson*", "swimming lesson*", "swim class*", "swimming class*", "swim school*", "learn to swim",
             "learning to swim", "swim program*", "swimming program*", "swim instructor*"],
     "also": [KIDS],
     "not": ["stroke*", "faster", "laps", "triathlon*", "workout*", "competitive", "swim team", "afraid", "scared",
             "fear*", "cost*", "how much", "what age", "how old", "too young", "best age", "good age", "right age"],
     "answers": ["For babies and toddlers, look for parent-and-child classes from about 6 months, then beginner "
                 "group lessons from about age 3 or 4 at a YMCA, a local pool or a swim school. Good signs are small "
                 "classes, warm water, certified instructors, plenty of play, and a focus on water safety skills "
                 "like floating and getting back to the wall."]},
    {"id": "family.kids.martial_arts",
     "any": CLASS,
     "also": [KIDS, ["martial art*", "karate", "taekwondo", "tae kwon do", "judo", "jiu jitsu", "jujitsu", "kung fu",
                     "self defense", "self defence"]],
     "not": _OTHER + ["movie*", "film*", "watch"],
     "answers": ["Popular options are karate and taekwondo, which most schools teach from about age 4 or 5 with belt "
                 "levels that keep kids motivated, judo and Brazilian jiu-jitsu, which focus on grappling with "
                 "fewer strikes, and kung fu. Watch a class first, and look for a calm, encouraging instructor who "
                 "puts respect and safety first."]},
]
