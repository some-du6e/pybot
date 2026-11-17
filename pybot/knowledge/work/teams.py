"""Work: teams and managing people. Teamwork and trust, low morale, team-building activities,
first-time managers, motivating a team, one-on-ones (from both sides), recognizing good work,
delegating, and meetings that run long or achieve nothing.

The sports module answers a bare "my team" ask with coaching advice at 0.70, so entries gated
on a work team carry weight to outrank it; any sport word in the message leaves it to sports."""

from ._people import BOSS, COWORKER, FAMILY, NOT_PERSONAL, SCHOOL, SPORT, TEAM

WORK_TEAM = TEAM + ["team", "teams", "department", "departments", "group at work", "coworker*", "co worker*",
                    "colleague*", "at work", "workplace*", "office", "staff", "employees", "company", "remote team",
                    "my people", "direct reports", "workers", "squad at work"]
NOT_TEAM = NOT_PERSONAL + ["class", "classroom", "volunteers", "church", "scouts", "pta"]
ME_MANAGER = ["new manager", "first time manager", "first time supervisor", "new supervisor", "new team lead*",
              "new team leader*", "newly promoted", "promoted to manager", "promoted to supervisor",
              "promoted to team lead*", "became a manager", "become a manager", "becoming a manager",
              "first management", "first manager", "managing people for the first time", "manage people for the first time",
              "managing a team for the first time", "manage a team for the first time", "lead a team for the first time",
              "leading a team for the first time", "manage my former", "managing my former", "manage my friends",
              "managing my friends", "manage former peers", "managing former peers", "new to managing", "new to management"]

ENTRIES = [
    {"id": "work.team.teamwork",
     "any": ["teamwork", "team work", "work together", "working together", "work well together", "work better together",
             "collaborat*", "cooperat*", "team dynamic*", "team spirit", "team culture", "trust each other",
             "trust one another", "build trust", "building trust", "team cohesion", "silos", "on the same page",
             "functioning team", "dysfunctional team", "stronger team", "better team"],
     "also": [WORK_TEAM],
     "not": NOT_TEAM + ["play", "playing", "field", "court", "team player"],
     "weight": 0.15,
     "answers": ["Teams work best when everyone knows the shared goal and who owns what, so write both down and "
                 "revisit them weekly. Build trust with small habits: keep commitments, share credit, admit "
                 "mistakes openly and ask quieter people for their view; a short weekly check-in and the odd team "
                 "lunch help people know each other as people. "
                 "What seems to be getting in the way right now?"]},
    {"id": "work.team.morale",
     "any": ["low morale", "morale is low", "morale is down", "poor morale", "boost morale", "boosting morale",
             "improve morale", "improving morale", "raise morale", "team morale", "employee morale", "staff morale",
             "morale"],
     "also": [WORK_TEAM],
     "not": NOT_TEAM,
     "weight": 0.18,
     "answers": ["Low morale usually comes from unclear goals, too much work or feeling unappreciated, so ask "
                 "people in one-on-ones what's draining them and fix one or two things quickly. Recognize good work "
                 "specifically, protect reasonable hours, share the reasons behind decisions, and celebrate small "
                 "wins together. "
                 "Has something changed recently, like layoffs or a heavier workload?"]},
    {"id": "work.team.building",
     "any": ["team building", "teambuilding", "team bonding", "team activit*", "team outing*", "team event*",
             "bonding activit*", "icebreaker*", "ice breaker*", "team retreat*", "team games", "team day",
             "team building exercise*", "office party ideas", "office games", "fun at work", "fun at the office"],
     "also": [["activit*", "ideas", "idea", "games", "events", "exercises", "suggest*", "ways", "tips", "fun",
               "how", "plan", "organize", "organise", "outing*", "what", "examples"]],
     "not": SPORT + ["kids", "children", "class", "classroom", "students", "campers", "scouts", "family reunion",
                    "teacher", "teachers", "pupils", "first day of school", "first week of school"],
     "weight": 0.18,
     "answers": ["Good team-building ideas are an escape room, a trivia or quiz afternoon, a cooking class or potluck "
                 "lunch, volunteering together, bowling or mini golf, and quick icebreakers at the start of "
                 "meetings. Pick something most people can join during work hours, and keep it optional and "
                 "inclusive rather than fiercely competitive. "
                 "How big is your team, and is it in person or remote?"]},
    {"id": "work.team.new_manager",
     "any": ME_MANAGER,
     "not": FAMILY + SCHOOL + SPORT + ["motivat*", "one on one*", "delegat*", "meeting*", "conflict*",
                                       "underperform*", "feedback", "review*", "salary", "interview*"],
     "weight": 0.1,
     "answers": ["In your first weeks, meet each team member one-on-one to learn their work, goals and frustrations, "
                 "and listen more than you change. Set clear expectations, keep regular one-on-ones, praise in "
                 "public and correct in private, and ask your own manager what success looks like in your first "
                 "90 days. "
                 "How big is your team?"]},
    {"id": "work.team.motivate",
     "any": ["motivat*", "employee engagement", "engage my team", "engage my employees", "disengaged", "inspire*",
             "keep them going", "get the best out of", "bring out the best in", "keep my team going",
             "keep my employees", "keep my staff"],
     "also": [TEAM + ["team", "employees", "staff", "my people", "direct reports", "workers", "coworkers",
                      "colleagues"]],
     "not": NOT_TEAM + ["motivate myself", "self motivat*", "stay motivated", "staying motivated", "get motivated",
                        "my motivation", "i am motivated", "i feel unmotivated", "i am unmotivated", "lack of motivation"],
     "weight": 0.15,
     "answers": ["Give people clear goals and the reason behind them, recognize good work specifically and soon, and "
                 "let them decide how to do it. Regular one-on-ones about their growth, not just tasks, and clearing "
                 "obstacles out of their way do more for motivation than perks or pizza parties. "
                 "What kind of work does your team do?"]},
    {"id": "work.team.one_on_one_with_manager",
     "any": ["one on one*", "1 on 1*", "one to one*", "1 to 1*", "check in meeting*", "check ins", "1:1"],
     "also": [BOSS, ["ask", "questions", "talk about", "discuss", "bring", "prepare", "agenda", "say", "expect",
                     "get the most", "make the most", "topics"]],
     "not": ["my employee*", "my staff", "my direct report*", "my reports", "i manage", "as a manager", "i am a manager",
             "new manager", "with my team", "with each team member", "tutor*", "therapist", "doctor", "teacher"]
            + FAMILY,
     "weight": 0.1,
     "answers": ["Bring a short list: your progress and wins, anything you're stuck on, and one or two questions like "
                 "'What should I focus on most right now?', 'What's one thing I could do better?' or 'What skills "
                 "should I build for the next step?'. Ending with agreed next steps makes each meeting count. "
                 "How often do you two meet?"]},
    {"id": "work.team.one_on_one_as_manager",
     "any": ["one on one*", "1 on 1*", "one to one*", "1 to 1*", "check in meeting*", "check ins"],
     "also": [["my employee*", "my staff", "my direct report*", "my reports", "i manage", "as a manager",
               "i am a manager", "new manager", "with my team", "with each team member", "team members",
               "my team"]],
     "not": FAMILY + SCHOOL + SPORT,
     "weight": 0.1,
     "answers": ["Hold them weekly or every two weeks for about 30 minutes, and let the employee set most of the "
                 "agenda. Ask 'What's going well?', 'Where are you stuck?' and 'How can I help?', cover their growth "
                 "as well as tasks, and note the agreed next steps so you can follow up next time. "
                 "How many people report to you?"]},
    {"id": "work.team.recognition",
     "any": ["appreciat*", "recogni*", "thank", "thanks", "gratitude", "reward*", "acknowledg*", "celebrat* their",
             "celebrat* the team", "give credit", "giving credit", "valued", "feel valued"],
     "also": [COWORKER + TEAM + ["employees", "staff", "workers", "team", "colleague"]],
     "not": NOT_PERSONAL + ["gift*", "present for", "presents for", "card for", "farewell", "leaving", "retire*",
                            "birthday", "christmas", "holiday party", "secret santa", "facial recogni*",
                            "recognize me", "recognized me", "appreciate me", "appreciated", "does not appreciate",
                            "not appreciated", "underappreciated", "under appreciated", "unappreciated"],
     "weight": 0.1,
     "answers": ["Thank people specifically and soon ('Your summary saved the client meeting'), in public if "
                 "they're comfortable with it, and mention their work to your own manager. Small gestures like a "
                 "handwritten note, a coffee, an early finish on a Friday or first pick of a new project often mean "
                 "more than generic rewards. "
                 "Is it for a particular project or everyday work?"]},
    {"id": "work.team.feel_unappreciated",
     "any": ["unappreciated", "underappreciated", "under appreciated", "not appreciated", "does not appreciate",
             "do not appreciate", "never appreciat*", "no one appreciates", "nobody appreciates", "taken for granted",
             "not valued", "do not feel valued", "undervalued", "overlooked", "never recogni*", "no recognition",
             "not recognized", "invisible at work", "never get credit", "never gets noticed", "not noticed"],
     "also": [BOSS + COWORKER + TEAM + ["at work", "my job", "workplace*", "company", "office", "employer*", "my work"]],
     "not": NOT_PERSONAL + ["family", "chores", "at home", "household"],
     "answers": ["Make your work visible: send your manager a short weekly or monthly note of what you finished and "
                 "the results, and mention wins in team meetings. Then ask directly in a one-on-one how your work is "
                 "seen and what would get you to the next step; if nothing changes, it's a fair sign to look at "
                 "other roles. "
                 "How long have you felt this way?"]},
    {"id": "work.team.delegate",
     "any": ["delegat*", "hand off tasks", "hand off work", "handing off", "let go of tasks", "do everything myself",
             "doing everything myself", "assign tasks", "assigning tasks", "assign work", "assigning work",
             "share the workload", "sharing the workload", "spread the workload"],
     "not": FAMILY + SCHOOL + ["chores", "housework", "convention", "delegation of", "congress", "un delegate*",
                               "model un", "political"],
     "answers": ["Hand off whole tasks to someone with the skills or the wish to learn them, and explain the goal, "
                 "the deadline and what 'done' looks like. Agree on a check-in point, let them choose how to do it, "
                 "and resist redoing their work; that's how trust and skills grow. "
                 "What kinds of tasks do you find hardest to hand off?"]},
    {"id": "work.meetings.better",
     "any": ["meeting*"],
     "also": [["unproductive", "productive", "too long", "waste of time", "wasting time", "waste our time",
               "better meetings", "run a meeting", "running a meeting", "run meetings", "running meetings",
               "lead a meeting", "leading a meeting", "lead meetings", "leading meetings", "chair", "facilitat*",
               "effective", "efficient", "pointless", "drag on", "drags on", "off topic", "off track", "run over",
               "runs over", "run long", "go nowhere", "achieve nothing", "more focused", "shorter"]],
     "not": NOT_TEAM + ["parent teacher", "aa", "support group", "book club", "hoa", "city council", "zoom fatigue",
                        "too many meetings", "back to back"],
     "weight": 0.1,
     "answers": ["Give every meeting a goal and a short agenda sent in advance, invite only the people who need to "
                 "decide or contribute, and keep it to 30 minutes or less. Start on time, park side topics for later, "
                 "and end with clear next steps: who does what by when. If there's nothing to decide, an email "
                 "update will often do. "
                 "How long do your meetings usually run?"]},
    {"id": "work.meetings.too_many",
     "any": ["too many meetings", "back to back meetings", "back to back calls", "meetings all day", "constant meetings",
             "endless meetings", "so many meetings", "meeting overload", "cut down on meetings", "fewer meetings",
             "meetings take up", "meetings eat"],
     "not": FAMILY + SCHOOL,
     "weight": 0.1,
     "answers": ["Audit your calendar: decline or skip meetings where you aren't needed to decide or contribute, ask "
                 "for an agenda before accepting, and offer to send an update by email instead. Block two or three "
                 "focus sessions a week as busy time, and suggest 25- or 50-minute defaults so there's a gap between "
                 "calls. "
                 "How many hours a week are you in meetings?"]},
    {"id": "work.team.better_manager",
     "any": ["better manager", "good manager", "great manager", "better boss", "good boss", "better supervisor",
             "good supervisor", "better team leader", "good team leader", "effective manager", "better team lead",
             "good team lead", "better leader to my team"],
     "also": [["be a", "become a", "being a", "how do i", "how can i", "tips", "advice", "ways to", "improve",
               "want to be", "learn to be"]],
     "not": FAMILY + SCHOOL + SPORT + ["qualities of", "what makes a", "makes a good", "my manager is", "my boss is",
                                       "find a good", "work for a good", "looking for a job with"],
     "weight": 0.1,
     "answers": ["Hold regular one-on-ones, set clear goals and explain why they matter, and give feedback often: praise "
                 "specifically in public, correct privately and early. Then get out of the way: let people own how they "
                 "work, clear obstacles, and ask your team every few months what you should start, stop or keep doing. "
                 "How big is your team?"]},
]
