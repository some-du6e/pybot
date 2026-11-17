"""Work: doing well in your job. Improving your job performance in general, and feeling stuck
in a job or career.

"What are the key factors that affect job performance?" is the examples row
work.performance_factors, so factor asks stay out; performance reviews are in pay.py."""

from ._people import FAMILY, SCHOOL, SPORT, WORK
from .soft_skills import HELP

ENTRIES = [
    {"id": "work.performance.improve",
     "any": ["job performance", "performance at work", "work performance", "my performance", "perform better",
             "do better at work", "do better at my job", "better at my job", "succeed at work", "succeed at my job",
             "successful at work", "successful at my job", "excel at work", "excel at my job", "stand out at work",
             "do well at work", "do well at my job", "do well in my job", "good at my job", "better employee",
             "more valuable employee", "impress my boss", "impress my manager"],
     "also": [HELP],
     "not": FAMILY + SCHOOL + SPORT + ["factor*", "affect*", "influence*", "review", "appraisal", "kpi*", "metric*",
                                       "athlet*", "car", "computer", "laptop", "phone", "engine", "game", "sleep",
                                       "diet", "promotion", "raise"],
     "weight": 0.05,
     "answers": ["Start by getting clear on what 'great' looks like: ask your manager which two or three results matter "
                 "most and how they'll be judged. Then protect time for that work, ask for feedback every few weeks "
                 "instead of waiting for reviews, and keep a list of wins with numbers; most gains come from working "
                 "on the right things. What's your role?"]},
    {"id": "work.performance.stuck",
     "any": ["stuck in my career", "stuck in my job", "stuck at work", "career is stuck", "career feels stuck",
             "stuck in a rut", "in a rut", "dead end job", "dead end career", "going nowhere", "plateaued",
             "plateau in my career", "stagnat*", "not growing", "no room to grow", "no growth", "career has stalled",
             "feel stuck", "feeling stuck", "not going anywhere"],
     "also": [WORK],
     "not": FAMILY + SCHOOL + ["schedule", "hours", "typical", "weight", "fitness", "gym", "relationship",
                               "car", "traffic", "snow", "mud"],
     "weight": 0.05,
     "answers": ["Start by naming what's missing: more money, new challenges, a better manager or a different field. "
                 "Then ask your manager about a stretch project or a path to the next role, learn one in-demand skill "
                 "with a short course, and have coffee chats with people in jobs you'd like; if nothing can change "
                 "where you are, that's your signal to start looking. What feels most stuck right now?"]},
    {"id": "work.performance.quality",
     "any": ["quality of my work", "work quality", "quality work", "higher quality work", "better quality work",
             "do better work", "improve my work", "produce better work", "standard of my work", "more thorough"],
     "also": [HELP],
     "not": FAMILY + SCHOOL + SPORT + ["artwork", "homework", "workout*", "essay*"],
     "weight": 0.05,
     "answers": ["Find out what 'good' looks like: ask your manager for an example of great work and the standard they "
                 "expect, then build a habit of checking your work before you send it, ideally after a short break. "
                 "Ask a skilled colleague to review one piece and give feedback, and pick one skill to sharpen each "
                 "month. What kind of work do you do?"]},
    {"id": "work.performance.satisfaction",
     "any": ["job satisfaction", "satisfied at work", "satisfied with my job", "satisfied at my job", "happier at work",
             "happier at my job", "happier in my job", "enjoy my job more", "enjoy work more", "enjoy my work more",
             "like my job more", "not happy at my job", "not happy at work", "not happy with my job", "unhappy at work",
             "unhappy at my job", "unhappy with my job", "unhappy in my job", "do not like my job", "dislike my job",
             "do not enjoy my job", "fulfilled at work", "more fulfilling", "find meaning in my work",
             "meaningful work", "more meaning", "love my job again", "feel more satisfied"],
     "not": FAMILY + SCHOOL + ["should i quit", "quit my job", "quitting", "resign*", "two weeks notice", "new job offer",
                               "career change", "change careers"],
     "weight": 0.1,
     "answers": ["Start by pinning down what's missing, since satisfaction usually comes from a few things: work that uses "
                 "your strengths, a decent manager, fair pay and people you like. Ask for a project that stretches you, "
                 "shape your role toward tasks you enjoy and build a friendship or two at work; if pay or your manager "
                 "is the real issue, raise it directly. What do you like least about it right now?"]},
    {"id": "work.performance.training",
     "any": ["training opportunit*", "development opportunit*", "learning opportunit*", "pay for training",
             "pay for a course", "pay for courses", "pay for my training", "pay for a certification", "company pay for",
             "employer pay for", "training budget", "learning budget", "education budget", "tuition reimbursement",
             "ask for training", "get training", "more training", "request training", "send me to a course",
             "send me on a course", "ask my employer to pay"],
     "also": [WORK + ["training", "course", "courses", "certification"]],
     "not": FAMILY + SCHOOL + SPORT + ["dog", "puppy", "potty", "sleep training", "marathon", "gym"],
     "weight": 0.1,
     "answers": ["Ask your manager in a one-on-one, framed around the team's needs: name the course or certification, its "
                 "cost and time, and how it helps your current work ('This Excel course would halve our monthly report "
                 "time'). Check with HR for a training budget or tuition reimbursement first, and offer to share what "
                 "you learn with the team. What skill do you want training in?"]},
]
