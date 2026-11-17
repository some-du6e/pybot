"""Apps by purpose for health and habits: period tracking, medication reminders, finding a doctor,
mental health,
quitting smoking, fasting, drinking more water, sleep sounds, habit trackers and journaling.
Same three-part match as apps.py: an app word, the purpose and a recommendation ask. Crisis words
keep every entry out, and fitness, meditation and sleep tracking stay with their own entries."""

from .apps import APP, APP_TROUBLE, KIDS, LIST_ASK, OTHER_SOFTWARE, PETS, answer

_TRACK = ["track", "tracking", "tracker", "trackers", "keep track", "log", "logging", "help me", "help with",
          "remind", "reminder", "reminders"]
_CRISIS = ["suicid*", "kill myself", "self harm", "hurt myself", "end my life", "crisis", "emergency"]

ENTRIES = [
    {"id": "technology.apps.period_tracker",
     "any": APP + ["period tracker", "period trackers", "cycle tracker", "cycle trackers"],
     "also": [["period", "periods", "menstrual", "menstruation", "cycle tracking", "track my cycle", "my cycle",
               "ovulation", "ovulating", "fertility", "fertile", "pms", "trying to conceive", "trying for a baby"],
              LIST_ASK + _TRACK + ["predict", "predicts"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + _CRISIS + [
         "trial", "free trial", "time period", "waiting period", "grace period", "period of time", "historical",
         "data", "sell", "selling", "i am pregnant", "she is pregnant", "my pregnancy", "pregnancy app*",
         "while pregnant"],
     "ask": "",
     "answers": [answer("Clue and Flo are the most popular period trackers: you log your period and symptoms, and "
                        "they predict your next period and fertile window. Apple Health and Samsung Health have "
                        "cycle tracking built in, Stardust and Period Calendar are simple free picks, and Natural "
                        "Cycles, used with a daily temperature reading, is FDA-cleared as birth control.")]},
    {"id": "technology.apps.medication",
     "any": APP,
     "also": [["medication", "medications", "medicine", "medicines", "meds", "pill", "pills", "prescription",
               "prescriptions", "vitamins", "supplements", "dose", "doses", "insulin", "inhaler"],
              LIST_ASK + _TRACK + ["remember", "forget", "forgetting", "manage"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + _CRISIS + [
         "order", "ordering", "buy", "buying", "delivery", "deliver", "cheap*", "price*", "cost*", "coupon*",
         "discount*", "interaction*", "side effect*", "identify", "identifier", "sleeping pill*", "birth control",
         "the pill"],
     "ask": "",
     "answers": [answer("Medisafe is the most popular free pill reminder: it alerts you at each dose, tracks refills "
                        "and can let a family member know if you miss one. MyTherapy also logs symptoms and blood "
                        "pressure, and on an iPhone the Health app's Medications section sets reminders without "
                        "another app. Your pharmacy's app can usually send refill reminders too.")]},
    {"id": "technology.apps.doctor_finder",
     "any": APP + ["website", "websites", "site", "sites"],
     "also": [["doctor", "doctors", "dentist", "dentists", "pediatrician", "paediatrician", "specialist",
               "specialists", "dermatologist", "physician", "physicians", "gp", "family doctor", "primary care"],
              ["find", "finding", "choose", "choosing", "pick", "book", "booking", "appointment", "appointments",
               "rate", "ratings", "reviews", "compare", "good", "best", "new"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + _CRISIS + ["online", "video", "virtual", "telehealth",
                                                            "telemedicine", "see a doctor", "talk to a doctor",
                                                            "chat with a doctor", "symptom*", "diagnos*",
                                                            "prescri*", "medication*", "doctor who", "dr who",
                                                            "become a", "medical school"],
     "ask": "",
     "answers": [answer("Zocdoc lets you search for doctors and dentists who take your insurance, read verified "
                        "patient reviews and book online, and Healthgrades has detailed profiles and ratings. Your "
                        "insurer's online directory shows who's in network, and asking friends or your current "
                        "doctor for a referral is still one of the best ways to find someone good.")]},
    {"id": "technology.apps.mental_health",
     "any": APP + ["website", "websites", "online therapy", "therapy app*", "online counseling",
                   "online counselling"],
     "also": [["mental health", "depression", "depressed", "therapy", "therapist", "therapists", "counseling",
               "counselling", "counselor", "counsellor", "mood", "moods", "cbt", "mental wellbeing",
               "emotional wellbeing", "low mood", "feeling down"],
              LIST_ASK + ["help", "help me", "help with", "cope", "coping", "manage", "track", "talk to someone"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + _CRISIS + KIDS + [
         "teen", "teens", "teenager*", "physical therapy", "physiotherapy", "speech therapy", "occupational therapy",
         "massage", "mood lighting", "mood ring", "mood board*", "journal*", "diary", "become a therapist"],
     "ask": "",
     "answers": [answer("Sanvello and MindShift CBT (free) teach practical tools for anxiety and low mood, with mood "
                        "tracking, and Headspace and Calm help with everyday stress through short guided exercises. "
                        "To talk to someone, BetterHelp and Talkspace match you with a licensed therapist by video, "
                        "phone or chat, and many employers offer a few free counseling sessions through an employee "
                        "assistance program.")]},
    {"id": "technology.apps.quit_smoking",
     "any": APP,
     "also": [["smoking", "smoke", "cigarette", "cigarettes", "cigs", "vaping", "vape", "nicotine", "tobacco"],
              ["quit", "quitting", "stop", "stopping", "give up", "giving up", "cut down", "cut back", "kick the habit",
               "help me", "smoke free"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + _CRISIS + KIDS + [
         "smoke detector*", "smoke alarm*", "smoker", "smokers", "smoked", "smoking meat", "bbq", "barbecue",
         "brisket", "grill*", "wildfire*", "smoke from", "air quality", "fire*"],
     "ask": "",
     "answers": [answer("Smoke Free and QuitNow! track your smoke-free days, the money you've saved and your health "
                        "milestones, with tips for getting through cravings, and the US National Cancer Institute's "
                        "QuitGuide is free; in the UK, the NHS Quit Smoking app does the same. Pairing an app with "
                        "nicotine patches or gum, or a free quitline like 1-800-QUIT-NOW, makes quitting far more "
                        "likely to stick.")]},
    {"id": "technology.apps.fasting",
     "any": APP + ["fasting tracker*", "fasting timer*"],
     "also": [["fasting", "intermittent fasting", "time restricted eating", "eating window", "16 8", "omad"],
              LIST_ASK + _TRACK + ["timer"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + KIDS + ["ramadan", "lent", "religious", "blood test*",
                                                          "before surgery", "pregnan*"],
     "ask": "",
     "answers": [answer("Zero is the most popular free fasting timer, with ready-made schedules like 16:8 and "
                        "reminders when your eating window opens and closes, and Fastic, BodyFast and Simple add meal "
                        "ideas and coaching. If you already log food in MyFitnessPal or Lose It!, both have fasting "
                        "trackers too. Check with your doctor first if you have diabetes or take medication.")]},
    {"id": "technology.apps.water_reminders",
     "any": APP + ["water reminder*", "water tracker*", "hydration reminder*", "hydration tracker*"],
     "also": [["water", "hydrated", "hydration", "hydrate", "fluids"],
              LIST_ASK + _TRACK + ["remember", "forget", "forgetting", "drink more", "drinking more"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + KIDS + ["water bill*", "water quality", "water filter*",
                                                          "water damage", "water leak*", "water heater*",
                                                          "plant*", "garden*", "lawn", "pool", "swim*", "boat*",
                                                          "fishing", "tide*", "surf*", "weather", "rain*"],
     "ask": "",
     "answers": [answer("WaterMinder and Hydro Coach set a daily goal from your weight and activity and remind you "
                        "through the day, and Plant Nanny and Waterllama make it a game by growing a plant or caring "
                        "for a llama as you drink. A smart bottle like HidrateSpark glows when it's time for a sip, "
                        "and your phone's own reminders work fine for an hourly nudge.")]},
    {"id": "technology.apps.sleep_sounds",
     "any": APP,
     "also": [["white noise", "brown noise", "pink noise", "sleep sounds", "rain sounds", "nature sounds",
               "ambient sounds", "ambient noise", "background noise", "background sounds", "soothing sounds",
               "relaxing sounds", "calming sounds", "sleep stories", "sleep story", "soundscape*"],
              LIST_ASK + ["help me", "sleep", "fall asleep", "play"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + ["noise cancel*", "noisy neighbor*", "noisy neighbour*",
                                                   "measure", "decibel*", "machine", "machines", "headphones",
                                                   "earbuds", "speaker*"],
     "ask": "",
     "answers": [answer("BetterSleep and White Noise Lite have hundreds of sounds, from rain and fans to brown noise, "
                        "that you can mix and set on a timer, and myNoise is a favorite for its realistic, adjustable "
                        "soundscapes. Calm and Headspace add sleep stories, and phones have it built in: iPhone's "
                        "Background Sounds (in Accessibility settings) and Google's Clock app both play soothing "
                        "sounds at bedtime.")]},
    {"id": "technology.apps.habit_tracker",
     "any": APP + ["habit tracker", "habit trackers"],
     "also": [["habit", "habits", "routine", "routines", "streak", "streaks", "daily goals", "resolution",
               "resolutions"],
              LIST_ASK + _TRACK + ["build", "building", "stick to", "keep", "form", "forming", "new"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + KIDS + _CRISIS + [
         "sleep", "sleeping", "bad habit*", "nail biting", "smoking", "vaping", "drinking", "spending", "money",
         "skin", "skincare", "skin care", "workout*", "work out", "fitness", "exercise", "gym", "running",
         "eating", "food", "diet", "study", "studying", "language*", "reading", "duolingo"],
     "ask": "Which habit are you starting with?",
     "answers": [answer("Habitica turns your habits into a role-playing game, Streaks (iPhone) and Loop Habit "
                        "Tracker (free on Android) make ticking off daily habits quick and satisfying, and HabitNow "
                        "and Way of Life add reminders and charts of your streaks. Start with one or two habits and "
                        "tie each to something you already do, like right after your morning coffee.")]},
    {"id": "technology.apps.journaling",
     "any": APP,
     "also": [["journal", "journals", "journaling", "journalling", "diary", "diaries", "gratitude",
               "mood tracking", "mood tracker", "track my mood"],
              LIST_ASK + ["help me", "start", "keep", "write", "writing"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + KIDS + _CRISIS + [
         "academic journal*", "journal article*", "scientific journal*", "research", "peer review*", "publish*",
         "food journal", "food diary", "calorie*", "workout*", "fitness", "dream*", "bullet journal ideas",
         "prompts", "what to write", "what should i write", "diary of a"],
     "ask": "",
     "answers": [answer("Day One is the most popular journaling app, with photos, locations, reminders and "
                        "encryption, and Apple's free Journal app on iPhone suggests prompts from your day. Journey "
                        "works on Android, iPhone and the web, Daylio lets you log your mood and activities in a "
                        "couple of taps without writing, and Penzu is a simple private journal.")]},
]
