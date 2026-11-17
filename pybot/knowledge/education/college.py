"""College: applying, the application essay, scholarships and the FAFSA, choosing and visiting
colleges, dorm packing, a gap year, community college, choosing a major, the first year and AP
classes. Definitions (Common App, early decision, Pell Grant...) live in the glossary."""

from .openers import verdict
from .words import HOWTO

_ASK = HOWTO + ["start", "steps", "process", "what do i need", "when", "where", "need to know", "prepare",
                "preparing", "get ready", "first", "what to"]

_GPA_CALC = ("To work out an unweighted GPA, turn each final grade into points, A = 4, B = 3, C = 2, D = 1 and "
             "F = 0, multiply each by the class's credits, add them up and divide by the total credits. A weighted "
             "GPA adds a point for AP or IB classes, and often half a point for honors, so an A there counts as 5.")
_GPA_GOOD = ("A 3.0 (a B average) is about the US average and meets most colleges' minimums, 3.5 or higher is "
             "strong for many state universities, and the most selective colleges expect around 3.9 or more, usually "
             "with hard classes. Colleges also look at how challenging your courses were and whether your grades "
             "are trending up.")


def _gpa(turn, ctx):
    if any(turn.has(w) for w in ("calculate", "calculated", "calculating", "work out", "figure out", "computed",
                                 "weighted", "unweighted", "how does gpa work", "how gpa works")):
        return _GPA_CALC
    return _GPA_GOOD


_MAJOR_CHOOSE = ("Start with what you enjoy and do well in, then look at what jobs each major leads to and what they "
                 "pay; the free Occupational Outlook Handbook covers hundreds of careers. Take intro classes in two "
                 "or three options in your first year, talk to professors and older students, and remember most "
                 "colleges let you wait until the end of sophomore year to declare.")
_MAJOR_CHANGE = verdict("Yes, and it's very common: ", "Not usually: ", "It's very common: ",
                        "about a third of students change majors at least once. Switching in your first two years "
                        "usually costs little time, since general-education classes count toward most majors, but a "
                        "late switch can add a semester or more. Meet an academic advisor to see which credits carry "
                        "over and map out a plan before you switch.")
_MAJOR_UNDECIDED = verdict("Yes, completely: ", "Not at all: ", "That's completely normal: ",
                           "lots of students start undecided, and most colleges don't ask you to declare until the end "
                           "of sophomore year. Use your general-education classes to try different subjects, talk to "
                           "professors and the career center, and pick classes that count toward a few majors you're "
                           "considering, so you stay on track to graduate on time.")


def _major(turn, ctx):
    if turn.has_any(("change my major", "changing my major", "switch my major", "switching my major", "change majors",
                     "switch majors", "changing majors", "switching majors", "change your major",
                     "switch your major")):
        return _MAJOR_CHANGE(turn, ctx)
    if turn.has_any(("undecided", "undeclared", "without a major")):
        return _MAJOR_UNDECIDED(turn, ctx)
    return _MAJOR_CHOOSE


ENTRIES = [
    {"id": "education.college.gpa",
     "any": ["gpa", "gpas", "grade point average"],
     "also": [["good", "need", "average", "competitive", "how high", "calculate", "calculated", "calculating",
               "work out", "figure out", "weighted", "unweighted", "for college", "colleges", "universities",
               "high enough", "low", "enough", "required", "minimum", "scale", "how does", "count"]],
     "not": ["improve my gpa", "raise my gpa", "my gpa up", "boost my gpa", "what is gpa", "what is a gpa",
             "what does gpa", "what is my gpa"],
     "answers": [_gpa]},
    {"id": "education.college.apply",
     "any": ["apply to college", "apply to colleges", "applying to college", "applying to colleges",
             "college application", "college applications", "apply for college", "applying for college",
             "college admission", "college admissions", "get into college", "get into a good college",
             "get into university", "get into a good university", "apply to university", "apply to universities",
             "applying to university", "applying to universities", "university application",
             "university applications"],
     "also": [_ASK + ["chances", "stand out", "improve"]],
     "not": ["essay", "essays", "personal statement", "scholarship*", "fafsa", "financial aid", "recommendation",
             "my son", "my daughter", "my child"],
     "answers": ["Start in junior year: build a list of six to ten colleges mixing reach, target and safety schools, "
                 "take the SAT or ACT if your colleges want it, and ask two teachers for recommendation letters "
                 "before summer. Draft your Common App essay (650 words max) over the summer, then submit in the "
                 "fall; early deadlines are around November 1 and regular ones around January 1."]},
    {"id": "education.college.essay",
     "any": ["college essay", "college essays", "application essay", "application essays", "admissions essay",
             "admission essay", "personal statement", "common app essay", "college application essay",
             "essay for college", "essay for my college", "essays for college"],
     "also": [HOWTO + ["write", "writing", "start", "good", "topic", "topics", "stand out", "about", "great",
                       "strong", "begin", "brainstorm"]],
     "answers": ["Tell one specific story only you could tell, a moment, a challenge or even a small everyday "
                 "detail, and show what it reveals about how you think and what you value instead of listing "
                 "achievements. Open with a vivid scene, write in your own voice, stay under the 650-word Common App "
                 "limit, and have a teacher or counselor read your draft."]},
    {"id": "education.college.scholarships",
     "any": ["scholarship", "scholarships", "grants for college", "college grants", "financial aid",
             "pay for college", "paying for college", "afford college", "money for college", "pay for university",
             "paying for university", "afford university", "college tuition", "cost of college", "college costs",
             "college fund", "paying for school"],
     "also": [_ASK + ["find", "finding", "get", "getting", "apply", "applying", "search", "win", "look", "looking",
                      "afford", "help", "options", "ways"]],
     "not": ["athletic scholarship*", "sports scholarship*", "football scholarship*", "basketball scholarship*",
             "soccer scholarship*", "what is a scholarship", "save for", "saving for", "529"],
     "answers": ["Start with the FAFSA, which unlocks federal grants and most college aid, and ask each college's "
                 "financial aid office about merit scholarships. Then search free databases like Fastweb, "
                 "Scholarships.com, Bold.org and the College Board's BigFuture, and don't skip small local awards "
                 "from community groups, employers and your school counselor, since they get far fewer "
                 "applicants. What year of school are you in?"]},
    {"id": "education.college.fafsa",
     "any": ["fafsa"],
     "also": [["fill out", "filling out", "fill in", "complete", "completing", "how do i", "how to", "apply",
               "deadline", "when", "submit", "need", "documents", "help", "steps", "start", "file", "filing"]],
     "not": ["what is the fafsa", "what is fafsa", "what is a fafsa", "what does fafsa"],
     "answers": ["Create a StudentAid.gov account (a parent needs one too if you're a dependent), then fill out the "
                 "form at fafsa.gov using your family's tax information from two years back. List every college "
                 "you're considering, submit as soon as it opens in the fall, and watch for your FAFSA Submission "
                 "Summary and each college's aid offer."]},
    {"id": "education.college.choose",
     "any": ["choose a college", "choosing a college", "pick a college", "picking a college", "choose a university",
             "choosing a university", "pick a university", "picking a university", "which college", "which colleges",
             "which university", "right college", "right university", "decide between colleges",
             "deciding between colleges", "college to go to", "college should i", "university should i",
             "college list", "choose between colleges", "deciding on a college", "decide on a college",
             "between two colleges", "between two universities", "between two schools", "between colleges",
             "between universities", "two colleges", "two universities", "college offers", "college acceptances",
             "accepted to two", "accepted into two", "into two colleges", "college decision"],
     "not": ["major", "my son", "my daughter", "my child"],
     "answers": ["Compare what matters day to day: strong programs in what you might study, the total cost after aid "
                 "(each school's net price calculator shows it), size and location, and graduation rates. Visit if "
                 "you can, sit in on a class and talk to current students, since how a campus feels matters more "
                 "than rankings. Which colleges are on your list so far?"]},
    {"id": "education.college.visit",
     "any": ["college visit", "college visits", "campus visit", "campus visits", "campus tour", "campus tours",
             "college tour", "college tours", "visit a college", "visiting colleges", "visiting a college",
             "tour a college", "touring colleges", "visit colleges", "university visit", "visiting universities"],
     "also": [HOWTO + ["ask", "questions", "look for", "expect", "prepare", "bring", "what to", "make the most"]],
     "answers": ["Book the official tour and info session, then explore on your own: eat in the dining hall, sit in "
                 "on a class, see a dorm and the library, and ask students what they'd change. Ask about class sizes, "
                 "access to professors, internships and what students do on weekends, and take notes and photos, "
                 "since schools blur together after a few visits."]},
    {"id": "education.college.dorm",
     "any": ["dorm", "dorms", "dorm room", "dorm rooms", "residence hall", "college packing", "pack for college",
             "packing for college", "bring to college", "need for college", "college essentials", "dorm essentials",
             "move in day", "college checklist", "college packing list", "take to college", "bring to my dorm",
             "pack for university", "packing for university", "bring to university"],
     "also": [HOWTO + ["bring", "pack", "packing", "need", "essentials", "must have*", "list", "buy", "decorate",
                       "decorating", "should"]],
     "not": ["roommate problem*", "roommate issue*", "conflict"],
     "answers": ["Dorm essentials are twin XL sheets (most dorm beds are longer than standard twins), a mattress "
                 "topper, a shower caddy and flip-flops for shared bathrooms, a surge-protected power strip, a desk "
                 "lamp, hangers, a laundry bag and detergent, a first-aid kit and a water bottle. Check your dorm's "
                 "banned list, often candles and space heaters, and agree on big items like a mini fridge with your "
                 "roommate. When do you move in?"]},
    {"id": "education.college.gap_year",
     "any": ["gap year", "gap years", "year off before college", "year off before university", "take a year off",
             "taking a year off", "break before college", "defer college", "defer my admission", "deferring college"],
     "also": [["good idea", "worth", "should i", "pros", "cons", "benefits", "bad idea", "thinking about",
               "considering", "advice", "how", "what can i do", "what to do", "ideas", "plan"]],
     "not": ["what is a gap year", "work", "job", "career break", "sabbatical"],
     "answers": ["It can be, if you go in with a plan: working to save money, an internship, volunteering or travel "
                 "can build maturity and focus, and many students come back more motivated. Apply to college first "
                 "and ask to defer your admission so your place is waiting, and set clear goals for the year so it "
                 "doesn't drift. What would you like to do with the year?"]},
    {"id": "education.college.community_college",
     "any": ["community college", "community colleges", "junior college", "two year college", "2 year college"],
     "also": [["benefit*", "pros", "cons", "advantage*", "disadvantage*", "worth", "good idea", "good option",
               "should i", "why", "transfer", "transferring", "cheaper", "save money", "considering",
               "thinking about", "thinking of", "is it"]],
     "not": ["what is a community college", "what is community college"],
     "answers": ["The big benefits are cost, often about a third of a public university's tuition, small classes, "
                 "flexible schedules for working students, and an easy path to a bachelor's through transfer "
                 "agreements with state universities. Many students do their first two years there and transfer as "
                 "juniors; check that your credits will transfer before you enroll."]},
    {"id": "education.college.major",
     "any": ["choose a major", "choosing a major", "pick a major", "picking a major", "decide on a major",
             "deciding on a major", "what should i major in", "what to major in", "which major", "undecided",
             "change my major", "changing my major", "declare a major", "my major", "college major",
             "what should i study in college", "what to study in college", "what should i study at university",
             "switch my major", "switching my major", "change majors", "switch majors", "changing majors",
             "switching majors", "undeclared", "without a major", "change your major", "switch your major"],
     "not": ["my son", "my daughter", "minor in", "what is a major"],
     "answers": [_major],
     "ask": "Which subjects do you enjoy most right now?"},
    {"id": "education.college.first_year",
     "any": ["freshman year", "first year of college", "first year at college", "first year of university",
             "first year at university", "start college", "starting college", "going to college",
             "going off to college", "college life", "new to college", "first semester", "college freshman",
             "freshman in college", "starting university", "start university", "going to university"],
     "also": [["tips", "advice", "prepare", "preparing", "expect", "succeed", "survive", "ready", "how",
               "what should", "should i know", "nervous", "scared", "make friends"]],
     "not": ["pack", "packing", "bring", "dorm", "essentials", "my son", "my daughter", "my child", "apply",
             "applying", "afford", "pay for", "major"],
     "answers": ["Go to every class, sit near the front and visit each professor's office hours once early on, even "
                 "with a simple question. Put every deadline from your syllabi into one planner, join one or two "
                 "clubs to meet people, and find the tutoring and writing centers before you need them. Protect your "
                 "sleep; it's the first thing to go."]},
    {"id": "education.college.ap_classes",
     "any": ["ap class", "ap classes", "ap course", "ap courses", "advanced placement", "ap exam", "ap exams",
             "honors classes", "honors class", "honors courses"],
     "also": [["worth", "should i", "take", "taking", "how many", "benefit*", "good idea", "too many", "pros",
               "cons", "help", "matter", "colleges"]],
     "not": ["what is an ap", "what are ap", "what is ap", "difference", "vs", "versus", "or ib", "and ib"],
     "answers": ["AP classes are worth it in subjects you're strong in or plan to study: a score of 3 or higher on the "
                 "May exam earns college credit at many schools, and colleges like to see challenging courses. Don't "
                 "overload, though; two or three APs you do well in beat five that wreck your grades and sleep."]},
]
