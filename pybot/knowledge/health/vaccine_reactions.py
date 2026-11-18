"""Health: how the body reacts after a shot. A sore arm, feeling achy or feverish for a day or
two after a flu, COVID, tetanus or other vaccine, and a baby who is fussy after routine shots.

Which vaccines adults need belongs to health.vaccines.adults_need and what a flu shot is to
health.flu.shot; these entries answer the reaction itself, so they match a symptom word and a
vaccine word.
"""

from ._shared import PETS

SHOT = ["shot", "shots", "vaccine", "vaccines", "vaccinated", "vaccination", "vaccinations", "jab", "jabs",
        "booster", "boosters", "injection", "injections", "immunization*", "immunisation*", "flu shot", "covid shot",
        "tetanus", "shingles shot", "shingrix", "hpv shot", "pneumonia shot"]

BABY = ["baby", "baby's", "babies", "infant", "infants", "newborn", "newborns", "toddler", "toddlers", "my son",
        "my daughter", "month old", "months old", "little one", "my kid", "my child", "her first", "his first"]

ENTRIES = [
    {"id": "health.vaccine.sore_arm",
     "any": ["sore arm", "arm sore", "arm is sore", "arm hurt*", "arm to hurt", "arm will hurt", "arm ache*",
             "arm aching", "arm pain", "arm is swollen", "arm swollen", "swollen arm", "lump on my arm",
             "arm is red", "red arm", "can not lift my arm", "arm feels heavy", "arm is tender",
             "arm is still sore", "arm still sore", "arm still hurts", "arm is still hurting", "arm still aches",
             "arm is still aching", "arm is still swollen", "arm still feels"],
     "also": [SHOT],
     "not": PETS + BABY,
     "weight": 0.05,
     "answers": ["That's completely normal: soreness where the needle went in, lasting a day or two, is the most "
                 "common reaction to any vaccine, because your immune system is getting to work right there. Keep "
                 "using the arm, since moving it eases the ache, and a cool pack or ibuprofen afterward helps; call "
                 "your doctor if redness keeps spreading after 2 days."],
     "ask": ""},
    {"id": "health.vaccine.side_effects",
     "any": ["side effect*", "achy", "aches", "aching", "tired", "exhausted", "wiped out", "fever", "feverish",
             "chills", "headache", "feel sick", "feel awful", "feel terrible", "feel crummy", "feel lousy",
             "feel bad", "feeling bad", "feel rough", "run down", "under the weather", "reaction", "nauseous",
             "how long does it last", "how long will it last", "how long do they last"],
     "also": [SHOT],
     "not": PETS + BABY + ["sore arm", "arm sore", "arm hurt*", "arm to hurt", "allergic", "allerg*", "do i need",
                           "should i get", "where can i get", "how often", "cost", "price", "insurance", "travel",
                           "before my trip", "dog*", "cat*"],
     "answers": ["Feeling achy, tired, headachy or a little feverish for a day or two is a normal sign your immune "
                 "system is responding, and it usually fades within 48 hours. Rest, drink plenty of fluids and take "
                 "acetaminophen or ibuprofen if you need it. Call your doctor if it lasts more than 3 days, and get "
                 "help right away for trouble breathing or swelling of the face."],
     "ask": ""},
    {"id": "health.vaccine.baby_reaction",
     "any": ["fussy", "fussier", "cranky", "crying", "cries", "irritable", "sleepy", "sleeping a lot", "fever",
             "clingy", "upset", "screaming", "leg is swollen", "swollen leg", "lump on her leg", "lump on his leg",
             "side effect*", "normal"],
     "also": [SHOT + ["2 month shots", "4 month shots", "6 month shots", "12 month shots", "checkup shots"], BABY],
     "not": PETS + ["allergic", "do i need", "should i get", "schedule", "delay*", "skip*", "autism"],
     "weight": 0.05,
     "answers": ["Yes, fussiness, extra sleepiness, a low fever and a sore, slightly swollen leg or arm for a day or two "
                 "are common after shots. Lots of cuddles and feeds help, and you can give infant acetaminophen if "
                 "your pediatrician okays the dose. Call the doctor for a fever of 104 F (40 C) or higher, crying "
                 "that won't settle for 3 hours, or if the baby seems unusually floppy or hard to wake."],
     "ask": ""},
]
