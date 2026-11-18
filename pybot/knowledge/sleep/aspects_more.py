"""Sleep aspect x ask table, second half: habits and schedules, waking up, odd things at night, what
sleep does, and the general asks. pybot/modules/sleep_aspects.py reads the ASPECTS of every file in
this folder in name order, so these rows come right after those in aspects.py, whose docstring gives
the row format. First match wins: keep the general asks last."""

from .aspects import ALARM, COMPLAINT, SHIFT_CELLS, SHOPPING

ASPECTS = [
    # ---- habits and schedules
    {"id": "sleep.polyphasic", "kind": "harm",
     "ask": r"polyphasic|biphasic|uberman|everyman|dymaxion|segmented sleep|split sleep\w*|(?:first|second) sleep"
            r"|two sleeps|sleep(?:ing)? in two (?:shifts|chunks|blocks|parts|stretches)",
     "yes": "The extreme kinds are: plans like Uberman, six 20-minute naps a day, cut out most deep and REM sleep, and "
            "people never really adapt, they just stay sleep-deprived. Biphasic sleep, a main night plus a short "
            "afternoon nap, is fine as long as the total reaches 7 to 9 hours.",
     "no": "Not the extreme kinds: plans like Uberman, six 20-minute naps a day, cut out most deep and REM sleep, and "
           "people never really adapt, they just stay sleep-deprived. Biphasic sleep, a main night plus a short "
           "afternoon nap, is fine as long as the total reaches 7 to 9 hours.",
     "what": "Polyphasic sleep splits sleep into several blocks across the day, like naps every few hours, instead of "
             "one long night. Biphasic sleep is the gentle version: a main night plus a nap, or two night blocks "
             "with a wakeful hour between, the 'first and second sleep' common before electric light.",
     "tip": "If you want a split schedule, keep a core night block of at least 5 to 6 hours and add one 20-minute "
            "nap in the early afternoon, so the total still reaches 7 to 9 hours. Skip the nap-only plans: they "
            "leave you short of the deep and REM sleep your body and brain need."},

    {"id": "sleep.naps", "kind": "help",
     "amount_for": r"how long|how many minutes|length|when|what time|best time|how late",
     "ask": r"naps?|napping|napped|power nap\w*|siestas?|doz(?:e|ing) off"
            # "How do I make sure I wake up after 20 minutes?" after "I always oversleep my naps."
            r"|(?:wake|waking|get|getting) (?:myself )?up (?:\w+ ){0,2}after (?:only )?(?:\d+|ten|fifteen|twenty|thirty)"
            r" (?:minutes|mins)",
     "keyed": [# "I always oversleep my naps": how to wake on time, before the length cells
               (r"oversleep\w* (?:\w+ ){0,3}naps?|overslept (?:\w+ ){0,3}naps?|naps? (?:\w+ ){0,4}(?:oversleep\w*"
                r"|overslept|turn\w* into|end\w* up (?:being )?(?:hours|two hours|too long)|last\w* (?:for )?hours)"
                r"|(?:wake|waking|get|getting) (?:myself )?up (?:\w+ ){0,2}after (?:only )?(?:\d+|ten|fifteen|twenty"
                r"|thirty) (?:minutes|mins)|(?:sleep|sleeping|slept) (?:through|past) (?:my |the )?nap alarm",
                "Set an alarm for about 25 minutes, which allows 5 to drift off, and put it out of reach so you have to "
                "get up to stop it. Nap sitting up on the sofa rather than in bed, with a little light in the room, "
                "or drink a coffee right before: it kicks in after about 20 minutes and helps you surface.",
                ("tip", "pos", "plain", "neg", "normal", "why", "best", "amount", "quit")),
               # "Is it safe to nap in my car on my lunch break?"
               (r"(?:in|inside) (?:my |the |your |a |our )?(?:car|truck|van|vehicle)|car naps?|(?:car|truck|van) (?:\w+ )?naps?",
                "It's fine if you're parked somewhere safe and legal: lock the doors, crack a window or run the air "
                "with the engine off rather than idling, recline the seat and set an alarm for 15 to 20 minutes. Give "
                "yourself a few minutes to wake up fully before you drive.",
                ("pos", "plain", "neg", "normal", "tip", "best")),
               # "After a bad night, is it better to nap or just go to bed early?"
               (r"naps?(?: \w+){0,6} or (?:\w+ ){0,4}(?:(?:go|going|get|getting) to (?:bed|sleep) (?:early|earlier)|early"
                r" nights?|bed early|sleep early|(?:an )?early bedtime|earlier bedtime)|(?:bed early|early nights?"
                r"|early bedtime|to bed earlier)(?: \w+){0,6} or (?:\w+ ){0,4}naps?",
                "If you can only pick one, go to bed early: an extra 30 to 60 minutes tonight pays back a short night "
                "without denting the next one. A 20-minute nap before 3 p.m. is fine too if you're struggling, but a "
                "long or late nap makes it harder to fall asleep at bedtime.",
                ("choice", "pick", "best", "pos", "plain", "tip")),
               (r"(?:[4-9]|1[01])(?: \d\d)? ?(?:pm|p m)|(?:at|around|after|past) (?:[4-9]|four|five|six|seven|eight)"
                r"(?! hours?| minutes?| mins?)(?: o clock)?|late (?:afternoon|in the day|in the evening)|in the evening"
                r"|evening naps?|after (?:work|dinner|school)|late naps?",
                "Late naps are the ones that cost you at night: after about 3 p.m. a nap eats into the sleep drive you "
                "need at bedtime, so you lie awake later. If you're wiped out after work, cap it at 10 to 20 minutes, "
                "or have an earlier night instead.", ("neg", "pos", "plain", "normal", "cause", "tip", "quit")),
               # "Is it unprofessional to nap at my desk?": it depends on the workplace, not a plain yes
               (r"(?:unprofessional|professional|rude|lazy|frowned upon|looks? bad|embarrass\w*|appropriate|acceptable"
                r"|allowed|get in trouble|fired|weird)(?: \w+){0,12} (?:work|office|desk|job|boss|manager|coworkers?"
                r"|colleagues?|cubicle|break ?rooms?|staff ?rooms?)|(?:work|office|desk|job|boss|manager|coworkers?"
                r"|colleagues?|cubicle|break ?rooms?|staff ?rooms?)(?: \w+){0,8}"
                r" (?:unprofessional|rude|lazy|frowned upon|looks? bad|embarrass\w*|appropriate|acceptable|allowed"
                r"|get in trouble|fired|weird)",
                "It depends on your workplace: in many offices a quick lunch-break nap is accepted, and some companies "
                "even have nap rooms, but elsewhere it can look bad, so check the norms or ask your manager. Napping in "
                "your car or a quiet room keeps it private, with an alarm set for 10 to 20 minutes.",
                ("pos", "plain", "neg", "normal", "tip", "affect", "blame", "choice")),
               (r"at work|work|office|lunch break|lunch ?time|lunch|my break|job|shift|desk|cubicle|coworkers?|colleagues?",
                "Yes, a 10 to 20 minute nap on your break can sharpen your focus for the afternoon, as long as your "
                "workplace is fine with it. Set an alarm so you don't slip into deep sleep, and if you can't nap, a "
                "short walk outside works well too.", ("pos", "plain", "neg", "tip", "normal")),
               (r"athletes?|performance|sports?|training|recovery|workouts?|game days?|matchdays?|race days?"
                r"|(?:before|after|ahead of) (?:a |an |the |my |our |tonight s |big )*(?:games?|match|matches|race|meet"
                r"|competition|tournament|fight|bout)|competitions?|tournaments?",
                "Yes, naps help athletes: a 20 to 30 minute nap improves alertness, reaction time and recovery, "
                "especially after a short night or before an evening session. Keep it before mid-afternoon so it "
                "doesn't cut into night sleep, which matters most.", ("pos", "plain", "cause", "tip", "why")),
               (r"catch(?:ing)? up|make up for|short night|bad night|rough night|(?:only|barely) (?:got|slept|had)"
                r"|full cycle|all nighter|pulled an all",
                "If you can spare the time, sleep about 90 minutes: that's one complete cycle of light, deep and REM "
                "sleep, so the alarm catches you near the surface rather than in deep sleep. Short on time, keep it "
                "to 20 minutes instead, and wake by mid-afternoon so tonight's sleep isn't affected.",
                ("pos", "plain", "tip", "best", "amount")),
               (r"every day|daily|each day|a lot|so much|all the time|long naps?|too long|hours?",
                "A short daily nap is fine and can boost alertness: keep it to 10 to 20 minutes and before about "
                "3 p.m. Needing long naps every day usually means you're short on night sleep, so look at your "
                "bedtime first.", ("neg", "pos", "plain", "normal", "cause"))],
     "yes": "Yes, a short nap is fine and can boost your alertness and mood: keep it to 10 to 20 minutes, and nap "
            "before about 3 p.m. so it doesn't keep you up at night.",
     "bad": "It could be: naps longer than about 30 minutes, or after 3 p.m., take the edge off your sleep drive, so "
            "you're less sleepy at bedtime. Keep naps to 10 to 20 minutes before mid-afternoon, or skip them for a "
            "week and see if nights get easier.",
     "no": "No, a short nap is fine and can boost your alertness and mood. Keep it to 10 to 20 minutes and before "
           "about 3 p.m.; long or late naps are the ones that leave you groggy and keep you up at night.",
     "why": "Grogginess after a nap is sleep inertia: if you sleep longer than about 30 minutes you drift into deep "
            "sleep, and waking from it leaves you foggy for a while. Keep naps to 10 to 20 minutes, or a full "
            "90-minute cycle, to avoid it.",
     "amount": "A nap of 10 to 20 minutes is the sweet spot: you wake before deep sleep, so you feel refreshed "
               "instead of groggy. Early afternoon, around 1 to 3 p.m., is the best time, and if you have longer, "
               "90 minutes gives you a full sleep cycle.",
     "tip": "A short nap can help: 10 to 20 minutes boosts alertness and mood without leaving you groggy. Set an "
            "alarm, and nap before about 3 p.m. so it doesn't cut into your night sleep.",
     "follow": "How are you sleeping at night?"},

    {"id": "sleep.routine", "kind": "help",
     "amount_for": r"how long (?:\w+ ){0,6}(?:routine|ritual|wind(?:ing)? down)|how (?:much time|many minutes)"
                   r" (?:\w+ ){0,6}(?:routine|ritual|wind(?:ing)? down)",
     "amount": "About 30 to 60 minutes is enough: start at the same time each night, dim the lights and put screens "
               "away, then do one or two calm things, like a warm shower, reading or gentle stretching. Keeping the "
               "same order matters more than the length.",
     "ask": r"(?:bedtime|night|nightly|nighttime|night time|evening|sleep|pre sleep|before bed|wind down) "
            r"(?:routines?|rituals?|habits?)|routines? (?:before|for) (?:bed|sleep)|wind(?:ing)? down"
            r"|relax\w* before bed|sleep hygiene|(?<!long )(?<!minutes )(?<!hours )(?<!hour )before bed|10 3 2 1 0",
     "keyed": [(r"10 3 2 1 0",
                "It's a countdown to bedtime: no caffeine in the last 10 hours, no food or alcohol in the last 3, no "
                "work in the last 2, no screens in the last hour, and zero hits of the snooze button in the morning. "
                "It's an easy way to remember the habits that matter most.", ALARM),
               (r"avoid\w*|not (?:do|eat|drink)|stay away from|skip|cut out|steer clear",
                "Skip caffeine after early afternoon, alcohol and heavy or spicy meals in the 3 hours before bed, hard "
                "workouts in the last hour or two, and screens for the last 30 to 60 minutes. Long or late naps and "
                "checking the clock in bed make sleep harder too.", ("tip", "best", "what"))],
     "yes": "Yes: doing the same calm steps in the same order each night, like dimming the lights, a warm shower and "
            "reading, cues your brain to wind down, so you fall asleep faster. Give it a week or two to work.",
     "tip": "Start a 30 to 60 minute wind-down at the same time each night: dim the lights, put screens away, take "
            "a warm shower, then read a paper book, stretch gently or listen to calm music. Doing the same steps in "
            "the same order teaches your brain that sleep is next.",
     "follow": "What does your evening usually look like?"},

    {"id": "sleep.relaxation", "kind": "help",
     "ask": r"meditat\w*|mindful\w*|breath\w*|relaxation|relax|relaxing|calm (?:down|my mind|myself)|body scan"
            r"|yoga nidra|counting sheep|count sheep|visuali[sz]\w*|progressive muscle|techniques?|apps?|trackers?"
            r"|military (?:sleep )?(?:method|technique|trick)",
     "not": SHOPPING + r"|(?:minutes|hours?|hrs?|percent) (?:of )?(?:deep|rem|light) sleep"
                       r"|(?:deep|rem) sleep (?:of |is |was )?(?:only |just |about )?\d",
     "keyed": [(r"count(?:ing)? sheep",
                "Not very well, according to an Oxford study: people told to count sheep fell asleep a little later "
                "than those asked to picture a calm, detailed scene, like a beach or a waterfall. Imagining a scene is "
                "absorbing enough to crowd out worries, while counting is too dull to hold your attention."),
               (r"military",
                "The military method: relax every muscle in your face, drop your shoulders and let your arms go heavy, "
                "breathe out slowly as you relax your chest and legs, then picture a calm scene or repeat \"don't "
                "think\" for 10 seconds. It's said to work in about 2 minutes after a few weeks of practice.", ALARM),
               (r"track\w*",
                "Sleep Cycle and Pillow estimate your sleep stages from your phone or watch and wake you at a light "
                "point, and Fitbit, Apple Watch and Oura rings track sleep on their own. Treat the stage numbers as "
                "rough estimates and watch the trends over weeks."),
               (r"apps?",
                "Popular picks are Calm and Headspace for guided meditations and sleep stories, Insight Timer for a "
                "big free library, and BetterSleep for soundscapes. Set them to stop on a timer and keep the screen "
                "dark so the phone itself doesn't keep you up.")],
     "yes": "Yes, it can: meditation and slow breathing calm your heart rate and quiet a racing mind, and studies "
            "find they help people fall asleep faster and sleep better. Ten minutes of a guided body scan or 4-7-8 "
            "breathing in bed is an easy place to start.",
     "tip": "Try 4-7-8 breathing: breathe in through your nose for 4 seconds, hold for 7, and breathe out slowly "
            "through your mouth for 8, four times over. Relaxing each muscle group from your toes up and a guided "
            "body-scan meditation work well too."},

    {"id": "sleep.exercise", "kind": "help",
     # "in the long run" is an idiom, not a run
     "ask": r"exercis\w*|work(?:ing)? out|workouts?|gym|running|(?<!long )runs?|jog\w*|yoga|stretch\w*|walk\w*"
            r"|physical activity"
            r"|active|sports?|training|lifting weights|cardio|swimming",
     "keyed": [(r"(?:exercis\w*|work(?:ing)? out|workouts?|gym|running|run|jog\w*|training|cardio|lifting) (?:late"
                r"|at night|in the evening|in the evenings|before bed|before bedtime|after dinner|close to bed\w*"
                r"|every (?:evening|night)|each (?:evening|night)|most (?:evenings|nights)|evenings|nightly"
                r"|at (?:[7-9]|1[01])(?: ?pm| p m| o clock)?|after (?:[7-9]|1[01])(?: ?pm| p m)?)"
                r"|(?:evening|night|late|nighttime|night time|late night) (?:workouts?|exercise|runs?|gym|training)"
                r"|(?:[7-9]|1[01]) ?(?:pm|p m) (?:workouts?|exercise|runs?|gym|training|sessions?|class\w*)",
                "For most people it's fine: moderate exercise in the evening doesn't hurt sleep, as long as you "
                "finish hard workouts about an hour or two before bed so your heart rate and body temperature can "
                "settle. Gentle stretching right before bed can even help."),
               (r"yoga|stretch\w*",
                "Yes, gentle yoga or stretching before bed can help: slow movement and deep breathing calm your "
                "nervous system, and regular yoga improves sleep quality in studies. Try 10 minutes of easy poses "
                "like child's pose, legs up the wall and a reclined twist.",
                ("pos", "plain", "cause", "tip", "why"))],
     "yes": "Yes, regular exercise is one of the best natural sleep aids: 30 minutes of moderate activity most days "
            "helps you fall asleep faster and get more deep sleep. Morning or afternoon workouts work best, and "
            "daylight outdoors helps set your body clock.",
     "tip": "Aim for 30 minutes of moderate activity most days, like brisk walking, cycling or swimming, ideally in "
            "the morning or afternoon and outdoors for the daylight. In the evening, stick to gentle yoga or "
            "stretching, and finish hard workouts an hour or two before bed.",
     "amount": "About 30 minutes of moderate activity most days, like a brisk walk, is enough to help you fall "
               "asleep faster and sleep more deeply. Morning or afternoon is best, and hard workouts should end an "
               "hour or two before bed."},

    {"id": "sleep.get_up", "kind": "help",
     "ask": r"get(?:ting)? (?:out of|up from) bed|get up (?:and|if|when)|stay(?:ing)? in bed|lie (?:in bed|there|awake)"
            r"|lying (?:in bed|there|awake)|toss\w* and turn\w*|watch\w* the clock|clock watching|check\w* the time",
     "not": r"snooz\w*",
     # "Should I get up or stay in bed and keep trying?" weighs the two options this row is about
     "keyed": [(r"get(?:ting)? (?:out of|up from) bed|get up|stay(?:ing)? in bed|lie there|lying there|keep (?:lying|trying)",
                "Get up: after about 20 minutes awake, go to another room and do something calm in dim light, like "
                "reading something dull, then go back to bed once you feel sleepy. Lying there frustrated teaches your "
                "brain that bed is a place for worrying.", ("choice",))],
     "yes": "Yes: after about 20 minutes awake, leave the bed and do something quiet under low light, like reading "
            "or folding laundry, then return once you feel sleepy. Lying there frustrated teaches your brain that "
            "bed is for worrying.",
     "tip": "If you're awake for about 20 minutes, get up, go to another room and do something calm in dim light, "
            "like reading a dull book, then go back when you're sleepy. Turn the clock away from you, since "
            "checking the time winds you up."},

    # The body clock itself: does it exist, how it works, could it be off. Resetting it is sleep.schedule's
    # (no tip cell here), and what it is the glossary's.
    {"id": "sleep.body_clock", "kind": "help",
     "ask": r"(?:body|internal|biological|built in|natural|inner) clocks?|body's (?:internal |natural |own )?clocks?"
            r"|circadian(?: rhythms?| clocks?| cycles?)?|sleep wake (?:cycles?|rhythms?)",
     "keyed": [(r"off|out of (?:sync|whack|step|balance)|messed up|thrown off|disrupted|broken|wrong|(?:the )?(?:cause"
                r"|reason|problem)|to blame|why i am",
                "It could be: late nights, weekend lie-ins, evening screens or shift work can push your body clock out "
                "of step, so you feel sleepy and alert at the wrong times. A fixed wake-up time and bright light soon "
                "after waking usually reset it within a week or two.",
                ("plain", "pos", "neg", "affect", "blame", "normal", "why"))],
     "yes": "Yes: your body runs on a roughly 24-hour internal clock, the circadian rhythm, controlled by a small area "
            "of the brain and set mainly by daylight. It times when you feel sleepy and alert, so irregular hours or "
            "late screens can throw it off and leave you tired.",
     "why": "A small area of the brain keeps a roughly 24-hour rhythm and resets it each day from the light reaching "
            "your eyes: morning light sets the clock, and darkness in the evening lets melatonin rise so you feel "
            "sleepy. Meal and exercise times nudge it too."},

    {"id": "sleep.schedule", "kind": "help",
     "ask": r"(?:sleep|sleeping) schedules?|schedule|same time|consisten\w*|regular (?:bedtime|hours|times|schedule)"
            r"|(?:a |the )(?:set|fixed) (?:wake ?up |waking |bed ?)?times?|social jet ?lag"
            r"|weekends?|sleep in|sleeping in|lie ins?|body clock|internal clock|sleep pattern\w*|sleep routine"
            r"|night owl|early bird|(?:stay|stays|stayed|staying) up late|irregular|fix my sleep|reset my sleep|sleep debt"
            r"|catch(?:ing)? up on sleep",
     "keyed": SHIFT_CELLS + [
               # "Can I reset my body clock by staying up all night?" rarely works
               (r"all ?nighters?|stay(?:ing)? up all night|(?:skip|skipping) (?:a night of )?sleep|(?:go|going) a night"
                r" without sleep|not (?:sleep|sleeping) (?:at all )?for a night",
                "It rarely works: after a night without sleep most people nap the next afternoon or crash early, and the "
                "clock ends up back where it was, or worse. Moving bedtime and wake-up time 15 to 30 minutes earlier "
                "each day, with bright light every morning, resets it more reliably.",
                ("pos", "plain", "normal", "tip", "best", "affect", "neg", "why")),
               (r"social jet ?lag",
                "Social jet lag is the body-clock shift you get from a different schedule at weekends: staying up and "
                "sleeping in a few hours later, then getting up early on Monday, is like flying across a couple of time "
                "zones every week. Keeping your wake-up time within an hour of usual all week prevents it.", ALARM),
               (r"sleep(?:ing)? in|slept in|lie ins?",
                "Sleeping in shifts your body clock later, a kind of social jet lag, so you feel off the rest of the "
                "day, and a long lie-in can wake you out of deep sleep, which leaves you groggy. Keeping your wake-up "
                "time within about an hour of usual avoids both.", ("why",)),
               # "Is it better to wake at the same time every day or whenever I wake up naturally?"
               (r"natural\w*|on (?:my|your|its|their) own|without (?:an |the |my |a )?alarms?|no alarms?"
                r"|when(?:ever)? (?:i|you|my body) (?:\w+ )?wakes?|when(?:ever)? (?:i am|i feel|you feel|you are) ready",
                "A fixed wake-up time is better for most people: it anchors your body clock, so you get sleepy at the "
                "same time each night. Waking without an alarm is a good sign you're sleeping enough, so the ideal is "
                "a set time you reach naturally; if your natural wake-up keeps drifting later, set the alarm and get "
                "morning light.", ("choice", "pick", "best", "pos", "plain", "neg")),
               # one late night: "I'm at a wedding until 2am Saturday. How do I keep my schedule from getting wrecked?"
               (r"(?:out|party\w*|dancing|celebrat\w*) (?:\w+ ){0,3}(?:until|till|til|past) (?:\d+|one|two|three|four"
                r"|midnight)|(?:one|a|the|this|that) late night|night out|late (?:party|wedding|concert|event|dinner)"
                r"|(?:wedding|party|concert|festival|new year\w*|reception|gala|prom|bachelor\w*|hen do|stag do|gig)"
                r"(?: \w+){0,8} (?:late|until|till|midnight|\d+ ?am)",
                "One late night won't wreck it if you protect the morning after: get up within an hour or two of your "
                "usual time, get daylight soon after, and if you're dragging, take a 20-minute nap before 3 p.m. Then "
                "go to bed at your normal time, and you're back on track the next day.",
                ("tip", "pos", "plain", "neg", "normal", "best", "affect", "blame", "quit")),
               # "Can you catch up on lost sleep over the weekend?": partly
               (r"(?:catch|catching|caught|make|making|made) up (?:on |for )?(?:\w+ ){0,3}(?:sleep|rest)|lost sleep"
                r"|sleep debt|sleep deficit|(?:repay|pay back|pay off|bank|banking) (?:\w+ ){0,2}sleep",
                "Partly: a weekend lie-in pays back some of a short week and eases the daytime sleepiness, but it "
                "doesn't fully undo the effects of short weeknights on focus and health, and sleeping in late shifts "
                "your body clock, so Monday feels worse. A bit more sleep every weeknight works better.",
                ("pos", "plain", "neg", "normal", "affect", "why", "best", "what")),
               (r"weekends?|sleep in|sleeping in|lie ins?|catch(?:ing)? up on sleep|sleep debt",
                "An extra hour now and then is fine, but sleeping in much longer shifts your body clock and makes "
                "Monday mornings harder, so keep your wake-up time within about an hour. If you're short on sleep, an "
                "earlier bedtime or a short early-afternoon nap helps more than a long lie-in."),
               (r"(?:normal|good|healthy|ideal|best|regular|typical|optimal|recommended|right|proper|consistent)"
                r" (?:\w+ )?(?:sleep )?schedules?|schedules? (?:is|should be) (?:normal|best|good|healthy|ideal)",
                "A healthy sleep schedule gives you 7 to 9 hours and keeps the same bedtime and wake-up time every "
                "day, weekends included, for example 10:30 p.m. to 6:30 a.m. Keeping it consistent matters more "
                "than the exact hours, because it keeps your body clock steady.",
                ("what", "best", "amount", "tip", "plain", "pos", "normal")),
               # "Is it better to go to bed early and wake early, or stay up late and sleep in?"
               (r"(?:early bird|early riser|early to bed|(?:go|going) to bed early|bed early|sleep early|wak\w* (?:up )?early)"
                r"(?: \w+){0,8} or (?:\w+ ){0,4}(?:late|night owl)|(?:night owl|stay\w* up late|(?:go|going) to bed late"
                r"|bed late|sleep late)(?: \w+){0,8} or (?:\w+ ){0,4}early",
                "Neither is healthier in itself: what matters is getting 7 to 9 hours at the same times every day, in "
                "step with your natural body clock. Early hours fit most work and school schedules, though, so if "
                "you have to be up early, going to bed early is the easier way to get enough sleep.",
                ("choice", "best", "pos", "plain", "neg", "normal")),
               # "Is it unhealthy to be a night owl?", "Is going to bed late bad if I still get 8 hours?"
               (r"(?:night owls?|late sleepers?|late chronotypes?|(?:go|going|goes) to (?:bed|sleep) (?:really |very |so )?late"
                r"|late bedtimes?)(?: \w+){0,8} (?:unhealthy|healthy|healthier|health|bad|worse|harmful|dangerous|die|dying"
                r"|lifespan|risks?|okay|ok|fine|wrong)|(?:unhealthy|healthy|bad|harmful|dangerous|wrong)(?: \w+){0,6}"
                r" (?:night owls?|late sleepers?|(?:go|going|goes) to (?:bed|sleep) (?:really |very |so )?late)",
                "Being a night owl isn't unhealthy in itself: it's largely genetic, and late sleepers who get 7 to 9 "
                "hours on a steady schedule do fine. The trouble comes when work or school forces early alarms and you "
                "run short on sleep, so keep the same hours every day and get daylight soon after you wake.",
                ("neg", "normal", "plain", "pos", "affect", "blame", "best", "why")),
               (r"night owl|stay(?:ing)? up late|later",
                "Night owls can shift earlier, slowly: move your wake-up time 15 minutes earlier every few days, get "
                "bright light right after waking, and dim the lights and put screens away in the evening. Keep the "
                "new times on weekends too, or the clock slides back.", ("tip", "pos", "plain", "cause"))],
     "bad": "Quite possibly: going to bed and waking at different times keeps your body clock guessing, a bit like "
            "jet lag, so you're not sleepy at bedtime. Keeping the same wake-up time every day, weekends included, is "
            "the quickest fix.",
     "yes": "Yes, a regular schedule is one of the most effective sleep fixes: going to bed and getting up at the "
            "same time every day, weekends included, keeps your body clock steady, so you get sleepy and wake up "
            "more easily.",
     "tip": "Pick a fixed wake-up time and keep it every day, even after a bad night, then move your bedtime earlier "
            "by 15 to 30 minutes every few days until you get 7 to 9 hours. Get daylight soon after waking, and "
            "keep caffeine and screens out of the evening.",
     # "How long does it take to fix my sleep schedule?": the reset time, not a number of hours
     "amount_for": r"how long|how many (?:days|weeks)|how (?:quickly|fast|soon)",
     "amount": "Usually one to two weeks: move your bedtime and wake-up time 15 to 30 minutes every couple of days "
               "and keep the wake-up time fixed, weekends too. Bright light right after waking and a dim, "
               "screen-free evening speed it up.",
     "follow": "What time do you usually go to bed and get up?"},

    # "An hour of sleep before midnight is worth two after": the myth, told in the context or the ask
    {"id": "sleep.midnight_myth", "kind": "help",
     # also the clock-time question behind it: "Does it matter what time I go to bed as long as I get 8 hours?",
     # "Is going to bed at midnight worse than 10pm if I sleep the same hours?"
     "ask": r"(?:before|after) midnight (?:\w+ ){0,4}(?:worth|counts?|equals?|better|twice|double)"
            r"|(?:worth|counts? (?:as|for)|equals?|as good as) (?:two|double|twice)"
            r"|(?:matter|matters|difference) (?:\w+ ){0,3}(?:what time|when) (?:i|you|we|people) (?:go to bed|go to sleep"
            r"|sleep|fall asleep|turn in)|(?:what time|when) (?:i|you|we) (?:go to bed|go to sleep|fall asleep) (?:\w+ ){0,3}"
            r"(?:matter|matters)|(?:bed|sleep|sleeping|asleep) (?:\w+ ){0,3}(?:midnight|\d+ ?(?:am|pm)|\d+|one|two|late)"
            r"(?: \w+){0,3} (?:worse|better|healthier|as good|as healthy) (?:than|as)"
            r"|(?:late|early|later|earlier) bedtimes? (?:\w+ ){0,2}(?:worse|better|healthier) than",
     "keyed": [(r"matter|matters|difference|worse|better|healthier|as good|as healthy",
                "Less than people think: the total hours and a steady schedule matter most, so midnight to 8 is about as "
                "restful as 10 to 6 if it fits your body clock and you keep it every day. A late bedtime only hurts "
                "when an early alarm cuts it short, so you end up with fewer hours.",
                ("neg", "pos", "plain", "normal", "affect", "what", "why", "best", "choice", "amount"))],
     "yes": "Not literally: no hour is worth two. There's a grain of truth, though: deep sleep comes mostly in the "
            "first few hours, so a regular bedtime around 10 to 11 p.m. that fits your body clock tends to feel more "
            "restful than a late or shifting one.",
     "why": "The saying comes from deep sleep, which comes mostly in the first few hours of the night, so the "
            "start of your sleep does the most repair. It's tied to when you fall asleep, not to the clock, so a "
            "steady bedtime matters more than beating midnight.",
     "tip": "Pick a bedtime that gives you 7 to 9 hours and keep it every night: deep sleep comes mostly in the "
            "first few hours, whenever they start, so a steady schedule beats racing to bed before midnight."},

    {"id": "sleep.bedtime", "kind": "help",
     "amount_for": r"what time|when|bedtime|how (?:early|late)|go to (?:bed|sleep)|best time|ideal time",
     "ask": r"bedtimes?|bed time|go(?:ing)? to bed|go to sleep|going to sleep|time to (?:go to )?(?:bed|sleep)"
            r"|turn in|(?:when|what time) (?:should|do|must) (?:i|we|you|adults|people) (?:go to )?sleep",
     "keyed": SHIFT_CELLS + [
               (r"(?:shift|move|get|bring|push|pull|change|fix|reset|adjust|switch)\w* (?:my |your |our |the |his "
                r"|her |their )?(?:bedtime|bed time|sleep time|sleep schedule|sleep|body clock)(?: \w+)? (?:back"
                r"|earlier)|(?:go|going|get|getting) to (?:bed|sleep) earlier|earlier bedtime",
                "Pull it back gradually rather than all at once: set your alarm 15 to 30 minutes earlier every day or "
                "two and go to bed that much earlier too, then get outside in the morning light soon after waking. "
                "Avoid naps and caffeine after lunch while you adjust, and keep the new times on weekends.",
                ("tip", "best", "pos", "plain")),
               (r"midnight|after (?:11|12|1|2)|(?:1|2|3|12) ?(?:am|a m)|so late|too late|late bedtimes?"
                r"|(?:go|going|went) to bed late",
                "It's not the late hour itself that hurts but the short or irregular sleep it often brings: sleeping "
                "1 a.m. to 9 a.m. every day is fine. Trouble starts when late nights meet early alarms, so aim for "
                "7 to 9 hours and the same times every day.", ("neg", "pos", "plain", "normal", "cause"))],
     "yes": "It's a good fit if it gives you 7 to 9 hours before your alarm and you can keep it every night. Most "
            "adults do well going to bed between about 10 and 11 p.m. for a 6 to 7 a.m. wake-up.",
     "amount": "Count back 7 to 9 hours from when you need to get up: for a 7 a.m. alarm, that's a bedtime between "
               "10 and 11 p.m., which suits most adults' body clocks. Going to bed at the same time every night "
               "matters more than the exact hour.",
     "what": "Count back 7 to 9 hours from when you need to get up: for a 7 a.m. alarm, that's a bedtime between 10 "
             "and 11 p.m., which suits most adults' body clocks. Going to bed at the same time every night matters "
             "more than the exact hour.",
     "tip": "Count back 7 to 9 hours from when you need to get up and make that your bedtime, then keep it every "
            "night, weekends too. Start winding down 30 to 60 minutes before, with dim lights and no screens."},

    # ---- waking up
    {"id": "sleep.fall_asleep_time", "kind": "help",
     "not": r"wide awake|wired",
     "ask": r"how long (?:should|does|do|will) (?:it )?(?:take|it take|people take|most people take|you take|i take)"
            r"(?: (?:me|people|you|someone|most people|the average person))? (?:to )?(?:fall asleep|get to sleep"
            r"|drift off)|time (?:it takes )?to fall asleep|sleep latency"
            r"|fall asleep (?:right away|instantly|straight away|immediately|as soon as)|head hits the pillow",
     "amount": "Most people fall asleep within 10 to 20 minutes. Dropping off in under 5 minutes every night can mean "
               "you're short on sleep, and regularly taking more than 30 minutes is a sign of insomnia worth working "
               "on.",
     "normal": "Taking 10 to 20 minutes to fall asleep is normal. Dropping off the moment your head hits the pillow "
               "can mean you're short on sleep, and regularly taking more than 30 minutes is a sign of insomnia worth "
               "working on.",
     "yes": "Taking 10 to 20 minutes to fall asleep is normal. Dropping off the moment your head hits the pillow can "
            "mean you're short on sleep, and regularly taking more than 30 minutes is a sign of insomnia worth "
            "working on."},

    {"id": "sleep.early_waking", "kind": "harm",
     "ask": r"wak(?:e|es|ing) up (?:too|really|very|so) early|wak(?:e|es|ing) (?:too|really|very|so) early"
            r"|wak(?:e|es|ing) up before (?:my|the) alarm|earlier than (?:i want|i need|my alarm|i would like)"
            r"|early morning wak\w*",
     "why": "Waking too early is often stress or a body clock that has drifted earlier, which is common with age, "
            "and bright early light, noise or alcohol the night before can trigger it too. Blackout curtains, a "
            "little more evening light and less evening alcohol usually help.",
     "yes": "It could be: waking too early is often stress or a body clock that has drifted earlier, which is "
            "common with age, and early light, noise or alcohol the night before can trigger it. Blackout curtains "
            "and a little more evening light usually help.",
     "tip": "Hang blackout curtains or wear an eye mask so dawn light doesn't wake you, get some bright light in the "
            "late afternoon and evening, and skip alcohol in the evening. If you wake and can't drift off, get up "
            "rather than lying there, and keep your wake-up time steady."},

    {"id": "sleep.night_waking", "kind": "harm",
     "ask": r"wak(?:e|es|ing) up (?:in the middle of the night|at night|during the night|every night|several times"
            r"|a lot|multiple times|often|so often|at (?:\d+|three|four|two)|around (?:\d+|three|four|two)|frequently)"
            r"|wak(?:e|es|ing) (?:in the night|during the night|at (?:\d+|three|four|two) ?(?:am|a m)?|several times)"
            r"|woke up (?:at|in the middle|during)|(?:2|3|4) ?am|(?:2|3|4) a m|stay(?:ing)? asleep|keep waking"
            r"|wak(?:e|es|ing) up (?:a few|a couple of|two|three|four|several|many|multiple|\d+) times"
            r"|times (?:a|per|each|every) night|(?:once|twice)(?: or (?:twice|two|three|more))? (?:a|per|each|every) night"
            r"|middle of the night|(?:can not|unable to|hard to|trouble) (?:get(?:ting)?|go(?:ing)?|fall(?:ing)?)"
            r" back (?:to sleep|asleep)|fall back asleep|go back to sleep|get back to sleep",
     "keyed": [(r"(?:get(?:ting)?|go(?:ing)?|fall(?:ing)?|drift(?:ing)?|drop(?:ping)?) back (?:to sleep|asleep|off)"
                r"|back to sleep",
                "Keep the lights off and the clock turned away, then breathe slowly with each out-breath longer than "
                "the in-breath, or relax your muscles one group at a time. If a worry keeps looping, jot it on a pad "
                "by the bed. Still wide awake after about 20 minutes? Read something dull in another room under a "
                "dim lamp until you feel drowsy.", ("tip", "best"))],
     "normal": "Yes, brief waking is normal: everyone surfaces a few times a night between sleep cycles, about every "
               "90 minutes, and usually forgets. It's only worth looking into if you're awake for long stretches or "
               "tired during the day.",
     "amount": "A few brief wakings a night are normal: you surface between sleep cycles about every 90 minutes and "
               "usually forget it. Being awake for more than 20 to 30 minutes, or most nights, is the kind worth "
               "working on.",
     "amount_for": r"how many times|how often|how long|how much",
     "yes": "It could be: waking in the early hours is often stress, since cortisol starts rising toward morning, "
            "and alcohol wearing off, a warm room, needing the bathroom and reflux are other common causes. Cutting "
            "evening alcohol and keeping the room cool and dark often helps.",
     "why": "Waking in the early hours is often stress: cortisol starts rising toward morning and a busy mind takes "
            "over. Alcohol wearing off, a warm room, needing the bathroom, reflux and sleep apnea are other common "
            "causes, so cut evening alcohol and keep the room cool and dark.",
     "tip": "Keep the room cool, dark and quiet, cut alcohol and big drinks in the evening, and don't check the "
            "time, which winds you up. If you're awake for more than 20 minutes, get up and read something calm in "
            "dim light until you feel sleepy, then go back to bed.",
     "follow": "Do you usually wake at the same time each night?"},

    {"id": "sleep.morning", "kind": "help",
     "amount_for": r"what time|when|wake|get up",
     "ask": r"wak(?:e|ing) up (?:early|earlier|on time|in the morning)"
            r"|get(?:ting)? up (?:early|earlier|in the morning|on time)|morning person|snooze|alarms?"
            r"|(?:wak(?:e|ing)|get(?:ting)?) up (?:\w+ ){1,3}(?:earlier|early)|wak(?:e|ing) (?:up )?naturally"
            r"|wake ?up (?:lights?|lamps?)|dawn simulat\w*"
            r"|(?:good|best|right|ideal|healthy) time to wake|time to wake up|time should i wake"
            r"|(?:what time|when) (?:should|do) (?:i|we|you|people) (?:wake|get up)"
            r"|(?:wak(?:e|ing)|get(?:ting)? up|ris(?:e|ing)) (?:up )?(?:at |by )?(?:[4-6]|four|five|six)(?: ?(?:am|a m"
            r"|o'?clock))? (?:\w+ ){0,4}(?:productiv\w*|successful|healthier|disciplin\w*)|early risers?"
            r"|(?:5|five) ?am club"
            r"|(?:sounds?|tones?|noises?|ringtones?|songs?|music|tunes?) (?:\w+ ){0,2}to wake (?:up )?to"
            r"|wak(?:e|ing) (?:up )?to (?:a |an |the |my |some |soft |gentle |loud )?(?:music|songs?|radio|beep\w*"
            r"|buzz\w*|sounds?|tones?|birdsong|chimes?|nature sounds)",
     # "How long until an earlier alarm feels normal?": the body clock shifts by minutes a day
     "keyed": [(r"(?:get|getting) used to|adjust\w* to|adapt\w* to|(?:how long|how many (?:days|weeks)) (?:\w+ ){0,6}"
                r"(?:earlier|new (?:wake|alarm|schedule|time))",
                "About one to two weeks if you go gradually, since your body clock only shifts by 15 to 30 minutes a "
                "day. Move the alarm 15 minutes earlier every few days, go to bed that much earlier too, and get "
                "bright light as soon as you're up.", ("amount", "tip", "normal", "plain", "pos", "best")),
               (r"naturally|without (?:an |any |the )?alarms?|no alarms?|ditch\w* (?:the |my )?alarm",
                "If you can, yes: waking on your own usually means you've had enough sleep and surfaced from a light "
                "stage, so you feel less groggy. Most people need an alarm for work, so keep a fixed bedtime that gives "
                "you 7 to 9 hours and you'll often start waking just before it.",
                ("pos", "plain", "best", "affect", "quit")),
               (r"productiv\w*|successful|success|disciplin\w*|(?:5|five) ?am club|early risers?|healthier",
                "Only if it suits your body clock and you still get 7 to 9 hours: early risers aren't more productive "
                "by default, and waking at 5 on six hours of sleep leaves you less sharp, not more. Night owls do "
                "best with a schedule that fits them; if you want earlier mornings, move bedtime first.",
                ("plain", "pos", "neg", "normal", "affect", "cause", "why", "what")),
               (r"(?:wake|wakes|waking|woke) up (?:right |just |a few minutes |minutes |seconds |exactly )?before (?:my "
                r"|the |an )?alarms?|before (?:my |the )?alarm (?:goes off|rings|sounds)",
                "That's your body clock at work: with a regular wake-up time, your body starts raising cortisol, body "
                "temperature and heart rate in the hour before, so you surface just ahead of the alarm. It's a sign of "
                "a steady schedule rather than a problem.", ALARM),
               (r"across the room|other side of the room|out of (?:arm'?s )?reach|away from (?:my |the )?bed",
                "Yes, it's one of the most reliable fixes: once you're on your feet you're far less likely to crawl "
                "back under the covers. Pair it with bright light as soon as you're up, like opening the curtains, "
                "and set the alarm for the time you truly need to rise rather than an earlier snooze time.",
                ("plain", "pos", "neg", "normal", "cause")),
               (r"snooz\w*",
                "Move the alarm out of arm's reach so switching it off means standing up, and set it for the time you "
                "really have to rise, since snoozing only chops your last sleep into groggy bits. Then get light "
                "straight away: open the curtains or switch on a bright lamp.", ("tip",)),
               (r"snooz\w*",
                "It's better not to: snoozing breaks your last bit of sleep into fragments that leave you groggier. "
                "Set the alarm for the time you actually need to get up, put it across the room, and open the "
                "curtains as soon as you're up.", ("neg", "pos", "plain", "tip", "quit")),
               # what to wake up to: sleeping through it, sunrise lights, the sound itself
               (r"(?:sleep|sleeping|slept) (?:right )?(?:through|past) (?:my |the |an |every )?alarms?"
                r"|(?:do not|never|can not|did not) (?:even )?hear (?:my |the )?alarms?|heavy sleepers?",
                "Put the alarm across the room so you have to get up to turn it off, and use a loud, changing tone "
                "or a vibrating alarm under the pillow. A sunrise light that brightens first helps too, but sleeping "
                "through alarms usually means you're short on sleep, so an earlier bedtime matters most.", ALARM),
               (r"sunrise|dawn simulat\w*|wake ?up lights?|light alarms?|(?:alarm|wake ?up) lamps?",
                "They help many people: a sunrise alarm brightens the room over 20 to 30 minutes before your wake-up "
                "time, so your body starts waking before the sound goes off and you feel less groggy. They're "
                "especially useful on dark winter mornings.", ALARM),
               (r"alarm (?:sounds?|tones?|noises?|ringtones?|songs?|music|tunes?|clocks?)|(?:sounds?|tones?|noises?"
                r"|ringtones?|songs?|music|tunes?) (?:(?:\w+ ){0,2}to wake (?:up )?to|for (?:my |an |the |a )?alarm|as (?:my |an "
                r"|the |a )?alarm)|(?:gentle|soft|loud|quiet|gradual|natural|vibrating|harsh|annoying|beeping|musical"
                r"|buzzing|blaring|ringing|music|song|radio) alarms?|(?:best|good|better|right|kind of|type of|sort of"
                r"|which|what) alarms?|alarm (?:to use|should)|wak(?:e|ing) (?:up )?to (?:a |an |the |my |some |soft "
                r"|gentle |loud )?(?:music|songs?|radio|beep\w*|buzz\w*|sounds?|tones?|birdsong|chimes?|nature sounds)",
                "Choose a sound that starts soft and gets louder, like birdsong, chimes or a calm song you like: a "
                "harsh, blaring beep jolts you awake and can leave you groggy and stressed. If you tend to sleep "
                "through it, put the alarm across the room or add a sunrise light.", ALARM)],
     "amount": "Whatever leaves you 7 to 9 hours after bedtime and that you can keep every day: for a 6:30 a.m. "
               "alarm, aim to be asleep by 10:30 p.m. Getting daylight right after waking makes an early start feel "
               "easier within a week or two.",
     "tip": "Shift your wake-up time earlier by 15 minutes every few days, keep it the same on weekends, and get "
            "daylight right away by opening the curtains or stepping outside. Put the alarm across the room, and "
            "move your bedtime earlier too so you still get 7 to 9 hours."},

    # A morning routine: what to do first, how long it should take, is it worth having. Wake-up times and
    # alarms are sleep.morning's, morning workouts the fitness entries'.
    {"id": "sleep.morning_routine", "kind": "help",
     "ask": r"(?:make|making|made) (?:my|the|your|our) beds?|morning routines?|first (?:thing )?(?:to do )?(?:in the morning|when (?:i|you) (?:wake|get up)|after (?:i |you )?"
            r"(?:wake|waking|get up|getting up))|start (?:my|the|your) (?:day|mornings?)|(?:good|better|productive|healthy|healthier"
            r"|calm|calmer) mornings?",
     "amount_for": r"how long|how much time|how many minutes",
     "keyed": [(r"(?:make|making|made) (?:my|the|your|our) beds?",
                "Yes, it's a good habit: it takes a minute, gives you a small win to start the day and makes the room "
                "calmer to come back to at night. If you like, throw the covers back for 10 minutes first so the "
                "sheets air out."),
               (r"wak(?:e|ing) up (?:early|earlier|on time)|(?:trouble|hard|difficult|struggl\w*) (?:time )?(?:with )?"
                r"(?:waking|getting up)|get(?:ting)? up (?:early|earlier)|not a morning person|night owl",
                "Start by fixing your wake-up time, weekends included, and put the alarm across the room so you have "
                "to get up. Then open the curtains or step outside for daylight, drink a glass of water, stretch for a "
                "few minutes and have a breakfast with protein; within a week or two, early mornings get easier.",
                ("tip", "best", "what", "plain", "pos")),
               (r"first",
                "Get up at the same time each day and drink a glass of water, then get daylight within the first half "
                "hour by opening the curtains or stepping outside. A few minutes of stretching or a short walk and a "
                "breakfast with some protein set you up well; leave your phone until you're ready.",
                ("tip", "best", "what", "plain", "pos"))],
     "yes": "Yes: doing the same few things each morning, at the same time, steadies your body clock and saves "
            "decisions, so you feel more awake and less rushed. Keep it short, like water, daylight, a little "
            "movement and breakfast, so it's easy to stick to.",
     "amount": "Anywhere from 15 minutes to an hour works: what matters is that it's simple enough to repeat every "
               "day. Twenty minutes for water, daylight, a little movement and breakfast is plenty, so set your alarm "
               "to leave that time without rushing.",
     "tip": "Keep it simple and the same every day: get up at a fixed time, drink a glass of water, get some "
            "daylight, move for a few minutes and eat a breakfast with protein before you check your phone. Laying "
            "out clothes and prepping breakfast the night before makes mornings calmer."},

    # Sleep stages: how long a cycle lasts, how much deep or REM sleep you need, how to get more. What they
    # are is the glossary's (no "what" cell).
    {"id": "sleep.stages", "kind": "help",
     "ask": r"deep sleep|deeper sleep|rem(?: sleep)?|light sleep|slow wave sleep|sleep (?:stages?|cycles?)"
            r"|stages? of sleep|(?:a|one|each|every|full) (?:sleep )?cycles?",
     "amount_for": r"how (?:long|much|many|often)|what (?:percent|percentage|portion|proportion|part)|enough",
     "keyed": [(r"middle of (?:a |my |the )?(?:sleep )?cycle|mid ?cycle|(?:wrong|right|best) (?:point|time|stage|part)"
                r" (?:of|in) (?:my |a |the )?(?:sleep )?cycle|sleep inertia|(?:sleep )?cycle (?:alarms?|apps?|calculators?)"
                r"|end of a (?:sleep )?cycle|wak\w* (?:up )?(?:during|in|from|out of) deep sleep|alarm (?:\w+ ){0,4}deep sleep",
                "Quite possibly: sleep runs in cycles of roughly 90 minutes, and being woken from deep sleep leaves you "
                "foggy for up to half an hour, a state called sleep inertia. Setting the alarm for 5 or 6 full "
                "cycles, say 7 hours 30 minutes or 9 hours after lights out, or using a sunrise alarm, makes waking "
                "easier.",
                ("pos", "plain", "normal", "cause", "neg", "why", "tip", "best")),
               (r"(?:\d+|only|just|about|around|barely) (?:minutes|hours?|hrs?|percent) (?:of )?deep sleep"
                r"|deep sleep (?:of |is |was )?(?:only |just |about )?\d"
                r"|(?:watch|tracker|fitbit|oura|garmin|whoop|smart ?ring|sleep app)\w* (?:\w+ ){0,6}deep sleep",
                "Treat tracker numbers loosely, since wrist devices estimate stages from movement and heart rate. "
                "Adults typically get about 1 to 2 hours of deep sleep a night, roughly 15 to 20%, and less with age. "
                "If you wake refreshed, a low reading isn't a worry; regular hours, daytime exercise and less evening "
                "alcohol all add deep sleep."),
               (r"(?:\d+|only|just|about|around|barely) (?:minutes|hours?|hrs?|percent) (?:of )?rem(?: sleep)?"
                r"|rem(?: sleep)? (?:of |is |was )?(?:only |just |about )?\d"
                r"|(?:watch|tracker|fitbit|oura|garmin|whoop|smart ?ring|sleep app)\w* (?:\w+ ){0,6}rem",
                "Treat tracker numbers loosely, since wrist devices estimate stages from movement and heart rate. "
                "Adults usually spend about 20 to 25% of the night in REM, around 90 to 120 minutes over 8 hours, "
                "mostly in the early morning, so a short night cuts it most. Evening alcohol reduces it too."),
               (r"rem", "About 20 to 25% of the night, so roughly 1.5 to 2 hours if you sleep 8 hours. REM comes in "
                "longer stretches toward morning, which is why cutting sleep short or drinking alcohol in the evening "
                "costs you the most of it.", ("amount",)),
               (r"rem", "REM sleep is when most vivid dreaming happens, and it helps you process emotions, learn new "
                "skills and store memories. It makes up about a quarter of the night, mostly in the last few hours "
                "before you wake.", ("why",)),
               (r"cycles?|stages?", "A sleep cycle lasts about 90 minutes, anywhere from 70 to 120: you go from light "
                "sleep into deep sleep and then REM, and repeat that 4 to 6 times a night, with more deep sleep early "
                "on and more REM toward morning.", ("amount", "best", "what"))],
     "amount": "Most adults get about 1 to 2 hours of deep sleep a night, around 15 to 25% of their sleep, mostly in "
               "the first half of the night. It naturally drops with age, so less than that isn't a worry if you "
               "wake up feeling rested.",
     "why": "Deep sleep is when your body repairs muscles and tissue, releases growth hormone and strengthens your "
            "immune system, and your brain clears waste and locks in memories. It's the stage that leaves you "
            "feeling physically restored.",
     "tip": "Give yourself enough hours on a regular schedule, since deep sleep comes early in the night and REM "
            "mostly near morning. Exercise during the day, keep the room cool, and skip alcohol and late caffeine, "
            "which cut into both."},

    # A short night or an all-nighter: getting through the day, then recovering.
    {"id": "sleep.short_night", "kind": "help", "tired": True,
     "ask": r"(?:only |barely |hardly |just )?(?:slept|got|had) (?:only |about |like |maybe |just |barely |around )?"
            r"(?:\d+|one|two|three|four|five|a few|a couple of|a couple) hours?(?: of sleep)?(?: last night)?"
            r"|(?:did not|could not|barely|hardly) (?:get any |get much )?sleep (?:at all |much )?last night"
            r"|no sleep (?:last night|at all)|all ?nighters?|pulled an all|up all night|stayed up all night"
            r"|(?:bad|rough|terrible|awful|sleepless) night(?:'s)?(?: of)? sleep|(?:get|getting|make it|power|push)"
            r" through (?:the |my |a )?(?:day|shift|workday|work day|exams?|work|school|class|today|tomorrow|meetings?)"
            r"|stay(?:ing)? (?:awake|alert|focused) (?:at|during|in|through) (?:work|class|the day|school|meetings?"
            r"|lectures?|the afternoon)",
     "keyed": [(r"recover\w*|catch up|make up|bounce back|get back on track|reset|back to normal",
                "Go to bed at your usual time tonight, or up to an hour early, rather than sleeping in late tomorrow, "
                "so your body clock stays on track. A 20-minute nap before 3 p.m. helps bridge the day, and one or "
                "two normal nights make up for a single all-nighter.", ("tip", "best", "what"))],
     "tip": "Get bright daylight and move a little first thing, have caffeine in the morning only, and drink plenty "
            "of water. A 10 to 20 minute nap after lunch helps if you can, light meals stop the afternoon crash, and "
            "it's a day to skip long drives. Then go to bed a little early tonight."},

    {"id": "sleep.waking_tired", "kind": "harm", "tired": True,
     "ask": r"wak(?:e|es|ing) up (?:tired|exhausted|groggy|feeling tired|still tired)|still tired"
            r"|(?:tired|exhausted|sleepy|drained|fatigued|wiped out|groggy|worn out) (?:\w+ ){0,2}no matter how"
            r"|no matter how (?:much|long|many hours) (?:i |you )?(?:sleep|slept|rest)"
            r"|(?:tired|exhausted|sleepy|drained|fatigued|wiped out) (?:even though|even when|even if|despite|though"
            r"|although)|tired (?:all the time"
            r"|even after|after sleeping|in the morning|every morning|during the day|all day)|always tired|groggy"
            r"|grogginess|not (?:feel(?:ing)? )?rested|unrefreshed|feel(?:ing)? rested|refreshed|daytime sleepiness"
            r"|always sleepy|sleepy (?:all the time|all day|during the day|in the day|at work)"
            r"|(?:daytime|day time) (?:tiredness|drowsiness|fatigue)"
            # "I get a full 8 hours but I'm still exhausted", "Exhausted even after 9 hours of sleep"
            r"|(?:still|always|constantly) (?:so |really |very )?(?:exhausted|drained|fatigued|sleepy|wiped out|worn out"
            r"|knackered|shattered|wrecked)"
            r"|(?:7|8|9|10|seven|eight|nine|ten)(?: or (?:8|9|10|eight|nine|ten))? (?:\w+ )?hours?(?: \w+){0,8} (?:tired"
            r"|exhausted|drained|fatigued|sleepy|wiped out|worn out|no energy)"
            r"|(?:tired|exhausted|drained|fatigued|sleepy|wiped out|worn out) (?:\w+ ){0,3}(?:even )?after (?:\w+ ){0,2}"
            r"(?:7|8|9|10|seven|eight|nine|ten|a full|a whole|a good)",
     "why": "Usually it's sleep quality rather than quantity: alcohol, a warm or noisy room, a late heavy meal or an "
            "irregular schedule keep sleep shallow, and waking mid-cycle makes you groggy. If you snore loudly or "
            "feel worn out every day, ask a doctor about sleep apnea, anemia or thyroid problems.",
     "yes": "It could be sleep quality rather than quantity: alcohol, a warm or noisy room, a late heavy meal or an "
            "irregular schedule keep sleep shallow. If you snore loudly or feel worn out every day, ask a doctor "
            "about sleep apnea, anemia or thyroid problems.",
     "tip": "Keep the same wake-up time every day, get daylight right away, and cut alcohol and late caffeine. Try "
            "going to bed 15 minutes earlier, and if you're tired every day despite 7 to 9 hours, see a doctor to "
            "rule out sleep apnea, anemia or thyroid problems."},

    {"id": "sleep.oversleeping", "kind": "harm", "tired": True,
     # "My naps keep turning into two hours. How do I stop oversleeping?" is sleep.naps's
     "not": r"naps?|napping|napped",
     "ask": r"sleep(?:ing)? too much|oversleep\w*|overslept|too much sleep|sleep(?:ing)? (?:for )?(?:10|11|12|13|14"
            r"|ten|eleven|twelve) hours|sleep(?:ing)? all day|sleeping a lot|sleep so much",
     "yes": "Now and then it's fine, especially if you're catching up, but regularly needing more than 9 to 10 hours "
            "can point to poor-quality sleep, low mood or a health issue like thyroid problems or sleep apnea. If "
            "it's every day and you still feel tired, see a doctor.",
     "why": "Regularly sleeping long is often a sign your sleep isn't restful, from sleep apnea, low mood, "
            "medication or an irregular schedule, rather than a need for more. Long sleep can also leave you "
            "groggy, since you wake from deeper sleep.",
     "tip": "Set a fixed wake-up time and keep it, even on weekends, get daylight straight away and stay active "
            "during the day. If you still need 10 hours or more to function, see a doctor to check for sleep "
            "apnea, thyroid problems or low mood."},

    # ---- odd things at night
    {"id": "sleep.parasomnia", "kind": "harm",
     "ask": r"sleep ?talk\w*|talk\w* in (?:my|his|her|their|your) sleep|sleep ?walk\w*|grind\w* (?:my |his |her )?teeth"
            r"|teeth grinding|clench\w*|bruxism|twitch\w*|jerk\w*|hypnic|jolt\w* awake"
            r"|sleep paralysis|paraly[sz]\\w*|(?:can not|could not|unable to|not able to) (?:\\w+ )?(?:move|spe"
            r"ak|scream)(?! (?:my|the|it|our|your|his|her|bedtime|on|forward|past|house|home|out|in|to|away|back)\\b)|frozen in (?:place|bed)",
     "keyed": [(r"sleep paralysis|paraly[sz]\w*|(?:can not|could not|unable to|not able to) (?:\w+ )?(?:move|speak"
                r"|scream)|frozen in (?:place|bed)",
                "That sounds like sleep paralysis: for a few seconds as you wake or drift off, your mind is awake "
                "while your body is still in the stillness of dream sleep, sometimes with a sense of pressure or a "
                "presence in the room. It's frightening but harmless, and it's most likely when you're short on "
                "sleep, stressed or sleeping on your back.", ALARM),
               (r"grind\w*|clench\w*|bruxism",
                "Grinding at night is common and often linked to stress, alcohol, caffeine or sleep apnea. A dentist "
                "can fit a night guard to protect your teeth, and winding down before bed and cutting evening "
                "caffeine and alcohol help."),
               (r"twitch\w*|jerk\w*|hypnic|jolt\w*",
                "Yes, that's normal: hypnic jerks, the sudden jolt or falling feeling as you drift off, happen to "
                "most people. They're more common when you're tired, stressed or had caffeine late, so a calmer "
                "evening makes them less frequent.")],
     "normal": "Yes, it's common and usually harmless, especially when you're stressed or short on sleep. A regular "
               "schedule, enough sleep and less evening alcohol make it less likely; see a doctor if it's frequent "
               "or you could hurt yourself.",
     "yes": "It's common and usually harmless, especially when you're stressed or short on sleep. A regular "
            "schedule, enough sleep and less evening alcohol make it less likely; see a doctor if it's frequent or "
            "you could hurt yourself.",
     "tip": "Get enough sleep on a regular schedule, cut evening alcohol and wind down before bed, since stress and "
            "short sleep set most of these off. See a doctor if it's frequent, violent or leaves you exhausted."},

    # Keeping a sleep diary to find out what's going wrong (dream journals are pybot/modules/sleep_dreams.py's).
    {"id": "sleep.diary", "kind": "help",
     "ask": r"sleep (?:diar(?:y|ies)|journals?|logs?)|(?:diar(?:y|ies)|journals?|logs?|record|track) of (?:my |your )?"
            r"sleep|(?:log|logging|record|recording|write down|writing down|note|noting) (?:my |your |when i |what time i )"
            r"?(?:sleep|bedtimes?|sleep times|sleep hours)",
     "yes": "Yes, it's a good idea: note your bedtime, wake-up time, night wakings and how rested you feel each "
            "morning, plus caffeine, alcohol, exercise and naps. After a week or two patterns usually show up, and "
            "it's exactly what a doctor will want to see.",
     "tip": "A sleep diary is a smart move: each morning for two weeks, note when you went to bed, about when you "
            "fell asleep, any wake-ups, when you got up and how rested you feel, plus caffeine, alcohol, exercise "
            "and naps the day before. Patterns usually show up within a week or two."},

    {"id": "sleep.doctor", "kind": "help",
     "ask": r"doctor|doctors|gp|physician|specialist|sleep study|sleep clinic|sleep test|medical (?:help|advice)"
            r"|professional help|therapist|cbt ?i|cbt|therapy|treat\w* (?:for )?insomnia|cure (?:for )?insomnia",
     "keyed": [(r"specialists?",
                "A sleep specialist is a doctor trained in sleep problems like insomnia, sleep apnea and restless "
                "legs. They go over your sleep habits and health, often ask for a two-week sleep diary, and may order "
                "a sleep study, overnight at a clinic or with a kit at home, before suggesting treatment such as "
                "CBT-I or a CPAP machine.", ("what", "best")),
               (r"sleep (?:study|studies|test|tests)",
                "A sleep study records your breathing, oxygen level, heart rate, brain waves and movements while you "
                "sleep, either overnight at a sleep clinic or with a simple kit at home. It's painless, since you "
                "just sleep with a few sensors attached, and it's the standard way to diagnose sleep apnea.",
                ("what", "best", "why"))],  # "What happens during a sleep study?" reads as a why ask
     "yes": "It's worth seeing a doctor if poor sleep lasts more than a few weeks, affects your days, or comes with "
            "loud snoring, gasping, leg twitching or low mood. They can check for sleep apnea or thyroid problems "
            "and refer you for CBT-I, the most effective treatment for insomnia.",
     "tip": "See a doctor if poor sleep lasts more than a few weeks or affects your days, and keep a two-week sleep "
            "diary to bring along. They can check for sleep apnea or thyroid problems and refer you for CBT-I, the "
            "most effective treatment for insomnia."},

    # ---- what sleep does
    {"id": "sleep.weight", "kind": "harm",
     "ask": r"weight|weight loss|lose weight|gain weight|weight gain|metabolism|appetite",
     "yes": "Yes: short sleep raises ghrelin, the hunger hormone, and lowers leptin, which tells you you're full, so "
            "you crave more snacks and sugary food. People who sleep under 7 hours tend to gain more weight, so "
            "7 to 9 hours supports any weight-loss plan."},

    {"id": "sleep.learning", "kind": "help",
     "ask": r"memory|memories|learning|studying|exams?|grades",
     "yes": "Yes, a lot: during deep and REM sleep your brain replays and stores what you learned that day, so sleep "
            "after studying helps you remember it, and even one short night hurts focus and recall. An all-nighter "
            "before an exam usually costs more than it gains.",
     "why": "During deep and REM sleep your brain replays and stores what you learned that day and clears out waste, "
            "so sleep after studying helps you remember it, and even one short night hurts focus and recall."},

    {"id": "sleep.less_sleep", "kind": "harm",
     "not": r"(?:than|as much as) (?:men|women|males|females|guys|girls|husbands|wives|my husband|my wife)",
     "ask": r"(?:need|needing|get by|getting by|function|functioning|survive|surviving|cope|coping|manage|thrive"
            r"|thriving|run|running|live) (?:on |with )?(?:less|little|very little|fewer hours of|only \w+ hours of) "
            r"sleep|short sleepers?|(?:train|teach|condition|get) (?:myself|my body|yourself|your body|me) to (?:sleep"
            r" less|need less)|need less sleep|(?:only|just) need (?:about |around )?(?:[2-6]|two|three|four|five|six)"
            r"(?: or (?:[3-7]|three|four|five|six|seven))? hours|natural short sleepers?|dec2",
     "keyed": [(r"(?:some|certain|a few|other|lots of|many) (?:people|folks|adults)|short sleepers?|genes?|genetic\w*"
                r"|dec2|(?:only|just) need",
                "Only a rare few: natural short sleepers, well under 1% of people, carry gene variants such as DEC2 "
                "and feel fine on 4 to 6 hours. Most people who say they get by on 5 hours have just got used to "
                "being tired, and tests show their focus and reaction times slipping.",
                ("plain", "pos", "neg", "normal", "affect", "what", "best", "why"))],
     "yes": "Not really: how much sleep you need is mostly set by your genes. People who cut back get used to feeling "
            "tired, but tests show their focus, mood and reaction times keep slipping. A rare few with a gene variant "
            "thrive on about 6 hours; most adults need 7 to 9.",
     "bad": "Yes, if it's a regular thing: most adults need 7 to 9 hours, and running short night after night dulls "
            "focus and mood and, over years, is linked to weight gain, heart disease and weaker immunity. An "
            "occasional short night is fine.",
     "tip": "You can't safely train your body to need less, but you can make the sleep you get count: keep a fixed "
            "wake-up time, a cool dark room and no alcohol or late caffeine, and take a 20-minute early-afternoon nap "
            "on short days. Most adults still need 7 to 9 hours."},

    {"id": "sleep.importance", "kind": "help",
     "ask": r"why (?:is|are) (?:good |enough |quality )?(?:sleep|sleeping|getting enough sleep|rest)"
            r"|why do (?:we|people|humans|you|i|our bodies|animals) (?:even |really |actually )?"
            r"(?:need (?:to )?)?"
            r"sleep|(?:importance|benefits?|purpose|point|advantages?) of (?:getting )?(?:a )?(?:good |enough |quality |proper "
            r"|deep |more |regular )?(?:night'?s )?(?:sleep|sleeping)|how important is sleep"
            r"|is sleep (?:so |really |that )?important|what does sleep do|sleep deprivation|lack of sleep"
            r"|not (?:getting|get) enough sleep|sleep deprived|(?:if|when) (?:you|we|i|people|someone)"
            r" (?:do not|does not|did not|can not|never|stop) (?:get (?:enough )?)?sleep|all nighters?"
            r"|what happens (?:to (?:your|my|our|the) (?:body|brain|mind) )?(?:when|while|during|as) (?:you |we |i "
            r"|people |someone )?(?:sleep|are asleep|are sleeping|sleeping)|what happens during sleep"
            r"|how long can (?:a person|people|someone|you|humans?|anyone|i|we) (?:go|survive|last|stay awake|live)",
     "keyed": [(r"how long can (?:a person|people|someone|you|humans?|anyone|i|we) (?:go|survive|last|stay awake|live)"
                r"|longest (?:anyone|someone|a person) (?:has )?(?:gone|stayed awake)|record for (?:staying awake"
                r"|no sleep)",
                "The record is about 11 days, set by a teenager named Randy Gardner in 1964, but it isn't safe: after "
                "24 hours awake your reactions are as slow as being over the drink-drive limit, and after two or "
                "three days people start to hallucinate.", ("amount", "what", "best", "plain", "pos", "why", "tip")),
               (r"signs?|symptoms?|how (?:do|can|would|will) (?:i|you) (?:know|tell)|am i (?:getting enough|sleep "
                r"deprived)",
                "Signs you're short on sleep are needing an alarm to drag yourself up, feeling drowsy by mid-morning "
                "or after lunch, nodding off when you sit still, poor focus and memory, irritability and leaning on "
                "caffeine to get through the day. Falling asleep within five minutes of lying down is another clue.",
                ("tip", "what", "best", "plain", "why", "normal", "pos")),
               (r"deprivation|deprived|lack of sleep|not (?:getting|get) enough|(?:do not|does not|did not|can not"
                r"|never|stop) (?:get (?:enough )?)?sleep|all nighters?",
                "Even one short night dulls focus, memory, reaction time and mood. Over weeks, too little sleep "
                "weakens your immune system and raises the risk of weight gain, diabetes, high blood pressure and "
                "depression, which is why adults need 7 to 9 hours a night.",
                ("why", "what", "best", "plain", "neg", "cause", "pos", "amount"))],
     "why": "Sleep is when your brain and body do their maintenance: it stores memories, clears waste from the "
            "brain, repairs muscles and supports your immune system, and it keeps the hormones behind appetite and "
            "mood in balance. Adults need 7 to 9 hours a night.",
     "yes": "Very: sleep is when your brain stores memories and clears out waste, your body repairs muscles and your "
            "immune system recharges. Adults need 7 to 9 hours, and regularly getting less raises the risk of heart "
            "disease, weight gain and low mood.",
     "what": "Sleep is when your brain and body do their maintenance: it stores memories, clears waste from the "
             "brain, repairs muscles and supports your immune system, and it keeps the hormones behind appetite and "
             "mood in balance. Adults need 7 to 9 hours a night.",
     "tip": "Good sleep helps your memory and focus, your mood, your immune system and your heart, and it keeps "
            "the hormones that control appetite in balance, which helps with weight. Adults get those benefits "
            "from 7 to 9 hours a night on a regular schedule."},

    # Sleep disorders as a group ("What are some common sleep disorders?", "Could I have a sleep disorder?"):
    # after every other specific row, so an ask that names apnea, a doctor, weight or memory goes to that row.
    {"id": "sleep.disorders", "kind": "help",
     "ask": r"sleep(?:ing)? (?:disorders?|conditions?|illness\w*|diseases?|syndromes?)|disorders? (?:of|that affects?"
            r"|affecting) (?:your |my |the )?sleep|types of (?:sleep problems|insomnia)"
            r"|(?:common|main|different|other|serious) sleep problems",
     "amount_for": r"how many|number of",
     "keyed": [(r"(?:is|are) (?:insomnia|narcolepsy|sleep ?walking|nightmares|night terrors|sleep paralysis|bruxism"
                r"|teeth grinding|jet lag|oversleeping|hypersomnia|restless legs?(?: syndrome)?) (?:a |an |considered "
                r"a |classed as a |counted as a |actually a |really a |real )?sleep(?:ing)? disorders?",
                "Yes, it's a recognized sleep disorder when it happens regularly and affects your days: for insomnia, "
                "doctors look for trouble sleeping at least three nights a week for three months or more. A doctor "
                "can confirm it and suggest treatment, such as CBT-I for insomnia.",
                ("plain", "pos", "normal", "affect", "blame", "neg", "what", "best")),
               (r"serious|dangerous|deadly|harmful|health risks?|risks?|bad for (?:you|your health)|kill",
                "They can be: untreated sleep apnea raises the risk of high blood pressure, heart disease, stroke and "
                "diabetes, and long-term insomnia is linked to depression and drowsy accidents. Most are very "
                "treatable, though, so it's worth seeing a doctor if your sleep has been off for weeks.",
                ("plain", "pos", "neg", "normal", "affect", "blame", "why", "what", "best", "tip")),
               (r"most common|commonest|most frequent|most likely|number one",
                "Insomnia is the most common, affecting about 1 in 10 adults long term, followed by sleep apnea, "
                "where breathing keeps pausing during sleep, often with loud snoring, and restless legs syndrome. "
                "Narcolepsy, body clock disorders and sleepwalking are rarer.", ("what", "best", "tip", "plain")),
               (r"signs?|symptoms?|how (?:do|can|would|will|could|should) (?:i|you|we|someone|people) (?:know|tell)"
                r"|diagnos\w*|tested|test for|find out",
                "Signs worth raising with a doctor are poor sleep on three or more nights a week for over three "
                "months, loud snoring with gasping or pauses in breathing, dozing off in the day despite enough "
                "hours in bed, and a crawling urge to move your legs at night. A sleep study can confirm most of "
                "them.", ("what", "best", "tip", "plain", "pos", "neg", "normal", "affect", "blame", "why")),
               (r"treat\w*|cure\w*|therap\w*|get rid of|fix\w*|manag\w*|cope|coping|deal with",
                "It depends on the disorder: insomnia responds best to CBT-I, a short course of therapy that resets "
                "sleep habits, sleep apnea is usually treated with a CPAP machine or a mouth guard, and restless "
                "legs often eases with iron, exercise and less caffeine. A doctor can tell which one you have.",
                ("what", "best", "tip", "plain", "pos"))],
     "yes": "It's possible if it has gone on for weeks: insomnia is the most common, and loud snoring with daytime "
            "sleepiness can point to sleep apnea. If poor sleep happens three or more nights a week or drags down "
            "your days, see a doctor; a sleep study can tell for sure.",
     "why": "It depends on the disorder: insomnia is usually driven by stress, irregular hours, caffeine or another "
            "health problem, sleep apnea by the airway narrowing during sleep, which is more likely with extra "
            "weight, age and alcohol, and restless legs often by low iron or genes.",
     "amount": "There are more than 80 recognized sleep disorders, but most fall into a few groups: insomnia, "
               "breathing problems like sleep apnea, movement disorders like restless legs, narcolepsy and other "
               "excessive sleepiness, body clock disorders and parasomnias like sleepwalking.",
     "what": "A sleep disorder is a condition that regularly disrupts how well, how long or when you sleep. The most "
             "common are insomnia, sleep apnea, where breathing keeps pausing with loud snoring, and restless legs "
             "syndrome; narcolepsy and sleepwalking are others.",
     "tip": "The most common are insomnia, trouble falling or staying asleep; sleep apnea, where breathing keeps "
            "pausing, often with loud snoring; and restless legs syndrome. Others include narcolepsy, body clock "
            "disorders such as delayed sleep phase, where you can't get to sleep until very late, and sleepwalking."},

    # ---- general asks: last, so a named aspect wins
    {"id": "sleep.sleep_better", "kind": "help", "general": True,
     "ask": r"sleep better|better sleep|improve (?:my |your |the )?(?:sleep|quality of (?:my )?sleep|sleep quality)"
            r"|fall asleep (?:faster|quicker|quickly|easier|more easily|sooner)|get to sleep (?:faster|quicker|quickly)"
            r"|help (?:me )?(?:fall )?(?:asleep|sleep)|things (?:that|to|which) (?:can )?help (?:me )?(?:fall )?"
            r"(?:asleep|sleep)|ways to (?:fall asleep|sleep)|good night'?s sleep|deeper sleep|sleep (?:more )?deeply"
            r"|quality of (?:my )?sleep|sleep quality|restful sleep|more sleep"
            r"|get (?:some |any |a )?(?:decent|good|proper|quality|restful|better|enough) (?:night'?s )?sleep|" + COMPLAINT,
     "keyed": [(r"faster|quicker|quickly|easier|more easily|sooner|(?:can not|could not|unable to|not able to)"
                r" (?:seem to |really |ever |actually )?(?:fall asleep|get to sleep)|(?:trouble|difficulty|problems?"
                r"|issues?|(?:a )?(?:hard|tough|difficult|rough) time|struggl\w*) (?:with )?(?:falling asleep"
                r"|getting to sleep)|takes? (?:me )?(?:hours|forever|ages|so long|a long time) to fall asleep",
                "Try 4-7-8 breathing once you're in bed (in for 4, hold for 7, out for 8), keep the room cool and "
                "dark with an eye mask or earplugs if needed, and play white noise or calm music on a timer. A fixed "
                "bedtime and a screen-free last hour make the biggest difference over time.", ("tip", "best")),
               (r"light sleepers?|sleep (?:so |really |very |pretty )?lightly|(?:every|the slightest|any|the smallest)"
                r" (?:little )?(?:noise|sound)s? wakes? me",
                "Block out what wakes you: earplugs or a fan or white-noise machine for sounds, blackout curtains or "
                "an eye mask for light, and a cool room around 18 C (65 F). Skip caffeine after noon and alcohol in "
                "the evening, since both make sleep lighter, and keep the same bedtime every night.",
                ("tip", "best"))],
     "tip": "Keep the same bedtime and wake-up time every day, stop caffeine by early afternoon and give yourself a "
            "screen-free hour to wind down. Keep the bedroom cool, dark and quiet, and if you're lying awake for more "
            "than about 20 minutes, get out of bed and do something relaxing in low light until drowsiness returns.",
     "follow": "Is it falling asleep or staying asleep that's harder for you?"},

    {"id": "sleep.causes", "kind": "harm", "general": True,
     "ask": r"what (?:could|might|may|would|can|is|are) (?:be )?(?:causing|the cause|the causes|the reason"
            r"|the reasons|behind)|what (?:could|might|may|would) (?:be|have gone) wrong|what is (?:going )?wrong"
            r"|whats wrong|(?:common |main |usual |possible |typical )?causes? (?:of|for) (?:it|this|that|my"
            r"|insomnia|poor sleep|bad sleep|sleepless\w*|sleep problems?|trouble sleeping|not sleeping)"
            r"|what causes|why (?:can i not|can not i|am i not able to|do i (?:have|struggle|find it)|am i having"
            r"|is it (?:so )?hard (?:for me )?to) (?:\w+ )?(?:sleep|fall asleep|stay asleep|get to sleep)"
            r"|why (?:can not|do not|could not) i (?:sleep|fall asleep|stay asleep|get to sleep)"
            r"|caus(?:e|ing) (?:it|this|that|my (?:insomnia|sleep\w*|trouble|problem))|(?:keeping|stopping) me"
            r" (?:up|awake|from sleeping)|reasons? (?:why|for) (?:i|my|this|it|insomnia|not sleeping|poor sleep)"
            r"|why (?:do|does|did|am|is|have|has) (?:i|my) (?:\w+ ){0,3}?(?:" + COMPLAINT + r")"
            r"|why (?:is|has) my sleep (?:been )?(?:so |really |very |always |getting )?(?:bad|poor|terrible|awful|light"
            r"|restless|broken|disrupted|off|worse)"
            # "What factors affect sleep quality?", "What things can disrupt your sleep?"
            r"|(?:factors|things|what) (?:that |which )?(?:can |could |might |may |often |usually |commonly |most )?"
            r"(?:affects?|impacts?|influences?|disrupts?|interferes? with|hurts?|ruins?|worsens?|determines?"
            r"|mess(?:es)? (?:up|with)) (?:\w+ ){0,3}?(?:sleep|sleeping)",
     "why": "Common culprits are stress or a busy mind, an irregular schedule, caffeine or alcohol later in the day, "
            "screens in bed, and a bedroom that's too warm, bright or noisy. Pain, reflux, medicines and conditions "
            "like sleep apnea can play a part too. What's your usual evening like before bed?",
     "yes": "It could be several things: common culprits are stress, an irregular schedule, caffeine or alcohol "
            "later in the day, screens in bed, and a bedroom that's too warm, bright or noisy. What's your usual "
            "evening like before bed?"},
]
