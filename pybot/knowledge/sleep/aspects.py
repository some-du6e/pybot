"""Sleep aspect x ask table for pybot/modules/sleep_aspects.py: things that help or hurt sleep. The rows
continue in aspects_more.py (habits, waking up, nights, general asks); the module reads both in name order.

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
     # "Can I drink alcohol if I took melatonin?": a safety ask, like sleeping pills with a drink
     "keyed": [(BOOZE,
                "It's best not to mix them: alcohol and melatonin both make you drowsy, so together they can leave you "
                "groggy and unsteady, and alcohol breaks up your sleep later in the night anyway. On nights you drink, "
                "skip the melatonin, or stop drinking a few hours before bed.", ALARM),
               (r"melatonin(?: \w+){0,4} (?:or|vs|versus) (?:\w+ ){0,2}magnesium|magnesium(?: \w+){0,4} (?:or|vs|versus)"
                r" (?:\w+ ){0,2}melatonin",
                "They do different jobs: melatonin nudges your body clock, so it suits jet lag or a late schedule, at "
                "0.5 to 3 mg an hour before bed, while magnesium may relax you a little, especially if you're low on "
                "it, at 200 to 400 mg in the evening. For everyday trouble falling asleep, magnesium is the gentler "
                "first try.", ("choice", "best", "pos", "plain", "affect")),
               (r"kick(?:s|ing)? in|take (?:\w+ ){0,3}(?:to (?:work|start working|take effect)|effect)|start working"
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
     # "What's a coffee nap?" is this cell's too: the glossary has no entry for it
     "keyed": [(r"(?:coffee|caffeine|espresso) naps?|nappuccinos?|(?:coffee|caffeine|espresso|cup) (?:\w+ ){0,3}(?:before|"
                r"then|and then) (?:\w+ ){0,2}naps?|naps? (?:\w+ ){0,3}after (?:\w+ ){0,2}(?:coffee|espresso)",
                "A coffee nap works for a lot of people: drink a coffee, then nap straight away for 15 to 20 minutes. "
                "Caffeine takes about 20 minutes to kick in, so it lands just as you wake and you get up sharper than "
                "with either alone. Do it before about 2 p.m. so it doesn't touch your night sleep.", ALARM),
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
            r"|water (?:before|at) (?:bed|night)|how much water|(?:stop|stopping) drinking"
            r"|(?:drink|drinking) (?:\w+ ){0,3}(?:water|fluids?|liquids?) (?:\w+ ){0,2}(?:in the evenings?|at night"
            r"|before (?:bed|sleep))",
     "amount_for": r"how much|when|what time|how long before|how many hours before|stop",
     "yes": "Very likely, if you're up to pee: drinking a lot in the evening, alcohol and caffeine all fill your "
            "bladder at night, and it gets more common with age. Drink most of your fluids earlier in the day, "
            "cut back in the 2 hours before bed and go just before lights out.",
     "bad": "Not for your health: a glass of water before bed is fine, and it can ease a dry mouth. The only catch is "
            "waking up to pee, so if that happens, drink most of your water earlier in the day and just sip in the "
            "last hour or two before bed.",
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
     # iron pills are a restless-legs or tiredness ask, not a bedtime drink ("Should I take iron supplements?")
     "not": r"iron|ferritin|anemi\w*|anaemi\w*",
     "ask": r"chamomile|valerian|herbal teas?|(?:warm |hot |glass of )?milk|(?:tart |sour )?cherr(?:y|ies)(?: juice)?|montmorency|magnesium"
            r"|lavender|essential oils?"
            r"|cbd|ashwagandha|passionflower|teas? (?:before|at|for) (?:bed|bedtime|night|sleep)"
            r"|(?:drink|drinks|beverages?)(?: \w+){0,3} (?:before|at|for) (?:bed|bedtime|night|sleep|sleeping)"
            r"|bedtime drinks?"
            r"|what (?:should|can|could) i drink|natural (?:remed\w*|sleep aids?|supplements?|ways|cures?)"
            r"|supplements?|home remed\w*",
     "keyed": [(r"cherr(?:y|ies)|montmorency",
                "There's a little evidence for it: tart cherries contain a small amount of melatonin, and in a few "
                "small studies a glass of tart cherry juice twice a day added a modest amount of sleep. It's a mild "
                "effect, not a fix, but it's a harmless thing to try, so long as the sugar fits your diet."),
               (r"cbd|cannabidiol|cannabis|marijuana|weed|thc|edibles?|gumm(?:y|ies) (?:with|containing) cbd",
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
     # "Does putting my phone across the room help me wake up?": the alarm trick, not screens at night
     "keyed": [(r"(?:across the room|out of (?:arm's |arms |my )?reach|other side of the room|away from (?:the |my )?bed)"
                r"(?: \w+){0,8} (?:wake\w*|waking|alarms?|snooz\w*|get(?:ting)? up|out of bed)|(?:wake\w*|waking|alarms?"
                r"|snooz\w*|get(?:ting)? up|out of bed)(?: \w+){0,8} (?:across the room|out of (?:arm's |arms |my )?reach"
                r"|other side of the room)",
                "It works well for most people: with the phone across the room you have to get out of bed to switch the "
                "alarm off, which breaks the snooze habit, and it keeps you off it at night too. Open the curtains or "
                "switch on a light as soon as you're up, so you don't crawl back in.",
                ("pos", "plain", "neg", "normal", "tip", "best", "affect", "choice")),
               (r"blue light (?:glasses|lenses|blocking|blockers?)|blue blocking|blue blockers?|amber (?:glasses|lenses)"
                r"|orange (?:glasses|lenses)|computer glasses",
                "They may help a little, but the evidence is mixed: amber or orange lenses that block most blue light "
                "seem to work better than clear 'blue light' glasses. Dimming screens and room lights and putting the "
                "phone away for the last hour before bed does more for most people."),
               (r"(?:with|leave|leaving|keep|keeping|have|having) (?:the |my )?(?:tv|television) on"
                r"|(?:tv|television) (?:is )?on (?:at night|all night|while)|fall(?:ing)? asleep (?:to|with|in front"
                r" of) (?:the )?(?:tv|television)",
                "It's not ideal: the light and changing sounds from a TV can pull you out of deep sleep even if you "
                "don't fully wake. If you like the background noise, set a sleep timer, or switch to a fan, white "
                "noise or a podcast with the screen off."),
               # "Is it bad to have a TV in the bedroom?", "We got a bedroom TV. Will watching it in bed hurt my sleep?"
               (r"(?:tvs?|televisions?) (?:in|for|out of) (?:the |my |our |your |a |his |her |their )?bedrooms?"
                r"|bedroom (?:tvs?|televisions?)|(?:tvs?|television) in bed|watch\w* (?:the )?(?:tv|television) in bed",
                "It's not ideal for sleep: people with a TV in the bedroom tend to go to bed later and sleep less, and "
                "its light and sound can break up your sleep, especially if it stays on. If you keep one, watch "
                "something calm, set the sleep timer and switch it off before you settle down.",
                ("neg", "plain", "pos", "affect", "why", "normal", "best"))],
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
     # "What music is good to wake up to?" is the morning row's alarm ask
     "not": SHOPPING + r"|to wake (?:up )?to|wak(?:e|ing) (?:up )?to (?:\w+ ){0,2}(?:music|songs?|sounds?)",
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
            r"|light alarms?|daylight saving\w*|clocks? (?:go|went|change\w*|going)|time change"
            # a dark paint colour ("Is a dark navy bedroom too gloomy?") is sleep.bedroom's; a dark room stays here
            r"|(?:dark|deep|moody) (?:navy|blue|green|grey|gray|charcoal|purple|red|brown)|navy|charcoal"
            r"|(?:dark|darker|deep|moody|black) (?:\w+ )?(?:walls?|paint\w*|colou?rs?|shades?|tones?)"
            r"|paint\w* (?:\w+ ){0,3}(?:dark|navy|black|charcoal|deep)",
     # light alarms are sleep.morning's, the clock change sleep.seasons's
     "ask": r"(?:light ?)?bulbs?|kelvin|colou?r temperature|(?:warm|warmer|cool|cooler|cold|daylight|white|red|amber"
            r"|orange|yellow) (?:white )?(?:light|lights|lighting|bulbs?|leds?)(?! therap\w*)"
            r"|(?:lights?|lighting|lamps?) (?:on|off)|night ?lights?|street ?lights?|blackout|curtains?|blinds"
            r"|eye ?masks?|sleep(?:ing)? masks?|too bright|bright (?:room|light|lights)|(?:dark|darker|darkness)"
            r"|light in (?:my|the) (?:room|bedroom)|morning (?:light|sun)|sunrise|sunlight|daylight|light exposure"
            r"|(?:still )?(?:light|bright) (?:out|outside)|so bright|(?:light|bright) (?:evenings|nights)",
     # "Is a really dark bedroom better for sleep?", "Do I need total darkness?": darkness helps, unlike the
     # light this row's verdicts are about
     "keyed": [(r"(?:dark|darker|pitch black|pitch dark|completely dark|totally dark) (?:\w+ )?(?:bedroom|room)"
                r"|(?:bedroom|room) (?:\w+ ){0,2}(?:dark|darker|pitch black)(?! (?:colou?rs?|walls?|paint))"
                r"|(?:sleep|sleeping) in (?:the |complete |total )?(?:dark|darkness)|(?:complete|total|full) darkness"
                r"|pitch (?:black|dark)",
                "Yes, for most people the darker the better: even dim light through closed eyelids can hold back "
                "melatonin and make sleep lighter. Blackout curtains or an eye mask, plus covering standby lights, "
                "get you there, and a dim red night light is fine if you need to get up.",
                ("pos", "plain", "best", "normal")),
               (r"(?:light ?)?bulbs?|kelvin|colou?r temperature|(?:warm|warmer|cool|cooler|cold|daylight|white|red|amber"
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
            r"|chilly|sweat\w*|summer|humid\w*|air ?con\w*|ac|thermostat|degrees|stuffy room|socks?"
            r"|(?:warm|warmer|hot|hotter|cool|cooler|cold|colder) (?:or|vs|versus) (?:a )?(?:warm|warmer|hot|hotter|cool"
            r"|cooler|cold|colder)",
     "keyed": [(r"(?:cold|cool|colder|cooler|chilly) (?:\w+ ){0,5}or (?:\w+ ){0,4}(?:warm|hot|warmer|hotter|toasty|heated)"
                r"|(?:warm|hot|warmer|hotter) (?:\w+ ){0,5}or (?:\w+ ){0,4}(?:cold|cool|colder|cooler|chilly)",
                "A cool room wins: around 16 to 19 C (60 to 67 F) suits most people, because your body temperature has "
                "to drop a little for you to fall and stay asleep, and a warm room means more waking. Too cold is no "
                "good either, so add a blanket or socks rather than turning the heat up.",
                ("choice", "pos", "plain", "neg", "best", "tip", "what")),
               (r"windows?|fresh air|ventilat\w*|stuffy",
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
     "not": r"restless legs?|rls|willis ekbom",  # "Will a warm bath ease my restless legs?" is that row's remedy ask
     # "Should I shower at night or in the morning for better sleep?"
     "keyed": [(r"(?:night|nights|evening|evenings|before bed|bedtime|pm)(?: \w+){0,3} or (?:\w+ ){0,3}mornings?"
                r"|mornings? or (?:\w+ ){0,3}(?:night|nights|evening|evenings|before bed|bedtime)",
                "For sleep, the evening wins: a warm shower or bath 1 to 2 hours before bed warms you up, and the "
                "cool-down afterwards helps you fall asleep faster. A morning shower is better for waking up, so if "
                "you only shower once, pick by which you need more help with.",
                ("choice", "pick", "best", "plain", "pos", "neg", "normal", "tip"))],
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
     "keyed": [(r"(?:back|side|stomach|front|belly)(?: \w+){0,4} (?:or|vs|versus) (?:\w+ ){0,3}(?:back|side|stomach"
                r"|front|belly)",
                "Side sleeping suits most people best: it eases snoring and reflux, and a pillow between your knees "
                "keeps your spine straight. Back sleeping is good for your neck and spine if you don't snore, and "
                "stomach sleeping is the one to avoid, since it twists your neck.", ("choice", "best", "pos", "plain")),
               (r"stomach|front|belly",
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
     "ask": r"snor\w*|sleep apnoea|sleep apnea|apnea|apnoea|stop(?:s|ped)? breathing|gasp\w*|chok\w*|c ?pap|bipap",
     # CPAP comfort ("I need a CPAP machine. Will I get used to it?", "My CPAP mask leaks. Any tips?"), then the
     # machine itself ("Does CPAP actually work?")
     "keyed": [(r"(?:c ?pap|bipap)(?: \w+){0,10} (?:used to|adjust\w*|masks?|uncomfortable|comfort\w*|claustroph\w*"
                r"|leak\w*|dry|noisy|loud|stand|hate|tolerat\w*|tips?)"
                r"|(?:used to|adjust\w*|masks?|uncomfortable|claustroph\w*|hate|stand|tolerat\w*)(?: \w+){0,10} (?:c ?pap|bipap)",
                "Most people do get used to it, usually within two to four weeks. Wear the mask for a while in the "
                "evening while you read or watch TV, use the ramp setting so the pressure starts low, and ask your "
                "supplier for a refit or nasal pillows if it leaks or feels claustrophobic. A heated humidifier fixes "
                "a dry mouth or nose.", ALARM),
               (r"c ?pap|bipap",
                "Yes, CPAP is the most effective treatment for obstructive sleep apnea: a mask gently blows air to keep "
                "your airway open, so the snoring and breathing pauses stop, and most people feel more rested within a "
                "couple of weeks of nightly use. Getting the mask fit right is what makes people stick with it.",
                ALARM),
               (r"find out|(?:get|getting|be|been) (?:tested|checked|diagnosed)|test(?:ed|ing)? (?:for|me)|diagnos\w*"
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
     # the user's own symptom wakes the partner ("My legs jerk all night and wake my wife up"): the symptom's row
     "not": REPORTER + r"|(?:legs?|snor\w*|teeth|grind\w*|kick\w*|jerk\w*|twitch\w*|talk\w*|breathing|gasp\w*"
                       r"|thrash\w*|toss\w*)(?: \w+){0,6} (?:wake|wakes|waking|woke|keep|keeps|keeping|kept|bother\w*"
                       r"|disturb\w*) (?:up )?(?:my |our )?(?:partner|husband|wife|boyfriend|girlfriend|spouse|roommate)"
                       # the partner's own grinding is sleep.bruxism's ("My wife grinds her teeth at night. Why?")
                       r"|(?:partner|husband|wife|boyfriend|girlfriend|spouse|roommate)(?: s)? (?:\w+ ){0,2}"
                       r"(?:grinds?|grinding|clench\w*)",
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
            r"|(?<!should i )(?<!should i be )(?<!need to )(?<!anything to )(?<!something to )(?<!how )(?:worry|worried)"
            r"|(?:mind|thoughts|brain|head) (?:\w+ ){0,2}(?:racing|races|race)\b"
            # "How can I stop my brain from spinning at bedtime?": a busy mind, not a bedtime ask
            r"|(?:mind|thoughts|brain|head) (?:\w+ ){0,2}(?:spinning|spins|spin|whirring|whirls|whirling|buzzing"
            r"|churning|going a mile a minute|going round and round|in overdrive)"
            r"|can not (?:stop|switch off|turn off|shut off) (?:thinking|my (?:mind|brain|thoughts))|busy mind"
            r"|(?:mind|brain|head|thoughts) (?:just |still |never )?(?:will not|would not|does not|can not|never)"
            r" (?:shut off|switch off|turn off|shut down|quiet down|slow down|calm down|stop)|(?:overactive|restless)"
            r" (?:mind|brain)|can not (?:switch|shut|turn) off"
            r"|my mind (?:will not|does not|can not) (?:\w+ )?(?:shut off|switch off|stop|quiet|calm|relax)"
            r"|panic\w*|nervous|(?:work|under|so much) pressure|deadlines?|work problems|burn ?out|overwhelm\w*"
            r"|switch(?:ing)? off"
            r"|(?:turn|turning|shut|shutting) (?:off )?(?:my )?(?:brain|mind)(?: off)?"
            r"|(?:quiet|quieting|calm|calming) (?:down )?(?:my )?(?:mind|brain|thoughts)|unwind",
     "keyed": [(r"grind\w*|clench\w*|bruxism",
                "Very often: stress and anxiety are the most common triggers for grinding or clenching your teeth at "
                "night, called bruxism, and it tends to flare in tense weeks. Winding down before bed and cutting "
                "evening caffeine and alcohol help, and a dentist can fit a night guard to protect your teeth."),
               (r"nightmares?|bad dreams?|vivid dreams?|scary dreams?|disturbing dreams?",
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
                "you're low."),
               # folk cures: "Does a bar of soap under the sheets really stop restless legs?"
               (r"soap|tonic water|quinine|pickle juice|mustard|vinegar",
                "There's no good evidence for it: the bar of soap under the sheets has never held up in a study, and "
                "quinine, the bitter part of tonic water, is no longer advised because of its side effects. Stretching, "
                "a warm bath, cutting evening caffeine and alcohol, and an iron check work better.", ALARM),
               # "What medication do doctors give for restless legs?"
               (r"medication\w*|medicines?|meds|drugs?|prescri\w*|pills?|treatments?|treated|treat|cure\w*"
                r"|gabapentin|pregabalin|ropinirole|pramipexole|requip|mirapex",
                "Doctors start by topping up low iron, often with tablets or an infusion, and removing triggers like "
                "caffeine, alcohol and sedating antihistamines. For symptoms most nights, gabapentin or pregabalin "
                "are now the usual first medicines; dopamine drugs like pramipexole are used less, since they can "
                "make it worse over time.", ("what", "best", "tip", "pos", "plain", "normal", "amount")),
               # "Does stretching before bed help restless legs?": a remedy, on a row whose verdict is about harm
               (r"stretch\w*|massag\w*|baths?|showers?|walk\w*|exercis\w*|yoga|heat|heating pads?|hot water bottles?"
                r"|cold|ice|compression|socks|foam rollers?|vibrat\w*|elevat\w*|raise my legs|home remed\w*"
                r"|natural\w*|remed(?:y|ies)",
                "Yes, for many people: gentle calf and hamstring stretches, a short walk or a warm bath in the "
                "evening, and massaging your legs all ease the urge, and getting up to move helps when it hits. "
                "Cutting caffeine and alcohol after lunch helps too, and if it's most nights, ask a doctor to check "
                "your iron.", ("pos", "plain", "tip", "best", "what"))],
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
     "ask": r"grind\w* (?:my |your |his |her |their |our )?teeth|(?:teeth|tooth) grinding|clench\w* (?:my |your |his |her |their |our )?"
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
            r"|restless legs?|stiff (?:neck|back|shoulders?)|crick in (?:my |the )?neck"
            r"|(?:neck|back|shoulders?|hips?) (?:hurt|hurts|hurting|aches|is sore|feels sore|feel sore)",
     # "I wake up with a stiff neck every morning. What am I doing wrong?": the pillow or the position
     "keyed": [(r"necks?",
                "Usually it's your pillow or position: the pillow should keep your head level with your spine, so "
                "side sleepers need a thicker, firmer one and back sleepers a thinner one. Avoid sleeping on your "
                "stomach, which twists your neck, and replace a pillow that's gone flat or lumpy."),
               (r"cramps?|cramping",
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
     "not": r"melatonin|iron|ferritin|anemi\w*|anaemi\w*",  # iron pills: sleep.restless_legs; "Since I started melatonin my dreams are wild. Is it the pills?" is sleep.melatonin's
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
     # "Why does my elderly mom nap so much during the day?"
     "keyed": [(r"naps?|napping|napped|doz(?:e|es|ing) off|dozes|nod(?:s|ding)? off|(?:sleeps?|sleeping) (?:\w+ ){0,2}(?:all"
                r" day|during the day|in the day|in the afternoons?)",
                "Daytime napping gets more common with age, because night sleep turns lighter and more broken and the "
                "body makes up for it by day. A short nap is fine, but long or frequent naps can point to poor night "
                "sleep, medicines, low mood or a health problem, so mention it to a doctor if it's new.",
                ("why", "normal", "neg", "plain", "pos", "affect", "blame", "tip")),
               (r"wak\w* (?:up )?(?:at |around |by |before )?(?:3|4|5|three|four|five)(?: ?am| a m| o clock| in the morning)?(?= |$)"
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
     # social jet lag is the weekend schedule shift: sleep.schedule's
     "not": r"(?:on|in) (?:a|an|the) (?:plane|flight|airplane|train|bus|car|overnight)|planes?|airplanes?|social jet ?lag",
     "keyed": [(r"hotels?|new place|unfamiliar|away from home|first night",
                "That's common, and it has a name, the first-night effect: part of your brain stays more alert in "
                "a new place. Bring something familiar, like your pillow, use earplugs and an eye mask, and keep "
                "your usual bedtime routine."),
               # "I moved to a new time zone. How many days until my sleep adjusts?"
               (r"how long|how many days|how much time|how (?:quickly|fast|soon) (?:will|does|do|can|until|before)"
                r"|(?:days?|weeks?|time) (?:to|until|till|before) (?:\w+ ){0,3}(?:adjust\w*|adapt\w*|recover\w*|normal|back)",
                "Roughly a day per time zone crossed, and flying east is usually harder than flying west. Morning "
                "daylight at your destination and a normal local bedtime speed it up.", ("amount", "tip", "plain", "pos", "normal"))],
     "yes": "Very likely, if you've crossed time zones: your body clock takes about a day per time zone to catch up. "
            "Get morning daylight, eat and sleep on local time, and keep any nap under 30 minutes.",
     "tip": "Switch to local time as soon as you land: get morning daylight, stay up until a normal local bedtime "
            "(a nap under 30 minutes is fine), and drink water rather than alcohol on the flight. A small dose of "
            "melatonin at local bedtime helps after flying east.",
     "follow": "How many time zones are you crossing?"},

    {"id": "sleep.shift_work", "kind": "harm",
     "ask": r"night shifts?|shift work\w*|shifts|work(?:ing)? nights|night work|graveyard shift|rotating shifts?"
            r"|sleep(?:ing)? during the day|day sleep\w*|sleep in the day",
     # "Should I sleep right after my night shift or wait until later?"
     "keyed": [(r"(?:right|straight|as soon as|soon|directly|immediately) (?:\w+ ){0,3}(?:after|when) (?:\w+ ){0,3}"
                r"(?:shifts?|work|get home|getting home)|(?:wait|stay up|staying up) (?:\w+ ){0,3}(?:until|till)"
                r"|(?:morning|afternoon) or (?:\w+ ){0,2}(?:afternoon|evening)",
                "Sleep soon after you get home: going to bed within an hour or two of the shift, in a dark, cool room, "
                "gives you the longest, deepest block, while staying up into the afternoon usually cuts it short. If "
                "one block doesn't last, split it: 4 to 5 hours after the shift and a nap before the next one.",
                ("pos", "plain", "choice", "pick", "best", "tip", "neg", "normal", "amount")),
               # "I've worked nights for years. Is it bad for my health in the long run?"
               (r"health\w*|unhealthy|long (?:term|run)|cancer|diabetes|heart|weight|lifespan|life expectancy"
                r"|shorten\w*|(?:health )?risks?|damag\w*",
                "Working nights for years does take a toll: it's linked to higher risks of weight gain, type 2 "
                "diabetes, heart disease and stomach problems, mostly because your body clock never fully adjusts and "
                "sleep stays short. A fixed sleep block, regular meals instead of grazing all night, daylight on days "
                "off and a yearly check-up cut the risk.",
                ("neg", "affect", "plain", "pos", "normal", "what", "why", "blame", "quit"))] + SHIFT_CELLS[:1],
     "yes": "Very likely: night shifts work against your body clock, which wants you awake in daylight, so day sleep "
            "is usually shorter and lighter. Blackout curtains, earplugs, sunglasses on the way home and the same "
            "sleep times on days off help most.",
     "tip": "Sleep in one main block as soon as you get home, in a dark, cool room with blackout curtains and "
            "earplugs, and wear sunglasses on the way home so morning light doesn't wake your brain up. Keep "
            "caffeine to the first half of your shift.",
     "follow": "Are your shifts fixed nights or rotating?"},
]
