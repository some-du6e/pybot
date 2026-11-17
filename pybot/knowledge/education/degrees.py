"""Degrees and credentials (task #202): whether online degrees and community college degrees are
respected, telling a legit online course from a scam, getting a job with a certificate, Google's
career certificates, how long each degree takes and what college and a master's cost. Degree and
certificate pairs are compare entries (compare/home_life.py, compare/education.py); professional
certifications by field are work.cert.* (knowledge/work/careers.py)."""

from .openers import verdict

_DEGREE_TIMES = (
    (("associate degree", "associate's degree", "associates degree", "associate degrees", "associate's",
      "associates"),
     "An associate degree usually takes two years of full-time study, about 60 credits, at a community college. "
     "Part-time students often take three to four years, while transfer credits, summer classes or AP and CLEP "
     "credit can shorten it, and the credits can count toward a bachelor's later."),
    (("mba", "mbas"),
     "A full-time MBA usually takes two years, and one-year accelerated programs are common in Europe and at some "
     "US schools. Part-time and executive MBAs for working professionals typically take two to three years of "
     "evening or weekend classes."),
    (("phd", "ph d", "doctorate", "doctoral degree", "doctoral"),
     "A PhD usually takes five to six years in the US after a bachelor's, about two years of coursework followed "
     "by research and a dissertation, and often three to four years in the UK and Europe, where students start "
     "with a master's. Lab sciences tend to run shorter than the humanities."),
    (("law degree", "law school", "jd"),
     "Law school takes three years of full-time study for a JD after a four-year bachelor's degree, so about "
     "seven years in all, plus passing the bar exam. Part-time programs usually take four years."),
    (("medical school", "med school", "medical degree", "md"),
     "Becoming a doctor in the US takes about 11 to 15 years: four years of college, four of medical school, then "
     "a residency of three to seven years depending on the specialty, longer with a fellowship."),
    (("master's degree", "masters degree", "master's", "masters", "graduate degree", "grad school",
      "graduate school"),
     "A master's degree usually takes one to two years of full-time study, about 30 to 60 credits, after a "
     "bachelor's. Part-time programs for working adults often take two to three years, and some accelerated "
     "programs finish in 12 months."),
    (("bachelor's degree", "bachelors degree", "bachelor's", "bachelors", "four year degree", "4 year degree",
      "undergraduate degree", "college degree", "university degree", "a degree", "degree"),
     "A bachelor's degree usually takes four years of full-time study in the US, about 120 credits, and three "
     "years in the UK and much of Europe. Transfer, AP and summer credits can shorten it, while part-time study or "
     "changing majors late can stretch it to five or six."),
)


def _degree_time(turn, ctx):
    for names, text in _DEGREE_TIMES:
        if turn.has_any(names):
            return text
    return _DEGREE_TIMES[-1][1]


_DEGREE_NAMES = [n for names, _ in _DEGREE_TIMES for n in names if n not in ("degree", "a degree", "md", "jd")]

_COLLEGE_COST_PUBLIC = ("In the US, a year at an in-state public university averages about $11,600 in tuition and "
                        "fees, about $30,800 for out-of-state students and about $43,000 at a private college, "
                        "plus roughly $12,000 to $15,000 for room and board. Community college averages about "
                        "$4,000 a year, and most students pay less than the sticker price once grants and "
                        "scholarships are counted.")
_MASTERS_COST = ("A master's degree in the US usually costs about $30,000 to $120,000 in total tuition, around "
                 "$60,000 on average, with public universities at the low end and private schools and top MBAs "
                 "at the high end. Employer tuition help, graduate assistantships that waive tuition, and online "
                 "programs at state universities can cut that a lot.")


def _cost(turn, ctx):
    if turn.has_any(("master's", "masters", "graduate degree", "grad school", "graduate school", "mba", "mbas")):
        return _MASTERS_COST
    return _COLLEGE_COST_PUBLIC


ENTRIES = [
    {"id": "education.degrees.online_respected",
     "any": ["online degree", "online degrees", "degree online", "degrees online", "online college",
             "online colleges", "online university", "online universities", "online bachelor's",
             "online bachelors", "online master's", "online masters", "online mba", "online programs",
             "online degree program", "online degree programs"],
     "also": [["respected", "legit", "legitimate", "real", "worth anything", "employers", "employer",
               "taken seriously", "take it seriously", "look down", "looked down", "as good as", "recognized",
               "valid", "credible", "frowned upon", "scam", "scams", "accredited", "accreditation", "reputable",
               "good as", "count", "accepted", "accept", "look bad", "stigma", "trust"]],
     "not": ["keep up", "falling behind", "motivated", "motivation", "focus", "teach", "teaching"],
     "answers": [verdict("Yes, as long as the school is accredited: ", "Not as long as the school is accredited: ",
                         "Most employers respect them as long as the school is accredited: ",
                         "employers mostly care about the school and the degree, not whether you studied online, and "
                         "many universities' online degrees don't say \"online\" on the diploma. Check the school in "
                         "the US Department of Education or CHEA database, and steer clear of places that promise a "
                         "degree in weeks or for life experience.")],
     "weight": 0.05,
     "ask": "What would you like to study?"},
    {"id": "education.degrees.course_legit",
     "any": ["legit", "legitimate", "a scam", "scam", "scams", "trustworthy", "reputable", "real deal",
             "fake", "rip off", "ripoff"],
     "also": [["online course", "online courses", "online class", "online classes", "course", "courses",
               "certificate program", "certificate programs", "bootcamp", "bootcamps", "coding bootcamp",
               "online program", "online school", "online certificate", "online certificates", "masterclass"]],
     "not": ["online degree", "online degrees", "online college", "online university"],
     "answers": ["Check who's behind it: courses from known universities, companies or platforms like Coursera, "
                 "edX and LinkedIn Learning are safe bets. Read recent reviews off the course's own site, look up "
                 "the instructor's real background, try a free lesson and check the refund policy. Be wary of "
                 "guaranteed jobs or income, countdown pressure to pay today, or a price far above similar "
                 "courses."],
     "weight": 0.05,
     "ask": "Which course are you looking at?"},
    {"id": "education.degrees.certificate_job",
     "any": ["certificate", "certificates", "certification", "certifications", "online course", "online courses",
             "bootcamp", "bootcamps", "career certificate", "career certificates", "online certificate",
             "online certificates", "self taught"],
     "also": [["get a job", "get hired", "land a job", "find a job", "job without a degree",
               "jobs without a degree", "without a degree", "instead of a degree", "instead of college",
               "enough to get", "hire me", "job ready", "get me a job", "get you a job", "lead to a job",
               "good job", "real job"]],
     "not": ["birth certificate", "gift certificate", "teaching certificate", "my son", "my daughter"],
     "answers": [verdict("Yes, in some fields: ", "Not in the right field: ", "In some fields, yes: ",
                         "IT support, data analysis, digital marketing, UX design and coding hire people with "
                         "certificates and no degree, especially when they can show real projects. A certificate "
                         "alone rarely does it, though, so build a small portfolio, get hands-on practice through "
                         "volunteering or freelance work, and network, since employers care most about what you can "
                         "prove you can do.")],
     "weight": 0.05,
     "ask": "Which field are you aiming for?"},
    {"id": "education.degrees.google_certificate",
     "any": ["google certificate", "google certificates", "google career certificate", "google career certificates",
             "google it support certificate", "google data analytics certificate", "google ux design certificate",
             "google project management certificate", "google cybersecurity certificate", "google it certificate",
             "google data analytics", "google it support", "google ux certificate", "ibm certificate",
             "ibm data science certificate", "meta certificate", "meta marketing certificate",
             "coursera certificate", "coursera certificates", "google certification", "google certifications"],
     "also": [["worth", "respected", "good", "legit", "help", "get a job", "employers", "value", "valuable",
               "recognized", "any good", "should i", "how long", "how much", "cost", "hard", "enough"]],
     "answers": ["It can be, as a low-cost start in a new field: Google's career certificates in IT support, data "
                 "analytics, project management, UX design and cybersecurity take about three to six months part "
                 "time on Coursera, at about $49 a month. Employers treat them as solid entry-level training rather "
                 "than a substitute for experience, so pair one with a few portfolio projects when you apply."],
     "weight": 0.1,
     "ask": "Which certificate are you looking at?"},
    {"id": "education.degrees.how_long",
     "any": _DEGREE_NAMES,
     "also": [["how long", "how many years", "how many months", "years does it take", "years to get",
               "years to finish", "years is a", "years is it", "how many credits", "how long is", "length of",
               "how quickly", "how fast", "take to get", "take to finish", "take to complete"]],
     "not": ["essay", "personal statement", "how long should", "how long ago", "how long after", "gown",
             "ceremony", "student loan", "loans", "pay off", "paying off"],
     "answers": [_degree_time],
     "weight": 0.05,
     "ask": ""},
    {"id": "education.degrees.cost",
     "any": ["how much does college cost", "how much does it cost to go to college", "how much does it cost to go to "
             "university", "how much is college", "how much is a college education", "how much is university",
             "how much does university cost", "how much does a degree cost", "how much does a college degree cost",
             "how much does a bachelor's degree cost", "how much does a bachelors degree cost",
             "how much does a master's degree cost", "how much does a masters degree cost",
             "how much does a master's cost", "how much does grad school cost", "how much does graduate school cost",
             "how much does an mba cost", "how much is a master's degree", "how much is a masters degree",
             "how much is grad school", "how much is an mba", "cost of college", "cost of a college education",
             "cost of university", "cost of a degree", "cost of a master's", "cost of a masters", "cost of grad school",
             "cost of an mba", "college cost", "college costs", "average cost of college", "average college tuition",
             "how expensive is college", "how expensive is university", "how expensive is grad school",
             "price of college", "cost to go to college", "cost to attend college", "how much is tuition",
             "how much does tuition cost", "master's degree cost", "masters degree cost", "mba cost",
             "how much does a year of college cost", "how much is a year of college"],
     "not": ["save for", "saving for", "529", "pay for", "paying for", "loan", "loans", "application", "applications",
             "textbook", "textbooks", "dorm", "parking", "meal plan", "germany", "uk", "england", "canada",
             "australia", "europe", "abroad", "why is"],
     "answers": [_cost],
     "weight": 0.05,
     "ask": ""},
    {"id": "education.degrees.community_college_respected",
     "any": ["community college", "community colleges", "junior college", "two year college", "2 year college"],
     "also": [["respected", "look bad", "looks bad", "looked down", "look down", "taken seriously", "real college",
               "embarrassing", "embarrassed", "ashamed", "shame", "stigma", "employers", "employer", "count",
               "valid", "legit", "as good as", "for losers", "bad idea", "judge", "judged"]],
     "not": ["what is a community college", "what is community college"],
     "answers": [verdict("Yes: ", "Not at all: ", "",
                         "a community college degree is a real, accredited credential, and employers mostly care "
                         "about your skills and the degree itself, not where you started. It's also a smart route to "
                         "a bachelor's, since you save thousands on the first two years and your diploma comes from "
                         "the university you finish at. Many nursing, tech and trade programs there lead straight to "
                         "good jobs.")],
     "weight": 0.1,
     "ask": ""},
]
