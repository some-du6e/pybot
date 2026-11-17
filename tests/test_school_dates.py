"""School calendar date asks (pybot/modules/school_dates.py). All messages are invented."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=4).respond(msg).note or ""


class SchoolDatesTest(unittest.TestCase):
    def test_events(self):
        cases = [
            ("My son keeps asking about field day. When is it usually?", "school_dates.sports_day"),
            ("When is the senior prom this year?", "school_dates.prom"),
            ("What week is spring break for our district?", "school_dates.spring_break"),
            ("When does Christmas break start for high school students?", "school_dates.winter_break"),
            ("When is Thanksgiving break at my daughter's school?", "school_dates.thanksgiving_break"),
            ("Any idea when the February half term is?", "school_dates.half_term"),
            ("When do schools let out for the summer?", "school_dates.last_day"),
            ("When do we go back to school in the fall?", "school_dates.first_day"),
            ("What time does the school day end?", "school_dates.hours"),
            ("When is commencement at my university?", "school_dates.graduation"),
            ("When is the winter formal?", "school_dates.dance"),
            ("Our school's homecoming is soon. When is it?", "school_dates.homecoming"),
            ("When is spirit week?", "school_dates.spirit_week"),
            ("When is the next ACT test?", "school_dates.act"),
            ("When are GCSE exams this year?", "school_dates.gcse"),
            ("When is our science fair?", "school_dates.science_fair"),
            ("When is back to school night at the elementary school?", "school_dates.back_to_school_night"),
            ("When do progress reports come out?", "school_dates.report_cards"),
            ("When are school photos?", "school_dates.picture_day"),
            ("When is my chemistry quiz?", "school_dates.class_test"),
        ]
        for msg, want in cases:
            self.assertEqual(note(msg), want, msg)

    def test_near_misses(self):
        for msg in ["What's the best time to ask my girlfriend to prom?",
                    "When did graduation gowns become a tradition?",
                    "When do you move the tassel at graduation?",
                    "When are the midterm elections this year?",
                    "When is my driving test?",
                    "When do kids usually start kindergarten?",
                    "When should I start planning the graduation party?",
                    "Any tips for field day games?"]:
            self.assertFalse(note(msg).startswith("school_dates."), msg)


if __name__ == "__main__":
    unittest.main()
