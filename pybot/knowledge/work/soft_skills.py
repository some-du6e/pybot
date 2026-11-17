"""Work: getting better at a professional skill. Leadership, problem solving, critical thinking,
adaptability, teamwork, creativity, decision making, emotional intelligence, work ethic,
attention to detail, organization, technical skills, motivation, confidence and goal setting.

Each entry needs the skill and a get-better or trouble ask ("improve", "tips", "I'm having
trouble..."). A definition ask ("What does adaptability mean in a work setting?") is left to the
glossary, whose soft-skill terms end with one way to practice. Communication skills are in
relationships.py; time management, focus and deadlines in productivity.py."""

from ._people import FAMILY, IMPROVE, SCHOOL, SPORT, WORK

HELP = IMPROVE + ["trouble", "struggl*", "hard time", "hard for me", "difficult for me", "not good at", "bad at",
                  "help me", "need help", "any tips", "any advice", "any suggestions", "what can i do",
                  "what should i do", "lack", "lacking", "weak", "weakness"]
DEFINE = ["mean", "means", "meaning", "definition", "define", "what is a", "what is an", "what are soft skills",
          "what are hard skills", "examples of", "difference between", "vs", "versus"]
NOT_SKILL = DEFINE + FAMILY + SCHOOL + SPORT + ["resume*", "cv", "interview*", "cover letter*"]


def _skill(key, names, answer, gate=None, extra_not=(), weight=0.0):
    also = [HELP] + ([gate] if gate else [])
    return {"id": "work.softskill." + key, "any": names, "also": also, "not": NOT_SKILL + list(extra_not),
            "weight": weight, "answers": [answer]}


ENTRIES = [
    _skill("leadership",
           ["leadership", "leadership skill*", "better leader", "good leader", "great leader", "effective leader",
            "lead a team", "leading a team", "lead people", "leading people", "lead others", "people management",
            "management skills", "managerial skills", "manage people better", "leader at work"],
           "Start leading before you have the title: run a small project or meeting, mentor a newer colleague, and "
           "volunteer to fix a problem nobody owns. Good leaders listen more than they talk, set clear goals, give "
           "credit and own their mistakes, so ask a few people for honest feedback on how you come across. Do you "
           "manage people now, or are you working toward it?",
           extra_not=["leadership style*", "types of leadership", "leadership position* in", "student council",
                      "class president", "makes a good", "make a good", "makes a great", "qualities of", "traits of",
                      "leadership qualities", "skills does a good", "project management", "manage projects",
                      "managing projects"]),
    {"id": "work.softskill.good_leader_traits",
     "any": ["makes a good leader", "make a good leader", "makes a great leader", "qualities of a good leader",
             "qualities of a leader", "leadership qualities", "traits of a good leader", "good leader qualities",
             "makes a good manager", "qualities of a good manager", "makes a good boss", "qualities of a good boss",
             "makes someone a good leader", "skills does a good leader", "skills of a good leader"],
     "not": FAMILY + SCHOOL + SPORT + ["kid*", "child*", "student*"],
     "weight": 0.1,
     "answers": ["Good leaders set a clear direction and explain why, listen before deciding, and treat people fairly. "
                 "They give credit publicly and feedback privately, stay calm under pressure, keep their word and own "
                 "their mistakes. Most of it can be learned by practicing on small projects and asking for feedback. "
                 "Are you stepping into a leadership role?"]},
    _skill("negotiation",
           ["negotiat*", "bargain*", "haggl*", "win win", "reach an agreement", "make a deal", "close a deal",
            "closing deals"],
           "Prepare first: know what you want, your walk-away point and what the other side cares about. In the room, ask "
           "open questions, listen more than you talk, and trade rather than give in ('If we move the deadline, I can add "
           "the extra report'); a pause after you make an offer is your friend. What are you negotiating, a deal, a "
           "deadline or something else?",
           gate=WORK, extra_not=["salary", "raise", "pay", "job offer", "offer letter", "car", "rent", "lease",
                                 "house", "price of a", "kids", "hostage"]),
    _skill("project_management",
           ["project management", "manage projects", "managing projects", "manage a project", "managing a project",
            "run projects", "running projects", "lead a project", "leading a project", "project manager skills",
            "keep projects on track", "keep a project on track", "projects on time"],
           "Start every project by writing down the goal, the deadline and who owns each piece, then break the work into "
           "tasks on a shared board like Trello, Asana or a simple spreadsheet. Hold a short weekly check-in, flag risks "
           "early and send stakeholders a few lines of status each week; the Google Project Management Certificate or "
           "the CAPM is a good next step. What kind of projects do you run?",
           extra_not=["school project*", "science project*", "home project*", "diy", "renovation"]),
    _skill("writing",
           ["writing skills", "write better", "writing at work", "business writing", "professional writing",
            "writing for work", "write more clearly", "clearer writing", "write reports", "writing reports",
            "report writing", "writing skill", "write clearly", "better writer"],
           "Lead with the point: put your main message or request in the first sentence, then the details. Keep sentences "
           "short, cut filler words, use bullets for lists and steps, and reread once aloud before sending; tools like "
           "Grammarly or Hemingway Editor flag long or unclear sentences. What do you write most at work, emails or "
           "reports?",
           gate=WORK, extra_not=["essay*", "novel", "story", "stories", "poem*", "creative writing", "fiction", "blog",
                                 "handwriting", "kid*", "cover letter*", "resume*"]),
    _skill("problem_solving",
           ["problem solving", "problem solver", "solve problems", "solving problems", "problem solving skill*",
            "troubleshooting skill*", "solve problems at work", "fix problems", "solve issues"],
           "Start by defining the problem in one clear sentence, then find the root cause by asking 'why?' a few "
           "times (the 5 Whys). List two or three possible fixes, pick one, try it on a small scale and check the "
           "result. Practicing this on small everyday snags at work builds the habit fast. What kind of problems "
           "come up most in your job?",
           extra_not=["math", "maths", "puzzle*", "kid*", "child*"]),
    _skill("critical_thinking",
           ["critical thinking", "think critically", "thinking critically", "critical thinker", "analytical thinking",
            "analytical skill*", "think more critically", "reasoning skill*", "think more clearly", "critical thinking skill*"],
           "Focus on questioning before you conclude: ask what the evidence is, what's missing and what else could "
           "explain it. Practice by listening fully to other viewpoints, writing down two or three options before "
           "you decide, and reviewing afterward what you got right or wrong. What kind of decisions do you make "
           "most at work?"),
    _skill("adaptability",
           ["adaptab*", "more adaptable", "adapt to change*", "adapting to change*", "adapt to new", "adapt quickly",
            "adapt better", "handle change*", "handling change*", "deal with change*", "dealing with change*",
            "cope with change*", "coping with change*", "embrace change", "resistant to change", "resist change",
            "changes at work", "change at work", "more flexible at work", "adapting to changes", "adapt to changes"],
           "Treat change as practice: volunteer for a new project, learn a new tool before you need it, or swap a "
           "task with a colleague. When plans shift, ask why so you understand the goal, focus on what you can "
           "control, and look for the next step instead of defending the old way. What kind of change are you "
           "dealing with at work?",
           gate=WORK, extra_not=["climate", "plant*", "animal*", "species", "evolution", "dog", "cat", "puppy"]),
    _skill("teamwork",
           ["teamwork skill*", "team player", "better team member", "work better with others", "work well with others",
            "working with others", "collaboration skill*", "collaborate better", "work in a team", "working in a team",
            "work on a team", "working on a team", "teamwork"],
           "Be the teammate people can count on: meet your deadlines, share updates before anyone has to ask, and "
           "offer help when you have room. Listen to others' ideas before pushing your own, give credit openly, and "
           "raise disagreements privately and early. What kind of team are you on?",
           extra_not=["my team", "our team", "my department", "our department", "my employees", "my staff",
                      "team members", "the team"]),
    _skill("creativity",
           ["creativ*", "more innovative", "innovat*", "new ideas", "fresh ideas", "think outside the box",
            "out of the box", "come up with ideas", "coming up with ideas"],
           "Give ideas room: block 30 minutes a week to explore a problem with no pressure to solve it, and write down "
           "every idea, even bad ones, since quantity leads to quality. Talk to people outside your team, borrow "
           "solutions from other fields, and try quick, cheap experiments instead of waiting for the perfect plan. "
           "What kind of work are you trying to be more creative in?",
           gate=WORK, extra_not=["hobby", "hobbies", "lunch break", "break at work", "art", "craft*", "paint*",
                                 "draw*", "writing", "story", "kids", "gift*", "date*", "costume*"]),
    _skill("decision_making",
           ["decision making", "make better decisions", "making better decisions", "decisive", "indecisive",
            "decision skills", "decisions at work", "make decisions", "making decisions", "make decisions faster",
            "second guessing myself", "second guess myself", "better decisions", "decisions under pressure",
            "jump to conclusions", "jumping to conclusions", "snap decisions", "rash decisions", "hasty decisions"],
           "Clarify the goal and the deadline first, then list two or three options with their pros, cons and "
           "risks, and ask the people affected for input. Decide quickly on choices that are easy to undo and save "
           "your time for the few that aren't; a two-minute review afterward sharpens your judgment. What kind of "
           "decisions do you find hardest?",
           gate=WORK, extra_not=["job offer*", "which job", "career change", "should i quit", "college", "major", "buy",
                                 "house", "car"]),
    _skill("emotional_intelligence",
           ["emotional intelligence", "eq", "emotionally intelligent", "self awareness", "self aware", "empathy",
            "empathetic", "read people", "reading people", "manage my emotions", "managing my emotions",
            "control my emotions", "controlling my emotions", "emotions at work", "keep my cool", "lose my temper",
            "losing my temper", "temper at work"],
           "Start with self-awareness: when you feel a strong reaction, pause and name the emotion before you "
           "respond. Practice empathy by asking people how they see a situation and listening without interrupting, "
           "and ask a trusted colleague for honest feedback on how you come across. When do emotions tend to run "
           "high for you at work?",
           gate=WORK),
    _skill("work_ethic",
           ["work ethic", "strong work ethic", "good work ethic", "hard worker", "more reliable", "dependable"],
           "A strong work ethic shows up as reliability: being on time, meeting deadlines, doing careful work without "
           "being chased and owning your mistakes. To build it, set small daily goals and hit them, ask for the next "
           "task when you finish, and keep every commitment, even small ones. What kind of job are you in?",
           extra_not=["mean", "means"]),
    _skill("attention_to_detail",
           ["attention to detail", "detail oriented", "careless mistakes", "silly mistakes", "small mistakes",
            "make fewer mistakes", "making fewer mistakes", "keep making mistakes", "sloppy", "more careful",
            "more accurate", "accuracy", "typos", "errors in my work"],
           "Build a quick check into the end of every task: keep a short checklist of the mistakes you make most, "
           "and reread important emails or numbers once after a short break, or aloud. Doing focused work in blocks "
           "without notifications cuts errors a lot too. What kind of mistakes slip through most?",
           gate=WORK, extra_not=["made a mistake", "made a big mistake", "made a huge mistake"]),
    _skill("organization",
           ["more organized", "more organised", "be organized", "get organized", "stay organized", "staying organized",
            "organizational skill*", "organization skill*", "organisation skill*", "disorganized", "disorganised",
            "organize my work", "organize my tasks", "organize my day", "organize my workday", "organize my desk",
            "organize my workspace", "organized at work", "organize my files", "keep track of my tasks",
            "keep track of everything"],
           "Keep one place for every task, like Todoist, Microsoft To Do or a simple notebook, and spend five "
           "minutes each morning picking your top three. Give files and emails a few clear folders, clear your desk "
           "at the end of the day, and put every deadline in your calendar with a reminder. Is it your tasks, your "
           "files or your desk that feels messiest?",
           gate=WORK, extra_not=["closet", "kitchen", "garage", "bedroom", "house", "home office"]),
    _skill("technical_skills",
           ["technical skill*", "tech skills", "computer skills", "digital skills", "hard skills", "excel skills",
            "software skills", "it skills", "data skills", "coding skills"],
           "Pick the one tool your job uses most, like Excel, a design app or a programming language, take a short "
           "course on LinkedIn Learning, Coursera or YouTube, and use it on a real task the same week. Ask a skilled "
           "colleague to show you their shortcuts; certifications like Microsoft Office Specialist or a Google "
           "Career Certificate help prove it. What field do you work in?",
           gate=WORK, extra_not=["senior*", "grandma", "grandpa", "elderly", "kids"]),
    _skill("motivation",
           ["motivated", "motivation", "unmotivated", "demotivated", "bored at work", "bored with my job",
            "boring job", "lost interest in my job", "no energy at work", "stay engaged", "lost my drive",
            "lack of motivation", "motivate myself"],
           "Set one small, clear goal each day and tick it off, since progress itself is motivating, and do your least "
           "favorite task first to get it out of the way. Change something in your routine, like where you work or a "
           "new skill to learn, and if the boredom lasts, ask your manager for a new project. Is it the work itself "
           "or something else that's draining you?",
           gate=WORK, extra_not=["my team", "my employees", "my staff", "gym", "workout*", "exercise", "diet",
                                 "weight", "running", "study", "homework", "work out", "working out", "fitness",
                                 "jog", "jogging", "lifting", "yoga"]),
    _skill("confidence",
           ["confident", "confidence", "self doubt", "doubt myself", "impostor syndrome", "imposter syndrome",
            "insecure", "feel like a fraud"],
           "Keep a running list of your wins and positive feedback and reread it before big moments; it replaces "
           "guesses with evidence. Prepare well for meetings so you have one point ready, speak up early, and ask for "
           "feedback regularly. Most people feel unsure sometimes, and confidence grows with practice. When do you "
           "feel least confident at work?",
           gate=WORK, extra_not=["interview*", "dating", "date", "body", "outfit", "public speaking", "speech",
                                 "presentation*", "speak up", "speaking up", "meeting*"]),
    _skill("goals",
           ["smart goal*", "set goals", "setting goals", "goal setting", "career goals", "professional goals",
            "work goals", "goals at work", "goals for work", "goals for my career", "goals for this year"],
           "Use SMART goals: Specific, Measurable, Achievable, Relevant and Time-bound. 'Get better at Excel' becomes "
           "'Finish an Excel course and build our monthly sales report by March 31.' Pick two or three goals, agree "
           "on them with your manager and check progress monthly. What would you most like to get better at this "
           "year?",
           gate=WORK, extra_not=["fitness", "weight", "workout*", "savings", "money", "diet", "running"]),
]
