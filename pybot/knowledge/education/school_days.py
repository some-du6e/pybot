"""Days on the school calendar that parents and students ask about: picture day, speaking at career
day, awards ceremonies and school concerts. Holidays and shows are in school_holidays.py; spirit week,
field day, carnivals and the last day are in school_life.py; senior photos are in senior_year.py."""

from .words import HOWTO

ENTRIES = [
    {"id": "education.school.picture_day",
     "any": ["picture day", "school picture*", "school photo*", "class picture*", "class photo day", "photo day",
             "school portrait*", "yearbook photo*", "yearbook picture*", "picture retake*"],
     "also": [HOWTO + ["wear", "wearing", "prepare", "ready", "look good", "hair", "smile", "outfit", "retake",
                       "retakes", "dress"]],
     "not": ["senior", "seniors", "order", "ordering", "price", "cost", "how much"],
     "answers": ["Pick a solid-colored top in a shade that suits them, skipping big logos, busy patterns and green if "
                 "there's a green screen, and get any haircut a week or two before, not the day before. Send a comb, "
                 "practice a relaxed smile in the mirror, and note the retake date in case of a blink or a bad hair "
                 "day."],
     "ask": "What grade is your child in?"},
    {"id": "education.school.career_day",
     "any": ["career day", "career days", "careers day", "career fair at school", "talk to students about my job",
             "talk to the class about my job", "speak to my child's class", "speak to my son's class",
             "speak to my daughter's class", "visit my child's class"],
     "also": [["talk about", "present", "presentation", "speak", "speaking", "say", "bring", "what should i",
               "tips", "ideas", "prepare", "interesting", "fun", "engaging", "how do i"]],
     "not": ["job fair", "hiring", "recruiter", "resume"],
     "answers": ["Keep it to 10 or 15 minutes for kids: say what you do in one simple sentence, show a tool, uniform "
                 "or photos from a real workday, and tell one short story about a problem you solved. Mention which "
                 "school subjects you use, leave plenty of time for questions, and a quick hands-on demo or small "
                 "giveaway makes it stick."],
     "ask": "What do you do for work?"},
    {"id": "education.school.awards_ceremony",
     "any": ["awards ceremony", "award ceremony", "awards night", "awards assembly", "award assembly", "honors night",
             "honors assembly", "honor roll assembly", "senior awards", "awards day", "awards banquet"],
     "also": [["expect", "wear", "what to", "how long", "tips", "should i", "attend", "bring", "happens",
               "etiquette", "gift", "flowers"]],
     "answers": ["School awards ceremonies usually last one to two hours: students are called up by name or category "
                 "to get certificates, medals or scholarships while families clap and take photos. Dress smart "
                 "casual, arrive early for a seat with a view of the stage, silence your phone, and stay to the end, "
                 "since leaving right after your own child's award looks rude."],
     "ask": ""},
    {"id": "education.school.concert",
     "any": ["school concert", "school concerts", "band concert", "choir concert", "orchestra concert",
             "winter concert", "spring concert", "holiday concert", "school performance", "music program",
             "school musical"],
     "also": [["tips", "expect", "wear", "what to", "should i", "parents", "parent", "bring", "etiquette",
               "how long", "record", "recording", "clap", "attend"]],
     "not": ["tickets", "near me", "buy", "audition", "auditions", "try out", "tryout", "nervous about performing"],
     "answers": ["Arrive 15 to 20 minutes early for a good seat, silence your phone, and keep any recording low and "
                 "quiet so you don't block anyone. Clap at the end of each piece, stay for the whole program instead "
                 "of leaving after your child's group, and a small bunch of flowers or a treat afterward makes the "
                 "night."],
     "ask": "What does your child play or sing?"},
]
