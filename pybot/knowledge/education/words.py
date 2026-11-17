"""Trigger words shared by the education knowledge files (this file has no ENTRIES)."""

from ..family.words import KIDS

# The kinds of test a study ask can be about.
TEST = ["test", "tests", "exam", "exams", "quiz", "quizzes", "final", "finals", "midterm", "midterms",
        "examination", "examinations", "test day", "exam day"]
# Words that put a message in school or college.
STUDY = ["study", "studying", "studies", "school", "schoolwork", "homework", "class", "classes", "college",
         "university", "student", "students", "exam", "exams", "test", "tests", "grades", "course", "courses",
         "semester", "assignments", "revision", "revising", "lectures"]
# Asks for advice or a method.
HOWTO = ["how", "tips", "tip", "advice", "ideas", "suggest", "suggestions", "suggestion", "recommend", "help",
         "best way", "ways to", "should i", "what should", "what can i", "strategies", "strategy", "any good"]
# A teacher talking about their own class.
TEACHER = ["i am a teacher", "as a teacher", "i teach", "my students", "my class", "my classroom", "my pupils",
           "teaching", "new teacher", "student teacher", "substitute teacher", "my lessons", "my lesson"]
# A parent talking about their child.
MY_KID = ["my son", "my daughter", "my child", "my kid", "my kids", "my children", "my teen", "my teenager",
          "my son's", "my daughter's", "my child's", "my kid's", "my stepson", "my stepdaughter", "our son",
          "our daughter", "our child", "our kids", "i am a parent", "as a parent"]

__all__ = ["KIDS", "TEST", "STUDY", "HOWTO", "TEACHER", "MY_KID"]
