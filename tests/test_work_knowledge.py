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

    def test_field_types_asked_as_information(self):
        # The field sits inside the phrase ("types of healthcare jobs") and the ask points back. Any of the
        # field's three rows (plain, _options, _list) carries the same answer.
        for msg, field in [
            ("Hospital jobs have always interested me. Could you tell me more?", "healthcare"),
            ("I'd like some info on bank jobs, what kinds are there?", "finance"),
            ("Can you tell me about different types of IT jobs?", "tech"),
            ("What kinds of government jobs are out there?", "government"),
            ("I'm interested in learning about engineering careers. Can you tell me about them?", "engineering"),
            ("I'm thinking about getting a factory job. What kinds of positions are there?", "manufacturing"),
        ]:
            with self.subTest(msg=msg):
                self.assertIn(entry(msg), ["work.jobs." + field + s for s in ("", "_options", "_list")])
        for msg in ("Can you tell me about different types of yoga?", "I'm learning about different kinds of tea."):
            with self.subTest(msg=msg):
                self.assertFalse(entry(msg).startswith("work.jobs"))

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
            ("How much notice should I give when I resign?", "work.rights.notice"),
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

    def test_becoming(self):
        self.check([
            ("What do I have to do to become a registered nurse?", "work.become.nurse"),
            ("How long does it take to become a nurse practitioner?", "work.become.nurse_practitioner"),
            ("My nephew wants to be an electrician. Where does he start?", "work.become.electrician"),
            ("What qualifications do teachers need?", "work.become.teacher"),
            ("Is law school the only way to be a lawyer?", "work.become.lawyer"),
            ("How hard is it to become an airline pilot?", "work.become.pilot"),
            ("How do I get my CDL to drive trucks?", "transport.car_owner.truck_driver_career"),
        ])

    def test_more_fields_and_situations(self):
        self.check([
            ("Which jobs let you travel a lot?", "work.jobs.travel"),
            ("I'm really good at math. What careers are there for me?", "work.jobs.math"),
            ("What kinds of jobs involve working with children?", "work.jobs.childcare"),
            ("Just finished college and I'm a recent grad. How do I land my first job?", "work.search.new_grad"),
            ("How do people get hired when they have no experience at all?", "work.search.no_experience"),
            ("Where can I find a good mentor for my career?", "work.career.mentor"),
            ("Why is my take home pay so much lower than my salary?", "work.pay.paycheck"),
            ("Any tips to prepare for my annual review?", "work.pay.performance_review"),
            ("I'd like to start a small business selling candles. What are the first steps?",
             "work.career.start_business"),
            ("I'm returning to work after ten years at home with my kids. Any advice?", "work.career.return_to_work"),
        ])

    def test_applications_and_tough_questions(self):
        self.check([
            ("What should I avoid doing in a job interview?", "work.interview.mistakes"),
            ("What should I not put on a resume?", "work.resume.mistakes"),
            ("It's been ten days since I sent my application and the company hasn't replied. Do I follow up?",
             "work.search.application_follow_up"),
            ("What's a good reason for leaving my current job that I can give employers?",
             "work.interview.why_you_left"),
            ("How do I answer why should we hire you?", "work.interview.why_here"),
            ("What should I say when they ask for my salary expectations?", "work.interview.salary_expectations"),
            ("Which skills are employers looking for these days?", "work.search.skills_employers_want"),
            ("Is it worth applying if I'm underqualified for the job?", "work.search.qualifications_gap"),
            ("I got an offer but I'm still waiting to hear back from another company I liked more.",
             "work.offer.waiting_on_another"),
            ("Any advice for making friends at my new job?", "work.first_day.impression"),
        ])

    def test_options_skills_and_search_situations(self):
        self.check([
            ("What skills would I need to get a job in software?", "work.skills.tech"),
            ("Which skills are needed for a career in accounting?", "work.skills.finance"),
            ("I'd love a job in healthcare but not as a nurse. What other options do I have?",
             "work.jobs.healthcare_options"),
            ("What are some well-paid office jobs?", "work.jobs.business_list"),
            ("What are some outdoor jobs for someone who loves nature?", "work.jobs.environment_list"),
            ("What are some common work from home jobs?", "work.remote.find"),
            ("How does a staffing agency work for job seekers?", "work.search.temp_agencies"),
            ("Are there jobs that will train me on the job?", "work.search.on_the_job_training"),
            ("How do I find local jobs in my town?", "places.jobs"),
            ("Which career would suit an organized, detail-oriented person?", "work.career.choose_path"),
            ("Is freelancing worth it? What are the downsides?", "work.side.freelancing_pros_cons"),
            ("I work remotely now. What do I need for a good home office setup?", "home.room.home_office"),
        ])

    def test_job_titles_glossary(self):
        self.check([
            ("Can you tell me what a paralegal does?", "glossary.does:paralegal"),
            ("What is an actuary?", "glossary.def:actuary"),
            ("What does a phlebotomist do?", "glossary.does:phlebotomist"),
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
            "I want to work out three times a week. Where do I start?",
            "My homework takes forever, any tips?",
            "Does this recipe work with gluten-free flour?",
            "How do I organize my workspace at home?",
            "What jobs do white blood cells do in the body?",
            "Where can I buy a gift certificate?",
            "How should I promote my bakery on social media?",
            "What is a good certificate of deposit rate?",
            "Does a vet need to see my dog for a small cut?",
            "I'm dressing up as a doctor for Halloween. Any costume ideas?",
            "I work as a nurse and I'm always exhausted after my shifts.",
            "When can I go back to work after having the flu?",
            "How do I hire a good plumber for my bathroom?",
            "What jobs did people have in ancient Rome?",
            "Can you enlist my help with a math problem?",
            "When can I resume my workout after a cold? What mistakes should I avoid?",
            "I applied to college two weeks ago and haven't heard back.",
            "My visa application has no response yet. Should I follow up?",
            "I'm planning a trip to Rome and want to stay in a hotel. What are some options?",
            "I work in healthcare and need better health insurance. What are my options?",
            "What are some good shoes for working in a hospital?",
            "What are some common yoga positions for fitness?",
            "What are some good role models in sports?",
            "I'm interested in medicine, but I don't want to be a doctor. What else is there?",
        ]:
            with self.subTest(msg=msg):
                self.assertFalse(entry(msg).startswith("work."), entry(msg))


if __name__ == "__main__":
    unittest.main()
