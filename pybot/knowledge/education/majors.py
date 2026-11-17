"""Which college major leads to a career ("I want to be a lawyer, what should I major in?"). High school
subjects for a career are in careers.py; how to enter a job (licenses, steps) is in work/become.py;
"how do I choose a major?" with no career named is education.college.major."""

_FIELDS = (
    (("lawyer", "lawyers", "law school", "attorney", "pre law", "prelaw", "law", "judge", "paralegal"),
     "Law schools accept any major, so pick one you'll earn a high GPA in: political science, history, English, "
     "philosophy and economics are the most common because they build reading, writing and argument skills. Your "
     "GPA and LSAT score matter far more than the major itself."),
    (("doctor", "doctors", "physician", "medical school", "med school", "pre med", "premed", "surgeon", "medicine",
      "dentist", "dental school", "pharmacist", "physician assistant"),
     "Medical schools accept any major as long as you finish the prerequisites: biology, general and organic "
     "chemistry, biochemistry, physics, statistics and English. Biology is the most common choice, but a high GPA, "
     "a strong MCAT score and clinical experience matter more than the major."),
    (("nurse", "nurses", "nursing", "registered nurse", "rn"),
     "Major in nursing: a Bachelor of Science in Nursing (BSN) takes about four years and prepares you for the "
     "NCLEX-RN licensing exam. An associate degree in nursing is a quicker, cheaper route to becoming an RN, and "
     "many nurses later top it up to a BSN."),
    (("vet", "veterinarian", "veterinary", "vet school"),
     "Vet schools accept any major with their prerequisites, but animal science, biology and zoology are the usual "
     "picks, covering biology, chemistry, organic chemistry, physics and biochemistry. Hundreds of hours working with "
     "animals, ideally alongside a vet, matter almost as much as grades."),
    (("teacher", "teachers", "teaching", "elementary teacher", "high school teacher"),
     "For elementary school, major in elementary or early childhood education, which includes student teaching and "
     "leads to a state license. For middle or high school, many major in the subject itself, like math, history or "
     "biology, and add an education minor or a teaching certificate program."),
    (("engineer", "engineers", "engineering"),
     "Major in the engineering branch that interests you, like mechanical, electrical, civil, chemical or computer "
     "engineering, ideally in an ABET-accredited program, which employers and the PE license look for. The first "
     "year is mostly calculus, physics and chemistry, so you can often pick the branch then."),
    (("psychologist", "psychology", "therapist", "counselor", "counseling", "social worker", "social work"),
     "Most start with a psychology major, adding statistics and research methods; social workers often major in "
     "social work. To practice you'll need a graduate degree: a master's for counselors, therapists and clinical "
     "social workers, and a doctorate (PhD or PsyD) for psychologists."),
    (("software engineer", "software developer", "programmer", "developer", "computer science", "coding",
      "software", "data scientist", "cybersecurity", "information technology"),
     "Computer science is the classic major for software jobs, with computer engineering, data science or "
     "information technology as alternatives. Many developers also come from math or self-taught paths, so "
     "internships and projects you can show on GitHub matter as much as the degree."),
    (("accountant", "accounting", "cpa"),
     "Major in accounting: the CPA license needs 150 credit hours with set accounting and business courses, so many "
     "students add a master's in accounting or extra classes. Internships at accounting firms, often in junior year, "
     "are the usual path to a first job."),
    (("business", "finance", "marketing", "entrepreneur", "management", "banker", "investment banking"),
     "A business administration degree with a concentration in finance, marketing or management is the usual route, "
     "and economics works well too. In business hiring, internships, networking and practical skills like Excel "
     "often count as much as the major."),
    (("journalist", "journalism", "reporter"),
     "Journalism or communications is the usual major, but English, political science or history work too if you "
     "write for the student paper, radio or a news site and land internships, since published clips matter more "
     "than the degree."),
    (("architect", "architecture"),
     "Major in architecture: a five-year Bachelor of Architecture (B.Arch) is the fastest route to a license, or a "
     "four-year pre-professional degree followed by a Master of Architecture. You'll also need about three years of "
     "supervised work and the ARE licensing exams."),
    (("graphic designer", "graphic design", "designer", "ux designer", "ux"),
     "Graphic design or visual communication, often a BFA, is the usual major, but your portfolio matters more than "
     "the degree, so take studio classes, learn Adobe Illustrator, Photoshop and Figma, and build real projects."),
    (("physical therapist", "physical therapy", "pt school"),
     "Physical therapists need a Doctor of Physical Therapy, so any major works if you finish the prerequisites; "
     "exercise science, kinesiology and biology are the most common because they cover anatomy, physiology, "
     "chemistry and physics."),
)
_PLURALS = ["architects", "accountants", "psychologists", "therapists", "counselors", "programmers", "developers",
            "journalists", "reporters", "designers", "vets", "veterinarians", "pharmacists", "dentists", "surgeons",
            "physicians", "physical therapists", "bankers", "entrepreneurs", "social workers", "data scientists",
            "software engineers", "software developers", "attorneys", "judges"]
_WORDS = sorted(set(w for words, _ in _FIELDS for w in words) | set(_PLURALS))


def _major(turn, ctx):
    for words, text in _FIELDS:
        if any(turn.has(w) or turn.has(w + "s") for w in words):
            return text
    return _FIELDS[0][1]


ENTRIES = [
    {"id": "education.college.major_for_career",
     "any": ["major in", "major", "majors", "what to study in college", "study in college", "pre law", "pre med",
             "premed", "prelaw", "undergrad", "undergraduate degree", "bachelor's degree", "college degree"],
     "also": [_WORDS,
              ["what should", "which", "best", "should i", "what do i", "what to", "good", "recommend", "need",
               "do i need", "what kind", "what type", "what is the best", "what major", "pick", "choose",
               "usually", "typical", "common"]],
     "not": ["double major", "minor", "change my major", "changing my major", "switch my major", "major league",
             "major key", "major chord", "major scale", "major problem", "major issue", "major surgery"],
     "answers": [_major],
     "ask": "What draws you to that career?"},
]
