"""Work: resumes, CVs and cover letters.

"resume" is also a verb ("resume running after an injury"), so the triggers are noun forms
("my resume", "a resume", "resume tips"). The plain entry answers "what should I include";
narrower entries (length, gaps, skills...) add an `also` group and outrank it."""

RESUME = ["my resume", "a resume", "your resume", "the resume", "his resume", "her resume", "our resumes",
          "new resume", "good resume", "strong resume", "resume tips", "resume writing", "resume template",
          "resume templates", "resume format", "resume builder", "resume should", "resume look",
          "resume stand out", "on a resume", "on my resume", "resumes for", "write resumes", "cv", "my cv",
          "a cv", "curriculum vitae"]
NOT_RESUME = ["cv joint", "cv joints", "cv axle", "cv boot", "school resumes", "class resumes",
              "cover letter", "cover letters"]

COVER = ["cover letter", "cover letters", "covering letter", "letter of application", "application letter",
         "motivation letter", "motivational letter"]


def _resume(key, also, answer, extra_not=()):
    return {"id": "work.resume." + key, "any": RESUME, "also": [also] if also else [],
            "not": NOT_RESUME + list(extra_not), "answers": [answer]}


def _cover(key, also, answer):
    return {"id": "work.cover_letter." + key, "any": COVER, "also": [also] if also else [],
            "answers": [answer]}


ENTRIES = [
    _resume("basics", None,
            "A strong resume has your contact details, a two- or three-line summary, your work experience in "
            "reverse order with results (\"cut wait times by 20%\" beats a list of duties), your key skills, and "
            "education or certifications. Keep it to one page unless you have 10+ years of experience, and "
            "tailor it to each job by mirroring keywords from the posting."),
    _resume("length", ["how long", "length", "how many pages", "one page", "1 page", "two pages", "2 pages",
                       "page long", "pages long", "too long", "multiple pages", "how many years"],
            "One page is the standard for most people, especially with under 10 years of experience; two pages "
            "is fine for senior roles or long careers, and academic CVs can run longer. Recruiters skim a resume "
            "in seconds, so cut older or unrelated jobs and focus on the last 10 to 15 years."),
    _resume("tailoring", ["tailor", "tailoring", "tailored", "customize", "customise", "each job", "every job",
                          "specific job", "job description", "job posting", "job ad", "stand out", "ats",
                          "applicant tracking", "keywords", "get noticed", "get past", "get more interviews",
                          "no callbacks", "not getting interviews"],
            "Mirror the job posting: use its key skills and wording in your summary and bullet points, since many "
            "employers screen resumes with applicant tracking software that scans for those keywords. Put your "
            "most relevant experience first, cut what doesn't fit, and back each claim with a number, like "
            "\"handled 60 calls a day\" or \"grew sales 15%.\""),
    _resume("action_verbs", ["action verb", "action verbs", "action word", "action words", "verbs",
                             "power words", "buzzwords", "words to use", "what words", "which words",
                             "describe my experience", "describe my job", "describe my duties", "bullet points",
                             "bullet point", "phrases"],
            "Start each bullet with a strong action verb, such as led, managed, built, launched, improved, "
            "increased, reduced, negotiated, designed or trained, and pair it with a result, like \"Reduced order "
            "errors by 15% by redesigning the checklist.\" Skip weak openers like \"responsible for\" and empty "
            "buzzwords like \"hard worker\" or \"team player.\""),
    _resume("gap", ["gap", "gaps", "time off", "break in", "career break", "unemployed", "unemployment",
                    "time out", "not worked", "have not worked", "stay at home", "years off", "year off"],
            "Be honest and brief: list the gap with a one-line reason like caregiving, health, travel or study, "
            "and include anything you did during it, such as courses, freelance work or volunteering. In "
            "interviews, explain it in a sentence and move on to why you're ready now; gaps are common and most "
            "employers won't dwell on them."),
    _resume("no_experience", ["no experience", "no work experience", "first resume", "first job",
                              "never had a job", "never worked", "little experience", "not much experience",
                              "high school", "teen", "teenager", "student", "students", "graduate",
                              "graduating", "recent grad", "college"],
            "With little work experience, lead with education and skills, then add anything that shows "
            "responsibility: part-time jobs, volunteering, school projects, clubs, sports, babysitting or "
            "freelance work. A short objective line naming the job you want helps, and one page is plenty."),
    _resume("format", ["format", "formatting", "template", "templates", "layout", "font", "fonts", "design",
                       "pdf", "look like", "should it look", "style"],
            "Use a clean reverse-chronological layout: name and contact details at the top, then summary, "
            "experience, skills and education, with clear headings and a simple font like Calibri, Arial or "
            "Garamond at 10 to 12 points. Save it as a PDF unless the posting asks for Word, and skip photos, "
            "graphics and text boxes that applicant tracking software can't read."),
    _resume("skills", ["skills", "skill"],
            "List 6 to 10 skills that match the posting, mostly hard skills like software, tools, languages and "
            "certifications (Excel, Salesforce, Spanish, forklift certified), plus a couple of soft skills such as "
            "leadership or customer service that your bullet points back up. Put the skills the job ad mentions "
            "first."),
    _resume("references", ["references", "reference"],
            "Leave references off the resume itself; \"references available upon request\" is outdated too. Keep "
            "a separate page with two or three references, usually former managers or colleagues who've agreed, "
            "with their title, phone and email, ready to send when an employer asks."),
    _resume("summary", ["summary", "objective", "profile", "about me", "personal statement"],
            "A resume summary is two or three lines at the top saying who you are, your strongest skills and what "
            "you bring, for example: \"Customer service lead with 5 years in retail, known for cutting complaints "
            "and training new hires.\" Use an objective instead only for a first job or a career change, naming "
            "the role you want."),
    _resume("hobbies", ["hobbies", "hobby", "interests"],
            "Add hobbies only if you have room and they show something useful for the job, like running "
            "marathons (discipline), coding side projects for a tech role, or leading a club (leadership). One "
            "short line at the bottom is enough, and skip generic ones like reading or watching movies."),
    _resume("photo", ["photo", "picture", "headshot", "selfie"],
            "In the US, UK and Canada, leave the photo off: most employers prefer that to avoid bias, and photos "
            "can confuse applicant tracking software. In parts of Europe, Asia and the Middle East a professional "
            "headshot on a CV is still common, so follow the norm for the country you're applying in."),
    {"id": "work.resume.mistakes",
     "any": RESUME + ["resume mistakes", "resume errors", "resume red flags", "resume mistake"],
     "also": [["mistakes", "mistake", "errors", "avoid", "red flags", "wrong", "not to include", "not to put",
               "should not", "do not put", "never put", "leave off", "not put", "should i not", "not include"]],
     "not": NOT_RESUME,
     "answers": ["The most common mistakes are typos, one generic resume sent to every job, listing duties instead of "
                 "results, an unprofessional email address, and going past two pages. Also leave off photos, your "
                 "age or marital status, salary history, and \"references available upon request.\""]},
    {"id": "work.resume.vs_cv",
     "any": RESUME + ["resume", "resumes"],
     "also": [["cv", "cvs", "curriculum vitae"], ["same", "difference", "different", "vs", "versus", "compare",
                                                    "or a", "instead", "mean"]],
     "not": NOT_RESUME,
     "answers": ["In the US and Canada, a resume is a one- or two-page summary tailored to each job, while a CV is "
                 "a longer, complete record used for academic, research and medical roles, listing publications, "
                 "presentations and grants. In the UK, Ireland and much of Europe, \"CV\" simply means what "
                 "Americans call a resume."]},

    _cover("basics", None,
           "A good cover letter fits on one page in three or four short paragraphs: open with the job title and "
           "why this company interests you, give two or three achievements that match what the posting asks "
           "for, then close by saying you'd welcome an interview. Address the hiring manager by name if you can "
           "find it, and write a fresh one for each job."),
    _cover("needed", ["do i need", "do i really need", "is it necessary", "necessary", "required", "worth it",
                      "still matter", "still need", "still necessary", "bother", "skip", "do employers read",
                      "does anyone read", "optional", "important"],
           "Send one whenever the posting asks for it or allows it, and especially for a career change, a gap, or "
           "a job you really want, since many hiring managers still read them. When it's optional and you're "
           "applying widely, a short tailored letter beats a generic one, so keep a template and rewrite the "
           "middle paragraph for each job."),
    _cover("length", ["how long", "length", "how many words", "one page", "how many paragraphs", "too long"],
           "Keep it under one page, around 250 to 400 words in three or four paragraphs. Hiring managers skim, so "
           "lead with why you fit the role and cut anything that just repeats your resume."),
    _cover("opening", ["start", "begin", "beginning", "open", "opening", "first sentence", "first line",
                       "address", "addressed", "dear", "greeting", "salutation", "to whom it may concern"],
           "Address it to the hiring manager by name, like \"Dear Ms. Patel,\" if you can find it on LinkedIn or "
           "the company site, otherwise \"Dear Hiring Manager.\" Then open with the exact job title and one "
           "strong reason you fit, such as a relevant achievement, instead of \"My name is...\""),
    _cover("closing", ["end", "ending", "close", "closing", "sign off", "conclude", "conclusion",
                       "last paragraph", "final paragraph"],
           "End by restating your interest and what you'd bring, then ask for the next step: \"I'd welcome the "
           "chance to discuss how I can help your team. Thank you for your time and consideration.\" Sign off "
           "with \"Sincerely\" or \"Best regards\" and your full name, phone number and email."),
]
