"""Narrow sleep aspect rows that must be tried before the broad rows in aspects.py (same format, see
there). Files load in name order and "aspect_narrow" sorts before "aspects", so these rows win the
first-match race: sleep talking before sleep.partner ("My husband talks in his sleep") and
sleep.stages ("talk in deep sleep"), siestas before sleep.naps, water on waking before
sleep.bathroom, a new wake-up time before sleep.night_waking ("waking up at 6 instead of 8").
Keep every ask specific: a broad pattern here shadows a better row in aspects.py.
"""

# Insomnia weighed against a bad patch: "Is it insomnia or just a rough week?", "What's the difference between
# insomnia and a bad night?" (modules/sleep_aspects.py lets this comparison through). Not insomnia vs apnea.
_PATCH = r"(?:just )?(?:a |an |some )?(?:bad|rough|poor|normal|off|restless|sleepless|tough) (?:night|patch|week|spell|sleep)s?"
INSOMNIA_OR_BAD_PATCH = (r"insomnia (?:or|vs|versus|and) " + _PATCH + r"|" + _PATCH + r" (?:or|vs|versus|and) "
                         r"(?:\w+ ){0,2}insomnia")

ASPECTS = [
    # Talking in your sleep, your own or a partner's ("My wife says I talk in my sleep. Should I worry?")
    {"id": "sleep.talking", "kind": "harm",
     "ask": r"sleep ?talk\w*|somniloquy|(?:talk|talks|talked|talking|mumbl\w*|mutter\w*|laugh|laughs|laughed"
            r"|laughing|chatter\w*) (?:out loud |a lot |so much |nonsense )?in (?:my|his|her|their|your|our|the|deep"
            r"|light) sleep",
     "keyed": [(r"truth\w*|secrets?|confess\w*|reveal\w*|(?:what|things) (?:i|he|she|they|you) (?:say|says|said)",
                "Not reliably: sleep talk comes from a brain that's only partly awake, so it's mostly mumbled "
                "fragments that make little sense, not a window into secrets or the truth. The talker rarely "
                "remembers any of it in the morning.",
                ("pos", "plain", "normal", "affect", "blame", "neg", "why", "best"))],
     "normal": "Yes, very: about two in three people talk in their sleep at some point, and it can happen in any "
               "stage, deep sleep included. It's harmless on its own, more likely when you're stressed, short on "
               "sleep, ill or have been drinking, and the talker rarely remembers it.",
     "bad": "Usually not: sleep talking is common and harmless, and most people do it now and then. It's worth "
            "mentioning to a doctor only if it comes with shouting, thrashing or acting out dreams, or starts "
            "suddenly later in adulthood.",
     "yes": "It can: stress, short sleep, fever, alcohol and some medicines all make sleep talking more likely, and "
            "it often runs in families. It's harmless in itself, and it usually eases once your sleep is more "
            "regular.",
     "why": "Sleep talking happens when part of the brain stirs toward waking while the rest stays asleep, so speech "
            "slips out, often mumbled and unrelated to any dream. Stress, short sleep, fever and alcohol make it "
            "more likely, and it tends to run in families.",
     "what": "Sleep talking, or somniloquy, is speaking during sleep without knowing it, from mumbles to whole "
             "sentences. It's very common, harmless on its own, and the sleeper rarely remembers it.",
     "tip": "It rarely needs treating: a regular schedule, enough sleep, and less stress and evening alcohol make it "
            "less frequent. Earplugs or white noise help a partner who's kept awake, and see a doctor if it comes "
            "with shouting, thrashing or acting out dreams."},

    # Sleep while ill: "Do I need more sleep when I'm sick?", "Why do I sleep so much when I have the flu?"
    {"id": "sleep.sick", "kind": "help",
     "amount_for": r"sleep\w*|rest|hours|naps?|napping",
     "ask": r"(?:when|while|if|whenever) (?:i am |you are |we are |they are |people are |someone is |one is |i get "
            r"|you get |i feel |you feel |i have been |you have been )?(?:sick|ill|unwell|poorly|under the weather)"
            # "a cold" needs its article: "I have cold feet" and "I get cold at night" are the bedroom's temperature
            r"|(?:have|has|having|got|get|getting|with|fighting|fight|catching|caught|had|down with) (?:(?:a |an )"
            r"(?:bad |nasty |heavy |head |chest )?cold|(?:a |the |an )?(?:bad |nasty |heavy |head |chest )?(?:flu|fever"
            r"|virus|bug|covid|stomach bug|infection|sore throat))",
     "not": r"sick of|sick and tired|(?:car|sea|motion|travel|home) ?sick\w*|sick days?",
     "keyed": [(r"cough\w*|blocked|stuffy|congest\w*|runny nose|(?:can not|hard to) breathe|sore throat",
                "Prop your head up on an extra pillow, run a humidifier or take a steamy shower before bed, and have "
                "a warm drink with honey. Saline spray clears a blocked nose, and a night-time cold remedy can help "
                "for a night or two; ask a pharmacist if you take other medicines.",
                ("tip", "best", "what", "pos", "plain"))],
     "yes": "Yes: when you're ill, your immune system releases chemicals that make you sleepy, and extra sleep helps "
            "it fight the infection, so sleeping 9 or 10 hours or napping through the day is normal for a few "
            "days. Rest as much as your body asks.",
     "normal": "Yes, it's normal to sleep far more when you're sick: your immune system releases chemicals that "
               "make you drowsy, and the extra rest helps you recover. If you still need much more sleep than usual "
               "a week or two after you feel better, check in with a doctor.",
     "bad": "It can: a blocked nose, a cough, fever or aches often break up sleep when you're ill, even though your "
            "body wants more of it. Propping your head up, a humidifier and a warm drink with honey before bed help "
            "until you're over it.",
     "why": "Fighting an infection takes a lot of energy, and immune signals called cytokines make you drowsy and "
            "deepen your sleep, which in turn helps your immune system work. That's why you can sleep far more "
            "than usual for a few days.",
     "amount": "More than usual: 8 to 10 hours or more, plus naps, is normal for a few days while you fight an "
               "infection. Let your body lead, then go back to your usual schedule once you feel better.",
     "tip": "Rest as much as your body asks, naps included, and prop your head up if a blocked nose or cough keeps "
            "you awake. A warm drink with honey, a humidifier and a cool, dark room help, and return to regular "
            "hours once you're better."},

    # Siestas and nap cultures: "Do people in Spain sleep less at night because of siestas?"
    {"id": "sleep.siesta", "kind": "help",
     "ask": r"siestas?|(?:spain|spanish|spaniards?|mediterranean|latin american|mexicans?|mexico|italians?|italy|greeks?"
            r"|greece|japan|japanese|china|chinese|cultures?|countries)(?: \w+){0,10} (?:nap|naps|napping)|(?:nap|naps|napping)(?: \w+){0,10} (?:spain|spanish"
            r"|spaniards?|cultures?|countries)|(?:spaniards?|people in spain|in spain people|spanish people)(?: \w+){0,4}"
            r" (?:sleep|sleeps|sleeping|bed|bedtimes?|stay up|night)",
     "keyed": [(r"(?:less|shorter|fewer hours|enough|more) (?:\w+ ){0,3}(?:sleep|at night)|sleep (?:\w+ )?less"
                r"|night ?time sleep|(?:at )?night (?:sleep|time)|(?:go|goes|going) to bed late|late (?:nights?"
                r"|bedtimes?|dinners?|hours)",
                "Partly: Spain keeps late hours, with dinner around 9 or 10 p.m. and bedtimes near midnight, so many "
                "Spaniards sleep less at night than other Europeans, and a siesta helps make up the gap. Only a "
                "minority nap daily now, though, since most people work straight through."),
               # a visitor's ask: "Will shops be closed during siesta when we visit Seville?"
               (r"(?:shops?|stores?|businesses|banks?|restaurants?|museums?|everything|things) (?:\w+ ){0,4}(?:close|closed"
                r"|closes|closing|shut|open)|opening (?:hours|times)|visit\w*|travel\w*|trip|tourists?",
                "In smaller towns and the south, many shops close from about 2 to 5 p.m. and reopen until 8 or 9, "
                "while chains, malls and city-centre stores in places like Madrid or Barcelona stay open all day. "
                "Restaurants serve lunch from about 1:30 to 4 and dinner from 9, so plan errands for the morning or "
                "evening.", ("plain", "normal", "neg", "pos", "affect", "what", "why", "tip", "best", "amount")),
               (r"(?:spain|spanish|spaniards?)(?: \w+){0,3} (?:still|nowadays|these days|anymore|really|actually|today"
                r"|every day|daily|all)|stereotype|is it true",
                "Less than the stereotype suggests: most Spaniards now work straight through the day, and only a "
                "minority nap daily, mostly on weekends, in summer or in smaller towns. The habit grew up in hot "
                "countries, where early afternoon is the hottest time, and it fits the natural dip after lunch."),
               # nap cultures beyond Spain: "Which cultures take afternoon naps?", "Is napping at work normal in
               # other countries?"
               (r"still|nowadays|these days|anymore|cultures?|countries|tradition\w*|world|mexico|mexican|mexicans"
                r"|italy|italian|italians|greece|greek|greeks|latin|japan|japanese|china|chinese|other places",
                "Plenty do: there's the siesta in Spain and parts of Latin America, the riposo in Italy and the midday "
                "rest in Greece, an after-lunch nap in China, and inemuri in Japan, where dozing at your desk can "
                "even signal hard work. Modern office hours have made long midday naps rarer, mostly kept for "
                "weekends and summer.")],
     "yes": "Yes, a short one is good for most people: 20 to 30 minutes after lunch fits the natural afternoon dip "
            "and boosts alertness and mood. Keep it before about 3 p.m. so it doesn't push back your bedtime; long "
            "siestas suit late-night schedules like Spain's.",
     "normal": "Yes, in Spain and many warm countries an afternoon rest after lunch is a long tradition, and a short "
               "nap fits the natural dip in alertness in the early afternoon. Even there, most people now nap "
               "mainly on weekends or holidays.",
     "why": "Siestas grew up in hot countries, where the early afternoon is the hottest part of the day, and they "
            "fit the natural dip in alertness after lunch. Spain's late dinners and bedtimes keep the habit useful "
            "there.",
     "what": "A siesta is a short rest or nap after the midday meal, traditional in Spain, Latin America and other "
             "warm countries, where shops in smaller towns still close from about 2 to 5 p.m. Most city workers "
             "now skip it on weekdays.",
     "amount": "A typical siesta is short, about 20 to 30 minutes after lunch, though traditional Spanish ones can "
               "stretch to an hour or more, balanced by late bedtimes. For most people 20 to 30 minutes is the sweet "
               "spot: long enough to recharge, short enough to wake without grogginess.",
     "tip": "Keep it to 20 to 30 minutes, right after lunch and before about 3 p.m., in a dim, quiet spot with an "
            "alarm set. A longer siesta of an hour or more fits only if you go to bed late, as many Spaniards do."},

    # Water and a dry mouth on waking (drinking before bed and night-time bathroom trips are sleep.bathroom's)
    {"id": "sleep.morning_water", "kind": "help",
     "ask": r"dry mouth|(?:mouth|throat) (?:is |feels |gets |is always |always )?(?:so |really |very )?(?:dry|parched)"
            r"|(?:wak(?:e|es|ing)|woke) up (?:so |really |very |feeling )?(?:thirsty|dehydrated|parched)"
            r"|water (?:\w+ ){0,5}(?:wak(?:e|es|ing)|woke|get(?:ting)? up|first thing|in the morning)"
            r"|(?:wak(?:e|es|ing)|woke|get(?:ting)? up|first thing|in the morning)(?: \w+){0,5} (?:drink|drinking"
            r"|glass of|glasses of|cup of|sip\w*) (?:\w+ ){0,2}water",
     "not": r"before (?:bed|sleep|sleeping|i go to bed)|pee|peeing|bathroom|toilet|wee|urinat\w*|bladder",
     "yes": "Yes, it's a good habit: you lose water overnight through breathing and sweat, so a glass or two on "
            "waking rehydrates you and can take the edge off morning grogginess. Keeping a glass by the bed makes "
            "it automatic.",
     "bad": "It can add to it: you lose water overnight, and even mild dehydration can leave you groggy and "
            "headachy in the morning. A glass or two of water on waking helps, but if you're groggy every day, look "
            "at your sleep schedule too.",
     "normal": "It's common, especially if you breathe through your mouth, snore or sleep in dry air, and a glass of "
               "water on waking sorts it. If it happens every morning with loud snoring or daytime tiredness, "
               "mention it to a doctor.",
     "amount": "One or two glasses, roughly 250 to 500 ml (8 to 16 oz), is plenty: you lose water overnight through "
               "breathing and sweat, so drinking on waking rehydrates you and sharpens you up. After that, sip "
               "through the day whenever you're thirsty.",
     "why": "A dry mouth on waking usually means you breathe through your mouth at night, from a blocked nose, "
            "snoring or sleeping on your back, or that the bedroom air is dry. Alcohol, salty dinners and some "
            "medicines add to it, and loud snoring with it can be sleep apnea, so mention that to a doctor.",
     "tip": "Keep a glass of water by the bed, run a humidifier if the air is dry, and clear a blocked nose so you "
            "breathe through it; nasal strips help some people. Cut back on alcohol and salty food in the evening, "
            "and see a doctor if it comes with loud snoring or daytime tiredness."},

    # Sleep debt: "Can you catch up on lost sleep?" (weekend lie-ins are sleep.schedule's, one all-nighter
    # sleep.short_night's)
    {"id": "sleep.debt", "kind": "help",
     "ask": r"sleep debt|sleep deficit|(?:catch|catching|caught|make|making|made) up (?:on |for )?(?:\w+ ){0,3}"
            r"(?:sleep|rest)|lost sleep|(?:repay|repaying|pay back|pay off|paying off|bank|banking|store|stock up on"
            r"|save up) (?:\w+ ){0,2}sleep|sleep (?:bank\w*|in advance|ahead of time)",
     "not": r"weekends?|saturdays?|sundays?|lie ins?|sleep(?:ing)? in|all ?nighters?|pulled an all|up all night",
     "yes": "Partly: after a short night or two, an earlier bedtime or a 20-minute nap pays most of it back. Weeks "
            "of short sleep can't be repaid with a couple of long nights, though, and big lie-ins shift your body "
            "clock, so steady 7 to 9 hours is what really works.",
     "no": "Yes, if it keeps up: running short every night adds up to slower thinking, worse mood and a weaker "
           "immune system, and over years it's linked to weight gain, heart disease and diabetes. Earlier nights "
           "pay it back better than one long lie-in.",
     "normal": "Yes: after a short week it often takes a few good nights to feel normal again, since the debt adds "
               "up and lingers as daytime sleepiness and fuzzy focus. Go to bed a little earlier for several nights "
               "rather than sleeping in late.",
     "what": "Sleep debt is the gap between the sleep you need and what you actually get, and it adds up: an hour "
             "short every night for a week is like missing a whole night. It shows as daytime sleepiness, poorer "
             "focus and mood, and dropping off the moment you lie down.",
     "why": "Sleep pressure builds the longer you're short, so a run of short nights leaves a debt your brain keeps "
            "asking you to repay, which is why you feel sluggish and crash early. Its effects on focus and mood "
            "linger even after you stop feeling sleepy.",
     "amount": "A night or two of extra sleep clears a small debt, but after weeks of short nights it can take a week "
               "or more of 8 to 9 hours, waking without an alarm when you can, to feel fully back to normal.",
     "tip": "Add sleep at the start of the night: go to bed 30 to 60 minutes earlier for a week or so, keep your "
            "usual wake-up time, and take a 20-minute nap before 3 p.m. if you need one. Big weekend lie-ins help "
            "less, since they shift your body clock."},

    # Red and amber light: "Is red light therapy good for sleep?", "Is a red night light okay?"
    {"id": "sleep.red_light", "kind": "help",
     "ask": r"red (?:light|lights|bulbs?|lamps?|night ?lights?|leds?|glow)(?: therapy| panels?| devices?| masks?)?"
            r"|photobiomodulation|(?:amber|orange) (?:light|lights|bulbs?|lamps?|night ?lights?)"
            # "What color night light is best for sleep?", "Which bulb colour should I use in the bedroom?"
            r"|(?:what|which|best|right) colou?r (?:\w+ ){0,2}(?:night ?lights?|lights?|bulbs?|lamps?|leds?)"
            r"|(?:night ?lights?|bulbs?|lamps?) colou?rs?",
     "keyed": [(r"therapy|panels?|devices?|masks?|photobiomodulation|treatments?",
                "Maybe a little, but the evidence is thin: a few small studies found red light therapy helped sleep, "
                "while others found nothing. What's solid is that dim red or amber light in the evening disturbs "
                "melatonin far less than bright white or blue light, so it's a good pick for a night-light.",
                ("pos", "plain", "affect", "normal", "tip", "best"))],
     "yes": "Yes, dim red or amber light is about the least disruptive light you can have at night: your body "
            "clock barely responds to it, unlike bright white or blue light. That makes it a good choice for a "
            "night-light or late reading; keep it dim and switch it off once you're asleep.",
     "no": "No, dim red light is about the least disruptive light you can have at night: your body clock barely "
           "responds to it, so it's a good choice for a night-light or late reading. Keep it dim and switch it off "
           "once you're asleep.",
     "why": "Your body clock reacts most to blue-rich light, which holds back melatonin, and least to "
            "long-wavelength red light, so dim red light is the least disruptive kind at night. Claims that red "
            "light therapy itself boosts melatonin or sleep rest on a few small studies.",
     "what": "Red light therapy shines low-level red or near-infrared light on the skin from a panel or mask, "
             "usually for 10 to 20 minutes. It's promoted for skin, pain and sleep, but the sleep evidence so far "
             "comes from a handful of small studies.",
     "tip": "Use dim red or amber bulbs for the last hour or two before bed and as a night-light for bathroom "
            "trips, and keep the bedroom dark once you're asleep. Treat red light therapy panels as an optional "
            "extra rather than a fix."},

    # A new wake-up time given as a clock time: "I want to start waking up at 6 instead of 8", "I have to get up
    # at 5 for my new job" ("two hours earlier" is sleep.morning's, night waking at 3 a.m. sleep.night_waking's)
    {"id": "sleep.wake_shift", "kind": "help",
     "amount_for": r"how long|how many (?:days|weeks)|how (?:quickly|fast|soon)",
     "ask": r"(?:wak(?:e|ing)|get(?:ting)?) up (?:at |by |around )?(?:\d+|five|six|seven|eight|nine)(?: ?am| a m"
            r"| o clock)? instead of|(?:start|starting|begin|beginning|want to|trying to|try to|learn to|get used to"
            r"|train myself to|teach myself to|need to|have to|going to) (?:\w+ ){0,2}(?:wak(?:e|ing)|get(?:ting)?) up"
            r" (?:at|by) (?:\d+|five|six|seven)",
     "yes": "Yes, most people adjust within a few weeks: shift your alarm and bedtime earlier by 15 minutes every few "
            "days, get bright light right after waking, and keep the same time on weekends so your body clock "
            "settles.",
     "why": "Your body clock is set by when you usually sleep and see light, so an alarm well before your usual "
            "time cuts into sleep your body still expects. Shifting gradually, with morning light and an earlier "
            "bedtime, moves the clock with you.",
     "amount": "At 15 minutes every few days, a two-hour shift takes two to four weeks; you can move 30 minutes every "
               "couple of days if you're strict about morning light and an earlier bedtime. Most people feel "
               "settled about a week after reaching the new time.",
     "tip": "Move your alarm 15 minutes earlier every two or three days and go to bed 15 minutes earlier too, so you "
            "keep a full night. Get bright light as soon as you're up, keep the new time on weekends, and skip "
            "caffeine after lunch so you're sleepy at the new bedtime."},

    # The night before a big day: "I have an exam tomorrow and can't sleep", "Will one bad night hurt my race?"
    {"id": "sleep.big_day", "kind": "harm",
     "amount_for": r"how (?:much|many hours|long)|hours|what time|when",
     "ask": r"(?:night|nights|evening) before (?:a |an |my |the |our |your |their |his |her )?(?:big |important |final |job |first )?"
            r"(?:exams?|tests?|finals|interviews?|presentations?|weddings?|races?|marathons?|games?|match|matches"
            r"|competitions?|auditions?|recitals?|performances?|speech|tournaments?|first day|big day|big event)"
            r"|(?:before|ahead of) (?:a |an |my |the )?(?:big|important) (?:\w+ )?(?:day|event|exam|test|interview"
            r"|meeting|presentation|race|game|match|competition|occasion)"
            r"|(?:exams?|tests?|finals|interviews?|presentations?|wedding|races?|marathon|game|match|competition"
            r"|audition|recital|speech|big day|first day) (?:\w+ ){0,4}tomorrow"
            r"|tomorrow(?: is| s|s)? (?:\w+ ){0,3}(?:exams?|tests?|finals|interviews?|presentations?|wedding|race|marathon"
            r"|game|match|competition|audition|recital|speech|big day|first day)",
     # "Should I nap before a big game?" is sleep.naps's (its athletes cell)
     "not": r"jet ?lag\w*|time zones?|red ?eye|long haul|overnight flight|naps?|napping|napped",
     "keyed": [(r"all ?nighters?|(?:stay|staying) up all night|cram\w*|study(?:ing)? (?:all night|late)",
                "Sleep wins: your brain files away what you studied while you sleep, so even 5 or 6 hours beats an "
                "all-nighter, which slows recall and reasoning the next day. Review the key points in the evening, "
                "then go to bed at your usual time.",
                ("choice", "pos", "neg", "plain", "affect", "blame", "tip", "best", "normal"))],
     "bad": "Less than you'd fear: one short night before a big day barely dents performance, because adrenaline "
            "keeps you sharp, and the sleep that counts most is the nights before it. So don't panic if you lie "
            "awake; resting quietly with your eyes closed still helps.",
     "yes": "Yes, but it's the week that counts: good sleep in the nights before helps memory and focus, while one "
            "short night before the day itself barely dents performance, since adrenaline keeps you sharp.",
     "normal": "Completely normal: nerves raise adrenaline and cortisol, which keep your mind busy just when you want "
               "to switch off, so most people sleep lightly before an exam, interview or race. One short night won't "
               "spoil your performance.",
     "why": "Nerves trigger adrenaline and cortisol, the alert system that helps you perform the next day, so your "
            "heart rate and thoughts stay up at bedtime. It's normal, and one short night won't spoil your "
            "performance.",
     "amount": "Aim for your usual 7 to 9 hours, and sleep well the two or three nights before, since that sleep "
               "matters more than the last one. Going to bed hours early usually backfires: you just lie awake.",
     "tip": "Don't force it: keep your usual bedtime, get everything ready for the morning and jot down what's on "
            "your mind, then wind down in dim light. In bed, breathe out slower than you breathe in, and if you're "
            "still awake, remember that lying still with your eyes closed rests you too."},

    # Sleep for athletes: "How much sleep does an athlete need?", "Does sleep help muscle recovery?"
    {"id": "sleep.athletes", "kind": "harm",
     "amount_for": r"how (?:much|many hours|long)|hours",
     "ask": r"athletes?|athletic|(?:marathon|half marathon|triathlon|race|endurance|football|soccer|basketball"
            r"|swim\w*|track|cross country|sports?) training|training (?:for|hard|plans?|sessions?|load|camp)"
            r"|marathons?|triathlons?|(?:muscle|muscles) (?:recovery|repair|growth|gains?|building)|build(?:ing)? muscle"
            r"|(?:sports?|athletic|game|race) performance|recover\w* (?:from|after) (?:workouts?|training|races?|games?"
            r"|matches)",
     "not": r"naps?|napping|napped",
     "keyed": [(r"more sleep|extra sleep|need (?:\w+ ){0,2}more|sleep more",
                "Yes, usually: hard training raises your sleep need, so most athletes do best on 8 to 10 hours a night "
                "rather than the usual 7 to 9. Add a 20 to 30 minute early-afternoon nap after big sessions, and bank "
                "extra sleep the week before a race.", ("normal", "plain", "pos", "affect", "neg", "blame")),
               (r"(?:only|just|on) (?:\d+|four|five|six|little|no|a few) (?:\w+ )?(?:hours?|sleep)|short (?:on )?sleep"
                r"|lack of sleep|sleep deprived|without (?:much )?sleep|bad night|poor sleep|little sleep",
                "It's not ideal: on short sleep your reaction time, endurance and focus drop and injury risk goes up, "
                "so swap a hard session for an easy one and get to bed early tonight. One short night is fine; a run "
                "of them hurts your training.", ("neg", "pos", "plain", "affect", "blame", "normal"))],
     "yes": "Yes, a lot: deep sleep is when your body releases growth hormone and repairs muscle, and short nights "
            "slow reaction time, sap endurance and raise injury risk. In one Stanford study, basketball players who "
            "slept about 10 hours a night sprinted faster and shot more accurately.",
     "bad": "It's not ideal: on short sleep your reaction time, endurance and focus drop and injury risk goes up, so "
            "swap a hard session for an easy one and get to bed early tonight. One short night is fine; a run of "
            "them hurts your training.",
     "amount": "Most athletes do best on 8 to 10 hours a night, more than the 7 to 9 most adults need, and many pros "
               "aim for 9 or more in heavy training. A 20 to 30 minute early-afternoon nap helps after hard sessions.",
     "why": "Deep sleep is when your body releases most of its growth hormone, repairs muscle and restocks its "
            "energy, and REM sleep locks in new skills, so short sleep slows recovery, reaction time and learning.",
     "tip": "Keep a steady 8 to 10 hour sleep window, even on rest days, and add a 20 to 30 minute early-afternoon "
            "nap after hard sessions. Finish intense training 2 or 3 hours before bed, keep the room cool and dark, "
            "and bank extra sleep the week before a race."},

    # The post-lunch dip: "Why do I crash every afternoon around 3pm?", "Is it normal to get so sleepy after
    # lunch?", "How do I beat the afternoon slump?". Nap asks are sleep.naps's; crashing computers are not sleep.
    {"id": "sleep.afternoon_dip", "kind": "harm", "tired": True,
     "not": r"naps?|napping|napped|computers?|laptops?|phones?|apps?|servers?|cars?|websites?|software|programs?"
            r"|games?|stocks?|markets?|crypto|bitcoin|browsers?|pcs?|windows",
     "ask": r"afternoon (?:slumps?|dips?|crash\w*|lulls?|energy dips?|fatigue|tiredness|sleepiness)|post ?lunch (?:dips?"
            r"|slumps?|crash\w*)|food coma|(?:crash|crashes|crashing|crashed|slump|slumps|hit a wall|hit the wall|fade"
            r"|fading|drag|dragging|nod off|nodding off|sleepy|tired|exhausted|drowsy|wiped out|knackered|zonked)"
            r"(?: \w+){0,4} (?:in|every|each|around|at|by|after|mid|during) (?:the )?(?:afternoons?|lunch|lunchtime"
            r"|mid afternoon|(?:1|2|3|4|one|two|three|four) ?(?:pm|p m|o clock))"
            r"|(?:after|following) (?:lunch|eating|meals?|i eat)(?: \w+){0,3} (?:sleepy|tired|drowsy|crash\w*|slump\w*)",
     "yes": "Partly: a big, carb-heavy lunch makes the dip deeper, but it's mainly your body clock, which has a "
            "natural lull in the early afternoon. A lighter lunch with protein, a short walk outside and enough sleep "
            "at night make the biggest difference.",
     "bad": "Not at all: an early-afternoon dip is built into everyone's body clock. If it's strong enough that you "
            "nod off at your desk most days, look at your night sleep first, since a short or broken night makes it "
            "much worse.",
     "normal": "Yes, completely: almost everyone has a dip in alertness in the early afternoon, built into the body "
               "clock, which is why siestas exist. A short night or a heavy lunch makes it stronger.",
     "why": "That's the post-lunch dip: your body clock has a natural lull in the early afternoon, around 1 to 3 p.m., "
            "and a big or carb-heavy lunch, a short night or not drinking enough make it hit harder. A lighter lunch, "
            "a short walk outside and a glass of water take the edge off.",
     "tip": "Eat a lighter lunch with protein and vegetables, get outside for a 10-minute walk, and drink some water. "
            "If you can, a 10 to 20 minute nap before 3 p.m. works best, and a coffee after lunch helps too, as long "
            "as it's your last of the day."},

    # What short sleep does: "What happens to your body if you only sleep 5 hours a night?", "How does sleep
    # deprivation affect you?". Verdicts on the user's own hours are the enough module's.
    {"id": "sleep.deprivation", "kind": "harm", "tired": True,
     "ask": r"(?:sleep|sleeping|slept|get|getting) (?:only |just |about |around |under |less than )?(?:[2-6]|two|three"
            r"|four|five|six)(?: or (?:[3-6]|three|four|five|six))? hours?|(?:lack|lacking|loss) of sleep"
            r"|sleep (?:loss|deprivation|deprived)|not (?:getting )?enough sleep|too little sleep",
     # only "what happens / how does it affect you" asks: verdicts and tips belong to other rows
     "keyed": [(r"\w+",
                "Night after night, 5 or 6 hours instead of 7 to 9 slows your reactions, memory and focus, makes you "
                "moodier and hungrier and weakens your immune system. Over years, regularly sleeping under 6 hours is "
                "linked to weight gain, high blood pressure, heart disease and diabetes.", ("why", "what"))]},

    # Telling insomnia from a bad patch: "How do I know if I have insomnia?", "Is it insomnia or just a rough week?",
    # "What are the symptoms of insomnia?". "What is insomnia?" stays with the glossary.
    {"id": "sleep.insomnia_signs", "kind": "harm",
     "ask": r"(?:signs?|symptoms?) of (?:chronic |real |actual |true )?insomnia|insomnia (?:signs?|symptoms?)"
            r"|(?:know|tell|sure|check) (?:\w+ ){0,4}(?:have|got|it is|it's|this is) (?:chronic |real |actual )?insomnia"
            r"|(?:count|counts|qualify|qualifies|considered) (?:as )?(?:chronic )?insomnia"
            r"|" + INSOMNIA_OR_BAD_PATCH +
            r"|(?:do|could|might|would|can) i (?:have|be having|be suffering from|suffer from) (?:chronic )?insomnia"
            r"|(?:is|could) (?:it|this|that) (?:be )?(?:chronic )?insomnia|diagnos\w* (?:\w+ ){0,2}insomnia"
            r"|insomnia diagnos\w*",
     "keyed": [(INSOMNIA_OR_BAD_PATCH,
                "A bad night is a one-off, usually down to stress, caffeine, a late night or a noisy room, and you "
                "bounce back. Insomnia is when falling or staying asleep is hard at least three nights a week despite "
                "enough time in bed, and it leaves you tired, foggy or irritable by day; past three months it counts "
                "as chronic.",
                ("neg", "pos", "plain", "normal", "affect", "blame", "quit", "why", "tip", "best", "what", "choice")),
               (r"insomnia",
                "Insomnia means trouble falling asleep, staying asleep or waking too early at least three nights a "
                "week despite enough time in bed, with daytime effects like tiredness, poor focus or irritability. If "
                "it has lasted three months, see a doctor: CBT for insomnia works better than pills in the long run.",
                ("neg", "pos", "plain", "normal", "affect", "blame", "why", "tip", "best", "what", "choice"))]},
]

