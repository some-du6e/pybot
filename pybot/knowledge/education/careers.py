"""Which school subjects or classes to take for a career field ("I want to be an engineer, what
subjects should I focus on?"). How to enter a job (degrees, licenses) lives in work/become.py."""

_FIELDS = (
    (("engineer", "engineering", "engineers", "robotics", "mechanical", "aerospace", "civil engineering"),
     "Focus on math, through calculus if your school offers it, and physics, plus chemistry. Engineering degrees are "
     "math-heavy, so strong algebra and trigonometry matter most, and a robotics club, coding or hands-on building "
     "projects show colleges real interest."),
    (("computer science", "programming", "programmer", "software", "coding", "developer", "computer", "computers",
      "cybersecurity", "data science", "tech", "technology", "game design", "video games"),
     "Take as much math as you can, ideally through precalculus or calculus, plus AP Computer Science Principles or "
     "AP Computer Science A if your school has them. Learning to code on your own, with Python on a free site like "
     "freeCodeCamp or Harvard's CS50, and building small projects matters as much as any class."),
    (("psychology", "psychologist", "mental health", "counselor", "counseling", "social work", "social worker",
      "psychiatrist", "psychiatry"),
     "Take psychology (AP if it's offered), biology, statistics and English, since the field leans on research, "
     "data and writing. Sociology and a health class help too, and volunteering with a helpline, tutoring or "
     "community group builds people skills."),
    (("healthcare", "health care", "medicine", "medical", "doctor", "nurse", "nursing", "pharmacist", "pharmacy",
      "dentist", "dental", "physician", "surgeon", "physical therapist", "physical therapy", "paramedic",
      "health", "hospital"),
     "Biology and chemistry are the core, with math through at least algebra 2 or statistics; anatomy, physics, "
     "psychology and a health science class help too. Volunteering at a hospital, clinic or care home shows real "
     "interest and helps you see which role suits you."),
    (("vet", "veterinarian", "veterinary", "animals", "zoologist", "zoology", "marine biologist", "marine biology"),
     "Take biology, chemistry and math through algebra 2 or precalculus, plus physics if you can, since veterinary "
     "and animal science degrees are science-heavy. Volunteering at a shelter, vet clinic or farm gives you the "
     "hands-on hours programs look for."),
    (("business", "finance", "accounting", "accountant", "economics", "marketing", "entrepreneur", "banking",
      "management", "investment", "investing"),
     "Math, especially statistics, plus economics, English for writing and presenting, and any business, "
     "accounting or computer classes your school offers. Running something real, like a club fundraiser or a small "
     "side business, teaches as much as a class."),
    (("law", "lawyer", "attorney", "legal", "judge", "politics", "government"),
     "English, history, government and debate build the reading, writing and arguing skills law needs, and a speech "
     "or Model UN club is great practice. In the US, law school accepts any college major; grades and the LSAT "
     "matter most."),
    (("architect", "architecture", "interior design", "design", "graphic design", "art", "artist", "animation"),
     "Art and design classes build your portfolio, which matters most for admission, and architecture also needs "
     "math through precalculus and physics. Drafting, CAD or digital design electives and a sketchbook habit help "
     "a lot."),
    (("teacher", "teaching", "education"),
     "Focus on the subject you'd like to teach, plus English and psychology, and look for chances to work with "
     "kids, like tutoring, coaching or summer camps. Most teachers then earn a bachelor's in education or their "
     "subject and a state teaching license."),
    (("environment", "environmental", "climate", "conservation", "ecology", "sustainability", "forestry"),
     "Biology, chemistry, earth or environmental science (AP Environmental Science if offered), and statistics are "
     "the core, plus geography. Joining an environmental club or volunteering on conservation projects shows real "
     "commitment."),
    (("journalism", "journalist", "writer", "writing", "media", "communications", "author"),
     "English and writing classes come first, plus history, government and a language, and working on the school "
     "newspaper, yearbook or a blog of your own gives you clips to show. Photography or video electives are a "
     "bonus."),
)
_DEFAULT = ("Look at what the career needs: health and science jobs need biology, chemistry and math; tech and "
            "engineering need math and physics; business needs math, economics and writing; and law or journalism "
            "need English, history and debate. Your school counselor can map out the courses year by year.")


_FIELD_WORDS = sorted({w for words, _ in _FIELDS for w in words})


def _subjects(turn, ctx):
    for words, text in _FIELDS:
        if any(turn.has(w) for w in words):
            return text
    return _DEFAULT


ENTRIES = [
    {"id": "education.careers.subjects",
     "any": ["subjects", "subject", "classes", "courses", "electives"],
     "also": [["career", "careers", "become", "be a", "be an", "job", "jobs", "work in", "working in", "field",
               "profession", "future", "major in", "go into", "pursue"] + _FIELD_WORDS,
              ["should i", "focus on", "take", "need", "important", "which", "what", "recommend", "good", "best",
               "help", "study"]],
     "not": ["hobby", "hobbies", "for fun", "pastime", "more creative", "something creative", "creative outlet",
             "teacher here", "i am a teacher", "my students", "online course*", "online class*", "free course*",
             "certificate*", "certification*", "bootcamp*", "already work", "my job", "my boss", "coworker*",
             "night classes", "evening classes", "career change", "switch careers", "change careers", "ap class*",
             "ap course*", "honors class*", "honors course*", "advanced placement"],
     "answers": [_subjects]},
]
