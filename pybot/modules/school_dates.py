"""School calendar dates: "When is my school's sports day?", "When does spring break start?",
"What day is picture day?", "When does school get out for summer?", "What time does school start?",
"Do you know when prom is this year?", "...our homecoming. When is it?".

We can't see a school's calendar, so the reply says so first (docs/live.md: lead with the honest
line), then gives when that event usually falls and where the exact date is posted. National test
dates (AP, SAT, ACT, GCSEs) are fixed, so those replies just give them. Asks for tips, ideas or the
best time to do something are left to the knowledge entries, and "when did" history asks to the
history modules."""

import re

from ..core.types import Candidate

SCORE = 0.82

_CAL = "I don't have your school's calendar, but "

# (id, event phrases, reply). Specific events come before the general ones that contain them:
# spirit week before homecoming, AP and SAT before plain exams, back-to-school night before school starting.
_EVENTS = [
    ("spirit_week", [r"spirit weeks?", r"spirit days?", r"homecoming week", r"pajama day", r"crazy hair day",
                     r"dress up days?"],
     _CAL + "spirit week usually runs the week before homecoming, in late September or October, with a dress-up "
     "theme each day. The student council posts the dates and themes a week or two ahead, often on the school's "
     "social media."),
    ("homecoming", [r"homecoming(?: game| dance| court| parade)?"],
     _CAL + "homecoming is usually in late September or October, built around a home football game, with spirit "
     "week the week before and the dance that weekend. The athletics schedule or the student council's posts will "
     "have the exact date."),
    ("prom", [r"(?:senior |junior )?prom(?: night)?", r"(?:senior |junior )?proms"],
     _CAL + "most proms fall in April, May or early June, a few weeks before graduation, usually on a Friday or "
     "Saturday night. The date is set early in the year, so check the school website, the student council's social "
     "media or the activities office."),
    ("dance", [r"winter formal", r"spring formal", r"semi formal", r"school dances?", r"sadie hawkins(?: dance)?",
               r"snowball(?: dance)?", r"formal dance", r"the formal", r"winter ball"],
     _CAL + "most high schools hold homecoming in the fall, a winter formal between December and February and prom "
     "in the spring. The student council or activities office posts each dance's date a few weeks ahead, along "
     "with ticket sales."),
    ("sports_day", [r"sports? days?", r"field days?", r"athletics days?", r"sports carnivals?",
                    r"track and field days?", r"sports meet"],
     _CAL + "sports days and field days are usually held near the end of the school year, often in May or June, or "
     "in the summer term in the UK. The exact date goes out in the school newsletter, website or parent app, and "
     "the PE teacher or front office can tell you too."),
    ("graduation", [r"graduations?", r"graduation ceremon(?:y|ies)", r"graduation day", r"commencement(?: ceremony)?",
                    r"grad night", r"convocation"],
     _CAL + "high school graduations usually fall in late May or June, and college commencements between early May "
     "and mid-June. Schools announce the date early in the year, so check the school website or senior emails, and "
     "ask how many guest tickets each graduate gets."),
    ("spring_break", [r"spring break", r"spring vacation", r"spring holidays?", r"easter break", r"easter holidays?",
                      r"easter vacation", r"spring recess"],
     _CAL + "spring break is usually one week between early March and mid-April; many districts line it up with "
     "Easter, and colleges often take it in mid-March. The district website posts the whole school-year calendar, "
     "usually as a one-page PDF."),
    ("winter_break", [r"winter break", r"christmas break", r"christmas holidays?", r"christmas vacation",
                      r"holiday break", r"winter vacation", r"winter holidays?", r"winter recess", r"xmas break"],
     _CAL + "winter break usually runs about two weeks, from just before Christmas until just after New Year's Day, "
     "and many colleges break from mid-December to mid-January. The district calendar on the school website lists "
     "the exact last and first days."),
    ("thanksgiving_break", [r"thanksgiving break", r"thanksgiving vacation", r"thanksgiving recess", r"fall break",
                            r"autumn break", r"october break"],
     _CAL + "Thanksgiving break is usually the Wednesday through Sunday of Thanksgiving week, the fourth Thursday "
     "of November, and some districts take the whole week. Fall breaks, where schools have them, are a few days in "
     "October. The district calendar has your dates."),
    ("half_term", [r"(?:october |february |may |autumn |spring |summer )?half terms?", r"half term holidays?",
                   r"term dates", r"inset days?"],
     "I don't have your school's term dates, but half terms in England usually fall in late October, mid-February "
     "and late May, a week each, and they vary a little by council and school. Your school's website or the local "
     "council's term dates page lists every holiday for the year."),
    ("back_to_school_night", [r"back to school nights?", r"curriculum nights?", r"meet the teacher(?: night| day)?",
                              r"meet your teacher", r"orientation(?: day| night)?", r"freshman orientation",
                              r"new student orientation"],
     _CAL + "back-to-school nights and meet-the-teacher events are usually in the first two to four weeks of the "
     "school year, in the evening, and new-student orientations are often the week before classes start. The "
     "school's welcome email or website will have the date."),
    ("last_day", [r"last day of school", r"last day of (?:the )?school year", r"last day of classes",
                  r"schools? (?:end|ends|finish|finishes|get out|gets out|let out|lets out|break up|breaks up)"
                  r"(?: for (?:the )?summer)?", r"summer break", r"summer vacation", r"summer holidays?",
                  r"end of (?:the )?school year", r"(?:get|gets|let|lets|break|breaks) (?:out|up) for (?:the )?summer",
                  r"school year (?:end|ends|finish|finishes|over)"],
     _CAL + "most US schools finish between late May and mid-June, depending on the state and any snow days to make "
     "up, while schools in England break up for summer in mid to late July. The district calendar on the school "
     "website has the exact last day."),
    ("first_day", [r"first day of school", r"first day back(?: at school)?", r"first day of classes",
                   r"schools? (?:start|starts|begin|begins|go back|goes back|resume|resumes|reopen|reopens|start back"
                   r"|starts back)", r"start of (?:the )?school year", r"school year (?:start|starts|begin|begins)",
                   r"(?:go|goes|going|head|heads) back to school", r"classes (?:start|begin)"],
     _CAL + "most US schools start between mid-August and early September, earlier in the South and often after "
     "Labor Day in the Northeast, while schools in England go back in early September. The district calendar on "
     "the school website has your exact first day."),
    ("ap_exams", [r"ap exams?", r"ap tests?", r"advanced placement exams?", r"ap (?:\w+ ){1,2}(?:exam|exams|test|tests)"],
     "AP exams are held over the first two full weeks of May every year, in morning and afternoon sessions, and the "
     "College Board posts the exact schedule on its AP site. Your school's AP coordinator will tell you where and "
     "when you'll sit each one."),
    ("sat", [r"sats", r"sat test", r"sat exam", r"the sat"],
     "The SAT is offered on Saturdays about seven times a year in the US: March, May, June, August, October, "
     "November and December. The College Board website lists this year's exact dates, with registration closing "
     "about two weeks before each test, and many schools also give a free school-day SAT in spring."),
    ("act", [r"act test", r"act exam", r"the act"],
     "The ACT is offered about seven times a year in the US, in February, April, June, July, September, October and "
     "December, usually on Saturdays. The ACT website lists the exact dates and registration deadlines, which close "
     "about five weeks before each test."),
    ("gcse", [r"gcses?", r"gcse exams?", r"a levels?", r"a level exams?", r"mock exams?", r"mocks"],
     "GCSE and A-level exams run from early or mid-May to late June, with A-level results in mid-August and GCSE "
     "results a week later, both on a Thursday. Your school's exams officer gives each student a personal timetable "
     "a few weeks before the first paper."),
    ("exams", [r"(?:final|semester|midterm|end of year|end of term|mid year|winter|spring) exams?", r"exams",
               r"exam (?:week|schedule|timetable|dates)", r"finals week", r"midterms?", r"my finals", r"our finals"],
     "I don't have your school's exam schedule, but finals usually come at the end of each semester, in mid-December "
     "and in late May or June, with midterms around the halfway point. Teachers announce dates a few weeks ahead, "
     "and the school website or your course page will have the full schedule."),
    ("class_test", [r"(?:my|our) (?!(?:\w+ ){0,2}?(?:driving|drivers?|driver's|road|covid|blood|pregnancy|drug|eye|eyes"
                    r"|hearing|dna|citizenship|theory|permit|license|licence|vision|lab|urine|allergy|genetic|hiv|std"
                    r"|sti|ielts|toefl|medical|physical|emissions|smog|mot|bar|board|licensing|certification)(?= ))"
                    r"(?:\w+ ){0,2}(?:test|tests|exam|exams|quiz|quizzes)"],
     "I can't see your class schedule, but your teacher has probably posted it: check the syllabus, your class page on "
     "Google Classroom, Canvas or the school portal, or ask a classmate. Most teachers announce tests at least a "
     "week ahead, so it's also worth asking at the end of the next class."),
    ("report_cards", [r"report cards?", r"progress reports?", r"grades (?:come|comes|be) out", r"interim reports?",
                      r"grades (?:be )?(?:posted|released)", r"final grades"],
     _CAL + "report cards usually come out a week or two after each grading period ends, every nine weeks or at the "
     "end of each term or semester, and many schools post grades in the parent portal first. The school calendar "
     "shows when each grading period ends."),
    ("picture_day", [r"picture days?", r"photo days?", r"school pictures?", r"school photos?", r"picture retakes?",
                     r"retake day", r"class photos?"],
     _CAL + "picture day is usually in the first month or two of the school year, in September or October, with a "
     "retake day later in the fall and sometimes a spring photo day. The school sends the date home with an order "
     "form, and the newsletter usually reminds you that week."),
    ("book_fair", [r"(?:scholastic )?book fairs?"],
     _CAL + "school book fairs usually run for about a week, often in the fall and again in spring, and many line "
     "up with parent-teacher conferences so families can stop by. The school newsletter or the fair's page on the "
     "Scholastic site lists the dates and hours."),
    ("science_fair", [r"science fairs?", r"stem fairs?", r"science expo"],
     _CAL + "most school science fairs are held in winter or early spring, between January and March, with project "
     "deadlines a few weeks before. Your science teacher or the school newsletter will have the date and the entry "
     "rules."),
]

_HOURS = ("I don't have your school's bell schedule, but most US middle and high schools start between about 7:30 "
          "and 8:30 a.m. and finish around 2:30 to 3:30 p.m., with elementary schools often a little later. The "
          "school website, student handbook or front office has the exact times, including early-release days.")

# Words allowed between the ask and the event: "when is (the next) prom", "when does my son's school get
# out", "what day is our school's picture day".
_FILL = (r"(?:(?:the|my|our|his|her|their|your|this|that|next|upcoming|annual|this year's|next year's|school's"
         r"|high school's|college's|district's|kid's|kids'|son's|daughter's|child's|children's|class's|senior"
         r"|junior|big|kids|students|we|i|school|high school|middle school|elementary school|college|university) ){0,4}")
_ASK = (r"(?:when (?:is|are|will|does|do|would)|what (?:date|day|days|dates|time|week|month) (?:is|are|does|do|will)"
        r"|which (?:date|day|days|week|month) (?:is|are|does|do|will)|what is the date of|what are the dates (?:of|for)"
        r"|how long until|how many (?:days|weeks) until)")
# "Do you know when spring break is?", "I wonder when prom is this year"
_AFTER = r" (?:is|are|will be|starts?|begins?|ends?|happens|is happening|takes place|comes)(?= |$)"
# "...my school's sports day. When is it?"
_POINTS_BACK = re.compile(r"(?:^| )when (?:is|are|will|does|do) (?:it|that|this|they|those|these)(?: (?:usually|normally"
                          r"|typically|going to be|held|happening|scheduled|planned|this year|next|start|starts|begin"
                          r"|end|over))* \?$")
_DAILY = (r"(?:school|classes|class|school day) (?:start|starts|begin|begins|end|ends|finish|finishes|get out|gets out"
          r"|let out|lets out)")
_TIME_ASK = re.compile(r"(?:^| )(?:what time (?:does|do|is|will)|how early (?:does|do)) " + _FILL + _DAILY + r"(?= |$)"
                       r"|(?:^| )when (?:does|do) " + _FILL + _DAILY + r" (?:in the morning|each day|every day)(?= |$)"
                       r"|(?:^| )(?:school hours|bell schedule)(?= |$)")
_SKIP = re.compile(r"(?:^| )(?:best time|good time|right time|ideal time|should (?:i|we|you|my|our|he|she|they)|ideas"
                   r"|tips|what to (?:wear|bring|buy|do|expect)|how (?:to|do i|can i|should i)|ask (?:someone|her|him"
                   r"|them) to|start (?:planning|studying|preparing|looking|shopping|saving|applying)|invented"
                   r"|traditions?|first held|origin|what age|how old|bbc)(?= |$)")


def _alt(phrases):
    return "(?:" + "|".join(phrases) + ")"


# What may follow the event: the end, a date or a word that ends the noun phrase, so "graduation party" and
# "midterm elections" are not the school events.
_END = (r"(?= \?| [0-9]| (?:at|for|this|next|in|on|of|around|usually|normally|typically|going|happening|held"
        r"|scheduled|start|starts|starting|begin|begins|end|ends|over|coming|come|out|due|released|posted|sent|handed"
        r"|again|exactly|supposed|planned|and|or|so|because|if|i|we|my|our|tomorrow|today|week|month|year|after|before"
        r"|from|until|by|offered|given|available|open|opens)(?: |$)|$)")
_ASKED = [(eid, re.compile(r"(?:^| )" + _ASK + " " + _FILL + _alt(ph) + _END + r"|(?:^| )when " + _FILL + _alt(ph)
                           + _AFTER), ans) for eid, ph, ans in _EVENTS]
_NAMED = [(eid, re.compile(r"(?:^| )" + _alt(ph) + r"(?= |$)"), ans) for eid, ph, ans in _EVENTS]


class SchoolDates(object):
    name = "school_dates"
    keywords = frozenset(("when", "date", "dates", "day", "days", "time", "week", "month", "until", "hours",
                          "schedule"))
    priority = 2

    def propose(self, turn, ctx):
        text = turn.text
        if _SKIP.search(text):
            return []
        for sent in turn.sentences:
            if _TIME_ASK.search(sent):
                return [Candidate(_HOURS, SCORE, self.name, "school_dates.hours")]
        for sent in turn.sentences:
            for eid, rx, ans in _ASKED:
                if rx.search(sent):
                    return [Candidate(ans, SCORE, self.name, "school_dates." + eid)]
        if any(_POINTS_BACK.search(s) for s in turn.sentences):
            for eid, rx, ans in _NAMED:
                if rx.search(text):
                    return [Candidate(ans, SCORE, self.name, "school_dates." + eid)]
        return []


MODULE = SchoolDates()
