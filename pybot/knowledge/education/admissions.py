"""College admissions decisions and strategy: what colleges look for, how many to apply to, whether
activities matter, what a good SAT or ACT score is, sending scores to test-optional colleges, early
decision, "why this college" essays, interviews, being waitlisted, deferred or rejected, transferring,
and whether grad school is worth it. The application timeline, the main essay, GPA, scholarships and
recommendation letters are in college.py and class_life.py."""

from .words import HOWTO, MY_KID

COLLEGE = ["college", "colleges", "university", "universities", "dream school", "top choice", "first choice",
           "admission", "admissions", "early decision", "early action", "ivy league", "uni"]
_JOBS = ["job", "jobs", "employer", "employers", "my boss", "interviewer at work", "company", "position",
         "internship"]


def _score(turn, ctx):
    act, sat = turn.has("act"), turn.has("sat")
    if turn.has("psat") and not sat:
        return ("PSAT scores run from 320 to 1520 and the average junior scores a little under 1000, so 1200 is well "
                "above average, and about 1400 or higher can reach National Merit range, depending on your state. "
                "Your score report also predicts the SAT range you're on track for.")
    if act and not sat:
        return ("The average ACT composite is about 19 or 20 out of 36, so 24 puts you around the top quarter and "
                "30 or higher in roughly the top 7%, competitive for selective colleges. A good score really "
                "depends on your list: look up each college's middle-50% range and aim for its upper half.")
    return ("The average SAT score is a little over 1000 out of 1600, so about 1200 puts you around the top "
            "quarter and 1400 or higher in roughly the top 7%, competitive for selective colleges. A good score "
            "really depends on your list: look up each college's middle-50% range and aim for its upper half.")


_REJECTED_ME = ("That really stings, and it's okay to be upset for a while. Rejections from selective colleges say "
                "more about how many applicants they turn away, often 90% or more, than about you, and students do "
                "well wherever they go. Focus on the colleges that said yes, visit if you can, and remember that "
                "transferring later is an option too.")
_REJECTED_KID = ("Let them be upset first: listen more than you fix, and tell them you're proud of the work they put "
                 "in. Selective colleges turn away most applicants, often 90% or more, so it isn't a verdict on your "
                 "child. When they're ready, look closely together at the colleges that said yes, ideally with a "
                 "visit.")


def _rejected(turn, ctx):
    return _REJECTED_KID if any(turn.has(w) for w in MY_KID) else _REJECTED_ME


ENTRIES = [
    {"id": "education.admissions.what_they_want",
     "any": ["colleges look for", "college look for", "universities look for", "admissions officers look for",
             "admissions look for", "colleges want to see", "colleges care about", "colleges care most about",
             "admissions officers want", "stand out to colleges", "impress colleges", "colleges value",
             "most important part of a college application", "most important part of my college application",
             "matters most in college admissions", "matters most for college admissions",
             "what matters most for college", "colleges look at", "universities look at", "colleges consider"],
     "not": _JOBS,
     "answers": ["Grades in challenging classes matter most: your GPA and whether you took honors, AP or IB "
                 "courses when you could. After that come test scores where required, your essays, teacher and "
                 "counselor recommendations, and activities that show depth and leadership, like years in one club "
                 "or a part-time job. Selective colleges also look for what makes you distinct, so one clear story "
                 "beats a long list."],
     "ask": "Which colleges are you thinking about?"},
    {"id": "education.admissions.gpa_matters",
     "any": ["gpa", "gpas", "grade point average", "grades", "my grades", "transcript"],
     "also": [["admission", "admissions", "colleges", "universities", "get into", "getting into", "into college",
               "into university", "into a good", "apply", "applying", "application", "applications",
               "admissions officers"],
              ["important", "importance", "matter", "matters", "count", "counts", "how much", "weigh", "weighted as",
               "care about", "care", "look at"]],
     "not": ["improve", "raise", "boost", "calculate", "calculating", "weighted gpa", "unweighted", "matters most",
             "matter most", "most important", "what do colleges", "what matters"],
     "answers": ["Grades matter more than anything else in most college admissions, along with how hard your "
                 "classes were, since four years of work predict how you'll do in college better than one test day. "
                 "An upward trend helps, and at test-optional colleges grades count even more. A 3.5 or higher is "
                 "strong for many state universities, and the most selective expect about 3.9 with honors or AP "
                 "classes."],
     "ask": ""},
    {"id": "education.admissions.how_many",
     "any": ["how many colleges", "how many universities", "how many schools should i apply",
             "how many schools to apply", "number of colleges", "how many college applications",
             "how many applications"],
     "also": [["apply", "applying", "application", "applications", "applied"]],
     "not": _JOBS,
     "answers": ["Most counselors suggest 6 to 10 colleges: two or three safeties where your grades and scores are "
                 "above the typical admit, three or four targets where you sit in the middle range, and two or three "
                 "reaches. Applying to more than about 12 rarely helps, and each application costs about $50 to $90 "
                 "unless you get a fee waiver."],
     "ask": "Do you have a few colleges in mind yet?"},
    {"id": "education.admissions.activities_matter",
     "any": ["extracurricular*", "activities", "clubs", "volunteer hours", "volunteering", "community service"],
     "also": [COLLEGE + ["application", "applications", "apply", "applying"],
              ["important", "matter", "matters", "count", "counts", "help", "helps", "how many", "look good",
               "need", "worth", "care about", "care", "enough", "impress"]],
     "not": _JOBS + ["what are some", "ideas", "suggest", "good extracurricular*", "best extracurricular*"],
     "answers": ["Yes, especially at selective colleges, but depth beats a long list: two or three activities you "
                 "stuck with for years, with growing responsibility or real results, impress more than ten clubs "
                 "joined once. A part-time job, caring for siblings or a project of your own counts too, so list "
                 "what you actually spend your time on."],
     "ask": "What activities are you involved in now?"},
    {"id": "education.admissions.good_score",
     "any": ["good sat score", "good act score", "average sat score", "average act score", "sat score", "act score",
             "sat scores", "act scores", "score on the sat", "score on the act", "good score on the sat",
             "good score on the act", "psat score", "psat scores"],
     "also": [["good", "average", "competitive", "decent", "high", "need", "aim for", "target", "out of",
               "percentile", "enough", "what is a", "is it good", "considered", "low"]],
     "not": ["improve", "raise", "boost", "increase", "bring up", "get a higher", "study", "studying", "prep",
             "prepare", "preparing", "practice", "test optional", "submit", "send"],
     "answers": [_score],
     "ask": ""},
    {"id": "education.admissions.test_optional",
     "any": ["test optional", "test optional schools", "test optional colleges", "submit my scores",
             "send my scores", "submit my sat", "send my sat", "submit my act", "send my act", "report my scores",
             "submit test scores", "send test scores", "submit scores", "send scores"],
     "also": [["should i", "worth", "or not", "whether", "do i", "good idea", "is it better", "if"]],
     "answers": ["Send your scores if they're at or above the college's middle-50% range for admitted students, "
                 "since they add a strength; if they're below it, leave them off and let your grades, courses and "
                 "essays speak. Test-optional colleges say they don't penalize you for skipping, but check whether "
                 "they want scores for merit scholarships."],
     "ask": "Do you know your colleges' score ranges?"},
    {"id": "education.admissions.early_decision",
     "any": ["early decision", "apply early", "applying early", "ed or ea", "ed vs ea"],
     "also": [["should i", "worth it", "good idea", "is it better", "pros and cons", "smart", "risky", "risk",
               "does it help", "help my chances", "increase my chances", "chances"]],
     "not": ["what is early decision", "what does early decision", "difference", "versus", "vs", "compared"],
     "answers": ["Apply early decision only if one college is your clear first choice and your family can afford "
                 "it without comparing aid offers, since ED is binding: if you're admitted, you go. ED admit rates "
                 "are often higher, but early action gets you an early answer without the commitment, and regular "
                 "decision keeps every option open."],
     "ask": "Is there one college you'd pick over all the others?"},
    {"id": "education.admissions.why_us_essay",
     "any": ["why this college", "why this school essay", "why us essay", "why us essays", "why us prompt",
             "why do you want to attend", "why i want to attend", "supplemental essay*", "supplement essay*",
             "supplemental question*", "why our college", "why our school"],
     "also": [HOWTO + ["write", "writing", "start", "answer", "approach", "good", "what to", "about", "essay"]],
     "answers": ["For a 'why this college' essay, name things only that college has: two or three specific courses, "
                 "professors, programs, clubs or traditions, and tie each one to your own interests and plans. Skip "
                 "the rankings, weather and prestige; if you could swap in another school's name and the essay "
                 "still works, it's too generic."],
     "ask": "Which college is the essay for?"},
    {"id": "education.admissions.interview",
     "any": ["college interview*", "admissions interview*", "admission interview*", "alumni interview*",
             "university interview*", "interview for college", "interview for a college", "interview with an alum",
             "interview with an alumni", "scholarship interview*", "interview for a scholarship"],
     "answers": ["Most college interviews are relaxed chats with an alum or admissions officer, so be ready to talk "
                 "about why the college fits you, a few activities you care about and what you might study, with "
                 "real examples. Prepare two or three questions about classes or student life, dress business "
                 "casual, and send a short thank-you email afterward."],
     "ask": "Is it with an alum or the admissions office?"},
    {"id": "education.admissions.waitlisted",
     "any": ["waitlist*", "wait list*", "wait listed", "waitlisted"],
     "also": [COLLEGE + ["school", "accepted", "application", "applied", "letter of continued interest"]],
     "not": ["restaurant", "transplant", "doctor", "surgery", "apartment", "daycare", "preschool", "puppy",
             "breeder", "concert", "tickets", "class registration", "course registration"],
     "answers": ["Accept your spot on the waitlist if you'd still go, then send the admissions office a short "
                 "letter of continued interest with any new grades or achievements, saying you'd enroll if admitted, "
                 "if that's true. Meanwhile, put a deposit down at a college you like by May 1, since waitlist offers "
                 "can come late or not at all."],
     "ask": "Do you have another college you're excited about?"},
    {"id": "education.admissions.deferred",
     "any": ["deferred", "deferral", "got deferred", "been deferred"],
     "also": [COLLEGE + ["application", "applied"]],
     "not": ["defer my loans", "deferred payment", "deferment", "tax", "taxes", "pension", "compensation", "loan",
             "loans", "gap year", "defer enrollment", "defer my enrollment", "defer admission"],
     "answers": ["Being deferred means the college will review you again with the regular applicants, so you're "
                 "still in the running. Send a short update letter with new grades, awards or activities and say "
                 "it's still your top choice, keep your senior grades strong, and finish your other applications on "
                 "time."],
     "ask": ""},
    {"id": "education.admissions.rejected",
     "any": ["rejected", "rejection", "rejections", "did not get in", "did not get into", "denied", "turned down",
             "not accepted", "was not accepted"],
     "also": [COLLEGE + ["school i wanted"]],
     "not": _JOBS + ["loan", "credit card", "date", "visa", "insurance", "claim", "publisher", "manuscript"],
     "answers": [_rejected],
     "ask": "Which colleges have said yes so far?"},
    {"id": "education.admissions.transfer",
     "any": ["transfer to another college", "transfer colleges", "transferring colleges", "transfer to a different college",
             "transfer to another school", "transfer schools", "transfer universities", "transferring universities",
             "transfer to a university", "transfer to another university", "transfer to a four year",
             "transfer to a 4 year", "transfer my credits", "credits transfer", "transfer credits",
             "transferring schools", "transfer student"],
     "also": [["how", "start", "steps", "process", "tips", "advice", "can i", "should i", "requirements",
               "credits", "deadline", "deadlines", "what do i need", "want to", "thinking about", "planning"]],
     "not": ["high school", "middle school", "elementary", "my son", "my daughter", "my child", "money", "bank",
             "funds", "wire"],
     "answers": ["Check the new college's transfer requirements and deadlines, often March to May for fall entry, and "
                 "ask which of your credits will count before you apply. Keep your college GPA up, since it matters "
                 "most for transfer admission, and look for transfer agreements: many states guarantee community "
                 "college students a place at a state university."],
     "ask": "Are you at a community college or a four-year school now?"},
    {"id": "education.admissions.grad_school",
     "any": ["grad school", "graduate school", "master's degree", "masters degree", "a master's", "a masters",
             "my master's", "phd", "doctorate", "graduate degree", "postgraduate", "postgrad"],
     "also": [["worth it", "worth", "should i", "good idea", "pros and cons", "go back", "is it", "do i need",
               "need a", "right for me", "pay off", "makes sense"]],
     "not": ["application", "apply", "applying", "personal statement", "gre", "letters", "funding", "afford"],
     "answers": ["It pays off most when the job you want requires it, like counseling, social work, nurse "
                 "practitioner, school leadership or research, or when an employer helps pay. On average, people "
                 "with a master's earn about 15 to 20% more than those with only a bachelor's, but programs can cost "
                 "$30,000 to $100,000 or more, so check salaries in your field and talk to people doing the job "
                 "first."],
     "ask": "What field are you thinking about?"},
]
