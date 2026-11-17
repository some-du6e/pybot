"""Homeschooling facets (task #202): pros and cons, whether it's legal and whether a parent needs
qualifications, how homeschooled kids make friends, choosing a curriculum, hours a day and cost.
Getting started is education.teach.homeschool (teaching.py); "what is homeschooling" is the
glossary."""

import re

_HOMESCHOOL = ["homeschool", "homeschooling", "homeschooled", "homeschooler", "homeschoolers", "home school",
               "home schooling", "home schooled", "home educate", "home educating", "home education",
               "home educated", "unschooling"]

_ANYWHERE = re.compile(r"\b(?:everywhere|every country|all countries|other countries|in europe|in germany|"
                       r"worldwide|around the world|in the world|in sweden|in the uk|in canada|in australia)\b")
_QUALIFIED = re.compile(r"\b(?:degree|teaching degree|certified|certificate|certification|qualified|qualifications|"
                        r"license|licensed|credentials|a teacher to)\b")


def _legal(turn, ctx):
    if _QUALIFIED.search(turn.text):
        return ("No, in almost every US state parents can homeschool without a teaching license or degree; a few "
                "ask for a high school diploma or GED, and a handful let a certified teacher supervise instead. What "
                "matters more is a clear plan and a routine, and co-ops, online classes or tutors can cover subjects "
                "you're less sure of.")
    if _ANYWHERE.search(turn.text):
        return ("Not everywhere: it's legal in all 50 US states, Canada, the UK, Australia and New Zealand, each with "
                "its own rules, but it's banned or tightly restricted in countries such as Germany, Sweden and the "
                "Netherlands except in rare cases. In the US, rules run from no notice at all to yearly testing or "
                "portfolio reviews, so check your state's law on HSLDA.org.")
    return ("Yes, homeschooling is legal in all 50 US states, but the rules vary: some need no notice at all, while "
            "others ask you to notify the district, teach set subjects, keep records or have yearly testing or a "
            "portfolio review. HSLDA.org summarizes each state's law, and your state's department of education "
            "lists the official requirements.")


ENTRIES = [
    {"id": "education.homeschool.pros_cons",
     "any": ["pros and cons", "pros", "cons", "advantages", "disadvantages", "benefits", "downsides", "drawbacks",
             "good idea", "bad idea", "worth it", "is it better", "better than public school", "good for kids",
             "bad for kids", "negatives", "positives"],
     "also": [_HOMESCHOOL],
     "not": ["what is homeschooling", "what is home schooling"],
     "answers": ["The main pros are lessons fitted to your child's pace and interests, a flexible schedule, more "
                 "family time and an escape from bullying or a poor-fit school. The cons are a big time commitment "
                 "for the parent, often one income less, curriculum costs, and more effort to find friends, group "
                 "activities and subjects like lab science. Co-ops, sports teams and online classes fill many of "
                 "those gaps."],
     "weight": 0.1,
     "ask": "How old are your kids?"},
    {"id": "education.homeschool.legal",
     "any": ["legal", "illegal", "allowed", "law", "laws", "requirements", "required", "regulations", "permission",
             "license", "licensed", "certified", "qualified", "qualifications", "teaching degree", "a degree",
             "credentials", "rules", "notify", "register"],
     "also": [_HOMESCHOOL],
     "answers": [_legal],
     "weight": 0.1,
     "ask": ""},
    {"id": "education.homeschool.social",
     "any": ["make friends", "making friends", "friends", "socializ*", "socialis*", "social skills", "social life",
             "lonely", "isolated", "meet other kids", "other kids", "socially", "peers", "social"],
     "also": [_HOMESCHOOL],
     "answers": ["Through regular activities outside the house: homeschool co-ops with group classes, sports teams, "
                 "scouts, music and art lessons, library programs, church or community groups, and park days run by "
                 "local homeschool groups. Research generally finds homeschooled kids do as well socially as their "
                 "peers when they get regular time with other kids, so aim for a few group activities a week."],
     "weight": 0.1,
     "ask": ""},
    {"id": "education.homeschool.curriculum",
     "any": ["curriculum", "curricula", "curriculums", "materials", "program", "programs", "textbooks",
             "online school", "resources", "what to teach", "what do i teach", "what should i teach", "lesson plans",
             "books", "subjects", "math program", "reading program"],
     "also": [_HOMESCHOOL],
     "not": ["start homeschooling", "get started", "where do i start", "where should i start", "how do i start",
             "how to start", "begin homeschooling", "starting homeschool"],
     "answers": ["There's no single best one, so match it to your child and your style: all-in-one boxed sets like "
                 "Sonlight, BookShark or Abeka make planning easy, Time4Learning and Khan Academy cover core subjects "
                 "online, and many families mix and match, like Singapore Math or Math-U-See plus library books for "
                 "reading and science. Start with math and reading, and try samples before buying a full year."],
     "weight": 0.1,
     "ask": "How old are your kids?"},
    {"id": "education.homeschool.hours",
     "any": ["how many hours", "how long each day", "how long a day", "hours a day", "hours per day", "how much time",
             "how long should", "daily schedule", "schedule", "school day", "how many days"],
     "also": [_HOMESCHOOL],
     "answers": ["Less than you'd think: about one to two hours a day of focused lessons for young kids, two to four "
                 "for upper elementary and middle school, and four to six for high schoolers, since one-on-one "
                 "teaching moves faster than a classroom. Many families do core subjects in the morning and leave "
                 "afternoons for reading, projects and outings."],
     "weight": 0.1,
     "ask": ""},
    {"id": "education.homeschool.cost",
     "any": ["cost", "costs", "how much", "expensive", "afford", "price", "cheap", "free", "budget"],
     "also": [_HOMESCHOOL],
     "answers": ["Usually about $700 to $1,800 a year per child for curriculum, books and activities, though it can be "
                 "nearly free with library books and online resources like Khan Academy, or several thousand with "
                 "tutors, co-ops and online schools. For many families the bigger cost is one parent working "
                 "less."],
     "weight": 0.1,
     "ask": ""},
]
