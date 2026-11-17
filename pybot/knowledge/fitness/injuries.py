"""Exercise injuries: shin splints, runner's knee, IT band pain, plantar fasciitis, Achilles pain,
blisters, running with bad knees, staying injury-free when running or lifting, and coming back
after an injury. "What are common running injuries?" lists are the examples module's
(knowledge/lists/fitness.py); sprains and strains in general are health's.

A named condition ("shin splints", "plantar fasciitis") is enough on its own; a body part
("my heel hurts") needs an exercise word as well, so a sore heel from new work shoes stays
with health.
"""

from ._shared import EXERCISE

_ACTIVE = ["run", "runs", "running", "runner", "runners", "jog", "jogging", "jogger", "marathon", "5k", "10k",
           "half marathon", "parkrun", "sprint*", "hike", "hiking", "walk", "walking", "jump*", "basketball",
           "soccer", "football", "tennis", "dance", "dancing", "hiit", "plyometric*"] + EXERCISE

_SHIN_SPLINTS = ("Shin splints usually mean you've done too much too soon, so cut back or swap running for cycling or "
                 "swimming for a week or two, and ice your shins for 15 minutes after activity. To stop them coming "
                 "back, add distance by no more than about 10% a week, run on softer ground like grass or trails, "
                 "replace worn-out shoes and strengthen your calves with heel raises.")

_RUNNERS_KNEE = ("Pain around or behind the kneecap after running is usually runner's knee, from weak hips and thighs "
                 "or a jump in mileage. Cut back for a week or two, ice it after activity, and strengthen with "
                 "squats, step-ups, glute bridges and clamshells; shorter, quicker steps also ease the load. See a "
                 "physio if it lasts more than a couple of weeks or the knee swells.")

_IT_BAND = ("Pain on the outside of the knee in runners is usually IT band syndrome. Cut back your mileage and avoid "
            "downhills for a while, foam roll your outer thigh and glutes, and strengthen your hips with clamshells, "
            "side-lying leg raises and side planks. It usually settles in 3 to 6 weeks; see a physio if it doesn't.")

_PLANTAR = ("Plantar fasciitis, a stabbing heel pain that's worst with your first steps in the morning, usually "
            "settles over a few weeks to months with less running and standing, calf stretches, rolling your foot "
            "over a frozen water bottle for 10 minutes, and supportive shoes (avoid going barefoot or wearing flat "
            "flip-flops). See a doctor or physio if it isn't improving after a month.")

_ACHILLES = ("Achilles pain at the back of the heel is usually tendinopathy from adding running or hills too fast. "
             "Cut back, skip hills and speedwork, and do slow heel drops off a step, 3 sets of 15 once or twice a "
             "day, which is the best-studied fix. A sudden sharp pain or a pop at the back of the ankle needs a "
             "doctor straight away.")

ENTRIES = [
    {"id": "fitness.injury.shin_splints",
     "any": ["shin splint*", "shinsplint*", "medial tibial stress"],
     "not": ["dog", "dogs", "horse", "horses"],
     "answers": [_SHIN_SPLINTS]},

    {"id": "fitness.injury.shin_pain",
     "any": ["shin pain", "shins hurt", "shin hurts", "shins ache", "shins are sore", "sore shins", "pain in my shin*",
             "my shins", "my shin", "front of my legs hurt", "lower legs hurt"],
     "also": [_ACTIVE],
     "not": ["bruise*", "bruising", "kicked", "hit my shin", "banged", "bumped", "coffee table", "dog", "dogs"],
     "answers": [_SHIN_SPLINTS]},

    {"id": "fitness.injury.runners_knee",
     "any": ["runner's knee", "runners knee", "knee pain", "knees hurt", "knee hurts", "knees ache", "knee aches",
             "sore knee*", "pain in my knee*", "pain in the knee*", "knees are sore", "knee is sore", "knees hurting",
             "knee is hurting", "knees start hurting", "knees start to hurt", "knee started hurting", "aching knees",
             "achy knees", "hurts my knees", "kneecap", "knee cap"],
     "also": [["run", "runs", "running", "runner", "runners", "jog", "jogging", "marathon", "5k", "10k", "parkrun",
               "runner's knee", "runners knee"]],
     "not": ["outside of my knee", "outside of the knee", "outer knee", "side of my knee", "it band", "itb",
             "iliotibial", "bad knee", "bad knees", "can i still", "can i run", "should i run", "safe to run",
             "worried about my knee*", "protect my knee*", "bad for my knee*", "bad for your knee*", "bad for the knee*",
             "surgery", "replacement", "torn", "acl", "meniscus", "swollen", "dog", "dogs"],
     "answers": [_RUNNERS_KNEE]},

    {"id": "fitness.injury.it_band",
     "any": ["it band", "itb", "iliotibial"],
     "not": ["dog", "dogs"],
     "answers": [_IT_BAND]},

    {"id": "fitness.injury.outer_knee",
     "any": ["outside of my knee", "outside of the knee", "outer knee", "side of my knee", "outer thigh",
             "outside of my thigh"],
     "also": [_ACTIVE],
     "not": ["dog", "dogs", "tattoo"],
     "answers": [_IT_BAND]},

    {"id": "fitness.injury.plantar_fasciitis",
     "any": ["plantar fasciitis", "plantar fascitis", "plantar faciitis", "plantar"],
     "not": ["dog", "dogs", "wart", "warts"],
     "answers": [_PLANTAR]},

    {"id": "fitness.injury.heel_pain",
     "any": ["heel pain", "heels hurt", "heel hurts", "pain in my heel*", "sore heel*", "heels are sore",
             "bottom of my foot", "bottom of my feet", "arch pain", "arches hurt", "arch of my foot"],
     "also": [_ACTIVE],
     "not": ["achilles", "back of my heel", "back of the heel", "blister*", "high heels", "dog", "dogs"],
     "answers": [_PLANTAR]},

    {"id": "fitness.injury.achilles",
     "any": ["achilles", "back of my heel", "back of the heel", "back of my ankle"],
     "also": [_ACTIVE + ["hurt*", "pain", "painful", "sore", "ache", "aches", "aching", "tight", "tendon",
                         "tendinitis", "tendonitis", "tendinopathy", "swollen", "stiff"]],
     "not": ["achilles heel", "achilles' heel", "who was", "greek", "myth*", "trojan", "troy", "iliad", "homer",
             "legend", "story", "dog", "dogs", "rupture*", "torn", "snapped"],
     "answers": [_ACHILLES]},

    {"id": "fitness.injury.blisters",
     "any": ["blister*"],
     "also": [["run", "runs", "running", "runner", "runners", "jog", "jogging", "marathon", "5k", "10k", "parkrun",
               "hike", "hiking", "walk", "walking", "new shoes", "sneakers", "trainers", "running shoes", "socks",
               "workout*", "exercise", "gym", "lifting", "rowing", "pull ups", "feet", "foot", "toes", "heel*"]],
     "not": ["burn", "burns", "burned", "sunburn*", "chickenpox", "cold sore*", "mouth", "lip", "lips", "rash",
             "paint", "dog", "dogs", "paw*"],
     "answers": ["Blisters come from friction, so wear snug, moisture-wicking socks (synthetic or merino, never "
                 "cotton), make sure your shoes leave a thumb's width at the toe and don't let your heel slip, and "
                 "rub anti-chafe balm or petroleum jelly on hot spots before you go. If one forms, leave it intact "
                 "and cover it with a hydrocolloid blister plaster such as Compeed."]},

    {"id": "fitness.injury.bad_knees",
     "any": ["bad knee", "bad knees", "weak knees", "knee problems", "knee problem", "knee issues", "dodgy knee*",
             "arthritis in my knee*", "knee arthritis", "old knee injury", "knee injury", "worried about my knee*",
             "protect my knee*", "easy on my knees", "easier on my knees", "easy on the knees", "hard on my knees",
             "hard on the knees", "bad for my knee*", "bad for your knee*", "bad for the knee*", "ruin my knees",
             "damage my knees", "wreck my knees"],
     "also": [["run", "running", "runner", "jog", "jogging", "marathon", "5k", "10k"],
              ["can i", "should i", "is it", "safe", "okay", "ok", "bad for", "still", "able to", "start",
               "is running", "is jogging", "bad idea", "good idea", "will running", "does running", "make it worse",
               "worse", "hurt my knees"]],
     "not": ["dog", "dogs", "surgery", "replacement", "torn", "acl", "meniscus"],
     "answers": ["Usually, yes: running doesn't wear out healthy knees, and studies find recreational runners get "
                 "knee arthritis less often than non-runners. Start with run-walk intervals on softer surfaces, "
                 "build by about 10% a week, wear supportive shoes and strengthen your quads and hips with squats "
                 "and step-ups. If running hurts, cycling, swimming and the elliptical keep you fit with less impact, "
                 "and a physio can check what your knees need."]},

    {"id": "fitness.injury.prevent_running",
     "any": ["prevent", "preventing", "prevention", "avoid", "avoiding", "reduce the risk", "lower the risk",
             "lower my risk", "reduce my risk", "injury free", "stay healthy", "without getting hurt",
             "without hurting myself", "without getting injured", "not get hurt", "not get injured", "worried about",
             "afraid of", "scared of"],
     "also": [["injury", "injuries", "injured", "injure", "hurt", "hurting myself", "getting hurt"],
              ["run", "runs", "running", "runner", "runners", "jog", "jogging", "marathon", "5k", "10k"]],
     "not": ["common running injur*", "common injur*", "injuries are common", "types of injur*", "kinds of injur*",
             "which injur*", "what injur*", "list", "shin splint*", "plantar", "achilles", "it band", "knee",
             "knees", "blister*", "dog", "dogs"],
     "answers": ["Most running injuries come from doing too much too soon, so build your weekly distance by no more "
                 "than about 10%, keep most runs at an easy, chatty pace and take at least one or two rest days a "
                 "week. Warm up with brisk walking and leg swings, replace your shoes every 300 to 500 miles, and do "
                 "two short strength sessions a week for your hips, glutes and calves."]},

    {"id": "fitness.injury.prevent_lifting",
     "any": ["prevent", "preventing", "prevention", "avoid", "avoiding", "reduce the risk", "lower the risk",
             "lower my risk", "reduce my risk", "injury free", "without getting hurt", "without hurting myself",
             "without getting injured", "not get hurt", "not get injured", "worried about", "afraid of", "scared of",
             "safely", "be safe", "stay safe"],
     "also": [["injury", "injuries", "injured", "injure", "hurt", "hurting myself", "getting hurt", "safely",
               "safe"],
              ["lift", "lifting", "lifts", "weights", "weight training", "strength training", "weightlifting",
               "deadlift*", "squat*", "bench press", "barbell", "dumbbell*", "gym"]],
     "not": ["run", "running", "runner", "jog", "jogging", "kid", "kids", "teen*", "child", "children", "son",
             "daughter", "pregnan*", "back pain", "dog", "dogs"],
     "answers": ["Learn each lift with a light weight first, or book a session with a trainer, and warm up with 5 "
                 "minutes of easy cardio and a couple of lighter sets. Add weight gradually, about 5% at a time, end "
                 "a set when your form starts to slip, keep your back neutral and your core braced, and give each "
                 "muscle group about 48 hours before training it hard again."]},

    {"id": "fitness.injury.comeback",
     "any": ["after an injury", "after injury", "after my injury", "after being injured", "after getting injured",
             "coming back from an injury", "come back from an injury", "coming back from injury",
             "returning from injury", "returning from an injury", "recovering from an injury",
             "recovered from an injury", "back from injury", "back from an injury", "since my injury",
             "injury comeback", "had an injury"],
     "also": [_ACTIVE],
     "not": ["dog", "dogs", "cat", "cats", "surgery", "concussion*", "head injury", "insurance", "lawyer", "claim",
             "work injury", "at work"],
     "answers": ["Get the all-clear from your doctor or physio first, then restart at about half of what you used "
                 "to do, with shorter, easier sessions and a rest day between. Mild discomfort, up to about 3 out of "
                 "10, that settles by the next morning is usually fine; sharper or lingering pain means back off. "
                 "Keep up your rehab exercises and build by about 10% a week."]},

    {"id": "fitness.injury.prevent_general",
     "any": ["prevent", "preventing", "prevention", "avoid", "avoiding", "reduce the risk", "lower the risk",
             "lower my risk", "reduce my risk", "injury free", "without getting hurt", "without hurting myself",
             "without getting injured", "not get hurt", "not get injured", "stay safe", "be safe"],
     "also": [["injury", "injuries", "injured", "injure", "hurt", "hurting myself", "getting hurt"],
              EXERCISE + ["sport", "sports", "sporty", "athletic", "active", "fit", "class", "classes", "hiit",
                          "crossfit"]],
     "not": ["run", "running", "runner", "jog", "jogging", "marathon", "5k", "10k", "lift", "lifting", "weights",
             "squat*", "deadlift*", "kid", "kids", "child", "children", "teen*", "son", "daughter", "pregnan*", "dog",
             "dogs", "work", "job", "office", "desk", "back pain", "knee", "knees"],
     "answers": ["Warm up for 5 to 10 minutes first, build intensity gradually (about 10% more a week), learn good form "
                 "with light loads, and rest at least a day between hard sessions for the same muscles. Wear proper "
                 "shoes for the activity, stay hydrated, and stop if you feel sharp pain rather than ordinary effort; "
                 "mixing in strength and mobility work protects joints too."]},
]
