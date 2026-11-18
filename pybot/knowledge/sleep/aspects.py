"""Sleep aspect x ask table for pybot/modules/sleep_aspects.py: things that help or hurt sleep.

Each row (first match wins, so specific rows come before general ones):

    {"id": "sleep.caffeine",
     "kind": "harm",          # "harm": a yes/no ask is about whether it hurts sleep; "help": helps
     "ask": r"caffein\\w*|coffee",   # regex on the normalized ask clause, whole words
     "not": r"...",           # optional: the row stays silent when this is anywhere in the message
     "general": True,         # optional: names no aspect ("what could be causing it?"), so an aspect
                              # named in the context wins over it
     "tired": True,           # optional: answers when tiredness is the message's only sleep word
     "amount_for": r"...",    # optional: the how-much / how-long / when asks the amount cell answers
     "yes": "...",            # verdict first, the row's main direction ("Could X be the cause?")
     "bad": "...",            # "Is it bad to X?" on a harm row, "Could X be why I can't sleep?" on a
                              # help row (falls back to yes on harm rows, to no on help rows)
     "no": "...",             # the other direction ("Does alcohol help me sleep?" on a harm row)
     "quit": "...",           # "Should I stop X?" (falls back to tip)
     "normal": "...",         # "Is it normal to X?" (falls back to yes)
     "why": "...",            # why, how does X affect sleep
     "amount": "...",         # how long, how much, what time, when (no fallback: a wrong amount loses badly)
     "what": "...",           # what is X; most definitions are the glossary's
     "tip": "...",            # how to, tips, what can I do
     "keyed": [(r"regex on the whole message", "text", ("pos", "tip"))],  # sub-asks, checked first;
                              # the optional tuple limits them to those kinds of ask ("cause" is
                              # both "affect" and "blame"; without one, all but a bare "what is X")
     "follow": "...",         # optional follow-up question after a tip
     "lists": False}          # optional: list asks ("recommend some X") answer low, so the examples
                              # lists, which name things, win where they have a row

Keep each answer under about 300 characters and lead with the direct answer.
"""

# When to stop or start something before bed: what the timing cells of amount asks answer.
WHEN = r"when|what time|how (?:late|early|soon)|how long before|how many (?:hours|minutes) before|cut ?off|stop"

# Every kind of ask: the alarm cells on sleep.morning answer "What's the least annoying alarm tone?" too.
ALARM = ("neg", "pos", "plain", "normal", "affect", "blame", "quit", "why", "tip", "best", "what", "choice")

# Someone else reporting the user's own sleep: "My wife says I stop breathing", "My roommate told me I sleepwalk"
REPORTER = (r"(?:partner|husband|wife|boyfriend|girlfriend|spouse|fianc\w*|roommate|mum|mom|dad|mother|father|sister"
            r"|brother|family|friends?)(?:'s| s)? (?:says|said|tells|told|thinks|noticed|notices|complains|complained"
            r"|mentioned|swears|claims|keeps telling)(?: me)?(?: that)? (?:i|i am|i have|my)")

# Product hunts ("I'm looking for a new pillow, any recommendations?") are the shopping modules' asks.
SHOPPING = r"looking for|shopping for|buy\w*|purchas\w*|brands?|where (?:can|do|should) i (?:get|find)|on sale|price\w*"

# Shift work said anywhere in the message: a schedule or bedtime ask from a shift worker gets shift advice.
ROTATING = (r"rotat\w*|(?:shifts?|schedule|hours|rota) (?:change|changes|changing|keep changing|switch\w*|vary|varies"
            r"|flip\w*)|(?:changing|different|varying|irregular|unpredictable|mixed) (?:shifts?|hours)"
            r"|shifts? every (?:week|few days|month)")
NIGHTS = (r"night shifts?|nights shifts?|work(?:ing)? (?:the )?nights|night work|graveyard shifts?|overnight shifts?"
          r"|on nights|shift work\w*|shift workers?|swing shifts?|12 hour shifts?")
SHIFT_CELLS = [
    (ROTATING,
     "When your shifts keep changing, keep a core block of about 4 hours' sleep at the same clock time every day, "
     "known as anchor sleep, and move the rest of your sleep an hour or two a day before a changeover. Rotating "
     "days to evenings to nights is easiest, and a dark, cool room plus bright light early in each shift help your "
     "body clock follow.", ("tip", "best", "what", "pos", "plain", "normal")),
    (NIGHTS,
     "On night shifts, go to bed soon after you get home, in a dark, cool room with blackout curtains and earplugs, "
     "and keep roughly the same sleep times on days off. Get bright light early in your shift, keep caffeine to its "
     "first half, and wear sunglasses on the way home so morning sun doesn't reset your body clock.",
     ("tip", "best", "what", "pos", "plain", "normal")),
]

# Sleeping pills and alcohol together is a safety ask, whichever of the two the ask clause names.
PILLS = (r"sleeping pills?|sleep(?:ing)? (?:tablets?|medications?|medicines?|meds|pills?|aids?)|ambien|zolpidem"
         r"|zopiclone|eszopiclone|lunesta|temazepam|trazodone|benzodiazepines?|benzos?|sedatives?|benadryl"
         r"|antihistamines?|nyquil|zzzquil|unisom|diphenhydramine|doxylamine|xanax|valium")
BOOZE = (r"alcohol\w*|wine|beers?|whiske?y|vodka|gin|rum|cocktails?|booze|nightcaps?|liquor|(?:a few|a couple of"
         r"|couple|two|three|some) drinks|been drinking|after drinking|while drinking|drunk|tipsy")
MIX = ("It's a risky mix: alcohol and sleep medicines such as zolpidem both depress the brain, so together they can "
       "make you far drowsier than either alone, slow your breathing and cause blackouts or sleepwalking. Skip the "
       "drink on nights you take the pill, and ask a pharmacist about your exact medicine.")

# Sleep complaints, said as the context of a vague ask ("I can't seem to fall asleep lately. Any advice?",
# "My sleep has been terrible. What can I do?") or as the ask itself ("How do I stop tossing and turning?").
# They name no aspect, so the general rows answer them, and only after every specific row has had its turn.
# List asks about sleep problems in general ("What are common sleep problems?") name no sufferer and miss.
COMPLAINT = (
    r"(?:trouble|difficulty|difficulties|problems?|issues?|(?:a )?(?:hard|tough|difficult|rough) time|struggl\w*)"
    r" (?:with )?(?:falling |getting |going |staying )?(?:to )?(?:sleep|sleeping|asleep)"
    r"|(?:can not|could not|unable to|not able to) (?:seem to |really |ever |actually )?(?:fall asleep|get to sleep"
    r"|go to sleep|get (?:any |enough |much |a good )?sleep|sleep)"
    r"|(?:not|never) (?:been )?sleeping (?:well|good|much|enough|properly|great|right|soundly)"
    r"|(?:sleep|sleeping|slept) (?:so |really |very |pretty )?(?:badly|poorly|terribly|horribly|awfully|lightly"
    r"|restlessly|fitfully)"
    r"|sleep (?:has been|have been|is|was|is getting|has gotten|keeps getting) (?:so |really |very |pretty |super )?"
    r"(?:bad|terrible|awful|poor|horrible|rough|worse|off|messed up|a mess|restless|broken|disrupted|light"
    r"|all over the place)"
    r"|(?:poor|bad|terrible|awful|restless|broken|disrupted|interrupted|fitful|lousy) sleep"
    r"|(?:having|have|had|got|get|getting|with|my|of) (?:some |a lot of |lots of |bad |serious |real )?sleep"
    r" (?:problems?|issues?|troubles?|struggles?|difficulties)"
    r"|sleepless\w*|insomnia\w*|toss(?:ing)? and turn(?:ing)?"
    r"|(?:light|restless|poor|bad|terrible|lousy|fitful) sleepers?"
    r"|takes? (?:me )?(?:hours|forever|ages|so long|a long time|too long) to (?:fall asleep|get to sleep)"
)

ASPECTS = [
    # ---- things people take or drink
    {"id": "sleep.melatonin", "kind": "help",
     "amount_for": WHEN + r"|how much|how many|doses?|dosage|mg|milligrams?|strength",
     "ask": r"melatonin",
     "keyed": [(r"kick(?:s|ing)? in|take (?:\w+ ){0,3}(?:to (?:work|start working|take effect)|effect)|start working"
                r"|how (?:long|quickly|fast|soon) (?:\w+ ){0,5}(?:work|kick|effect)",
                "Most people feel it within 30 to 60 minutes, so take it about an hour before your target bedtime. "
                "For shifting your body clock, as with jet lag or a late schedule, it takes a few nights at the same "
                "time to notice the change.", ("amount", "why", "plain", "pos", "tip")),
               (r"(?:not|never|does not|did not|is not|isn't|doesn't|didn't) (?:\w+ ){0,3}(?:work\w*|help\w*|do anything)"
                r"|stopped working|does nothing|did nothing|no effect|useless",
                "Melatonin mostly shifts your body clock rather than knocking you out, so it does little for insomnia "
                "from stress or habits. Try a low dose, 0.5 to 1 mg, 1 to 2 hours before bed at the same time each "
                "night with the lights dimmed; if it still doesn't help after a couple of weeks, a fixed wake-up time "
                "and CBT-I work better."),
               (r"foods?|eat|eating|naturally (?:found|occurring|in)|natural sources?|cherr(?:y|ies)|in (?:any|some) food",
                "A few foods contain small amounts: tart cherries and their juice, pistachios, walnuts, oats, tomatoes, "
                "milk and eggs. The doses are far lower than in a supplement, so they help a little at most; a "
                "regular bedtime and a dark room do more.", ("neg", "pos", "plain", "normal", "what", "best", "tip")),
               (r"prescriptions?|over the counter|otc|without a doctor|legal|illegal|banned|buy (?:it )?(?:in|at)",
                "It depends on the country: in the US and Canada it's sold over the counter as a supplement, while "
                "the UK, much of Europe and Australia sell it only on prescription, apart from some low doses. "
                "Either way, check with a doctor if you take other medicines.",
                ("neg", "pos", "plain", "normal", "what", "best", "tip")),
               # "Will my body stop making its own?", "Is it okay to take every night?"
               (r"every (?:single )?night|each night|nightly|long term|for (?:months|years)|stop (?:making|producing)"
                r"|(?:make|makes|making|produce|produces|producing) (?:its|it s|my|your) own|own melatonin|addict\w*"
                r"|habit forming|dependen\w*|hooked|rely on|relying on",
                "For most adults, yes: taking it nightly for weeks or a few months is considered safe, it isn't "
                "habit-forming, and it doesn't stop your body making its own melatonin. Long-term use hasn't been "
                "studied much, so stick to the lowest dose that works, 0.5 to 3 mg, and check with a doctor if you "
                "still need it after a few months.", ("neg", "pos", "plain", "cause", "normal", "why", "tip", "quit")),
               (r"nightmares?|(?:vivid|weird|weirdest|strange|stranger|strangest|crazy|crazier|craziest|wild|wilder|wildest"
                r"|intense|bizarre|odd|bad|scary|realistic|more) dreams?|dreams? (?:are|have been|got|get|getting|seem)"
                r" (?:so |really |super |very |more |a lot more |much more )?(?:vivid|weird|strange|crazy|wild|intense"
                r"|bizarre|odd|scary|realistic)",
                "Yes, vivid or strange dreams are one of its most common side effects, probably because it can "
                "lengthen REM sleep, when most dreaming happens. A lower dose, 0.5 to 1 mg, or taking it a little "
                "earlier in the evening usually tones them down.", ("neg", "pos", "plain", "cause", "normal", "why")),
               (r"groggy|grogg\w*|hangover|hung ?over|drowsy (?:the next|in the morning|all day)|(?:sleepy|tired|foggy)"
                r" (?:the next|in the morning|all day)",
                "It can be: grogginess the next morning usually means the dose was too high or taken too late, so some "
                "is still working when you wake. Drop to 0.5 to 1 mg and take it 1 to 2 hours before bed, and it "
                "usually clears.", ("neg", "pos", "plain", "cause", "normal", "why", "tip")),
               (r"safe|side effects?|addict\w*|habit forming|dependen\w*|every night|each night|nightly|long term"
                r"|too much|overdose|bad|harm\w*|dangerous|risks?|ok|okay|fine|alright|all right|groggy|grogg\w*"
                r"|hangover|next (?:day|morning)|headaches?|nightmares?|vivid dreams?|dizz\w*",
                "For most adults it's safe short term: melatonin isn't habit-forming, and side effects are usually "
                "mild, like grogginess, headaches or vivid dreams. Stick to 0.5 to 3 mg, and check with a doctor "
                "before taking it for months, while pregnant or alongside other medicines.",
                ("neg", "pos", "plain", "cause", "normal", "why", "tip")),
               (r"jet ?lag\w*|time ?zones?|flights?|flying|fly|travel\w*|trips?|abroad|overseas",
                "Time it to your destination: once you arrive, take 0.5 to 3 mg half an hour to an hour before the "
                "local bedtime for the first few nights. Flying east, starting a couple of days before you leave at "
                "the new bedtime helps, and getting morning daylight after you land speeds up the reset.",
                ("amount", "tip", "best")),
               # "When should I take it?", "How long before bed?": a timing ask, not a dose ask
               (r"how (?:long|early|soon) before|(?:what time|when) (?:\w+ ){0,4}(?:take|taking)|(?:best|right|ideal)"
                r" time (?:\w+ ){0,3}(?:take|taking)|(?:morning|night|bedtime) or (?:at )?(?:night|bedtime|morning)",
                "Take it 30 to 60 minutes before you want to be asleep, at the same time each night, with the lights "
                "dimmed. After a long flight, line it up with the local bedtime at your destination for the first "
                "few nights; a small dose, 0.5 to 3 mg, works as well as a big one.", ("amount", "tip", "best")),
               (r"jet ?lag\w*|time ?zones?|flights?|flying|fly|travel\w*|trips?|abroad|overseas",
                "Yes, jet lag is where melatonin works best: take 0.5 to 3 mg half an hour to an hour before the "
                "local bedtime for the first few nights after you arrive, and get morning daylight there to help "
                "your body clock catch up.", ("pos", "plain", "normal", "affect"))],
     "yes": "It can, mainly when your body clock is off, as with jet lag, night shifts or a late sleep schedule: "
            "take 0.5 to 3 mg about an hour before bed. It does less for everyday insomnia, where a fixed wake-up "
            "time and a screen-free wind-down help more.",
     "why": "Melatonin is the hormone your brain releases as it gets dark, telling your body clock that night has come. "
            "A supplement sends that signal earlier, which is why it helps most with jet lag or a late body clock and "
            "only a little with everyday insomnia.",
     "amount": "Less than most people think: 0.5 to 3 mg is enough for most adults, taken 30 to 60 minutes before "
               "bed. Bigger doses don't work better and are more likely to leave you groggy the next morning.",
     "tip": "Take a small dose, 0.5 to 3 mg, about an hour before your target bedtime, with the lights dimmed and "
            "screens off. It works best for resetting your body clock after jet lag or a late schedule, and is "
            "meant for short-term use."},

    {"id": "sleep.pills", "kind": "harm",
     "ask": r"sleeping pills?|sleep(?:ing)? (?:tablets?|medications?|meds|pills?|aids?)|ambien|zolpidem|benadryl"
            r"|antihistamines?|nyquil|zzzquil|unisom|diphenhydramine|doxylamine",
     "keyed": [(BOOZE, MIX)],
     "yes": "They're fine for a night or two, but not as a long-term fix: over-the-counter antihistamine pills "
            "often leave you groggy the next day, and prescription ones can become habit-forming. For ongoing "
            "insomnia, CBT-I, a short course of sleep therapy, works better and lasts longer.",
     "no": "For an occasional bad night they're okay, but not as a regular fix: antihistamine sleep aids often "
           "leave you groggy, and prescription pills can become habit-forming. If you need them most nights, ask "
           "a doctor about CBT-I, which treats insomnia without pills."},

    {"id": "sleep.caffeine", "kind": "harm",
     "amount_for": WHEN + r"|last (?:cup|coffee)",
     "ask": r"caffein\w*|coffee|coffees|espresso|lattes?|cappuccinos?|energy drinks?|colas?|sodas?|soft drinks?|decaf"
            r"|green tea|black tea|iced tea|matcha|pre workout",
     "keyed": [(r"(?:coffee|caffeine|espresso) naps?|nappuccinos?|(?:coffee|caffeine|espresso|cup) (?:\w+ ){0,3}(?:before|"
                r"then|and then) (?:\w+ ){0,2}naps?|naps? (?:\w+ ){0,3}after (?:\w+ ){0,2}(?:coffee|espresso)",
                "A coffee nap works for a lot of people: drink a coffee, then nap straight away for 15 to 20 minutes. "
                "Caffeine takes about 20 minutes to kick in, so it lands just as you wake and you get up sharper than "
                "with either alone. Do it before about 2 p.m. so it doesn't touch your night sleep."),
               (r"(?:as soon as|right after|straight after|right when|the (?:minute|moment|second)) (?:i |you )?"
                r"(?:wake|get up|getting up|waking)"
                r"|(?:on|upon) waking|first thing in the morning|before breakfast|morning (?:coffee|cup)"
                r"|(?:wait|delay\w*) (?:\w+ ){0,4}(?:after (?:i |you )?(?:wake|waking)|before (?:my |your |the )?(?:first )?"
                r"(?:coffee|cup))",
                "A morning coffee won't hurt your sleep, since it's cleared long before bedtime. Some people feel "
                "steadier if they wait until they've had water and some daylight, about an hour after waking, but the "
                "evidence for waiting is thin, so go with what suits you and keep the last cup before about 2 p.m.",
                ("pos", "plain", "neg", "normal", "cause", "tip", "best", "amount", "choice"))],
     "yes": "Quite possibly: caffeine blocks the chemical that makes you feel sleepy, and about half of it is still "
            "in your body 5 to 6 hours after a cup, so an afternoon coffee can delay sleep and make it lighter. "
            "Try stopping by noon or 2 p.m. for a week and see if it helps.",
     "bad": "Late in the day, yes: about half the caffeine from a cup is still in your body 5 to 6 hours later, so "
            "coffee after about 2 p.m. can delay sleep and make it lighter even if you do drop off. A morning cup "
            "is fine.",
     "no": "Not too late in the day: about half the caffeine from a cup is still in your body 5 to 6 hours later, "
           "so a morning coffee is fine but one after about 2 p.m. can delay sleep and make it lighter. Decaf or "
           "herbal tea is a safer afternoon drink.",
     "why": "Caffeine blocks adenosine, the chemical that builds up during the day and makes you sleepy, and your "
            "body takes 5 to 6 hours to clear half of it. So an afternoon coffee can delay sleep, cut your deep "
            "sleep and make you wake more often.",
     "quit": "Probably, if you drink it after lunch: about half the caffeine from a cup is still in your body 5 to 6 "
             "hours later. You don't need to give it up; have your last cup by early afternoon and switch to decaf or "
             "herbal tea after that.",
     "amount": "Stop caffeine at least 8 hours before bed, so by about 2 p.m. if you go to bed at 10 or 11. Tea, "
               "cola, energy drinks and dark chocolate count too.",
     "tip": "Have your last coffee by early afternoon, about 8 hours before bed, and switch to decaf or herbal tea "
            "after that. Tea, cola, energy drinks and dark chocolate carry caffeine too, and cutting back slowly "
            "avoids withdrawal headaches.",
     "follow": "When do you usually have your last coffee?"},

    {"id": "sleep.alcohol", "kind": "harm",
     "amount_for": WHEN + r"|how much|how many (?:drinks|glasses)",
     "ask": r"alcohol\w*|wine|beers?|nightcaps?|whiske?y|vodka|cocktails?|booze|hangovers?|(?:a|my|few|couple of)"
            r" drinks|drink(?:ing)? (?:at night|in the evening|before bed)",
     "not": r"water|fluids|teas?|milk|juice|coffee|caffeine",
     "keyed": [(PILLS, MIX)],
     "yes": "It could be: alcohol helps you nod off, but as your body breaks it down a few hours later it breaks up "
            "your sleep, cuts REM sleep and makes you wake more, often around 3 a.m. Try finishing drinks at least "
            "3 hours before bed, or skip them for a week and compare.",
     "bad": "For sleep, yes: alcohol makes you drowsy at first, but a few hours later it breaks up your sleep, cuts "
            "REM sleep and causes early waking, so you wake less rested. If you drink, keep it to one or two and "
            "finish at least 3 hours before bed.",
     "no": "Not really: alcohol makes you drowsy at first, but a few hours later it breaks up your sleep, cuts REM "
           "sleep and causes early waking, so you wake less rested. If you drink, finish at least 3 hours before "
           "bed.",
     "why": "Alcohol is a sedative, so it helps you fall asleep, but as your body processes it, it disrupts the "
            "second half of the night: less REM sleep, more waking, more bathroom trips and heavier snoring.",
     "quit": "It may well help: alcohol breaks up the second half of the night, so many people sleep more deeply "
             "within days of cutting back. At least finish drinks 3 to 4 hours before bed, and try a dry week to see "
             "the difference.",
     "amount": "Finish your last drink at least 3 to 4 hours before bed, and keep it to one or two. Alternating with "
               "water helps, and a week without alcohol is a quick test of how much it's costing your sleep.",
     "tip": "Finish your last drink at least 3 to 4 hours before bed, keep it to one or two, and alternate with "
            "water. A week without alcohol is a quick test of how much it's costing your sleep."},

    {"id": "sleep.bathroom", "kind": "harm",
     "ask": r"pee|peeing|bathroom|toilet|urinat\w*|bladder|drink(?:ing)? (?:a lot of )?(?:water|fluids)"
            r"|water (?:before|at) (?:bed|night)|how much water|(?:stop|stopping) drinking",
     "amount_for": r"how much|when|what time|how long before|how many hours before|stop",
     "yes": "Very likely, if you're up to pee: drinking a lot in the evening, alcohol and caffeine all fill your "
            "bladder at night, and it gets more common with age. Drink most of your fluids earlier in the day, "
            "cut back in the 2 hours before bed and go just before lights out.",
     "no": "A few sips are fine: just drink most of your water earlier in the day and cut back in the last 2 hours "
           "before bed so you're not up to pee. Staying hydrated during the day matters more than a big glass at "
           "bedtime.",
     "amount": "Drink most of your water earlier in the day and cut back in the last 2 hours before bed; a few sips "
               "if you're thirsty is fine. If you're up more than once a night to pee, stop fluids about 3 hours "
               "before bed.",
     "tip": "Drink most of your fluids earlier in the day, cut back in the 2 hours before bed, go just before "
            "lights out, and go easy on evening alcohol and caffeine, which make you produce more urine. If it's "
            "two or more times a night, mention it to a doctor."},

    {"id": "sleep.natural_remedies", "kind": "help",
     "lists": False,
     "ask": r"chamomile|valerian|herbal teas?|(?:warm |hot |glass of )?milk|tart cherr\w*|cherry juice|magnesium"
            r"|lavender|essential oils?"
            r"|cbd|ashwagandha|passionflower|teas? (?:before|at|for) (?:bed|bedtime|night|sleep)"
            r"|(?:drink|drinks|beverages?)(?: \w+){0,3} (?:before|at|for) (?:bed|bedtime|night|sleep|sleeping)"
            r"|bedtime drinks?"
            r"|what (?:should|can|could) i drink|natural (?:remed\w*|sleep aids?|supplements?|ways|cures?)"
            r"|supplements?|home remed\w*",
     "keyed": [(r"cbd|cannabidiol|cannabis|marijuana|weed|thc|edibles?|gumm(?:y|ies) (?:with|containing) cbd",
                "The evidence is thin: a few small studies suggest CBD can ease anxiety and help some people sleep, "
                "but doses vary a lot, products are loosely regulated and it can interact with other medicines. THC "
                "makes you drowsy but cuts REM sleep, so it's no long-term fix; check with a doctor first."),
               (r"lavender|essential oils?",
                "Lavender has some evidence behind it: a few drops on your pillow or in a diffuser seems to help "
                "people relax and sleep a little better. It's gentle and cheap, so it's worth trying alongside a "
                "regular bedtime and a dark, cool room.", ("pos", "plain", "cause", "tip", "why", "best")),
               (r"magnesium",
                "It may help a little, especially if you're low on it: magnesium glycinate, 200 to 400 mg in the "
                "evening, is the form most often used for sleep and is gentle on the stomach. Check with a doctor "
                "if you take other medicines or have kidney problems.", ("pos", "plain", "cause", "tip", "amount"))],
     "yes": "It can help a little: chamomile tea, warm milk and tart cherry juice are calming, caffeine-free "
            "bedtime drinks, and the ritual of a warm drink helps you wind down. Keep it to a small cup about an "
            "hour before bed so you're not up in the night for the bathroom.",
     "tip": "Good bedtime drinks are chamomile or valerian tea, warm milk, tart cherry juice and plain water, about "
            "an hour before bed. Magnesium in the evening and a little lavender oil on your pillow help some "
            "people too. Skip caffeine after early afternoon and go easy on alcohol."},

    {"id": "sleep.nicotine", "kind": "harm",
     "ask": r"smok\w*|nicotine|vap(?:e|es|ing)|cigarettes?|cigars?",
     "yes": "It could be: nicotine is a stimulant, so smoking or vaping in the evening makes it harder to fall "
            "asleep, and cravings can wake you in the night. Smokers also get less deep sleep. Avoid nicotine for "
            "a few hours before bed, and quitting usually improves sleep within weeks.",
     "tip": "Keep nicotine out of the last few hours before bed, since it's a stimulant that delays sleep and can "
            "wake you with cravings. If you're quitting, sleep may be rough for a week or two, so lean on a "
            "steady bedtime and skip caffeine late in the day."},

    {"id": "sleep.wired", "kind": "harm",
     "ask": r"tired but wired|wired (?:but|and) tired|(?:exhausted|tired|sleepy|knackered|drained|wiped out|worn out)"
            r"\b(?: \w+){0,8} (?:but|yet|then) (?:\w+ ){0,12}(?:wide awake|wired|alert|buzzing|can not (?:fall asleep"
            r"|sleep|switch off|drift off))",
     "yes": "Often, yes: being worn out doesn't switch off stress hormones like cortisol, so a busy mind, late screens, "
            "caffeine after lunch or a late workout can keep your brain alert even when your body is spent.",
     "normal": "Very common, and it has a name, 'tired but wired': a body that's spent and a brain that's still on, "
               "usually from stress, late screens or caffeine after lunch. A wind-down hour with dim lights helps.",
     "why": "That's 'tired but wired': being worn out doesn't switch off stress hormones like cortisol, so a busy mind, "
            "late screens or caffeine after lunch keep your brain alert while your body is spent. Lying awake in bed "
            "a lot also teaches your brain that bed is for thinking.",
     "tip": "Give yourself a wind-down hour with dim lights and no screens, jot down what's on your mind, and keep "
            "caffeine before about 2 p.m. Lying there wide awake for ages makes it worse, so after a while move to "
            "another room with a dull book and soft light, and head back once your eyes get heavy."},

    {"id": "sleep.food", "kind": "harm",
     "amount_for": WHEN + r"|how long (?:should i |do i |to )?wait",
     "ask": r"eat|eating|ate|foods?|meals?|dinner|supper|snacks?|snacking|sugar|sugary|sweets|spicy|diet|hungry"
            r"|hunger|chocolate|heartburn|acid reflux|reflux|indigestion|carbs?|protein|bananas?|kiwis?",
     "keyed": [(r"sugar|sugary|sweets|desserts?|candy|chocolate",
                "It can: sugary snacks late in the evening spike and then drop your blood sugar, which can make sleep "
                "lighter and more restless, and chocolate adds caffeine. A small snack with some protein or fiber, "
                "like yogurt or a banana, is a better bedtime choice.", ("cause", "neg", "plain", "why", "pos")),
               (r"heartburn|acid reflux|reflux|indigestion|gerd",
                "Reflux is worse lying flat, so finish dinner 3 hours before bed, keep it light and skip spicy, "
                "fatty or acidic foods, coffee and alcohol in the evening. Raising the head of your bed by 15 to "
                "20 cm or sleeping on your left side also helps keep acid down."),
               (r"(?:what|which|good|best|any|some) (?:\w+ )?(?:foods?|snacks?|things to eat)"
                r"|(?:foods?|snacks?) (?:that|to|which) (?:help|make|promote|improve)|what (?:should|can|could) i eat",
                "Foods that can help include tart cherries, kiwis, bananas, oats, almonds and walnuts, yogurt or "
                "warm milk, and fatty fish like salmon. Keep evening snacks small and finish big meals 2 to 3 "
                "hours before bed.", ("tip", "best", "pos", "plain"))],
     "yes": "It can: a big, rich or spicy meal within 2 to 3 hours of bed keeps your digestion busy and can cause "
            "heartburn, while going to bed hungry can wake you too. Finish dinner 2 to 3 hours before bed, and if "
            "you need a snack, keep it small, like a banana, yogurt or a few nuts.",
     "bad": "A big meal is: eating a large, rich or spicy meal within 2 to 3 hours of bed can cause heartburn and "
            "lighter, more restless sleep. A small snack is fine, though, like a banana, yogurt, oatmeal or a few "
            "almonds.",
     "no": "A light snack is fine and can even help if you're hungry: try a banana, yogurt, oatmeal, a few almonds "
           "or whole-grain toast. Save big, spicy, fatty or sugary meals for at least 2 to 3 hours before bed.",
     "amount": "Finish your last big meal 2 to 3 hours before bed so your digestion has settled. A small snack "
               "closer to bedtime, like a banana or some yogurt, is fine if you're hungry.",
     "tip": "Eat dinner 2 to 3 hours before bed, keep it moderate rather than heavy, spicy or very sugary, and have "
            "a small snack like a banana, yogurt or a few almonds if you're hungry later. Foods like tart cherries, "
            "kiwis and oats may help a little too."},

    # ---- screens, reading and sound
    {"id": "sleep.screens", "kind": "harm",
     "amount_for": WHEN + r"|how much screen time",
     "ask": r"phones?|phone's|smartphones?|screens?|screen time|tv|tvs|television|tablets?|ipads?|laptops?"
            r"|computers?|social media|scrolling|scroll|blue light|netflix|youtube|tiktok|instagram|video games?"
            r"|gaming|devices?|electronics",
     "keyed": [(r"blue light (?:glasses|lenses|blocking|blockers?)|blue blocking|blue blockers?|amber (?:glasses|lenses)"
                r"|orange (?:glasses|lenses)|computer glasses",
                "They may help a little, but the evidence is mixed: amber or orange lenses that block most blue light "
                "seem to work better than clear 'blue light' glasses. Dimming screens and room lights and putting the "
                "phone away for the last hour before bed does more for most people."),
               (r"(?:with|leave|leaving|keep|keeping|have|having) (?:the |my )?(?:tv|television) on"
                r"|(?:tv|television) (?:is )?on (?:at night|all night|while)|fall(?:ing)? asleep (?:to|with|in front"
                r" of) (?:the )?(?:tv|television)",
                "It's not ideal: the light and changing sounds from a TV can pull you out of deep sleep even if you "
                "don't fully wake. If you like the background noise, set a sleep timer, or switch to a fan, white "
                "noise or a podcast with the screen off.")],
     "yes": "Very likely: screens keep your brain engaged, and their light delays melatonin, the hormone that makes "
            "you sleepy, so you fall asleep later and sleep more lightly. Put the phone away 30 to 60 minutes "
            "before bed and charge it outside the bedroom.",
     "bad": "For sleep, yes: screens keep your brain engaged and their light delays melatonin, the hormone that "
            "makes you sleepy, so you fall asleep later and sleep more lightly. Put them away 30 to 60 minutes "
            "before bed and charge your phone outside the bedroom.",
     "no": "Not right before bed: screens keep your brain alert and their light delays melatonin, so you tend to "
           "fall asleep later and sleep more lightly. If you do use them, turn on night mode, dim the brightness "
           "and stop 30 to 60 minutes before bed.",
     "why": "Screens affect sleep two ways: their bright, bluish light tells your brain it's still daytime and "
            "delays melatonin, and scrolling, messages or shows keep your mind busy when it should be winding "
            "down.",
     "quit": "It usually helps: putting screens away 30 to 60 minutes before bed lets melatonin rise and your mind "
             "settle, so most people fall asleep faster within a week or two. Charging your phone outside the bedroom "
             "makes it stick.",
     "amount": "Stop screens 30 to 60 minutes before bed. That gives your brain time to wind down and melatonin "
               "time to rise, and charging your phone outside the bedroom makes the habit stick.",
     "tip": "Set a screens-off time 30 to 60 minutes before bed, charge your phone outside the bedroom and use a "
            "real alarm clock. Fill the gap with a book, a podcast or a bath, and turn on night mode if you must "
            "use a screen.",
     "follow": "What do you usually do in the hour before bed?"},

    {"id": "sleep.clutter", "kind": "harm",
     "ask": r"clutter\w*|declutter\w*|messy|untidy|(?:a|the|such a|in a|total|complete) mess(?! with| up| around)"
            r"|(?:piled|covered|cluttered|full|stacked) (?:up )?with (?:\w+ ){0,3}(?:clothes|laundry|books|stuff|junk"
            r"|things|chargers|cables|papers)|nightstands?|night stands?|bedside tables?",
     "yes": "It might: a cluttered bedroom keeps part of your mind on chores just when you want to switch off, and a "
            "tangle of chargers adds glowing lights and buzzes. Clear the nightstand down to what you actually use "
            "at night, find the rest another home, and charge your phone outside the bedroom.",
     "why": "Clutter is a quiet stressor: it reminds your brain of unfinished jobs just when you want to relax, and "
            "gadgets in the pile add light and notifications. A clear, calm room makes it easier to switch off.",
     "tip": "Clear the nightstand down to the few things you reach for at night and put everything else in a drawer "
            "or another room. Charge phones away from the bed, and a quick two-minute tidy before lights out makes "
            "the room feel calmer."},

    {"id": "sleep.reading", "kind": "help",
     "ask": r"read|reading|books?|novels?|kindle|e ?readers?",
     "not": r"read (?:that|somewhere|online|an article|a study|about|up on)|i have read|reading (?:that|about)"
            r"|(?:good|any|what|which|some) (?:\w+ )?(?:books?|novels?)|recommend\w*|suggest\w*",
     "keyed": [(r"kindle|e ?readers?|e ?books?",
                "A basic e-ink reader is fine, especially with the light turned low and warm: it gives off far less "
                "light than a phone or tablet and has no notifications. Tablets and phones are brighter and easier "
                "to get pulled into, so they're the ones to avoid.")],
     "yes": "Yes, reading a paper book in warm, dim light is one of the best ways to wind down: it takes your mind "
            "off the day without a screen's bright light. Pick something calm rather than a page-turner, and stop "
            "when your eyes get heavy.",
     "no": "No, reading is one of the best ways to wind down, as long as it's a paper book or a dim e-ink reader "
           "in soft light. Pick something calm rather than a page-turner, and put it down when your eyes get "
           "heavy.",
     "tip": "Read a paper book or a dim e-ink reader for 15 to 30 minutes in warm, low light, and pick something "
            "calm rather than a thriller. If you can, read in a chair first and get into bed when you feel "
            "sleepy."},

    {"id": "sleep.sound_aids", "kind": "help",
     "ask": r"white noise|pink noise|brown noise|(?:sound|noise) machines?|music|songs?|podcasts?|audiobooks?|asmr"
            r"|rain sounds|nature sounds|sleep sounds|sleep stories|fan on|with a fan|headphones|earbuds"
            r"|(?:a |the |my )?fans? (?:running|blowing|on all night)|(?:keep|leave|run|running|use|using|sleep with)"
            r" (?:a |the |my )?fans?",
     "not": SHOPPING,
     # "Is it bad to sleep with a fan on?" and "Could my fan be why I wake up?" want the no
     "keyed": [(r"snor\w*",
                "It helps a lot of people: a steady hum, especially low brown noise, covers the rise and fall of "
                "snoring so it jolts you awake less often. Soft foam earplugs on top work for the loudest snorers, "
                "and snoring that's loud every night is worth a doctor's check for sleep apnea.",
                ("pos", "plain", "normal", "affect", "tip", "best", "choice")),
               (r"fan on|with a fan|fans?",
                "No, for most people it's fine and often helps: a fan keeps the room cool and its steady hum masks "
                "other noises. Point it away from your face if it dries your eyes or nose, and dust the blades so it "
                "doesn't blow dust around.", ("neg", "blame")),
               (r"fan on|with a fan|fans?",
                "Yes, for most people: a fan keeps the room cool and its steady hum masks other noises, and both help "
                "sleep. Point it away from your face if it dries your eyes or nose, and keep it clean so it doesn't "
                "blow dust around.", ("pos", "plain", "affect", "normal")),
               (r"music|songs?|playlists?|podcasts?|audiobooks?|sleep stories",
                "Yes, calm music or a quiet podcast can help you drift off: slow, lyric-free tracks around 60 beats "
                "per minute lower your heart rate and quiet a busy mind. Keep the volume low and set a timer for 30 "
                "to 45 minutes so it doesn't disturb your sleep later.", ("pos", "plain", "cause"))],
     "yes": "Yes, for many people: steady white, pink or brown noise masks sudden sounds like traffic or a snoring "
            "partner, so you wake less. Calm music or a podcast at low volume works too; use a timer if you'd "
            "rather not have it on all night.",
     "no": "No, low, steady sound is fine for most people and can help mask other noises. Keep the volume low and "
           "use a sleep timer so lyrics or changing tracks don't pull you out of deep sleep later in the night.",
     "lists": False,
     "tip": "Slow, lyric-free music works best: Marconi Union's Weightless, Debussy's Clair de Lune, Brian Eno's "
            "ambient albums or a lo-fi playlist, or rain sounds and white or brown noise. Set a timer for 30 to 45 "
            "minutes and keep the volume low."},

    # ---- the bedroom
    {"id": "sleep.noise", "kind": "harm",
     "not": r"snor\w*",
     "ask": r"nois\w*|loud|neighbou?rs?|neighbou?r's|traffic|(?:street|outside|background|loud) sounds?|earplugs?"
            r"|ear plugs?|barking|sirens?",
     "keyed": [(r"earplugs?|ear plugs?",
                "Yes, soft foam earplugs are one of the cheapest fixes for a noisy room: they cut noise by roughly 30 "
                "decibels, enough to soften traffic and snoring. Roll them thin, push them in fully, and replace them "
                "every couple of weeks.", ("pos", "plain", "cause", "tip", "normal"))],
     "yes": "It could be: noise can pull you out of deep sleep even when you don't fully wake up, so you feel less "
            "rested. Foam earplugs, a white-noise machine or a fan to cover sudden sounds, and heavy curtains or a "
            "rug to soften them all help.",
     "tip": "Try soft foam earplugs and a white-noise machine or fan to mask sudden sounds, and hang heavy curtains, "
            "add a rug or move the bed away from the noisy wall. If it's the neighbors, a friendly word about quiet "
            "hours often works better than you'd expect.",
     "follow": "Is it traffic, neighbors or someone in the house?"},

    {"id": "sleep.light", "kind": "harm",
     "not": r"sunrise (?:alarms?|clocks?|lamps?|lights?)|(?:wake ?up|alarm) (?:lights?|lamps?)|dawn simulat\w*"
            r"|light alarms?|daylight saving\w*|clocks? (?:go|went|change\w*|going)|time change",
     # light alarms are sleep.morning's, the clock change sleep.seasons's
     "ask": r"(?:light ?)?bulbs?|kelvin|colou?r temperature|(?:warm|warmer|cool|cooler|cold|daylight|white|red|amber"
            r"|orange|yellow) (?:white )?(?:light|lights|lighting|bulbs?|leds?)(?! therap\w*)"
            r"|(?:lights?|lighting|lamps?) (?:on|off)|night ?lights?|street ?lights?|blackout|curtains?|blinds"
            r"|eye ?masks?|sleep(?:ing)? masks?|too bright|bright (?:room|light|lights)|(?:dark|darker|darkness)"
            r"|light in (?:my|the) (?:room|bedroom)|morning (?:light|sun)|sunrise|sunlight|daylight|light exposure"
            r"|(?:still )?(?:light|bright) (?:out|outside)|so bright|(?:light|bright) (?:evenings|nights)",
     "keyed": [(r"(?:light ?)?bulbs?|kelvin|colou?r temperature|(?:warm|warmer|cool|cooler|cold|daylight|white|red|amber"
                r"|orange|yellow) (?:white )?(?:light|lights|lighting|bulbs?|leds?)(?! therap\w*)",
                "Pick a warm white bulb of 2700K or lower, or an amber one, at low brightness, and aim the lamp at the "
                "page rather than your eyes. Bright, bluish light in the evening holds back melatonin and keeps your "
                "brain alert, while warm, dim light lets you wind down."),
               (r"(?:sleep|sleeping|leave|leaving|keep|keeping|with) (?:the |a )?(?:lights?|lamp) on|lights? on",
                "It's better to sleep in the dark: even dim light can delay melatonin and keep your sleep lighter. "
                "If you need some light, use a dim, warm night light low down, away from your eyes, rather than "
                "a lamp or the ceiling light."),
               (r"(?:eye|sleep|sleeping) masks?|blackout (?:curtains?|blinds|shades)",
                "Yes, for many people: an eye mask or blackout curtains block streetlights and early sun, so "
                "melatonin keeps flowing and you wake less, especially in summer or a bright city. Pick a soft, "
                "contoured mask that doesn't press on your eyes.", ("pos", "plain", "tip", "best", "normal", "affect"))],
     "yes": "It can: even dim light at night can delay melatonin and make sleep lighter, and early morning sun can "
            "wake you too soon. Blackout curtains or an eye mask, covering standby lights, and a dim, warm bulb if "
            "you need a night light make a real difference.",
     "why": "Light is your body clock's main signal: bright light in the evening delays melatonin, the hormone that "
            "makes you sleepy, while bright light in the morning sets your clock so you feel sleepy earlier at "
            "night. That's why dark nights and bright mornings help most.",
     "tip": "Make the room as dark as you can: blackout curtains or an eye mask, tape over standby lights, and a "
            "dim, warm night light only if you need one. Then get bright daylight soon after waking, which sets "
            "your body clock so you feel sleepy earlier at night."},

    {"id": "sleep.temperature", "kind": "harm",
     "amount_for": r"temperature|degrees|how (?:cold|warm|hot|cool)|thermostat",
     "ask": r"(?:too|so|really|very|it is|it gets|getting) (?:hot|warm)|hot (?:room|bedroom|nights?|weather|summer"
            r"|days?|flat|apartment|house)|warm (?:room|bedroom|nights?|weather|house)|(?:the|summer) heat|heat ?waves?"
            r"|how (?:cold|cool|warm|hot) (?:should|does|do|is|can) (?:a |the |my |your )?(?:bed)?rooms?"
            r"|windows? (?:open|closed|cracked)|open (?:the |a |my )?windows?|fresh air|ventilat\w*|stuffy (?:bed)?room"
            r"|overheat\w*|temperatures?|too cold|cold (?:room|bedroom|feet|hands|house|nights?|weather)|freezing"
            r"|chilly|sweat\w*|summer|humid\w*|air ?con\w*|ac|thermostat|degrees|stuffy room|socks?",
     "keyed": [(r"windows?|fresh air|ventilat\w*|stuffy",
                "It can help: an open window keeps the room cooler and lets stale air out, and studies link fresher "
                "bedroom air with deeper sleep. If street noise, light or pollen comes in with it, use earplugs, or a "
                "fan and an air purifier instead.", ALARM),
               (r"socks?",
                "Socks in bed are fine and can even help: warm feet let your body shed heat, which is a cue for "
                "sleep, so many people fall asleep a little faster in them. Pick loose cotton or wool ones, and "
                "kick them off if you get too warm in the night."),
               (r"too cold|cold (?:room|bedroom|feet|hands|house|nights?|weather)|freezing|chilly|winter",
                "Warm the bed rather than the room: flannel sheets, a heavier duvet, socks for cold feet and a warm "
                "shower before bed all help. The room itself can stay around 16 to 19 C (60 to 67 F), since a hot "
                "room disturbs sleep too.", ("tip", "pos", "plain", "cause", "neg")),
               (r"sweat\w*",
                "Night sweats are usually a warm room or heavy bedding: aim for 16 to 19 C (60 to 67 F), use "
                "breathable cotton or linen and skip alcohol and spicy food late. If they soak your sheets often "
                "for no clear reason, or come with fever or weight loss, see a doctor.")],
     "yes": "Quite likely: your body needs to cool down slightly to fall and stay asleep, so a warm room, above "
            "about 22 C (72 F), makes sleep lighter and more broken. Aim for 16 to 19 C (60 to 67 F), with "
            "breathable cotton or linen bedding and a fan if it's hot.",
     "amount": "Around 16 to 19 C (60 to 67 F) suits most people: your body temperature drops as you fall asleep, "
               "and a cool room helps it along. Use lighter or heavier bedding rather than turning the heat up.",
     "what": "Around 16 to 19 C (60 to 67 F) suits most people: your body temperature drops as you fall asleep, and "
             "a cool room helps it along. Use lighter or heavier bedding rather than turning the heat up.",
     "tip": "Keep blinds closed during the day, run a fan or the AC before bed, and use light cotton or linen "
            "sheets. A lukewarm shower before bed and a cool, damp cloth or chilled pillowcase help on hot nights; "
            "aim for a room around 16 to 19 C (60 to 67 F)."},

    {"id": "sleep.bath", "kind": "help",
     "amount_for": WHEN + r"|how long|how hot|how warm",
     "ask": r"baths?|showers?|hot tub|sauna|bathing",
     "yes": "Yes, a warm bath or shower 1 to 2 hours before bed helps: it warms you up, and the drop in body "
            "temperature afterwards tells your body it's time to sleep. Studies find it helps people fall asleep "
            "about 10 minutes faster.",
     "amount": "About 1 to 2 hours before bed works best, for 10 to 20 minutes in warm, not scalding, water. The "
               "cool-down afterwards is what makes you sleepy.",
     "tip": "Take a warm bath or shower 1 to 2 hours before bed, for 10 to 20 minutes, with the lights low. The "
            "drop in body temperature afterwards is what makes you sleepy, so don't jump straight into bed hot."},

    {"id": "sleep.weighted_blanket", "kind": "help",
     "ask": r"weighted blankets?",
     "not": SHOPPING,
     "yes": "They help some people, especially with anxiety or restlessness: the steady pressure feels calming, a "
            "bit like a hug. Pick one about 10% of your body weight, and skip it for young children or if you have "
            "breathing or circulation problems.",
     "tip": "Pick a weighted blanket about 10% of your body weight, in a breathable cotton or bamboo cover if you "
            "run hot. Give it a week or two to get used to, and skip it if you have breathing or circulation "
            "problems."},

    {"id": "sleep.bedroom", "kind": "harm",
     "ask": r"bedrooms?|(?<!across )(?<!of )(?:my|the|your) room|sleep(?:ing)? (?:environment|space|area|setup|set up)"
            r"|environment|surroundings",
     "keyed": [(r"(?:house|indoor|potted|snake|spider)? ?plants?|succulents?|aloe vera|peace lil(?:y|ies)",
                "Plants are fine in the bedroom: they give off a tiny bit of carbon dioxide at night, far too little to "
                "matter, and a bit of greenery makes the room feel calmer. Skip strongly scented flowers if you have "
                "allergies, and don't overwater, since damp soil can grow mold.",
                ("plain", "pos", "neg", "normal", "affect", "cause", "why", "tip")),
               (r"(?:bright|red|orange|yellow|neon|hot pink|lime|purple) (?:\w+ )?(?:bedroom|room|walls?|paint|colou?rs?)"
                r"|paint\w* (?:\w+ ){0,3}(?:red|orange|yellow|neon|bright)",
                "It might a little: bright, saturated shades like red and orange are energizing, so a whole room in "
                "them can feel less restful than calm colors such as soft blue, sage green, grey or warm neutrals. A "
                "deeper, muted version, or red bedding and accents, keeps the color without the buzz.",
                ("plain", "pos", "neg", "cause", "normal", "why")),
               (r"(?:dark|navy|black|charcoal|moody|deep) (?:\w+ )?(?:bedroom|room|walls?|paint|colou?rs?)"
                r"|paint\w* (?:\w+ ){0,3}(?:dark|navy|black|charcoal)",
                "Dark, muted colors like navy, charcoal or forest green are fine for sleep, and many people find them "
                "cozy and calming; they also bounce back less light from street lamps and screens. Add warm, "
                "dimmable lamps so the room doesn't feel gloomy in the evening.",
                ("plain", "pos", "neg", "cause", "normal", "why"))],  # which colors are best: the decor entries
     "yes": "It could be: a bedroom that's too warm, bright or noisy, or full of screens and clutter, keeps sleep "
            "light and broken. Aim for cool (around 16 to 19 C or 60 to 67 F), dark and quiet, and keep work and "
            "screens out so your brain links the room with rest."},

    {"id": "sleep.mattress", "kind": "harm",
     "amount_for": r"how often|replace|how long (?:do|does|should|will|can|until)|how old|lifespan|last",
     "ask": r"mattress\w*|pillows?|uncomfortable bed|new bed",
     "lists": False,
     "keyed": [(r"pillows?",
                "Match it to how you sleep: side sleepers need a firm, thick pillow that fills the gap to the "
                "shoulder, back sleepers a medium one, and stomach sleepers a thin, soft one or none. Memory foam "
                "holds its shape, while down and feather are softer and easier to squash into place.",
                ("tip", "best", "what"))],
     "not": SHOPPING + r"|head hits the pillow",
     "yes": "It could be: a mattress that sags or is more than 7 to 10 years old, or a pillow that's too flat or too "
            "high for how you sleep, causes aches and tossing and turning. If you sleep better in hotels or wake up "
            "stiff and sore, it's probably time for a new one.",
     "amount": "Replace a mattress every 7 to 10 years and pillows every 1 to 2 years, sooner if they sag, go lumpy "
               "or you wake up sore. A pillow that stays folded in half instead of springing back is worn out.",
     "tip": "Pick firmness by how you sleep: side sleepers usually do best on medium-soft with a thicker pillow, "
            "back sleepers on medium-firm, and stomach sleepers on firm with a thin pillow. Look for a trial "
            "period, since it takes a few weeks to know."},

    {"id": "sleep.position", "kind": "help",
     "lists": False,
     "ask": r"(?:sleep|sleeping) positions?|positions? (?:to|for) sleep\w*|best position|(?:sleep|sleeping|lie|lying)"
            r" on (?:my|your|the) (?:back|side|stomach|front|left|right|belly)|(?:side|back|stomach) sleep\w*",
     "keyed": [(r"stomach|front|belly",
                "It's the hardest position on your body: lying on your stomach twists your neck and flattens your "
                "lower back's curve, which can cause aches. If you can't switch, use a very thin pillow or none, and "
                "a flat pillow under your hips."),
               (r"(?:on|sleep\w*) (?:my|your|the) back|back sleep\w*",
                "For most people it's fine and good for the neck and spine, but it makes snoring and sleep apnea "
                "worse and can aggravate reflux. A pillow under your knees eases your lower back; if you snore, try "
                "your side instead.")],
     "yes": "Side sleeping suits most people: it eases snoring and acid reflux, and a pillow between your knees keeps "
            "your spine straight. Back sleeping is good for the neck and back but can worsen snoring, and stomach "
            "sleeping is the hardest on your neck.",
     "tip": "Side sleeping suits most people: it eases snoring and acid reflux, and a pillow between your knees keeps "
            "your spine straight. Back sleeping is good for the neck and back but can worsen snoring, and stomach "
            "sleeping is the hardest on your neck."},

    # ---- other people and the body
    {"id": "sleep.sleep_study", "kind": "help",
     "ask": r"sleep stud(?:y|ies)|polysomnogra\w*|sleep labs?|sleep clinics?|sleep tests?|(?:home|overnight) "
            r"(?:sleep )?(?:tests?|stud(?:y|ies))",
     "keyed": [(r"how long|how many (?:nights|hours)",
                "A lab study is one night: you arrive in the evening, sleep there and leave by about 7 a.m. A home "
                "test usually runs one to three nights, and results come back in a week or two.", ("amount",))],
     "yes": "It's painless: you sleep in a private room while stick-on sensors on your head, chest, legs and a finger "
            "track brain waves, breathing, oxygen and heart rate, and most people sleep enough for a result. A home "
            "test is simpler, a small monitor with a nose sensor and finger clip.",
     "what": "In a lab sleep study you spend a night in a private room while painless stick-on sensors track your "
             "brain waves, breathing, oxygen, heart rate and leg movements. A home test is simpler: a small monitor "
             "with a nose sensor and finger clip that you wear for a night or two.",
     "tip": "In a lab sleep study you spend a night in a private room while painless stick-on sensors track your "
            "brain waves, breathing, oxygen, heart rate and leg movements. Bring your own pajamas and pillow, skip "
            "caffeine and naps that day, and don't worry: most people sleep enough for a result."},

    {"id": "sleep.snoring", "kind": "harm",
     "ask": r"snor\w*|sleep apnoea|sleep apnea|apnea|apnoea|stop(?:s|ped)? breathing|gasp\w*|chok\w*|cpap",
     "keyed": [(r"find out|(?:get|getting|be|been) (?:tested|checked|diagnosed)|test(?:ed|ing)? (?:for|me)|diagnos\w*"
                r"|sleep stud(?:y|ies)|sleep tests?|home test",
                "A sleep study confirms it: your doctor can order a home test, a small monitor you wear for a night or "
                "two that tracks your breathing and oxygen, or an overnight stay in a sleep lab. Tell them about loud "
                "snoring, gasping, morning headaches and daytime sleepiness.",
                ("what", "best", "tip", "plain", "pos", "affect")),
               (r"symptoms?|signs?|how (?:do|can|would|will) (?:i|you|we) (?:know|tell)|warning",
                "The main signs of sleep apnea are loud snoring with pauses in breathing, gasping or choking at "
                "night, waking with a dry mouth or a headache, and feeling exhausted during the day despite a full "
                "night in bed. A partner often notices the pauses first, and a sleep study, often done at home, "
                "confirms it.", ("what", "best", "tip", "plain", "pos", "affect")),
               (REPORTER,
                "If they hear pauses in your breathing, gasping or choking, get it checked: those are classic signs of "
                "sleep apnea, and a doctor can confirm it with a sleep study, often done at home. Snoring on its own is "
                "common and usually harmless; side sleeping and skipping evening alcohol help."),
               (r"partner|husband|wife|boyfriend|girlfriend|spouse|fianc\w*|roommate|he snores|she snores"
                r"|they snore",
                "Earplugs and a white-noise machine help you sleep through it, and going to bed first gives you a "
                "head start. They can try sleeping on their side, nasal strips and no alcohol in the evening; loud "
                "snoring with pauses or gasps is worth a doctor's check for sleep apnea.",
                ("tip", "pos", "plain", "quit"))],
     "yes": "It can be: loud, regular snoring, especially with pauses, gasping or daytime sleepiness, can be a sign "
            "of sleep apnea, which breaks up your sleep many times an hour. Light, occasional snoring is common and "
            "harmless, but the loud kind is worth a doctor's check.",
     "why": "Snoring happens when your airway narrows during sleep and the relaxed tissue in your throat vibrates as "
            "you breathe. Sleeping on your back, extra weight, alcohol, a blocked nose and age all make it more "
            "likely.",
     "tip": "Sleeping on your side, losing a little weight, skipping alcohol in the evening and treating a stuffy "
            "nose with saline spray or nasal strips all reduce snoring. Loud snoring with gasping or pauses in "
            "breathing can be sleep apnea, which a doctor can test for.",
     "follow": "Is it you or a partner who snores?"},

    {"id": "sleep.partner", "kind": "harm",
     "not": REPORTER,
     "ask": r"partner|partner's|husband|wife|boyfriend|girlfriend|spouse|roommate|share (?:a|the|my) bed"
            r"|sharing (?:a|the|my) bed|separate beds|sleep divorce|(?:sleep|sleeping) (?:\w+ )?together",
     "keyed": [(r"hot|warm|cold|cool|temperatures?|thermostat|heat\w*|blankets?|duvets?|covers|sweat\w*|freez\w*",
                "Split the bedding: two separate duvets of different weights, the Scandinavian way, let each of you "
                "set your own warmth. Keep the room on the cool side, around 18 C (65 F), and let the one who runs "
                "cold add flannel sheets, socks or a heated pad on their side.",
                ("tip", "best", "pos", "plain", "quit")),
               (r"different (?:bedtimes?|schedules?|sleep schedules?|hours|times)|(?:night owl|early bird) and"
                r"|(?:goes|go|comes|come|gets|get) (?:to|into) bed (?:later|earlier|after|before)|(?:goes|go|gets|get"
                r"|comes|come) to (?:bed|sleep) (?:at|around|after|before|by) \w+(?: \w+)? (?:and|but|while|whereas) "
                r"(?:i|my)|(?:later|earlier) "
                r"(?:than|bedtime)",
                "Lots of couples manage it: go to bed together for a chat or a cuddle, then the night owl gets up "
                "again, or comes in later with a dim light and a silenced phone. An eye mask and earplugs for the "
                "early sleeper and a quiet routine for the late one make the difference.",
                ("tip", "best", "pos", "plain", "normal", "cause", "neg"))],
     "yes": "It may well be: a partner's snoring, tossing, different bedtimes or a stolen duvet are common sleep "
            "disruptors. Two separate duvets, a bigger bed, earplugs and an eye mask help, and plenty of couples "
            "sleep better in separate beds on bad nights.",
     "tip": "Try two separate duvets so you don't wake each other, a bigger mattress, and earplugs and an eye mask "
            "if your bedtimes differ. If snoring is the problem, side sleeping and nasal strips help them, and "
            "separate rooms on bad nights is perfectly normal."},

    {"id": "sleep.stress", "kind": "harm",
     "ask": r"stress|stressed|stressful|anxiety|anxious|worries|worrying|overthink\w*|racing thoughts|nerves|nervous"
            r"|(?<!should i )(?<!should i be )(?<!need to )(?<!anything to )(?<!something to )(?:worry|worried)"
            r"|(?:mind|thoughts|brain|head) (?:\w+ ){0,2}(?:racing|races|race)\b"
            r"|can not (?:stop|switch off|turn off|shut off) (?:thinking|my (?:mind|brain|thoughts))|busy mind"
            r"|(?:mind|brain|head|thoughts) (?:just |still |never )?(?:will not|would not|does not|can not|never)"
            r" (?:shut off|switch off|turn off|shut down|quiet down|slow down|calm down|stop)|(?:overactive|restless)"
            r" (?:mind|brain)|can not (?:switch|shut|turn) off"
            r"|my mind (?:will not|does not|can not) (?:\w+ )?(?:shut off|switch off|stop|quiet|calm|relax)"
            r"|panic\w*|nervous|(?:work|under|so much) pressure|deadlines?|work problems|burn ?out|overwhelm\w*"
            r"|switch(?:ing)? off"
            r"|(?:turn|turning|shut|shutting) (?:off )?(?:my )?(?:brain|mind)(?: off)?"
            r"|(?:quiet|quieting|calm|calming) (?:down )?(?:my )?(?:mind|brain|thoughts)|unwind",
     "keyed": [(r"nightmares?|bad dreams?|vivid dreams?|scary dreams?|disturbing dreams?",
                "Yes, anxiety is one of the most common nightmare triggers: a stressed brain keeps working through "
                "worries during REM sleep, so dreams turn vivid and upsetting. Winding down without news or work email, "
                "writing worries down before bed and regular exercise usually make them less frequent.")],
     "yes": "Very likely: stress keeps your body on alert, raising cortisol and leaving your mind racing at bedtime, "
            "so it's harder to fall asleep and you wake more often. Try writing down your worries and tomorrow's "
            "to-dos an hour before bed, then slow breathing (in for 4, out for 6) once you're in bed.",
     "bad": "Very likely: stress keeps your body on alert, raising cortisol and leaving your mind racing at bedtime, "
            "so it's harder to fall asleep and you wake more often. Writing your worries down before bed and slow "
            "breathing in bed both help.",
     "why": "Stress triggers cortisol and adrenaline, which keep your heart rate up and your mind alert when it "
            "should be winding down, so you take longer to fall asleep, sleep more lightly and wake more often, "
            "often in the early hours.",
     "tip": "Give yourself a wind-down hour: write your worries and tomorrow's to-do list on paper, dim the lights "
            "and stay off work email. In bed, try slow breathing or relaxing each muscle group in turn, and if "
            "sleep hasn't come after about 20 minutes, leave the bed and read something calm.",
     "follow": "Is it mostly work, or something else on your mind?"},

    {"id": "sleep.mood", "kind": "harm",
     "ask": r"depress\w*|low mood|feeling down|sad|sadness|grief|griev\w*|mental health|lonely|loneliness|mood",
     "yes": "It could be: sleep and mood are closely linked, so depression and low mood commonly cause trouble "
            "falling asleep, early waking or sleeping too much, and poor sleep makes mood worse in turn. If low "
            "mood has lasted more than a couple of weeks, talk to a doctor, since treating one helps the other.",
     "tip": "Keep a steady wake-up time, get outside in daylight every morning and move a little each day, which "
            "helps both mood and sleep. If low mood or poor sleep has lasted more than a couple of weeks, talk to "
            "a doctor; treating one usually helps the other."},

    {"id": "sleep.restless_legs", "kind": "harm",
     "ask": r"restless legs?(?: syndrome)?|rls|willis ekbom|(?:creepy|crawly|crawling|tingl\w*|twitchy|jumpy|jittery"
            r"|fidgety|buzzing|itchy) (?:\w+ ){0,3}(?:legs?|calf|calves|thighs?|feet)"
            r"|(?:legs?|calf|calves|thighs?) (?:\w+ ){0,5}(?:creepy|crawly|crawling|tingl\w*"
            r"|twitch\w*|jump\w*|jitter\w*|fidget\w*|buzz\w*|kick\w*|jerk\w*)|urge to move (?:my |your )?legs"
            r"|kick\w* (?:my |his |her |their |your )?legs?",
     "keyed": [(r"heredit\w*|genetic\w*|genes?|inherit\w*|runs? in (?:the |my |our )?famil\w*|famil(?:y|ies)|passed down"
                r"|(?:my|his|her) (?:mom|mum|dad|mother|father|parents?|grandma|grandmother|grandpa|grandfather|sister"
                r"|brother|aunt|uncle) (?:has|had|gets|got) (?:it|them|rls|restless)",
                "Often, yes: restless legs runs in families, especially when it starts before about 40, and around "
                "half of people with it have a close relative who has it too. Low iron, pregnancy, kidney problems "
                "and some medicines can bring it on as well, so ask a doctor to check your ferritin.", ALARM),
               (r"iron|ferritin|anemi\w*|anaemi\w*",
                "Yes, low iron is one of the most common causes: the brain needs iron to make dopamine, which keeps "
                "leg movements in check. Ask a doctor for a ferritin blood test before taking supplements, since "
                "symptoms often ease once levels are topped up, even if you're not anemic."),
               (r"pregnan\w*",
                "It's very common in pregnancy, especially the third trimester, and usually fades within weeks of the "
                "birth. Gentle stretching, walking, a warm bath and leg massage help, and ask your midwife or doctor "
                "to check your iron, since low levels make it worse."),
               (r"caffein\w*|coffee|alcohol|wine|beer|smok\w*|nicotine",
                "They can make it worse: caffeine, alcohol and nicotine are common triggers, especially in the "
                "evening. Try cutting them after lunch for a couple of weeks and see if your legs settle."),
               (r"magnesium",
                "The evidence is weak: magnesium helps some people, mostly those low on it, but studies haven't shown "
                "a clear benefit for restless legs. Iron is the supplement with real evidence, if a blood test shows "
                "you're low.")],
     "yes": "It could be restless legs syndrome: an urge to move your legs, often with a crawling, tingling or aching "
            "feeling, that comes on in the evening or when you lie still and eases when you move. Low iron is a "
            "common cause, so a doctor can check that, and stretching, a warm bath and less caffeine often help.",
     "normal": "Yes, it's common: up to 1 in 10 adults have restless legs at some point, more often women, older "
               "adults and pregnant women. It's harmless in itself but can wreck sleep, so if it happens most nights, "
               "a doctor can check your iron and suggest treatment.",
     "why": "Restless legs seems to come from faulty dopamine signaling in the brain, often linked to low iron there. "
            "It runs in families, and pregnancy, kidney problems and some medicines, like antihistamines and some "
            "antidepressants, can trigger it. Symptoms follow your body clock, so they peak in the evening.",
     "tip": "Stretch your calves and massage your legs in the evening, take a warm bath before bed, and cut caffeine, "
            "alcohol and nicotine later in the day. A regular bedtime helps, getting up to walk when the urge hits "
            "eases it, and if it happens most nights, ask a doctor to check your iron levels."},

    {"id": "sleep.bruxism", "kind": "harm",
     "ask": r"grind\w* (?:my |your |his |her |their |our )?teeth|(?:teeth|tooth) grinding|clench\w* (?:my |your )?"
            r"(?:teeth|jaw)|jaw clench\w*|bruxism|(?:sore|aching|achy|tight|stiff) jaw|jaw (?:pain|aches?|hurts?)"
            r"|night ?guards?|mouth ?guards?",
     "keyed": [(r"guards?|splints?",
                "Yes, if you grind or clench: a custom night guard from your dentist protects your enamel, takes the "
                "strain off your jaw and often eases morning headaches. A drugstore boil-and-bite guard is a cheaper "
                "start, but a fitted one is thinner and stays put.",
                ("pos", "plain", "neg", "normal", "affect", "tip", "best", "what"))],
     "yes": "It can: grinding or clenching your teeth at night, called bruxism, wears down enamel, leaves your jaw "
            "sore and can make sleep lighter. It's often linked to stress, caffeine, alcohol and sleep apnea, and a "
            "dentist can check for wear and fit a night guard.",
     "why": "Night-time grinding, called bruxism, is mostly tied to stress and anxiety, plus caffeine, alcohol, "
            "smoking and some antidepressants. It's also common with snoring and sleep apnea, when the jaw tenses as "
            "the airway narrows.",
     "tip": "Ask your dentist about a custom night guard, which protects your teeth and takes the strain off your "
            "jaw. Cut back on caffeine and alcohol in the evening, wind down before bed, and put a warm compress on "
            "your jaw. If you also snore loudly, get checked for sleep apnea."},

    {"id": "sleep.pain", "kind": "harm",
     "ask": r"pain|painful|aches?|aching|sore|arthritis|back hurts|neck hurts|hips? hurts?|cramps?|cramping"
            r"|restless legs?",
     "keyed": [(r"cramps?|cramping",
                "Night leg cramps are common, especially with age: stretch your calves before bed, drink enough "
                "water during the day, and when one hits, flex your foot up toward your knee and walk around. If "
                "they happen most nights, a doctor can check your medicines and minerals.")],
     "yes": "It could well be: pain is one of the most common reasons for broken sleep, and poor sleep in turn "
            "makes pain feel worse. A supportive mattress and pillow, a pillow between or under your knees, and a "
            "warm bath before bed help; if pain wakes you most nights, see a doctor.",
     "tip": "Find a position that takes the strain off: a pillow between your knees for side sleeping or under them "
            "on your back. A warm bath or heat pad before bed and gentle stretching help, and if pain wakes you "
            "most nights, ask a doctor about the timing of pain relief."},

    {"id": "sleep.allergies", "kind": "harm",
     "ask": r"allerg\w*|stuffy nose|blocked nose|runny nose|congest\w*|hay fever|sinus\w*|dust mites?|asthma"
            r"|cough\w*|a cold|the flu|flu",
     "keyed": [(r"cough\w*|a cold|the flu|flu",
                "A cough or cold is worse lying flat: prop your head up with an extra pillow, have a spoonful of "
                "honey in warm water or tea before bed, run a humidifier or take a hot shower, and use saline spray "
                "for a blocked nose. See a doctor if a cough lasts more than three weeks.")],
     "yes": "It could: a stuffy nose and itchy eyes make it harder to breathe and stay asleep, and dust mites in "
            "bedding are a common trigger. Wash bedding weekly in hot water, use allergy-proof pillow covers and "
            "try a saline rinse or a non-drowsy antihistamine.",
     "tip": "Wash your bedding weekly in hot water, use allergy-proof covers on the pillows and mattress, keep "
            "windows shut on high-pollen nights and shower before bed to rinse off pollen. A saline rinse or "
            "nasal strips help you breathe, and a pharmacist can suggest an antihistamine."},

    {"id": "sleep.medication", "kind": "harm",
     "not": r"melatonin",  # "Since I started melatonin my dreams are wild. Is it the pills?" is sleep.melatonin's
     "ask": r"medications?|medicines?|meds|pills|prescriptions?|antidepressants?|steroids?|decongestants?"
            r"|beta blockers?|side effects?",
     "yes": "It could: some common medicines disrupt sleep, including decongestants, steroids, some antidepressants "
            "and blood pressure pills, and anything with caffeine. Don't stop a prescription on your own, but ask "
            "your doctor or pharmacist whether the timing or the medicine could be changed.",
     "tip": "Ask your doctor or pharmacist whether any of your medicines can disrupt sleep and whether you could "
            "take them earlier in the day; decongestants, steroids and some antidepressants are common culprits. "
            "Don't stop a prescription on your own."},

    {"id": "sleep.hormones", "kind": "harm",
     "ask": r"menopaus\w*|perimenopaus\w*|hot flash\w*|hot flush\w*|hormon\w*|periods?|pms|pregnan\w*|thyroid",
     "keyed": [(r"pregnan\w*",
                "Very common, especially later on: sleep on your side, ideally the left, with a pillow between your "
                "knees and one under your bump, keep dinners light and early to avoid heartburn, and drink more "
                "earlier in the day so you're up less at night.")],
     "yes": "It could be: hormone changes around periods, pregnancy and menopause often disturb sleep, with hot "
            "flashes, night sweats and more waking at night. A cool room, light layers, less evening alcohol and "
            "caffeine, and a regular schedule help, and a doctor can discuss treatment if it persists.",
     "tip": "Keep the bedroom cool, wear light layers and keep a glass of cold water by the bed for hot flashes, and "
            "cut evening alcohol, caffeine and spicy food. If it's affecting most nights, a doctor can talk you "
            "through treatments, including hormone therapy."},

    {"id": "sleep.age", "kind": "harm",
     "amount_for": r"how (?:much|many hours of) sleep|how many hours|hours",
     "ask": r"my age|age|ages|older|getting old|old age|ageing|aging|elderly|seniors?|retire\w*|over (?:40|50|60|65|70)"
            r"|in (?:my|your|their) (?:40s|50s|60s|70s|80s|forties|fifties|sixties|seventies|eighties)"
            r"|(?:4|5|6|7|8)\d years? old|i am (?:4|5|6|7|8)\d",
     # Early waking in older age ("My mum is 80 and up at five every morning. Is that just getting older?")
     "keyed": [(r"wak\w* (?:up )?(?:at |around |by |before )?(?:3|4|5|three|four|five)(?: ?am| a m| o clock| in the morning)?(?= |$)"
                r"|wak\w* (?:up )?(?:so |too |really |very )?early|early (?:riser|waking|wakings)|before (?:dawn|sunrise)"
                r"|crack of dawn|(?:up|awake) (?:at|by|around) (?:3|4|5)(?: ?am| a m)?(?= |$)",
                "Yes, it's very common: the body clock runs earlier as we age, so many older people are drowsy by 9 "
                "p.m. and wide awake by 4 or 5 a.m. A walk in the late afternoon sun or a bright lamp after dinner, "
                "plus going to bed a little later, nudges the clock back.",
                ("normal", "pos", "plain", "cause", "neg", "why", "affect")),
               (r"wak\w* (?:up )?(?:at |around |by |before )?(?:3|4|5|three|four|five)(?: ?am| a m| o clock| in the morning)?(?= |$)"
                r"|wak\w* (?:up )?(?:so |too |really |very )?early|early (?:riser|waking|wakings)|before (?:dawn|sunrise)"
                r"|crack of dawn|(?:up|awake) (?:at|by|around) (?:3|4|5)(?: ?am| a m)?(?= |$)",
                "Get bright light in the late afternoon and evening, from a walk outside or a bright lamp, and push "
                "bedtime a little later: that shifts an early body clock back. Keep the bedroom dark at dawn, and skip "
                "long late-afternoon naps that let you go to bed too early.", ("tip", "best", "quit")),
               (r"need\w* (?:\w+ ){0,2}less sleep|less sleep (?:as|when|once) (?:you|we|people|they) (?:age|get older)"
                r"|sleep (?:need|needs) (?:drop|go down|decrease|shrink)\w*",
                "Not really: the need drops only a little, and most people over 65 still do best with 7 to 8 hours. "
                "What changes is the sleep itself: it gets lighter and more broken and the body clock shifts earlier, "
                "so older people often get less sleep than they need.", ALARM)],
     "yes": "It could well be: from middle age on, most people get less deep sleep, wake more often in the night and "
            "find their body clock shifting earlier, so they get sleepy early and wake before dawn. Morning "
            "daylight, staying active and less caffeine and alcohol help.",
     "normal": "Yes, it's normal for sleep to get lighter and more broken with age, and for your body clock to shift "
               "earlier. Your need for sleep doesn't drop much, though: most older adults still do best with 7 to 8 "
               "hours.",
     "amount": "Adults over 65 still need about 7 to 8 hours a night: the need doesn't drop much with age, but sleep "
               "gets lighter and more broken, so a short early-afternoon nap can help make up the difference.",
     "tip": "Get bright light in the morning and some in the late afternoon to steady your body clock, stay active "
            "during the day, keep naps short and early, and cut caffeine after noon. If you snore or wake gasping, "
            "ask a doctor about sleep apnea, which gets more common with age."},

    {"id": "sleep.seasons", "kind": "harm",
     "ask": r"seasons?|seasonal|winter|autumn|spring|daylight saving\w*|clocks? (?:go|went|change\w*|going|going)"
            r"|time change|shorter days|longer days|dark (?:mornings|evenings)|light (?:mornings|evenings)"
            r"|weather|full moon|moon",
     "keyed": [(r"full moon|moon",
                "Possibly a little: a few studies found people sleep about 20 minutes less, and more lightly, around "
                "the full moon, though the effect is small and not found in every study. Blackout curtains take "
                "care of the extra light."),
               (r"daylight saving\w*|clocks? (?:go|went|change\w*|going)|time change",
                "The clock change throws your body clock off by an hour, which can take a few days to a week to "
                "settle. Shift your bedtime by 15 minutes a day in the days before, and get bright morning light "
                "after the change."),
               (r"oversleep\w*|hibernat\w*|sleep\w* (?:a lot |so much |way |much )?(?:more|longer|too much)"
                r"|(?:9|10|11|12|nine|ten|eleven|twelve) hours",
                "Many people do need more sleep in the darker months: less daylight means your body makes melatonin "
                "for longer, and grey mornings make it harder to feel awake. Morning light helps most, from a walk "
                "outside or a light box at breakfast. Low mood and no energy that last for weeks can be seasonal "
                "depression (SAD), which a doctor can treat.",
                ("normal", "plain", "pos", "neg", "cause", "why"))],
     "yes": "Yes, that's possible: seasonal changes shift daylight and temperature, and your body clock runs on "
            "light, so long summer evenings can delay sleep while dark winter mornings make it harder to wake. Get "
            "outside in the morning light, and keep the bedroom dark and cool.",
     "tip": "Get daylight early in the day, ideally a 15 to 30 minute walk outside in the morning, keep your bedroom "
            "dark and cool, and stick to the same bedtime and wake-up time. In winter, a light box in the morning "
            "can help if you feel low and sluggish."},

    {"id": "sleep.travel", "kind": "harm",
     "ask": r"jet ?lag\w*|time ?zones?|hotels?|new place|unfamiliar|away from home|first night",
     "not": r"(?:on|in) (?:a|an|the) (?:plane|flight|airplane|train|bus|car|overnight)|planes?|airplanes?",
     "keyed": [(r"hotels?|new place|unfamiliar|away from home|first night",
                "That's common, and it has a name, the first-night effect: part of your brain stays more alert in "
                "a new place. Bring something familiar, like your pillow, use earplugs and an eye mask, and keep "
                "your usual bedtime routine."),
               (r"how long",
                "Roughly a day per time zone crossed, and flying east is usually harder than flying west. Morning "
                "daylight at your destination and a normal local bedtime speed it up.", ("amount",))],
     "yes": "Very likely, if you've crossed time zones: your body clock takes about a day per time zone to catch up. "
            "Get morning daylight, eat and sleep on local time, and keep any nap under 30 minutes.",
     "tip": "Switch to local time as soon as you land: get morning daylight, stay up until a normal local bedtime "
            "(a nap under 30 minutes is fine), and drink water rather than alcohol on the flight. A small dose of "
            "melatonin at local bedtime helps after flying east.",
     "follow": "How many time zones are you crossing?"},

    {"id": "sleep.shift_work", "kind": "harm",
     "ask": r"night shifts?|shift work\w*|shifts|work(?:ing)? nights|night work|graveyard shift|rotating shifts?"
            r"|sleep(?:ing)? during the day|day sleep\w*|sleep in the day",
     "keyed": SHIFT_CELLS[:1],
     "yes": "Very likely: night shifts work against your body clock, which wants you awake in daylight, so day sleep "
            "is usually shorter and lighter. Blackout curtains, earplugs, sunglasses on the way home and the same "
            "sleep times on days off help most.",
     "tip": "Sleep in one main block as soon as you get home, in a dark, cool room with blackout curtains and "
            "earplugs, and wear sunglasses on the way home so morning light doesn't wake your brain up. Keep "
            "caffeine to the first half of your shift.",
     "follow": "Are your shifts fixed nights or rotating?"},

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
     "ask": r"naps?|napping|napped|power nap\w*|siestas?|doz(?:e|ing) off",
     "keyed": [(r"(?:[4-9]|1[01])(?: \d\d)? ?(?:pm|p m)|(?:at|around|after|past) (?:[4-9]|four|five|six|seven|eight)"
                r"(?! hours?| minutes?| mins?)(?: o clock)?|late (?:afternoon|in the day|in the evening)|in the evening"
                r"|evening naps?|after (?:work|dinner|school)|late naps?",
                "Late naps are the ones that cost you at night: after about 3 p.m. a nap eats into the sleep drive you "
                "need at bedtime, so you lie awake later. If you're wiped out after work, cap it at 10 to 20 minutes, "
                "or have an earlier night instead.", ("neg", "pos", "plain", "normal", "cause", "tip", "quit")),
               (r"at work|work|office|lunch break|my break|job|shift",
                "Yes, a 10 to 20 minute nap on your break can sharpen your focus for the afternoon, as long as your "
                "workplace is fine with it. Set an alarm so you don't slip into deep sleep, and if you can't nap, a "
                "short walk outside works well too.", ("pos", "plain", "neg", "tip", "normal")),
               (r"athletes?|performance|sports?|training|recovery|workouts?",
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
     "amount_for": r"how long (?:\w+ ){0,4}(?:routine|ritual|wind(?:ing)? down)|how (?:much time|many minutes)"
                   r" (?:\w+ ){0,4}(?:routine|ritual|wind(?:ing)? down)",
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
     "ask": r"exercis\w*|work(?:ing)? out|workouts?|gym|running|runs?|jog\w*|yoga|stretch\w*|walk\w*|physical activity"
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
               (r"sleep(?:ing)? in|slept in|lie ins?",
                "Sleeping in shifts your body clock later, a kind of social jet lag, so you feel off the rest of the "
                "day, and a long lie-in can wake you out of deep sleep, which leaves you groggy. Keeping your wake-up "
                "time within about an hour of usual avoids both.", ("why",)),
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
     "ask": r"(?:before|after) midnight (?:\w+ ){0,4}(?:worth|counts?|equals?|better|twice|double)"
            r"|(?:worth|counts? (?:as|for)|equals?|as good as) (?:two|double|twice)",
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
            r"|times (?:a|per|each|every) night"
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
            r"|(?:5|five) ?am club",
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
                r"|ringtones?|songs?|music|tunes?) (?:to wake (?:up )?to|for (?:my |an |the |a )?alarm|as (?:my |an "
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
     "ask": r"morning routines?|first (?:thing )?(?:to do )?(?:in the morning|when (?:i|you) (?:wake|get up)|after (?:i |you )?"
            r"(?:wake|waking|get up|getting up))|start (?:my|the|your) (?:day|mornings?)|(?:good|better|productive|healthy|healthier"
            r"|calm|calmer) mornings?",
     "amount_for": r"how long|how much time|how many minutes",
     "keyed": [(r"wak(?:e|ing) up (?:early|earlier|on time)|(?:trouble|hard|difficult|struggl\w*) (?:time )?(?:with )?"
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
     "ask": r"wak(?:e|es|ing) up (?:tired|exhausted|groggy|feeling tired|still tired)|still tired|tired (?:all the time"
            r"|even after|after sleeping|in the morning|every morning|during the day|all day)|always tired|groggy"
            r"|grogginess|not (?:feel(?:ing)? )?rested|unrefreshed|feel(?:ing)? rested|refreshed|daytime sleepiness"
            r"|always sleepy|sleepy (?:all the time|all day|during the day|in the day|at work)"
            r"|(?:daytime|day time) (?:tiredness|drowsiness|fatigue)",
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
            r"sleep|(?:importance|benefits?|purpose|point) of (?:good |enough |quality )?sleep|how important is sleep"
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
            r"|the reasons|behind)|(?:common |main |usual |possible |typical )?causes? (?:of|for) (?:it|this|that|my"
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
