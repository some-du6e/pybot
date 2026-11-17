"""Do online course certificates count? Asks about what a platform's certificate is worth to employers,
whether it is accredited, or whether it gives school or college credit. The verdict rows
(platform_verdicts.py) answer "is X worth it" in general; this row needs a certificate or credit word
plus a platform name, and answers for the platform named."""


def _has(turn, phrases):
    padded = " %s " % turn.text
    return any(" %s " % p in padded for p in phrases)


_BY_PLATFORM = (
    (("khan academy",),
     "Khan Academy doesn't give certificates or official credit; it's free teaching and practice. You do earn "
     "mastery levels, energy points and badges, and teachers or parents can see progress, but for credit you'd "
     "need your school, a community college course, or an AP or CLEP exam."),
    (("futurelearn", "future learn"),
     "A paid FutureLearn certificate shows you finished a course from a named university, which is fine on a CV "
     "or LinkedIn, but most short courses are not accredited credit. Its microcredentials and online degrees "
     "are the ones that carry academic credit and weigh more with employers."),
    (("coursera",),
     "Coursera certificates carry the name of the university or company behind the course, and the professional "
     "certificates from Google, IBM or Meta are respected for entry-level roles. Single courses aren't college "
     "credit, though some count toward Coursera degrees or are recommended for credit by ACE."),
    (("edx",),
     "edX verified certificates carry the university's name, like Harvard or MIT, and look good on a CV. Single "
     "courses aren't credit, but MicroMasters and some professional programs can count toward a master's degree "
     "at the partner school."),
    (("udemy",),
     "A Udemy certificate only shows you completed the course; it isn't accredited and employers rarely weigh it. "
     "List the skill on your CV and show a project you built with it, which counts for far more."),
    (("linkedin learning", "lynda"),
     "LinkedIn Learning certificates go straight onto your profile and show initiative, but they aren't "
     "accredited. Some courses do count toward continuing-education credits for groups like PMI or SHRM."),
    (("duolingo",),
     "The Duolingo app gives no certificate, but the separate Duolingo English Test, which costs under $100, is "
     "accepted as English proof by thousands of universities."),
    (("skillshare",),
     "Skillshare gives no formal certificate; it's built around projects, and those finished projects in a "
     "portfolio are what you'd show an employer or client."),
    (("codecademy", "code academy", "freecodecamp", "free code camp"),
     "Coding course certificates help a little on a CV, but employers hire on what you can show: put two or three "
     "finished projects on GitHub and link them, which says far more than the certificate."),
)


def _answer(turn, ctx):
    for names, text in _BY_PLATFORM:
        if _has(turn, names):
            return text
    return ("Online course certificates show initiative and fit nicely on LinkedIn or a CV, but employers care more "
            "about the name behind the course and what you can show you did with the skill. For real credit, look "
            "for accredited degrees, microcredentials or courses recommended for college credit.")


ENTRIES = [
    {"id": "education.platform.certificate_value",
     "any": ["certificate", "certificates", "certification", "certifications", "credential", "credentials",
             "accredited", "accreditation", "college credit", "school credit", "course credit", "credit",
             "credits"],
     "also": [["khan academy", "futurelearn", "future learn", "coursera", "edx", "udemy", "linkedin learning", "lynda",
               "duolingo", "skillshare", "codecademy", "code academy", "freecodecamp", "free code camp",
               "online course", "online courses", "mooc", "moocs"],
              ["recognized", "recognised", "employer", "employers", "resume", "cv", "linkedin", "worth", "count",
               "counts", "real", "legit", "valuable", "value", "accredited", "credit", "get a", "do i get",
               "can i get", "do you get", "offer", "give", "mean anything", "matter", "respected", "hiring", "jobs",
               "job"]],
     "not": ["credit card", "credit cards", "credit score", "tax credit", "google career certificate*",
             "google certificate*", "cost", "costs", "how much", "price", "pay", "fee", "fees", "expensive"],
     "answers": [_answer],
     "ask": "",
     "weight": 0.1},
]
