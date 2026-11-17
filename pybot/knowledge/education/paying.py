"""Paying for school (task #202): keeping student debt down, private against federal loans, writing a
scholarship essay, and scholarships for adults and parents going back to school. Finding
scholarships and the FAFSA are in college.py; paying off loans you already have is a money entry
(knowledge/shopping/debt.py)."""

import re

_YESNO = re.compile(r"^(?:are there|is there|are any|is it possible|can|could|do|does|will) ")
_ADULT_AID = ("fill out the FAFSA first, since Pell Grants and most aid have no age limit, then ask your employer "
              "about tuition assistance and your college's aid office about awards for adult learners. Search "
              "Fastweb, Scholarships.com and the Department of Labor's CareerOneStop finder for adult or returning "
              "students; groups like the Jeannette Rankin Foundation and Soroptimist International fund women "
              "going back to school.")


def _adult_aid(turn, ctx):
    if _YESNO.match(turn.focus):
        return "Yes, plenty: " + _ADULT_AID
    return _ADULT_AID[0].upper() + _ADULT_AID[1:]


ENTRIES = [
    {"id": "education.aid.avoid_debt",
     "any": ["student loans", "student loan", "student debt", "college debt", "loans for college",
             "debt from college", "graduate with debt", "too much debt", "avoid debt", "without debt", "debt free",
             "debt for college", "borrow for college", "borrowing for college", "take out loans",
             "taking out loans", "how much to borrow", "how much should i borrow"],
     "also": [["worried", "worry", "worrying", "scared", "afraid", "nervous", "avoid", "minimize", "reduce",
               "limit", "less", "too much", "without", "keep", "stressed", "how much", "should i", "smart",
               "college", "university", "school", "tuition"]],
     "not": ["pay off", "paying off", "pay down", "paying down", "repay", "repaying", "repayment", "forgive*",
             "refinanc*", "consolidat*", "income driven", "already have", "i owe", "my loans", "in default",
             "collections", "private student loan", "private student loans", "private loan", "private loans",
             "my son", "my daughter", "my child"],
     "answers": ["Borrow federal loans first, and only what you need for tuition and basics, since they have fixed "
                 "rates and flexible repayment. Then shrink the total: fill out the FAFSA every year, apply for "
                 "lots of small scholarships, start at a community college or an in-state public school, and work "
                 "part time or through work-study. A good rule is to borrow no more in total than you expect to "
                 "earn in your first year."],
     "weight": 0.1,
     "ask": ""},
    {"id": "education.aid.private_loans",
     "any": ["private student loan", "private student loans", "private loan", "private loans", "federal or private",
             "private or federal", "federal vs private", "private vs federal", "sallie mae", "parent plus",
             "parent plus loan", "parent plus loans", "cosign*", "co sign*"],
     "also": [["should i", "take out", "taking out", "worth", "good idea", "bad idea", "or", "vs", "difference",
               "better", "need", "get", "how", "college", "school", "tuition", "student"]],
     "not": ["pay off", "paying off", "refinanc*", "car", "mortgage", "apartment", "lease"],
     "answers": ["Only after federal aid runs out: federal student loans have fixed rates, income-driven "
                 "repayment, deferment and possible forgiveness, while private loans depend on your or a "
                 "cosigner's credit and have far fewer protections. If you need one, compare rates from several "
                 "lenders, choose a fixed rate, and borrow only the gap between your aid and the real cost."],
     "weight": 0.1,
     "ask": ""},
    {"id": "education.aid.scholarship_essay",
     "any": ["scholarship essay", "scholarship essays", "essay for a scholarship", "essay for scholarships",
             "essays for scholarships", "scholarship application essay", "essay for my scholarship",
             "essay for the scholarship", "scholarship personal statement"],
     "answers": ["Answer the exact prompt with one specific story: a challenge you faced, what you did and what you "
                 "learned, instead of a list of achievements. Tie it to the scholarship's mission, open with a vivid "
                 "moment, stay within the word limit and have a teacher proofread it. Save every essay, since many "
                 "prompts overlap and you can adapt them."],
     "weight": 0.1,
     "ask": ""},
    {"id": "education.aid.adult_scholarships",
     "any": ["scholarships for adults", "scholarships for adult", "scholarships for older", "scholarships for returning",
             "scholarships for single", "scholarships for moms", "scholarships for mothers", "scholarships for parents",
             "scholarships for working", "scholarships for nontraditional", "scholarships for non traditional",
             "scholarships for mature", "grants for adults", "grants for adult", "grants for single",
             "grants for returning", "grants for older", "grants for moms", "grants for mothers",
             "financial aid for adults", "financial aid for adult", "aid for returning", "scholarships",
             "scholarship", "grants", "financial aid"],
     "also": [["adult", "adults", "older student", "older students", "returning student", "returning students",
               "going back to school", "back to school", "back to college", "go back to school",
               "go back to college", "single mom", "single moms", "single mother", "single parent",
               "single parents", "working adults", "non traditional", "nontraditional", "mature student",
               "mature students", "over 25", "over 30", "over 40", "at my age", "in my 30s", "in my 40s",
               "in my 50s", "finish my degree", "career change"]],
     "not": ["my son", "my daughter", "my child", "my kid", "for my kids", "for kids", "teen", "teens"],
     "answers": [_adult_aid],
     "weight": 0.15,
     "ask": ""},
]
