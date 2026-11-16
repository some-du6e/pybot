"""Work: job interviews (preparation, common questions, what to wear, follow-up, nerves).

The plain entry is general preparation; narrower entries add an `also` group. Interviews that
are not the user's own job interview (college, visa, podcast, hiring someone) are excluded,
and so are rejections, which job_search.py answers."""

INTERVIEW = ["interview", "interviews", "interviewing", "interviewer", "interviewers", "job interview",
             "job interviews"]
NOT_INTERVIEW = ["informational interview", "informational interviews", "information interview",
                 "college interview", "school interview", "admission", "admissions", "visa", "podcast",
                 "celebrity", "interview someone", "interview a", "interview candidates",
                 "interviewing candidates", "conduct an interview", "conducting interviews", "conduct interviews",
                 "rejected", "rejection", "did not get the job", "turned down", "star method"]


def _iv(key, also, answer, extra_not=()):
    return {"id": "work.interview." + key, "any": INTERVIEW, "also": [also] if also else [],
            "not": NOT_INTERVIEW + list(extra_not), "answers": [answer]}


_SALARY = ("Research the range for the role first on Glassdoor, Payscale or LinkedIn Salary. If they ask early, you "
           "can say you'd like to learn more about the role before naming a number; otherwise give a range with "
           "your real target near the bottom, like \"Based on my research, roles like this pay $55,000 to "
           "$65,000.\"")

_WEAKNESS = ("For strengths, name two that match the job and back each with a quick example. For a weakness, pick "
             "a real but manageable one and show how you're working on it, like \"I used to over-prepare, so now I "
             "set time limits on drafts.\" Avoid clichés like \"I'm a perfectionist\" or \"I work too hard.\"")

ASK_THEM = ["questions to ask", "questions should i ask", "questions can i ask", "ask the interviewer",
            "ask the employer", "ask the hiring manager", "ask them", "ask at the end", "questions for the interviewer",
            "questions for them", "what should i ask", "what can i ask", "what to ask", "any questions for"]

ENTRIES = [
    _iv("prepare", None,
        "Research the company and the role, then practice answers to common questions out loud, using the STAR "
        "method (situation, task, action, result) for questions about your experience. Prepare two or three "
        "questions to ask them, plan your outfit and route the night before, and aim to arrive about 10 minutes "
        "early."),
    _iv("common_questions", ["common questions", "common interview questions", "typical questions",
                             "usual questions", "what questions", "which questions", "questions will",
                             "questions might", "questions do", "questions are", "questions to expect",
                             "questions should i expect", "questions to prepare", "questions they ask",
                             "be asked", "get asked", "they ask", "will they ask", "might they ask", "expect"],
        "Expect \"Tell me about yourself,\" \"Why do you want this job?\", \"What are your strengths and "
        "weaknesses?\", \"Tell me about a time you handled a challenge or a conflict,\" and \"Where do you see "
        "yourself in five years?\" Prepare a short story for each using the STAR method: situation, task, "
        "action, result.",
        ASK_THEM + ["should i ask", "can i ask"]),
    _iv("ask_them", ASK_THEM,
        "Good ones are \"What does a typical day look like in this role?\", \"What would success look like in "
        "the first 90 days?\", \"What do you enjoy most about working here?\" and \"What are the next steps?\" "
        "Save questions about salary and vacation for after an offer unless they bring it up."),
    _iv("what_to_wear", ["wear", "wearing", "dress", "dressed", "dressing", "outfit", "outfits", "attire",
                         "clothes", "clothing", "suit", "shoes", "tie", "look professional"],
        "Aim one step dressier than what people wear there day to day. For a corporate job that means a dark "
        "suit or a blazer with tailored trousers or a skirt, a pressed shirt or blouse (a tie for men) and "
        "polished shoes; for a casual workplace, smart business casual like chinos and a button-down works. "
        "Make sure it's clean, fits well and feels comfortable."),
    _iv("follow_up", ["thank you", "thank you note", "thank you email", "follow up", "following up", "followup",
                      "after the interview", "after an interview", "after my interview", "hear back", "heard back",
                      "hearing back", "not heard", "no response", "how long until", "how long does it take",
                      "how long should i wait", "waiting to hear", "call back", "callback"],
        "Send a short thank-you email within 24 hours: thank them for their time, mention something specific you "
        "discussed, and restate your interest. If you haven't heard back by the date they gave, or after about a "
        "week, a polite one-line follow-up asking about the timeline is perfectly normal."),
    _iv("nerves", ["nervous", "anxious", "anxiety", "nerves", "scared", "afraid", "calm", "stress", "stressed",
                   "stressful", "panic", "confident", "confidence", "worried", "freaking out"],
        "Nerves are normal and interviewers expect a few. Practice your answers out loud, ideally in a mock "
        "interview with a friend, plan to arrive early, and take a slow breath before you answer; it's fine to "
        "pause and think. They invited you because your application impressed them, so treat it as a two-way "
        "conversation about whether the job fits you."),
    _iv("about_yourself", ["tell me about yourself", "about yourself", "introduce myself", "introduce yourself",
                           "talk about myself", "describe yourself", "describe myself"],
        "Keep it to about a minute and use a present, past, future shape: what you do now, one or two past "
        "experiences or wins that matter for this role, and why you want this job. Skip personal details and "
        "don't recite your whole resume."),
    _iv("strengths_weaknesses", ["weakness", "weaknesses", "strength", "strengths", "greatest weakness"], _WEAKNESS),
    _iv("video_phone", ["video", "zoom", "virtual", "online interview", "interview online", "phone interview",
                        "phone screen", "over the phone", "on the phone", "webcam", "camera", "microsoft teams",
                        "skype", "google meet"],
        "Test your camera, mic and internet beforehand, sit facing a window or lamp with a tidy background, and "
        "close other apps and notifications. Look at the camera when you speak, dress as you would in person, "
        "and keep your resume and a few notes beside the screen. On a phone interview, find a quiet spot and "
        "smile while you talk; it comes through in your voice."),
    _iv("what_to_bring", ["bring", "take with", "carry", "pack"],
        "Bring a few printed copies of your resume, a list of references, a notepad and pen, your ID, and a "
        "portfolio or work samples if they fit the role. Have the interviewer's name, the address and your list "
        "of questions handy, and put your phone on silent."),
    _iv("salary", ["salary", "pay", "expectations", "expected salary", "compensation", "how much money", "wage",
                   "wages"], _SALARY),
    _iv("arrival", ["early", "arrive", "arrival", "on time", "late", "what time"],
        "Arrive 10 to 15 minutes early; much earlier can put pressure on the interviewer, so wait nearby if you "
        "get there sooner. If something comes up and you'll be late, call or email as soon as you know, "
        "apologize briefly and give your new arrival time."),
    _iv("body_language", ["body language", "eye contact", "handshake", "posture", "fidget", "fidgeting"],
        "Greet everyone with a smile and a firm handshake, sit up straight, keep natural eye contact and nod "
        "while they talk. Keep your hands relaxed on the table or in your lap, and avoid fidgeting with your "
        "phone, pen or hair."),
    _iv("second_round", ["second interview", "final interview", "second round", "final round", "next round",
                         "third interview"],
        "A second interview usually goes deeper: you may meet more of the team or senior managers, get more "
        "detailed or technical questions, and sometimes a task or presentation. Review what you discussed the "
        "first time, prepare fresh examples, and ask sharper questions about the team and the first few months; "
        "being invited back is a good sign."),
    _iv("panel_group", ["panel", "group interview"],
        "In a panel interview, greet each person, look at whoever asked the question but include the others as "
        "you answer, and note everyone's names so you can thank them individually afterward. In a group "
        "interview with other candidates, share ideas, listen and build on others' points rather than talking "
        "over them."),
    {"id": "work.interview.mistakes",
     "any": INTERVIEW,
     "also": [["mistakes", "mistake", "avoid", "red flags", "not to do", "not say", "never say", "should not say",
               "should not do", "do not say", "do not do", "worst thing", "turn off", "turn offs"]],
     "not": NOT_INTERVIEW,
     "answers": ["The most common mistakes are arriving late or unprepared, knowing little about the company, rambling "
                 "instead of giving clear examples, criticizing a former boss, and having no questions at the end. "
                 "Also avoid checking your phone, bringing up salary too early, and forgetting a thank-you email "
                 "afterward."]},
    {"id": "work.interview.why_you_left",
     "any": ["why i left", "why you left", "why did you leave", "reason for leaving", "reasons for leaving",
             "left my last job", "leaving my last job", "left my previous job", "leaving my current job",
             "why i am leaving", "why i want to leave", "fired from my last job"],
     "also": [["explain", "answer", "say", "tell", "interview", "interviews", "employer", "employers", "asked",
               "ask", "question", "respond"]],
     "answers": ["Keep it short, honest and positive, and point forward: \"I learned a lot there, but I want more "
                 "chances to grow in project management, which is why this role appeals to me.\" If you were let go, "
                 "say so in a sentence and focus on what you learned, and never criticize a former boss or team."]},
    {"id": "work.interview.why_here",
     "any": ["why do you want to work here", "why do you want this job", "why should we hire you",
             "why should i hire you", "why this company", "why do you want to work for us",
             "why do you want to work for", "why are you interested in this"],
     "answers": ["Connect three things: something specific you admire about the company (a product, its mission or its "
                 "growth), how the role fits your skills, and what you want to learn there. For \"Why should we hire "
                 "you?\", give your two strongest qualifications for this exact job with a quick example of each."]},
    {"id": "work.interview.salary_expectations",
     "any": ["salary expectations", "salary expectation", "expected salary", "desired salary", "salary requirements",
             "salary range should i", "what salary should i ask", "how much should i ask for"],
     "not": ["raise", "promotion"],
     "answers": [_SALARY]},
    {"id": "work.interview.weakness_question",
     "any": ["greatest weakness", "biggest weakness", "weakness question", "weaknesses question", "greatest strength",
             "biggest strength", "my weaknesses", "my weakness", "my strengths", "strengths and weaknesses question"],
     "also": [["interview", "interviews", "job", "answer", "employer", "employers", "hiring", "question", "asked",
               "ask me", "say"]],
     "answers": [_WEAKNESS]},
    {"id": "work.interview.star_method",
     "any": ["star method", "star technique", "star format", "star approach", "star response", "star answers"],
     "answers": ["STAR stands for Situation, Task, Action, Result. Set up the situation and your task in a sentence "
                 "or two, spend most of the answer on the specific actions you took, then finish with the result, "
                 "ideally with a number, like \"we cut complaints by 30%.\" It fits any \"Tell me about a time "
                 "when...\" question."]},
]
