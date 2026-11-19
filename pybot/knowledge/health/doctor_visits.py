"""Health: the practical side of seeing a doctor. What to bring, bringing someone along, how early to
arrive, nerves before an appointment, questions to ask, what happens at a check-up, how often to get
one, fasting before a blood test and when results come back, whether insurance covers a
prescription, and video visits.

General "how do I prepare for my appointment?" asks and "does my insurance cover this visit?" stay
with the topic fallback (topics/food_health.py: health.doctor_visit, health.insurance), finding a
new doctor with school.community.find_doctor, and seeing a doctor about stress with
health.help.see_doctor. "Near me" asks are left to the live module.
"""

from ._shared import PETS, is_yesno

# A doctor or a medical visit is named. "doctor*" also matches "doctor's", which is one word here.
DOCTOR = ["doctor*", "physician*", "gp", "clinic", "checkup*", "check up", "check ups", "physical exam*",
          "annual physical", "a physical", "my physical", "medical appointment*", "medical", "specialist*",
          "pediatrician*", "dermatologist*", "cardiologist*", "gynecologist*", "primary care", "wellness visit*",
          "telehealth", "urgent care"]

NOT_DOCTOR = PETS + ["vet", "vets", "veterinarian*", "become a doctor", "becoming a doctor", "be a doctor",
                     "medical school", "med school", "doctorate", "phd", "doctor who", "car", "mechanic*",
                     "hair", "salon", "barber*", "nail*", "interview*", "job", "court"]

# Entries whose `also` takes a bare "appointment*" veto appointments with someone else: "my tattoo
# appointment", "an appointment at the bank", "the passport office", "my divorce lawyer".
NOT_APPT = ["tattoo*", "piercing*", "bank", "banker*", "mortgage*", "loan", "loans", "lawyer*", "attorney*",
            "solicitor*", "accountant*", "tax", "taxes", "dmv", "passport*", "visa", "embassy", "consulate", "notary",
            "realtor*", "estate agent*", "landlord*", "groomer*", "hairdresser*", "hairstylist*", "stylist*",
            "beautician*", "makeup", "make up artist*", "lash*", "brows",
            "eyebrow*", "a facial", "facials", "tailor*", "photographer*", "financial advis*", "advisor*",
            "adviser*", "contractor*", "plumber*", "electrician*", "technician*", "repair shop*", "genius bar",
            "apple store", "insurance agent*", "teacher*", "admissions", "florist*", "caterer*", "dress fitting*"]

CHECKUP = ["physical", "physicals", "checkup*", "check up", "check ups", "annual exam*", "wellness visit*",
           "wellness exam*", "physical exam*", "routine exam*", "health check*", "well visit*"]

NOT_CHECKUP = NOT_DOCTOR + ["dentist*", "dental", "teeth", "tooth", "eye exam*", "eye doctor*", "optometrist*",
                            "physical therap*", "physical activit*", "physical education", "physical science*",
                            "physical fitness", "physical health", "physical book*", "physical copy", "physical store*",
                            "physical media", "physical game*", "furnace", "boiler", "hvac", "oil change",
                            "bike", "bicycle", "roof", "chimney"]


def _how_often(turn, ctx):
    lead = "It's a good habit. " if is_yesno(turn) else ""
    return (lead + "Most healthy adults under 50 do well with a check-up every one to three years, and once a year "
            "after 50 or if you have a condition like high blood pressure or diabetes. Children need more frequent "
            "well-child visits. A dental check-up every six months and an eye exam every one to two years are worth "
            "keeping up too.")


def _fasting(turn, ctx):
    lead = "Only if it's a fasting test" if is_yesno(turn) else "It depends on the test"
    return (lead + ": fasting is usually needed for cholesterol or blood sugar, and your doctor or the lab will "
            "say so. Then have nothing but water for 8 to 12 hours, easiest overnight with a morning appointment. "
            "Keep drinking water, which makes your veins easier to find, take your usual medicines unless told "
            "otherwise, and skip coffee, gum and exercise beforehand.")


def _bring_someone(turn, ctx):
    tail = ("they can take notes, remember what the doctor said and ask the questions you forget. Let the front desk "
            "know when you check in, and you can ask them to step out for any part of the exam you'd rather do "
            "alone.")
    if is_yesno(turn):
        return ("Yes, you can almost always bring a friend or family member, and it's a good idea if you're nervous "
                "or expect a lot of information: " + tail)
    return "Bringing a friend or family member is a good idea if you're nervous or expect a lot of information: " + tail


def _expect(turn, ctx):
    if turn.has_any(CHECKUP_WORDS):
        return ("A routine check-up usually takes 20 to 30 minutes: a nurse checks your weight, blood pressure and "
                "pulse, then the doctor asks about your health, habits, medicines and family history, listens to "
                "your heart and lungs, and looks at your ears, throat, skin and belly. They may order blood work "
                "such as cholesterol and blood sugar, and update vaccines and screenings for your age.")
    return ("You'll check in with your ID and insurance card, then a nurse takes your weight, blood pressure and "
            "temperature and asks why you've come. The doctor goes over your symptoms and history, examines you, and "
            "explains the next steps, such as tests, a prescription or a referral. Most visits give you 15 to 20 "
            "minutes with the doctor, so have your questions written down.")


def _too_sick_to_go(turn, ctx):
    lead = "Yes: call" if is_yesno(turn) else "Call"
    return (lead + " the office and ask to switch to a video or phone visit, which many doctors offer now, or to "
            "reschedule for when you're well enough. Many insurers also run a 24/7 nurse line or a virtual urgent "
            "care service. If you have trouble breathing, chest pain or feel faint, call 911 instead.")


# The patient cannot get to the visit: too unwell to go out, stuck in bed, or no ride.
CANT_GO = ["not feeling well enough", "not well enough", "too sick", "too ill", "too unwell", "too weak",
           "can not leave", "cannot leave", "leave my house", "leave the house", "leave home", "leave my home",
           "from home", "from my house", "without leaving", "stuck at home", "stuck in bed", "housebound",
           "bedridden", "get out of bed", "no ride", "do not have a ride", "do not have a car", "need a ride",
           "no way to get", "no transportation", "can not drive",
           "can not get there", "can not get to"]

CHECKUP_WORDS = ("physical", "physicals", "checkup", "checkups", "check up", "check ups", "annual exam",
                 "wellness visit", "wellness exam", "physical exam", "routine exam", "health check", "well visit")

ENTRIES = [
    {"id": "health.doctor.how_long",
     "any": ["how long will it take", "how long does it take", "how long will it last", "how long does it last",
             "how long will the appointment", "how long does the appointment", "how long is a", "how long are",
             "how long will i be", "how much time", "how long do appointments", "how long does a doctor",
             "how long does a typical", "how long does an appointment", "how long does a checkup",
             "how long does a physical", "how long is a doctor", "how long is a typical", "how long is an appointment",
             "how long are doctor", "how long will my"],
     "also": [DOCTOR + ["appointment*"]],
     "not": NOT_DOCTOR + NOT_APPT + ["results", "heal", "healing", "recover*", "get an appointment", "to get a", "get a doctor",
                          "book", "booking", "wait for an appointment", "get in", "wait to see",
                          "waiting list", "to see a specialist", "referral", "medicine to work", "antibiotic*",
                          "to kick in", "contagious", "symptoms", "dentist*", "salon", "hair", "nails", "spa",
                          "massage", "vet"],
     "answers": ["Plan on about an hour door to door: a routine visit usually gives you 15 to 20 minutes with the "
                 "doctor, and a first visit or annual physical 30 to 60, but check-in, forms and waiting add time. "
                 "Arriving 10 to 15 minutes early with your medication list ready keeps it moving."],
     "ask": ""},
    {"id": "health.doctor.cancel",
     "any": ["cancel", "cancelling", "canceling", "reschedul*", "change my appointment", "move my appointment",
             "can not make it", "cannot make it", "miss my appointment", "missed my appointment", "no show"],
     "also": [DOCTOR],
     "not": NOT_DOCTOR + ["feeling better", "feel better", "feel fine", "insurance", "subscription", "membership",
                          "gym", "dentist*", "salon", "flight", "hotel"],
     "answers": ["Call the office as soon as you know, ideally at least 24 hours ahead, since many clinics charge a "
                 "late-cancellation or no-show fee, often $25 to $50. Many also let you cancel or reschedule in their "
                 "patient portal or app, or by replying to the reminder text, and booking the new time on the same "
                 "call saves you waiting weeks for a slot."],
     "ask": ""},
    {"id": "health.doctor.feeling_better",
     "any": ["feeling better", "feel better now", "feel fine now", "feeling fine now", "symptoms went away",
             "symptoms are gone", "got better", "still go", "still keep", "worth going", "should i cancel"],
     "also": [DOCTOR + ["appointment*"]],
     "not": NOT_DOCTOR + NOT_APPT + ["how can i", "what can i do", "help me", "to feel better", "dentist*", "salon", "therap*",
                          "vet"],
     "answers": ["Usually it's still worth going, especially for a follow-up, a check-up or something that keeps "
                 "coming back: the doctor can confirm it's cleared up, catch anything you'd miss and answer the "
                 "questions you'd saved. If it was a minor one-off that's completely gone, call the office; they'll "
                 "tell you whether to keep the slot or free it for someone else."],
     "weight": 0.05,
     "ask": ""},
    {"id": "health.doctor.what_to_bring",
     "any": ["bring", "take with me", "take along", "have with me", "pack"],
     "also": [DOCTOR],
     "not": NOT_DOCTOR + ["someone", "somebody", "a friend", "my friend", "partner", "husband", "wife", "boyfriend",
                          "girlfriend", "mom", "mother", "dad", "father", "family member", "relative", "support person",
                          "kid", "kids", "child", "children", "baby", "son", "daughter", "bring up", "bring it up",
                          "bring this up", "brought up", "gift", "present", "flowers", "hospital bag", "labor",
                          "birth", "overnight", "stay", "bring down", "bring my fever", "bring a fever", "kit",
                          "kits", "first aid"],
     "answers": ["Bring your photo ID and insurance card, a list of every medicine and supplement you take with the "
                 "doses (or the bottles themselves), any allergies, and a few notes on your symptoms: when they "
                 "started and what makes them better or worse. Add your questions, recent test results or records "
                 "from other doctors, and a way to pay the copay."],
     "ask": "Is it a routine check-up or about something specific?"},
    {"id": "health.doctor.bring_someone",
     "any": ["bring someone", "bring somebody", "bring a friend", "bring a family member", "bring a relative",
             "bring my partner", "bring my husband", "bring my wife", "bring my boyfriend", "bring my girlfriend",
             "bring my mom", "bring my mother", "bring my dad", "bring my father", "someone with me",
             "somebody with me", "someone come with me", "come with me", "go with me", "support person",
             "take someone", "take a friend", "accompany me", "chaperone"],
     "also": [DOCTOR + ["appointment*"]],
     "not": NOT_DOCTOR + NOT_APPT,
     "answers": [_bring_someone],
     "weight": 0.05,
     "ask": ""},
    {"id": "health.doctor.arrive_early",
     "any": ["how early", "arrive early", "get there early", "show up early", "be early", "what time should i arrive",
             "what time should i get there", "when should i arrive", "when should i get there", "early should i",
             "minutes early", "minutes before", "running late", "be late", "am late", "i am late"],
     "also": [DOCTOR + ["new patient", "paperwork", "intake form*", "dentist*", "dental", "blood test*", "blood work",
                        "lab work", "x ray", "mri", "scan", "procedure", "surgery"]],
     "not": NOT_DOCTOR + ["flight", "airport", "train", "concert", "class", "school"],
     "answers": ["Aim for 10 to 15 minutes early for a routine visit, and 15 to 20 minutes for your first visit "
                 "with a new doctor, since there are forms about your history and insurance. Many clinics let you "
                 "fill those in online or in their app beforehand, which saves time. If you're running late, call "
                 "ahead, because some offices reschedule patients who are more than 10 to 15 minutes late."],
     "ask": ""},
    {"id": "health.doctor.nervous",
     "any": ["nervous", "anxious", "scared", "afraid", "frightened", "terrified", "dread*", "white coat",
             "fear of doctors", "doctor anxiety", "calm down", "calm myself", "calm my nerves", "less nervous",
             "less anxious", "settle my nerves"],
     "also": [["appointment*", "checkup*", "check up", "physical exam*", "a physical", "my physical",
               "going to the doctor", "go to the doctor", "seeing the doctor", "see the doctor", "seeing a doctor",
               "seeing my doctor", "doctor visit*", "doctor appointment*", "doctor's appointment*", "doctors",
               "the doctor", "my doctor", "white coat", "doctor anxiety"]],
     "not": NOT_DOCTOR + NOT_APPT + ["should i see", "should i go", "do i need to see", "need to see a doctor", "worth seeing",
                          "see a doctor about", "when to see", "talk to my doctor", "tell my doctor",
                          "results", "diagnosis", "surgery", "operation", "needle*", "shot", "shots", "injection*",
                          "vaccin*", "blood test*", "blood drawn", "blood draw", "dentist*", "dental", "therapist*",
                          "therapy", "stress", "stressed", "overwhelm*", "panic attack*", "my health",
                          "my son", "my daughter", "my child", "my kid", "my baby", "toddler"],
     "answers": ["That's really common, and a little prep helps: write your symptoms and questions down so you "
                 "don't have to remember them on the spot, and bring someone along if that's comforting. Tell the "
                 "nurse or doctor you're nervous, since they deal with it every day and will slow down and explain "
                 "things. In the waiting room, slow breathing, in for 4 counts and out for 6, takes the edge off."],
     "ask": "Is it a routine check-up or about something specific?"},
    {"id": "health.doctor.questions",
     "any": ["questions", "what should i ask", "what to ask", "what can i ask", "ask my doctor", "ask the doctor",
             "ask a doctor", "should i ask", "things to ask"],
     "also": [DOCTOR],
     "not": NOT_DOCTOR + ["therapist*", "dentist*", "insurance", "covered", "coverage", "bill*", "cost*", "nurse*",
                          "personal questions", "awkward questions", "embarrass*", "medical history"],
     "answers": ["Good ones to ask: What could be causing this? Do I need any tests, and when will I get the "
                 "results? What are my treatment options, and their side effects? Is there anything I should "
                 "change day to day? Which warning signs mean I should call you or come back? Write them down "
                 "beforehand, most important first, and jot notes on the answers."],
     "ask": ""},
    {"id": "health.doctor.checkup_expect",
     "any": ["what happens", "what to expect", "what should i expect", "what can i expect", "what do they do",
             "what will they do", "what will happen", "what is involved", "what is included", "what do they check",
             "what do they look for", "what does a", "what goes on", "expect"],
     "also": [CHECKUP + ["doctor*", "physician*", "gp", "clinic", "medical appointment*", "primary care",
                         "new patient"]],
     "not": NOT_CHECKUP + ["results", "surgery", "procedure", "therap*", "specialist*", "biopsy", "mri", "scan*",
                           "x ray", "pregnan*", "baby", "babies", "kid*", "child*", "son", "daughter"],
     "answers": [_expect],
     "ask": ""},
    {"id": "health.doctor.how_often",
     "any": ["how often", "how frequently", "every year", "once a year", "how many times a year", "annual*", "yearly",
             "every two years", "regular checkup*", "regular check ups", "regular check up"],
     "also": [CHECKUP + ["see a doctor", "see my doctor", "see the doctor", "go to the doctor", "visit the doctor",
                         "visit my doctor", "visit a doctor", "doctor visit*"]],
     "not": NOT_CHECKUP + ["flu shot*", "flu vaccine*", "tetanus", "booster*", "mammogram*", "colonoscop*",
                           "blood pressure", "cholesterol", "workout*", "exercise", "prepare", "preparing",
                           "preparation", "get ready", "getting ready"],
     "answers": [_how_often],
     "ask": ""},
    {"id": "health.doctor.fasting",
     "any": ["fast", "fasting", "eat before", "eat anything before", "drink before", "drink water before",
             "eat or drink", "eat breakfast", "skip breakfast", "drink coffee before", "have coffee before",
             "food before", "eat the night before", "eat the morning of"],
     "also": [["blood test*", "blood work", "bloodwork", "blood drawn", "blood draw", "lab work", "lab test*", "labs",
               "cholesterol test*", "glucose test*", "blood sugar test*", "lipid panel"]],
     "not": PETS + ["results", "how fast", "how long", "come back", "intermittent fasting", "fasting diet",
                    "weight loss", "lose weight", "ramadan"],
     "answers": [_fasting],
     "ask": ""},
    {"id": "health.doctor.test_results",
     "any": ["results", "result"],
     "also": [["blood test*", "blood work", "bloodwork", "lab work", "lab test*", "labs", "lipid panel", "biopsy",
               "x ray", "mri", "ct scan", "scan"]],
     "not": PETS + ["understand", "read my", "mean", "means", "normal range*", "high", "low", "abnormal", "covid",
                    "pregnan*", "dna", "ancestry", "seo", "search"],
     "answers": ["Routine blood tests such as a blood count, cholesterol or blood sugar usually come back within 1 to "
                 "3 days, while specialized tests and biopsies can take a week or more. Many clinics post results "
                 "in their patient portal or app as soon as they're ready, and the doctor's office will usually call "
                 "if something needs attention. If you haven't heard in a week, call and ask."],
     "ask": ""},
    {"id": "health.doctor.prescription_coverage",
     "any": ["prescription*", "medication*", "medicine*", "meds", "drug*", "pills", "inhaler*", "insulin"],
     "also": [["insurance", "insurer", "covered", "cover", "covers", "coverage", "formulary", "copay", "co pay"]],
     "not": PETS + ["car insurance", "auto insurance", "travel insurance", "home insurance", "renters insurance",
                    "pet insurance", "life insurance", "cover letter", "covering", "cover my", "cover the cost"],
     "answers": ["Look the drug up in your plan's formulary, the list of covered medicines on your insurer's "
                 "website or app, or call the member services number on your card. Your pharmacy can also run the "
                 "prescription through your insurance and tell you the price before you pay. If it isn't covered, "
                 "ask your doctor about a generic or a covered alternative, or check discount programs like GoodRx."],
     "ask": ""},
    {"id": "health.doctor.telehealth_prepare",
     "any": ["video visit*", "video appointment*", "video call with my doctor", "video call with the doctor",
             "telehealth", "telemedicine", "virtual visit*", "virtual appointment*", "online appointment*",
             "video consult*", "zoom appointment*", "appointment over video", "appointment on video"],
     "also": [["prepare", "prep", "ready", "set up", "first time", "first one", "never done", "never had", "tips",
               "what do i need", "how does it work", "how do they work", "what to expect", "what should i expect",
               "anything i should know"]],
     "not": PETS + ["prescri*", "refill*", "insurance", "cover*", "cost*"],
     "weight": 0.1,
     "answers": ["Log in 10 to 15 minutes early so app updates or camera and sound problems get sorted before the "
                 "doctor joins, and sit somewhere private with good light facing you. Have a list ready of your "
                 "symptoms and when they started, the medicines you take and what you want to ask, plus your "
                 "pharmacy's name, and a thermometer or blood pressure cuff if you own one."],
     "ask": ""},
    {"id": "health.doctor.telehealth_prescriptions",
     "any": ["prescri*", "medication*", "medicine*", "refill*", "antibiotic*", "birth control"],
     "also": [["video visit*", "video appointment*", "video call", "telehealth", "telemedicine", "virtual visit*",
               "virtual appointment*", "online doctor*", "over video", "online appointment*", "phone appointment*",
               "over the phone", "online visit*", "virtual doctor*", "video chat"]],
     "not": PETS,
     "weight": 0.1,
     "answers": ["Yes, for most things: a doctor on a video visit can prescribe common medicines like antibiotics, birth "
                 "control, allergy and blood pressure pills, and refills, and send them straight to your pharmacy. Some "
                 "controlled drugs, like strong painkillers or ADHD medicine, may need an in-person visit first, and "
                 "they'll ask you to come in if they need to examine you or run a test."],
     "ask": ""},
    {"id": "health.doctor.telehealth",
     "any": ["telehealth", "telemedicine", "virtual visit*", "virtual appointment*", "video visit*",
             "video appointment*", "video call with my doctor", "online doctor*", "virtual doctor*", "doctor online",
             "teladoc", "see a doctor online", "online appointment*"],
     "not": PETS + ["therap*", "counsel*", "vet"],
     "answers": ["Video visits work well for many everyday problems, like cold and flu symptoms, rashes, urinary "
                 "infections, prescription refills, follow-ups and mental health, and they save you the trip. They "
                 "aren't right for anything that needs a hands-on exam or a test, such as chest pain, a possible "
                 "broken bone or bad stomach pain. Check your insurer's app first, since many plans cover them with "
                 "a low or no copay."],
     "ask": ""},
    # Too sick, or without a ride, to make it to the visit: switch to a video or phone visit.
    {"id": "health.doctor.too_sick_to_go",
     "any": CANT_GO,
     "also": [DOCTOR + ["appointment*", "appt"],
              ["appointment*", "appt", "visit", "go in", "go to", "get to", "make it", "option*", "alternative*",
               "instead", "another way", "other way*", "any way", "a way to", "talk to a doctor",
               "speak to a doctor", "talk to my doctor", "speak to my doctor"]],
     "not": NOT_DOCTOR + ["dentist*", "dental", "orthodont*", "school", "work", "shift", "class", "classes",
                          "call in sick", "sick day*", "sick note", "doctor's note", "doctor note"],
     "answers": [_too_sick_to_go],
     "ask": ""},
]
