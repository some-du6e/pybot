"""Parents helping children learn at home (task #202): making learning fun (toddlers and school-age
kids), helping with reading and with math, and getting kids excited about science. Learning to read
for the first time, reading struggles and summer learning are in parents.py and student_skills.py;
homework is in homework.py."""

from .words import MY_KID
from ..family.words import KIDS

_PARENT = MY_KID + ["parent", "parents", "mom", "dad", "mother", "father", "at home", "my kids", "our kids"]
_LITTLE = ("toddler", "toddlers", "preschooler", "preschoolers", "2 year old", "3 year old", "4 year old",
           "two year old", "three year old", "four year old", "little one", "little ones", "baby", "babies")

_FUN_LITTLE = ("Learn through play: sort toys by color and size, count stairs, snacks and cars, sing alphabet and "
               "counting songs, and read picture books together every day. Name everything you see on walks, do "
               "simple crafts and puzzles, and let them help in the kitchen, which builds new words and early "
               "math.")
_FUN_KIDS = ("Turn everyday life into learning: cook together to practice fractions, play board and card games like "
             "Monopoly, Scrabble or Uno, try kitchen science experiments, and visit libraries, museums and nature "
             "trails. Let their interests lead, like dinosaurs, space or Minecraft, and use apps like Khan Academy "
             "Kids or Prodigy for a little screen-time practice.")


def _fun(turn, ctx):
    return _FUN_LITTLE if turn.has_any(_LITTLE) else _FUN_KIDS


ENTRIES = [
    {"id": "education.home.learning_fun",
     "any": ["make learning fun", "making learning fun", "learning fun", "fun ways to learn", "learn through play",
             "learning through play", "learning at home", "learn at home", "educational activities",
             "fun learning activities", "learning activities", "fun educational activities", "teach at home",
             "teaching at home", "learning games at home", "educational things to do", "learn while having fun",
             "fun way to learn", "more fun to learn", "love learning", "love of learning", "excited about learning",
             "interested in learning", "keep them learning"],
     "also": [KIDS + ["family"]],
     "not": ["my students", "as a teacher", "i am a teacher", "homeschool*", "summer", "over the break",
             "winter break", "spring break", "language", "spanish", "french", "piano", "guitar", "coding"],
     "answers": [_fun],
     "weight": 0.1,
     "ask": "How old are your kids?"},
    {"id": "education.home.help_reading",
     "any": ["help my child with reading", "help my son with reading", "help my daughter with reading",
             "help my kid with reading", "help my kids with reading", "help with reading", "help him with reading",
             "help her with reading", "help them with reading", "help him read", "help her read", "help them read",
             "improve reading", "improve his reading", "improve her reading", "improve their reading",
             "reading skills", "better reader", "better readers", "read better", "practice reading",
             "reading at home", "support reading", "support his reading", "support her reading", "reading practice",
             "help my child read", "help my son read", "help my daughter read", "help my kid read",
             "reading comprehension"],
     "also": [_PARENT],
     "not": ["my students", "as a teacher", "i am a teacher", "struggl*", "learn to read", "learning to read",
             "read more", "love reading", "love to read", "dyslexi*", "behind in reading", "below grade level"],
     "answers": ["Read together for 15 to 20 minutes every day, taking turns with pages, and let your child pick books "
                 "they enjoy at a comfortable level. Ask questions as you go, like \"What do you think happens "
                 "next?\", help them sound out tricky words rather than just supplying them, and keep books, comics "
                 "and magazines around the house. Library trips and audiobooks keep it fun."],
     "weight": 0.1,
     "ask": "How old is your child?"},
    {"id": "education.home.help_math",
     "any": ["help my child with math", "help my son with math", "help my daughter with math", "help my kid with math",
             "help my kids with math", "help with math", "help him with math", "help her with math",
             "help them with math", "math at home", "practice math", "math practice", "math skills", "better at math",
             "improve math", "improve his math", "improve her math", "improve their math", "good at math",
             "love math", "like math", "math fun", "fun with math", "hates math", "afraid of math"],
     "also": [_PARENT],
     "not": ["my students", "as a teacher", "i am a teacher", "homework", "different from how i learned",
             "new method", "common core", "tutor", "struggl*"],
     "answers": ["Make math part of everyday life: count, measure and compare while cooking or shopping, play card and "
                 "board games like Uno, Yahtzee or Monopoly, and do quick mental-math challenges in the car. Khan "
                 "Academy and Prodigy are free for practice, and asking your child to explain how they solved a "
                 "problem builds more understanding than drills. Stay positive about math yourself, since kids pick "
                 "up our attitudes."],
     "weight": 0.1,
     "ask": "How old is your child?"},
    {"id": "education.home.science",
     "any": ["excited about science", "interested in science", "love science", "into science", "science fun",
             "science at home", "science activities", "science experiments at home", "curious about science",
             "love of science", "passion for science", "interest in science", "like science", "enjoy science",
             "fun science", "science projects at home", "learn about science", "stem activities", "stem at home",
             "interested in stem", "excited about stem"],
     "also": [KIDS],
     "not": ["my students", "as a teacher", "i am a teacher", "science fair", "career", "college", "major"],
     "answers": ["Follow their questions: why the sky is blue or how plants drink can each become a mini-experiment, "
                 "and kitchen science like baking-soda volcanoes, growing crystals, making slime or a lemon battery "
                 "makes it hands-on. Visit science museums, planetariums and nature trails, watch Wild Kratts, SciShow "
                 "Kids or Mystery Science, and get a magnifying glass, a bug kit or a kids' microscope."],
     "weight": 0.1,
     "ask": "How old are your kids?"},
]
