import unittest

from pybot import Bot


def entry(msg):
    return Bot(seed=3).respond(msg).note or ""


class WorkKnowledgeTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(entry(msg), want)

    def test_job_fields(self):
        self.check([
            ("I'd like to work at a supermarket. What kinds of jobs do stores have?", "work.jobs.retail"),
            ("What are the main roles in a hospital?", "work.jobs.healthcare"),
            ("Which careers are available in the tech industry?", "work.jobs.tech"),
            ("What types of jobs are there in hospitality?", "work.jobs.hospitality"),
            ("I want to be an electrician or plumber. What other jobs are in the skilled trades?", "work.jobs.trades"),
            ("No clue what I want to do yet. What are the common job categories?", "work.jobs.categories"),
            ("What are some high paying careers?", "work.jobs.high_paying"),
            ("What jobs can I get without a degree?", "work.jobs.no_degree"),
        ])

    def test_resumes_and_cover_letters(self):
        self.check([
            ("My CV is ancient. What should a resume include these days?", "work.resume.basics"),
            ("Is two pages too long for a resume?", "work.resume.length"),
            ("How do I explain a two year gap on my resume?", "work.resume.gap"),
            ("Which action verbs look good on a resume?", "work.resume.action_verbs"),
            ("Is a CV the same thing as a resume?", "work.resume.vs_cv"),
            ("How do I start a cover letter?", "work.cover_letter.opening"),
        ])

    def test_interviews(self):
        self.check([
            ("Got an interview at a bank next week, how should I prepare?", "work.interview.prepare"),
            ("What should I wear to my job interview?", "work.interview.what_to_wear"),
            ("What questions should I ask the interviewer at the end?", "work.interview.ask_them"),
            ("Should I send a thank you email after the interview?", "work.interview.follow_up"),
            ("I get so nervous before interviews. Help!", "work.interview.nerves"),
            ("How do I answer the greatest weakness question?", "work.interview.weakness_question"),
            ("Which strengths should I mention during an interview?", "work.interview.strengths_weaknesses"),
            ("How do I use the STAR method to answer interview questions?", "work.interview.star_method"),
        ])

    def test_search_offers_and_pay(self):
        self.check([
            ("Which websites are best for finding a job?", "work.search.where_to_look"),
            ("I keep getting rejected after applying to jobs.", "work.search.rejection"),
            ("Any tips for a career fair next week?", "work.search.job_fair"),
            ("How can I negotiate a higher salary in my job offer?", "work.offer.negotiate"),
            ("What's the best way to ask for a pay raise?", "work.pay.raise"),
            ("How do I get promoted at work?", "work.pay.promotion"),
            ("How much notice should I give when I resign?", "work.leave.resign"),
        ])

    def test_careers_and_certifications(self):
        self.check([
            ("I can't figure out which career is right for me.", "work.career.choose_path"),
            ("I'm 35 and thinking about a career change into teaching.", "work.career.change"),
            ("What certifications are good for a career in IT?", "work.cert.it"),
            ("Is the PMP certification worth it for a project manager?", "work.cert.project_management"),
            ("Which certificates help you get a job in healthcare?", "work.cert.healthcare"),
        ])

    def test_schedules_workplaces_and_new_job(self):
        self.check([
            ("How many hours count as full-time?", "work.schedule.full_time"),
            ("What's the difference between full-time and part-time jobs?", "work.schedule.full_vs_part"),
            ("What are standard working hours for an office job?", "work.schedule.office_hours"),
            ("How does overtime pay work for hourly employees?", "work.schedule.overtime"),
            ("What types of workplace environments are there?", "work.workplace.types"),
            ("Is it a good idea to rent a desk in a coworking space?", "work.workplace.coworking"),
            ("Could I ask my manager to let me work from home two days a week?", "work.remote.ask"),
            ("Any tips for staying productive while working from home?", "work.remote.tips"),
            ("What should I expect on my first day at a new job?", "work.first_day.expect"),
            ("What are some good summer jobs for teenagers?", "work.side.student_jobs"),
        ])

    def test_near_misses_stay_out_of_work(self):
        for msg in [
            "When can I resume running after a sprained ankle?",
            "My car's CV joint makes a clicking noise.",
            "What should my son expect on his first day of school?",
            "How do I raise kids to be kind?",
            "How does overtime work in a hockey game?",
            "I'm thinking about hiring a professional organizer. What do they do?",
            "My home network keeps dropping. Any tips?",
            "What are the benefits of walking to work?",
            "I want to work out three times a week. Where do I start?",
            "My homework takes forever, any tips?",
            "Does this recipe work with gluten-free flour?",
            "How do I organize my workspace at home?",
            "What jobs do white blood cells do in the body?",
            "Where can I buy a gift certificate?",
            "How should I promote my bakery on social media?",
            "What is a good certificate of deposit rate?",
        ]:
            with self.subTest(msg=msg):
                self.assertFalse(entry(msg).startswith("work."), entry(msg))


if __name__ == "__main__":
    unittest.main()
