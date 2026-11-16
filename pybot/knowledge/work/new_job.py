"""Work: starting a new job (what to expect on the first day, what to wear, making a good start).

The first day of school, daycare or a new gym routine is not a new job, so those contexts are
excluded; the lab entry adds its setting as a second group and outranks the general one."""

FIRST = ["first day", "first week", "first days", "first few days", "first month", "first 90 days",
         "starting a new job", "start a new job", "starting my new job", "start my new job", "new job tomorrow",
         "new job on monday", "new job next week", "first shift", "starting a new position", "new position",
         "start a new position", "starting a new role", "new role", "onboarding", "orientation day", "my new job",
         "a new job", "the new job"]
JOB = ["job", "work", "office", "position", "role", "workplace", "company", "boss", "manager", "coworkers",
       "co workers", "colleagues", "team", "career", "employer", "onboarding", "orientation", "laboratory", "lab",
       "hospital", "restaurant", "store", "shift", "hired", "new hire", "intern", "internship"]
NOT_FIRST = ["school", "class", "classes", "kindergarten", "college", "university", "preschool", "daycare", "camp",
             "semester", "high school", "student", "baby", "puppy", "kitten", "pregnancy", "pregnant", "period",
             "diet", "gym", "workout", "workouts", "trip", "vacation", "cruise", "got a new job", "got the job",
             "landed", "find a new job", "finding a new job", "looking for a new job", "looking for a job",
             "search for a new job", "searching for a new job", "apply", "applying", "interview", "resume", "cv",
             "offer", "commute", "commuting"]


def _first(key, also, answer, extra_not=()):
    return {"id": "work.first_day." + key, "any": FIRST, "also": [JOB] + ([also] if also else []),
            "not": NOT_FIRST + list(extra_not), "answers": [answer]}


ENTRIES = [
    _first("expect", None,
           "Expect a lot of setup and introductions: HR paperwork (bring your ID and bank details for payroll), "
           "getting your computer, email and badge, a tour, and meeting your manager and team, often with a walk "
           "through policies and safety rules. Arrive 10 to 15 minutes early, take notes, learn names, and ask "
           "plenty of questions; nobody expects you to be productive on day one."),
    _first("lab", ["laboratory", "lab", "labs", "research lab"],
           "Your first day in a lab usually centers on safety: training on protective gear, chemical handling and "
           "emergency procedures, plus a tour, introductions to your supervisor and team, and access to the systems "
           "and lab notebooks you'll use. Wear closed-toe shoes and long pants, take notes, and don't use equipment "
           "until someone has walked you through it."),
    _first("what_to_wear", ["wear", "wearing", "dress", "dressed", "outfit", "clothes", "attire", "dress code"],
           "Match what your new coworkers wear, or go one notch dressier: if nobody told you the dress code, ask HR "
           "or your manager, and otherwise choose neat business casual like trousers or a skirt with a collared shirt "
           "or blouse and clean shoes. It's easier to dress down on day two than to recover from being underdressed."),
    _first("impression", ["nervous", "anxious", "impression", "good impression", "make friends", "fit in",
                          "stand out", "succeed", "success", "do well", "tips", "advice"],
           "A little nervousness is normal, and most coworkers remember being new. Show up a few minutes early, smile "
           "and introduce yourself, learn names, and ask questions rather than guessing; saying yes to lunch or "
           "coffee invitations in the first week and asking your manager what success looks like in your first 90 "
           "days go a long way."),
]
