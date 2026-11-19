"""Getting ready for a medical visit: what to do before a check-up or doctor's appointment, the
insurance checks to make first, and how to prepare for a shot. People ask these on their own
("How should I prepare for my physical?") and right after a first question about the visit
("I'm due for a check-up. ... Is there anything I should do to prepare?"), where the contextual
reading (pybot/memory/followup.py) used to give the earlier topic again for want of an entry.
What to bring and what happens at a check-up are health.doctor.what_to_bring and
health.doctor.checkup_expect (doctor_visits.py)."""

_VISIT = ["check up", "check ups", "checkup", "checkups", "physical", "physicals", "annual exam", "annual physical",
          "yearly physical", "annual check up", "annual checkup", "yearly check up", "yearly checkup", "wellness visit",
          "wellness exam", "doctor*", "doctor's", "physician*", "gp", "appointment*", "medical visit*",
          "primary care", "new patient"]
_PREP = ["prepare", "prepares", "preparing", "preparation", "preparations", "prep", "get ready", "getting ready",
         "do anything before", "do before", "anything i should do", "anything i need to do", "anything to do before",
         "need to do anything", "should i do anything", "beforehand", "ahead of my", "ahead of the"]
# Visits with their own routine (pets, teeth, eyes, procedures, scans) and appointments that are not medical.
_NOT_VISIT = ["vet", "vets", "veterinarian", "dog", "dogs", "puppy", "cat", "cats", "kitten", "pet", "pets",
              "dentist*", "dental", "teeth", "orthodont*", "eye exam", "optometrist", "surgery", "operation",
              "procedure", "colonoscopy", "endoscopy", "mri", "ct scan", "x ray", "ultrasound", "biopsy", "labor",
              "interview", "interviews", "hair", "haircut", "salon", "barber", "nail*", "court", "tax*", "visa",
              "passport", "dmv", "bank", "lawyer", "therap*", "counsel*", "pregnan*", "baby", "babies", "kid",
              "kids", "child", "children", "son", "daughter", "toddler", "telehealth", "video visit", "virtual visit"]
_SHOT = ["vaccin*", "vaccine*", "immuniz*", "immunis*", "shot", "shots", "jab", "jabs", "flu shot", "booster",
         "boosters"]
_INSURER = ["insurance", "insurer", "insured", "health plan", "blue cross", "blue shield", "bcbs", "aetna", "cigna",
            "united healthcare", "unitedhealthcare", "kaiser", "humana", "anthem", "medicaid", "medicare",
            "in network", "out of network", "copay", "copays", "co pay", "coverage", "covered", "covers"]

ENTRIES = [
    {"id": "health.doctor.prepare_visit",
     "any": _PREP,
     "also": [_VISIT],
     "not": _NOT_VISIT + _INSURER + ["fast", "fasting", "blood test", "blood work", "bloodwork", "nervous",
                                            "anxious", "scared", "afraid", "bring", "wear"],
     "answers": ["Before a check-up or doctor's appointment, write down your symptoms (when they started and "
                 "what makes them better or worse) and the questions you want answered, and list every medicine "
                 "and supplement you take, with the doses. Bring your photo ID and insurance card, ask the office whether you should skip "
                 "breakfast if blood work is planned, and arrive 10 to 15 minutes early for the paperwork."],
     "ask": ""},
    {"id": "health.doctor.insurance_before_visit",
     "any": _INSURER,
     "also": [_VISIT, _PREP + ["before my", "before the", "before i go", "before going"]],
     "not": _NOT_VISIT + _SHOT + ["cost*", "how much", "price*", "pay for", "afford", "cheap*", "no insurance",
                                  "without insurance", "uninsured", "switch*", "change my", "choose", "pick",
                                  "which plan", "best plan"],
     "answers": ["Check two things before you go: that the doctor is in-network for your exact plan, on your "
                 "insurer's website or by calling the member number on the back of your card, and whether your "
                 "plan needs a referral from your primary care doctor first. Ask the office what your copay will "
                 "be, then bring the card and a photo ID to the appointment."],
     "ask": ""},
    {"id": "health.vaccine.prepare",
     "any": _SHOT,
     "also": [["prepare", "prepares", "preparing", "preparation", "preparations", "prep", "get ready",
               "getting ready", "before getting", "before i get", "before my shot", "before my vaccin*",
               "before the shot", "before the vaccin*", "beforehand", "do anything before", "anything i should do",
               "anything i need to do", "eat before", "eat beforehand", "what to wear", "what should i wear"]],
     "not": _NOT_VISIT + ["travel", "traveling", "travelling", "trip", "abroad", "country", "countries", "side effect*",
                          "sore", "reaction*", "after my", "after the", "afterward*", "booster seat"],
     "answers": ["A vaccine or booster shot needs very little prep: eat something and drink some water beforehand "
                 "so you're less likely to feel faint, and wear a short-sleeved or loose top so your upper arm is easy to reach. Bring your "
                 "ID, insurance card and vaccination record, mention any allergies or past reactions, and plan to "
                 "stay about 15 minutes afterward so they can check on you."],
     "ask": ""},
]
