"""Health: health insurance terms and medical bills. Deductibles, copays and coinsurance, the
out-of-pocket maximum, premiums, in- and out-of-network care, explanation-of-benefits letters,
free preventive care, HSAs and FSAs, and what to do about a medical bill.

Car, home, renters, pet and travel insurance have entries of their own (vehicles.insurance, pets.*),
so NOT_OTHER keeps their messages out. Whether insurance covers a visit you have booked belongs to
health.doctor.* and therapy costs to health.help.therapy_cost.
"""

from ._shared import PETS

NOT_OTHER = PETS + ["car", "cars", "auto", "vehicle", "vehicles", "truck", "motorcycle", "home insurance",
                    "homeowner*", "renter*", "travel insurance", "tax deductible", "tax deduction*", "taxes",
                    "life insurance", "pet insurance", "flood", "collision", "comprehensive", "accident claim",
                    "tax", "irs", "donation*", "charity", "charitable", "write off", "business expense*"]

# Words that place a message in health care: a visit, a bill, a plan.
CARE = ["doctor", "doctors", "doctor's", "checkup", "checkups", "check up", "physical", "medical", "health",
        "hospital", "hospitals", "bill", "bills", "billed", "insurance", "insurer", "plan", "clinic", "urgent care",
        "er", "emergency room", "visit", "appointment", "appointments", "prescription*", "surgery", "mri", "x ray",
        "lab", "labs", "blood work", "specialist", "specialists", "therapist", "dentist", "dental", "copay*",
        "coinsurance", "deductible*", "hsa", "fsa", "medicaid", "medicare", "marketplace", "obamacare", "provider*"]

ENTRIES = [
    {"id": "health.insurance.deductible",
     "any": ["deductible", "deductibles"],
     "not": NOT_OTHER,
     "weight": 0.05,
     "answers": ["Until you meet the deductible, you pay the insurer's negotiated price for visits and tests "
                 "yourself; it's the amount you spend each year before the plan pays part of the bill. After that "
                 "you owe just a copay or a percentage, often 10 to 30%, up to your out-of-pocket maximum. "
                 "Preventive checkups are usually free, so ask if any tests were billed as diagnostic."],
     "ask": ""},
    {"id": "health.insurance.copay",
     "any": ["copay", "copays", "co pay", "co pays", "copayment*", "coinsurance", "co insurance"],
     "not": NOT_OTHER,
     "answers": ["A copay is a flat fee for a visit or prescription, like $25 to see your doctor, while coinsurance is a "
                 "percentage of the bill, such as 20%, that you pay once your deductible is met. Your plan pays the "
                 "rest, and both count toward your yearly out-of-pocket maximum."],
     "ask": ""},
    {"id": "health.insurance.out_of_pocket",
     "any": ["out of pocket max*", "out of pocket limit*", "maximum out of pocket", "oop max*", "out of pocket cap"],
     "not": NOT_OTHER,
     "weight": 0.05,
     "answers": ["The out-of-pocket maximum is the most you'll pay for covered care in a plan year, counting your "
                 "deductible, copays and coinsurance. Once you reach it, the plan pays 100% of covered in-network care "
                 "until the year resets; your monthly premiums and out-of-network bills don't count toward it."],
     "ask": ""},
    {"id": "health.insurance.premium",
     "any": ["premium", "premiums"],
     "also": [["health insurance", "health plan", "insurance plan", "medical insurance", "deductible*", "copay*",
               "medicare", "medicaid", "marketplace", "obamacare", "my plan"]],
     "not": NOT_OTHER + ["premium gas", "premium fuel", "spotify", "youtube", "subscription*", "account", "membership"],
     "answers": ["The premium is what you pay every month just to have the plan, whether or not you see a doctor. It's "
                 "separate from the deductible, copays and coinsurance you pay when you get care, so a plan with a low "
                 "premium usually has a higher deductible, and the reverse."],
     "ask": ""},
    {"id": "health.insurance.network",
     "any": ["in network", "out of network", "network", "networks"],
     "also": [CARE + ["covered", "cover", "covers", "accepts my", "take my", "takes my", "surgeon*", "pay", "cost",
                      "costs", "charged", "anesthesi*", "ambulance", "radiolog*", "out of pocket"]],
     "not": NOT_OTHER + ["wifi", "wi fi", "internet", "router", "social network*", "networking", "network event*",
                         "tv network", "cable", "phone", "mobile", "computer*", "server*", "linkedin"],
     "answers": ["In-network doctors and hospitals have agreed prices with your insurer, so you pay far less there; out "
                 "of network you can owe much more or, with an HMO, the whole bill except in emergencies. Check your "
                 "insurer's online directory or call the number on your card, and ask the office to confirm they take "
                 "your specific plan."],
     "ask": ""},
    {"id": "health.insurance.eob",
     "any": ["explanation of benefits", "eob", "eobs"],
     "not": NOT_OTHER,
     "weight": 0.05,
     "answers": ["An explanation of benefits is a summary from your insurer, not a bill: it shows what the provider "
                 "charged, the discount your plan negotiated, what the plan paid and what you may owe. Wait for the "
                 "actual bill from the office, compare the two, and call your insurer if the amounts don't match."],
     "ask": ""},
    {"id": "health.insurance.preventive_free",
     "any": ["preventive care", "preventive visit*", "preventative care", "annual physical", "yearly physical",
             "wellness visit*", "wellness exam*", "annual checkup", "yearly checkup", "annual check up"],
     "also": [["free", "covered", "cover", "covers", "cost", "costs", "pay", "charged", "bill", "billed", "insurance"]],
     "not": NOT_OTHER,
     "answers": ["Most US plans cover preventive care, like a yearly physical, standard screenings and routine vaccines, "
                 "at no cost with an in-network doctor. If you bring up a new problem or the doctor orders tests for "
                 "symptoms during the visit, that part can be billed as a regular visit, which is why a free physical "
                 "sometimes comes with a bill."],
     "ask": ""},
    {"id": "health.insurance.hsa_fsa",
     "any": ["hsa", "hsas", "fsa", "fsas", "health savings account*", "flexible spending account*"],
     "not": NOT_OTHER,
     "answers": ["Both let you pay medical costs with pre-tax money. An HSA comes with a high-deductible plan, rolls "
                 "over every year and stays yours if you change jobs; an FSA comes through your employer and is "
                 "mostly use-it-or-lose-it by the end of the plan year, though some plans allow a small carryover. "
                 "Both cover copays, prescriptions, glasses and dental work."],
     "ask": ""},
    {"id": "health.insurance.denied_claim",
     "any": ["denied", "denial", "rejected", "turned down", "will not cover", "would not cover", "refused to cover",
             "refuses to cover", "not covered", "is not covering", "stopped covering", "declined"],
     "also": [["claim", "claims", "insurance", "insurer", "coverage", "health plan", "my plan"]],
     "not": NOT_OTHER + ["visa", "loan", "credit", "mortgage", "apartment", "rental", "warranty", "phone", "laptop"],
     "weight": 0.05,
     "answers": ["Yes, you can appeal, and many denials get overturned. Call your insurer and ask for the exact reason, "
                 "since it's often a billing code error or missing prior authorization the doctor's office can fix and "
                 "resubmit. If not, file a written appeal before the deadline on the letter, usually 180 days, with a "
                 "letter from your doctor explaining why you need it."],
     "ask": ""},
    {"id": "health.insurance.prior_authorization",
     "any": ["prior authorization", "prior authorisation", "prior auth", "preauthorization", "pre authorization",
             "preauthorisation", "pre approval", "preapproval", "pre approved", "preapproved", "pre cert*"],
     "also": [CARE + ["mri", "scan", "surgery", "procedure", "medication*", "drug", "drugs", "test"]],
     "not": NOT_OTHER + ["loan", "mortgage", "credit card", "apartment", "car loan"],
     "answers": ["Prior authorization means your insurer has to approve a test, drug or procedure before you get it, or "
                 "it may not pay. Your doctor's office sends the request, so ask them to confirm it's approved before "
                 "your appointment, and call your insurer if it's taken more than a week or two."],
     "ask": ""},
    {"id": "health.insurance.approval",
     "any": ["approve", "approves", "approved", "approval", "sign off", "authorize", "authorise", "authorization"],
     "also": [["insurance", "insurer", "health plan", "my plan", "medicare", "medicaid"],
              ["mri", "scan", "surgery", "procedure", "medication*", "drug", "drugs", "test", "tests", "treatment",
               "specialist", "referral", "physical therapy", "first"]],
     "not": NOT_OTHER + ["loan", "mortgage", "credit card", "apartment", "car loan", "denied", "denial", "rejected"],
     "answers": ["Often, yes: many plans need prior authorization for MRIs, CT scans, surgery and some medicines, "
                 "meaning the insurer approves it first or may not pay. Your doctor's office sends the request, so ask "
                 "them to confirm it's approved before your appointment, and call the number on your card if it's "
                 "taking more than a week or two."],
     "ask": ""},
    {"id": "health.insurance.medical_bill",
     "any": ["medical bill*", "hospital bill*", "doctor bill*", "doctor's bill*", "er bill*", "bill from my doctor",
             "bill from the doctor", "bill from the hospital", "bill from my checkup", "surprise bill*",
             "bill for my visit", "bill after my"],
     "also": [["wrong", "mistake*", "error*", "too high", "too much", "expensive", "afford", "can not pay", "negotiate",
               "lower", "reduce", "dispute", "payment plan", "huge", "big", "pay it", "what do i do", "what should i do",
               "unexpected", "did not expect"]],
     "not": NOT_OTHER,
     "answers": ["Ask for an itemized bill and compare it with your insurer's explanation of benefits, since billing "
                 "errors are common. If it's right but more than you can pay, call the billing office: most will set "
                 "up an interest-free payment plan, and many hospitals offer discounts or financial aid if you ask."],
     "ask": ""},
]
