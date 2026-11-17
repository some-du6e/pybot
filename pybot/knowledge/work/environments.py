"""Work: what a workplace is like. For restaurants, hospitals, factories and warehouses, retail
stores, construction sites, call centers and labs: what the work environment is like day to day,
and what to expect on the first day there.

Each entry needs the setting plus a work context ("work in a", "job at", "new job", "shift"),
so "what should I expect at a fancy restaurant?" stays a dining question. The general first-day
entries and the lab one are in new_job.py; the first-day ones here reuse its triggers and add a
setting group, so they outrank the general one when the setting is named."""

from ._people import FAMILY, SCHOOL
from .new_job import FIRST as FIRST_JOB, JOB, NOT_FIRST

WORK_CTX = ["work in", "working in", "work at", "working at", "job in", "job at", "jobs in", "jobs at", "new job",
            "first job", "hired", "employee", "staff", "career in", "starting a job", "start a job", "started a job",
            "starting work", "start working", "my shift", "shifts", "on the job", "position at", "position in",
            "role at", "role in", "working as", "work as", "job as", "job offer", "offer from", "work there",
            "working there", "work for", "working for", "employer"]
EXPECT = ["what is it like", "what it is like", "work environment", "working environment", "what should i expect",
          "what to expect", "what can i expect", "what do i expect", "day to day",
          "typical day", "a day in the life", "atmosphere", "is it hard", "is it stressful", "pros and cons",
          "good place to work", "know before"]
FIRST = ["first day", "first week", "first shift", "first days", "orientation", "onboarding", "training day"]
NOT_HERE = FAMILY + SCHOOL + ["eat", "eating", "dine", "dining", "reservation*", "menu", "order food", "near me",
                              "visit", "visiting", "patient", "surgery", "my doctor", "shopping", "buy"]

SETTINGS = [
    ("restaurant", ["restaurant", "restaurants", "cafe", "diner", "fast food", "kitchen staff", "line cook",
                    "waiter", "waitress", "server job", "serving tables", "bartender", "bartending"],
     "Restaurant work is fast-paced and social: expect busy lunch and dinner rushes, hours on your feet, and evening, "
     "weekend and holiday shifts. Servers earn much of their pay in tips, kitchens are hot and loud, and comfortable "
     "non-slip shoes make a real difference. Will you be serving or working in the kitchen?",
     "Expect a tour of the kitchen and dining room, a walk through the menu and the ordering system, and shadowing an "
     "experienced server or cook for a shift or two. Wear comfortable non-slip shoes, tie back long hair and ask lots "
     "of questions; learning where everything lives is half the job. Will you be front of house or in the kitchen?"),
    ("hospital", ["hospital", "hospitals", "clinic", "medical center", "nursing home", "care home", "emergency room",
                  "healthcare setting"],
     "Hospitals run around the clock, so expect 8 or 12-hour shifts that include nights, weekends and holidays, strict "
     "hygiene and safety rules, and a fast pace with close teamwork between nurses, doctors and support staff. It's "
     "demanding but meaningful work. What role will you have there?",
     "Your first day is usually orientation: HR paperwork, your ID badge and system logins, infection-control and "
     "safety training, and a tour of your unit. Many hospitals pair you with a preceptor or mentor for the first "
     "weeks, so bring a notebook, comfortable shoes and your questions. What role are you starting in?"),
    ("factory", ["factory", "factories", "manufacturing plant", "manufacturing job", "assembly line", "production line",
                 "warehouse", "warehouses", "distribution center", "fulfillment center", "processing plant"],
     "Factory and warehouse work is hands-on and structured: set shifts, often including nights or a rotating "
     "schedule, standing or walking most of the day, and strict safety rules with steel-toe boots, gloves or ear "
     "protection. Expect steady targets and breaks at fixed times. Is it a factory or a warehouse job?",
     "Expect safety training first: protective gear like steel-toe boots, gloves and ear protection, the emergency "
     "exits and how to report hazards. Then you'll shadow someone at your station to learn the machine or picking "
     "system and the shift's targets. Wear sturdy closed-toe shoes and bring your ID. Is it a factory or a warehouse?"),
    ("retail", ["retail store", "retail job", "in retail", "a store", "the store", "supermarket", "grocery store",
                "department store", "clothing store", "the mall", "a shop", "cashier"],
     "Retail work means a lot of time on your feet helping customers, running the register, restocking shelves and "
     "keeping the store tidy, with busy weekends and holiday seasons. Schedules often change week to week and include "
     "evenings, and friendly, patient service is the skill managers value most. What kind of store is it?",
     "Expect paperwork, a store tour and training on the register, returns and the stockroom, often shadowing a "
     "coworker for your first shift. Wear comfortable shoes and the uniform or dress code they gave you, learn where "
     "the most-asked-about items are, and smile at customers even while you're learning. What kind of store is it?"),
    ("construction", ["construction site", "construction job", "building site", "construction work", "in construction",
                      "construction company", "construction crew"],
     "Construction work is physical and mostly outdoors in all weather, with early starts around 6 or 7 a.m., lots of "
     "lifting, standing and climbing, and strict safety rules: hard hat, steel-toe boots, high-visibility vest and eye "
     "protection. Most people start as a laborer or apprentice. Which trade are you interested in?",
     "Your first day starts with a site safety induction: hard hat, steel-toe boots, high-visibility vest and eye "
     "protection, plus where the hazards and first aid are. You'll probably work alongside an experienced crew member "
     "carrying materials and learning the basics, so arrive early with water and gloves. Which trade are you in?"),
    ("call_center", ["call center", "call centre", "contact center", "customer service center", "help desk"],
     "Call center work means taking or making calls on a headset most of the shift, following scripts and logging each "
     "call, with targets for call time and customer satisfaction. Expect set breaks and some evening or weekend shifts; "
     "staying calm with frustrated callers is the key skill. Is it customer service or sales?",
     "Expect classroom-style training for the first days or weeks: the phone system, scripts, the customer database and "
     "common issues, then listening in on live calls before you take your own. Bring a notebook; accuracy and a calm, "
     "friendly tone matter more than speed at first. Is it customer service or sales?"),
    ("startup", ["startup", "startups", "start up company", "tech startup", "early stage company"],
     "Startups are fast-moving and informal: small teams, broad roles where you wear many hats, quick decisions and "
     "frequent change, often with long hours. You can learn a lot fast and have real impact, but job security and "
     "benefits can be thinner than at a big company. What role will you have there?",
     None),
    ("lab", ["laboratory", "a lab", "the lab", "research lab", "lab job", "lab technician"],
     "Lab work is careful and methodical: running experiments or tests, recording results in detail and following "
     "strict safety rules with a lab coat, gloves and goggles. Hours are usually regular weekdays, though some "
     "experiments and hospital labs need shifts, and attention to detail matters most. Is it a research lab or a "
     "clinical one?",
     None),
]


def _entries():
    out = []
    for key, names, env, first in SETTINGS:
        out.append({"id": "work.environment." + key, "any": names, "also": [WORK_CTX, EXPECT],
                    "not": NOT_HERE + FIRST, "weight": 0.05, "answers": [env]})
        if first:  # built like new_job.py's lab entry: its triggers plus a setting group
            out.append({"id": "work.first_day." + key, "any": FIRST_JOB, "also": [JOB, names],
                        "not": NOT_FIRST + NOT_HERE, "answers": [first]})
    return out


ENTRIES = _entries()
ENTRIES += [
    {"id": "work.environment.good_workplace",
     "any": ["good work environment", "healthy work environment", "positive work environment", "good workplace",
             "healthy workplace", "good company culture", "healthy company culture", "great place to work",
             "good company to work for", "good employer", "toxic workplace", "toxic work environment",
             "bad work environment", "good working environment", "best workplace*"],
     "also": [["look for", "signs", "sign of", "tell if", "know if", "find", "what makes", "qualities", "red flags",
               "spot", "recognize", "what does"]],
     "not": FAMILY + SCHOOL + ["create", "creating", "build a", "building a", "as a manager", "my team", "my employees",
                               "my staff", "remote", "deal with", "dealing with", "cope", "coping", "survive",
                               "handle", "handling", "stuck in", "i work in a toxic", "my workplace is"],
     "weight": 0.1,
     "answers": ["Look for clear expectations, a manager who gives regular feedback, reasonable hours, and people who "
                 "seem to like each other and stay for years. Red flags are high turnover, vague job descriptions, "
                 "constant overtime and staff who won't talk openly; ask in interviews how success is measured and why "
                 "the last person left, and check Glassdoor reviews. What kind of role are you looking for?"]},
    {"id": "work.environment.comfortable_desk",
     "any": ["workspace", "work space", "desk", "workstation", "work station", "cubicle", "office chair",
             "desk setup", "desk set up"],
     "also": [["comfortable", "comfort", "cozy", "cosy", "ergonomic*", "set up", "setup", "posture", "back pain",
               "neck pain", "nicer", "better to work at", "pleasant"]],
     "not": FAMILY + SCHOOL + ["personaliz*", "personalis*", "decorat*", "stretch*", "exercise*", "buy", "standing desk",
                               "help desk", "front desk", "desk job"],
     "weight": 0.1,
     "answers": ["Start with the setup: screen at eye level about an arm's length away, a chair that supports your lower "
                 "back with your feet flat on the floor, and elbows at about 90 degrees at the keyboard. Then add "
                 "comfort: good light, ideally near a window, a plant, and water within reach, and stand up every "
                 "half hour or so. Is it an office desk or a home setup?"]},
    {"id": "work.environment.personalize_desk",
     "any": ["personaliz*", "personalis*", "decorat*", "make it feel like mine", "make it my own", "brighten up",
             "spruce up", "make it nicer", "add personality"],
     "also": [["desk", "cubicle", "workspace", "work space", "office", "workstation"]],
     "not": FAMILY + SCHOOL + ["home office", "christmas", "halloween", "holiday", "party", "birthday", "baby shower"],
     "weight": 0.1,
     "answers": ["Keep it simple and work-friendly: a plant, one or two framed photos, a nice mug or pen holder, a small "
                 "desk lamp, and a print or calendar you like. Check any company rules first, and keep most of the "
                 "surface clear so it still works as a workspace. Do you have your own desk or a shared one?"]},
]
