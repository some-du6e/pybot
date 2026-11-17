"""Work: getting to work. Making a commute more enjoyable or productive, cutting its cost and
stress, and why cycling to work pays off.

Modes in depth (bikes, buses, trains, e-scooters, carpools, park and ride) belong to the
transport tables and the glossary; these entries answer the commuter's own question, so each one
needs a commute word and a commute-specific ask. Live asks (traffic now, the next bus) are left
to the live module."""

from ._people import FAMILY, SCHOOL

COMMUTE = ["commute", "commutes", "commuting", "my drive to work", "drive to work", "the drive to work",
           "trip to work", "ride to work", "journey to work", "getting to work", "way to work", "train to work",
           "bus to work", "commute to work", "commuting to work"]
LIVE = ["right now", "today", "tonight", "this morning", "near me", "traffic report", "next bus", "next train",
        "schedule for", "timetable"]
NOT_HERE = LIVE + FAMILY + SCHOOL

ENTRIES = [
    {"id": "work.commute.make_better",
     "any": ["enjoyable", "productive", "productively", "more fun", "less boring", "boring", "bearable", "pass the time",
             "make the most of", "make good use of", "use my commute", "use the time", "what to do on", "what to do during",
             "things to do on", "things to do during", "what can i do on", "what can i do during", "listen to",
             "podcast*", "audiobook*", "kill time", "make it go faster", "go by faster", "more pleasant"],
     "also": [COMMUTE],
     "not": NOT_HERE + ["cost", "cheaper", "save money", "stress*", "traffic"],
     "weight": 0.1,
     "answers": ["Turn it into your own time: queue up podcasts, audiobooks or a language app like Duolingo, and on a "
                 "train or bus read, plan your day or clear messages so you can switch off sooner at home. If you "
                 "drive, stick to audio and leave 10 minutes early so delays don't spoil it. How long is your commute "
                 "each way?"]},
    {"id": "work.commute.stress",
     "any": ["stress*", "less stressful", "frustrat*", "traffic", "road rage", "anxious", "anxiety", "tiring",
             "exhausting", "draining", "hate my commute", "dread my commute", "long commute", "awful commute",
             "terrible commute", "worn out", "too long"],
     "also": [COMMUTE],
     "not": NOT_HERE + ["cost", "cheaper", "save money", "enjoyable", "productive", "productively", "podcast*",
                        "audiobook*", "traffic light*", "traffic laws", "traffic ticket*"],
     "weight": 0.1,
     "answers": ["Leave 10 to 15 minutes earlier so delays stop feeling urgent, check a traffic or transit app before "
                 "you go, and fill the time with a podcast or audiobook you look forward to. If it's long every day, "
                 "ask about shifting your hours to miss rush hour, a remote day or two, or switching to the train or "
                 "a park and ride. How long is your commute now?"]},
    {"id": "work.commute.cost",
     "any": ["cost", "costs", "cheaper", "cheapest", "save money", "saving money", "expensive", "afford", "money on",
             "spend less", "spending less", "cut the cost", "reduce the cost", "budget"],
     "also": [COMMUTE + ["gas money", "parking costs", "parking at work"]],
     "not": NOT_HERE + ["car insurance", "buy a car", "buying a car", "which car", "electric car", "lease"],
     "weight": 0.1,
     "answers": ["Compare the full cost per trip, then try the cheapest option that fits: carpooling splits gas and "
                 "parking, a monthly transit pass usually beats single fares, and cycling or walking short distances "
                 "costs almost nothing. Ask your employer about commuter benefits or parking subsidies, and a remote "
                 "day or two a week cuts costs fastest. How do you get to work now?"]},
    {"id": "work.commute.cycling_benefits",
     "any": ["bike to work", "biking to work", "cycle to work", "cycling to work", "ride my bike to work",
             "riding my bike to work", "bike commut*", "bicycle to work", "cycle commut*", "commute by bike",
             "commuting by bike", "commute on a bike", "cycling commute", "e bike to work"],
     "also": [["benefit*", "advantage*", "pros", "good idea", "worth it", "why", "good for", "healthier", "reasons"]],
     "not": NOT_HERE + ["cons", "disadvantage*", "safe", "safety", "what do i need", "what should i wear", "gear",
                        "which bike", "what bike", "buy a bike", "lock"],
     "weight": 0.2,  # "biking instead of driving" also fires the compare row commute.bike_walk_drive at 0.70
     "answers": ["Cycling to work builds exercise into your day, which is good for your heart, weight and mood, and in "
                 "a city it's often the fastest way to cover 2 to 8 miles because you skip traffic and parking. It "
                 "also saves money on gas, fares and parking and cuts your carbon footprint; a helmet, lights and a "
                 "solid lock are all you need to start. How far is your commute?"]},
    {"id": "work.commute.walking_benefits",
     "any": ["walk to work", "walking to work", "walk to the office", "walking to the office", "walk to my job",
             "walk to my office", "walking commute", "commute on foot", "commuting on foot", "walk instead of driving",
             "walking instead of driving", "walk my commute", "walk to and from work"],
     "also": [["benefit*", "advantage*", "pros", "good idea", "worth it", "why", "good for", "healthier", "reasons",
               "good for you", "healthy"]],
     "not": NOT_HERE + ["cons", "disadvantage*", "safe", "safety", "shoes", "what should i wear", "rain", "snow",
                        "dark", "how far", "how long"],
     "weight": 0.2,  # the compare row commute.bike_walk_drive answers "walking instead of driving" at 0.70
     "answers": ["Walking to work builds exercise into your day, which is good for your heart, weight and mood, and it "
                 "lowers stress so you arrive more alert. It also saves money on gas and parking, cuts your carbon "
                 "footprint and gives you time to think or listen to a podcast; walking part of the way, from a bus "
                 "stop or a farther parking spot, counts too. How far is your commute?"]},
]
