"""Dream themes and dream asks for pybot/modules/sleep_dreams.py.

THEMES: what a dream was about, found anywhere in the message ("I keep dreaming that I'm
falling"). First match wins, so narrow themes come first.

    {"id": "dreams.falling",
     "theme": r"falling|fell",     # regex, whole words, on the normalized message
     "not": r"fall(?:ing)? asleep", # optional: not this theme when this is in the message
     "text": "...",                 # opens with how common it is, then what it usually reflects
     "cultures": [(r"...", "...")]} # optional: what cultures make of the theme, for a dreams.cultures
                                    # ask; the first pair whose regex matches the dream answers

ASKS: dream asks with no theme ("Why do we dream?", "Why can't I remember my dreams?"),
matched on the ask clause and then the whole message, first match first.

    {"id": "dreams.recall", "ask": r"...", "text": "...", "stop": "..."}   # stop: optional,
                                                                           # for "how do I stop"
    Optional: "also": a second regex that must match too; "score": overrides 0.7 (0.74 for an
    ask that is the whole point of the message, above the sleep aspect table's 0.72). Rows with
    a higher score also answer before the how-to-stop advice ("Any tips?").
Keep each answer under about 300 characters and lead with the direct answer.
"""

THEMES = [
    {"id": "dreams.teeth",
     # "My uncle says losing a tooth in a dream is a bad omen. Is that a thing elsewhere too?"
     "cultures": [(r"teeth|tooth",
                   "Yes, it's one of the most widespread dream superstitions. In Chinese, Filipino, Mexican and Jewish "
                   "folk belief, losing teeth in a dream foretells a death in the family, and the ancient Greek dream "
                   "book of Artemidorus read teeth as relatives. Researchers today tie these dreams to stress, worry "
                   "about how you look or grinding your teeth.")],
     "theme": r"teeth|tooth",
     "text": "Dreams of losing your teeth rank among the most widespread there are, and they're usually tied to "
             "worry about how others see you, losing control, or a big change like a new job or a breakup. Stress "
             "and grinding your teeth at night can set them off too."},
    {"id": "dreams.chased",
     "theme": r"chas(?:e|ed|es|ing)|being followed|someone (?:is |was )?(?:after|following) me|hunted|run(?:ning)? away"
              r"|ran away",
     "text": "Being chased is one of the most common dream themes, and it usually reflects stress or anxiety, or "
             "something in your waking life you're trying to avoid, like a conflict, a decision or a deadline. "
             "Noticing what you're running from in the dream can be a useful clue."},
    {"id": "dreams.falling",
     "cultures": [(r"fall|falls|falling|fell|dropping|plummet\w*",
                   "Falling dreams turn up in every culture, and folk traditions mostly read them as a warning of a "
                   "setback, a loss of status or bad luck ahead. Psychologists see them instead as anxiety or "
                   "feeling out of control in waking life.")],
     "theme": r"fall|falls|falling|fell|dropping|plummet\w*",
     "not": r"fall(?:ing|s)? (?:back )?asleep|fell (?:back )?asleep|fall in love|falling in love|fell in love",
     "text": "Falling is one of the most common dream themes, and it's usually linked to feeling out of control, "
             "insecure or overwhelmed about something in your waking life, like work, money or a relationship."},
    {"id": "dreams.flying",
     "cultures": [(r"fl(?:y|ies|ying|ew|own)|float\w*|soar\w*",
                   "Flying dreams are mostly read as good omens: freedom, success or rising above a problem, and many "
                   "shamanic and Indigenous traditions see them as the spirit travelling while the body sleeps. "
                   "Psychologists link them to wanting freedom or feeling on top of things.")],
     "theme": r"fly|flying|flew|float\w*|soar\w*",
     "text": "Flying dreams are common and usually pleasant: they're often linked to a sense of freedom, confidence or "
             "rising above a problem. Struggling to stay up in the air can reflect feeling held back by something in "
             "your waking life."},
    {"id": "dreams.naked",
     "theme": r"naked|nude|no clothes|undressed|underwear|without (?:any )?clothes",
     "text": "Being naked in public is a very common dream theme, and it usually reflects feeling exposed, vulnerable "
             "or worried about being judged, often before a new job, a presentation or another situation where you "
             "feel on show."},
    {"id": "dreams.late",
     "theme": r"(?:being|running|was|am|were|i am|i was) late|late for|miss(?:ed|ing)? (?:a|the|my) (?:flight|plane"
              r"|train|bus|exam|test|meeting)|exams?|tests?|unprepared|forgot to study|(?:at|in|back (?:at|in)) school"
              r"|in class",
     "text": "Being late, missing a flight or sitting an exam you haven't studied for are classic stress dreams, and "
             "they usually reflect pressure or a fear of not measuring up in waking life. They're common before "
             "deadlines or big events, even years after school."},
    {"id": "dreams.death",
     "cultures": [(r"(?:dead|late|deceased|passed) (?:\w+ )?(?:grand\w*|mother|mom|mum|father|dad|parents?|relatives?"
                   r"|husband|wife|brother|sister|friend|aunt|uncle)|visit\w*|ancestors?|spirits?",
                   "Yes, many do: in Mexican, Chinese, Filipino and many African and Indigenous traditions, a dead "
                   "relative appearing in a dream is treated as a real visit, often bringing a message, a warning or "
                   "a sign they're at peace. Psychologists see these dreams as part of grieving and remembering."),
                  (r"die|dies|died|dying|death|dead|funeral|killed",
                   "Many cultures read it as a good sign rather than a warning: Chinese folk belief and old European "
                   "lore that 'dreams go by contraries' both say dreaming of a death means long life or a fresh "
                   "start. Psychologists agree it's rarely about real death, more often an ending or big change.")],
     "theme": r"die|dies|died|dying|death|dead|funeral|killed|kill(?:ing)? me",
     "text": "Dreams about death are common and rarely about actual dying: they usually stand for an ending or a big "
             "change, like a move, a new job or the end of a relationship. Dreaming about someone who has died is "
             "also a normal part of grief."},
    {"id": "dreams.cheating",
     "theme": r"cheat\w*|affair|unfaithful",
     "text": "Dreams about a partner cheating are common and usually reflect your own insecurities or a fear of being "
             "left out or let down, not a sign that it's happening. They often show up when you feel less connected "
             "or more stressed than usual."},
    {"id": "dreams.ex",
     "theme": r"(?:my|an|your|his|her|their|our) ex(?:es)?|exes|ex (?:boyfriend|girlfriend|husband|wife|partner)"
              r"|former (?:partner|boyfriend|girlfriend)|old (?:flame|boyfriend|girlfriend)",
     "text": "Dreaming about an ex is very common and rarely means you want them back: it usually reflects unfinished "
             "feelings, a lesson from that relationship, or something in your current life that echoes it."},
    {"id": "dreams.pregnancy",
     "cultures": [(r"pregnan\w*|bab(?:y|ies)|giving birth|gave birth",
                   "In many traditions, dreaming of pregnancy or a baby means something new is on its way, like a "
                   "project, money or good luck, and in Korea a conception dream, a taemong, is said to announce a "
                   "real pregnancy. Psychologists read these dreams as growth or a new phase in your life.")],
     "theme": r"pregnan\w*|giving birth|gave birth|having a baby",
     "text": "Pregnancy dreams are common and usually symbolic: they tend to stand for something new growing in your "
             "life, like a project, an idea or a change you're preparing for. Pregnant people also have them more "
             "often, along with more vivid dreams in general."},
    {"id": "dreams.drowning",
     "theme": r"drown\w*|flood\w*|tsunami|tidal wave|under ?water|waves?",
     "text": "Drowning and flood dreams are common, and they usually reflect feeling overwhelmed by emotions or by too "
             "much going on at once. Calm water in a dream tends to go with feeling settled, rough water with "
             "stress."},
    {"id": "dreams.lost",
     "theme": r"(?:was|am|were|got|getting|being|get|i am|i was|totally|completely) lost|lost in|can not find (?:my way"
              r"|the way|my car|my house|the exit)|could not find (?:my way|the way|the exit)|maze",
     "text": "Being lost in a dream is common and usually reflects feeling unsure of your direction in waking life, "
             "about a decision, a job or a relationship. It often shows up during transitions."},
    {"id": "dreams.trapped",
     "theme": r"trapped|stuck|locked in|can not (?:move|run|scream|speak|talk|escape)|could not (?:move|run|scream"
              r"|speak|escape)|frozen|paralys\w*|paralyz\w*",
     "text": "Feeling trapped or unable to move, run or scream in a dream is common: your body really is still during "
             "REM sleep, and the theme often reflects feeling stuck or powerless in waking life. If you wake unable "
             "to move for a few seconds, that's sleep paralysis, which is harmless."},
    {"id": "dreams.snakes",
     "cultures": [(r"snakes?",
                   "Snake dreams mean very different things around the world: in Hindu and several East Asian "
                   "traditions a snake can signal wisdom, good fortune or even a coming baby, while much European and "
                   "Christian folklore reads it as a hidden enemy or temptation. Psychologists usually link it to a "
                   "fear or a big change you're facing.")],
     "theme": r"snakes?|spiders?|insects?|bugs?|rats?",
     "text": "Snakes and spiders are common dream figures, and they're usually linked to a hidden fear or worry, or "
             "to someone or something in your life you don't trust. The feeling in the dream, fear or calm, says "
             "more than the animal itself."},
    {"id": "dreams.car",
     "theme": r"car crash\w*|crash(?:ed|ing)? (?:my |the |a |our )?car|(?:brakes|steering) (?:failed|failing|stopped"
              r"|would not|did not|were not)|lost control of (?:the|my) car|(?:car|bus|train) (?:went|was going) out of"
              r" control",
     "text": "Car dreams usually mirror how in control of your life you feel: failing brakes or a crash tend to show "
             "up when things seem to be moving too fast or slipping out of your hands, at work or at home."},
    {"id": "dreams.wedding",
     "theme": r"weddings?|getting married|got married|marry(?:ing)?|married",
     "text": "Wedding dreams are common and usually about commitment or a big decision rather than marriage itself; "
             "they often show up when you're taking on something new, like a job, a move or the next step in a "
             "relationship."},
    {"id": "dreams.attacked",
     "theme": r"attack(?:ed|ing)?|shot|stabbed|beat(?:en)? up|fight(?:ing)?|fought|war",
     "text": "Being attacked or caught in a fight is a common stress dream, and it usually reflects feeling "
             "threatened, criticized or under pressure in waking life. It often fades once that conflict or worry is "
             "dealt with."},
    {"id": "dreams.monsters",
     "theme": r"monsters?|zombies?|demons?|ghosts?|intruders?|someone in my (?:house|room)|break(?:ing)? in",
     "text": "Monsters, intruders and ghosts are classic nightmare figures, and they usually stand for stress, fear or "
             "a problem you'd rather not face. They're more common when you're anxious, short on sleep or watched "
             "something scary before bed."},
]

ASKS = [
    # "Is it true that if you hit the ground in a falling dream you die?", "Why do I always wake up right
    # before I land?": the myth and the jolt, whatever theme the rest of the sentence tells
    {"id": "dreams.die_myth", "score": 0.74,
     "ask": r"die (?:in real life|for real|in your sleep|in real)|(?:if|when) you die in (?:a |your )?dreams?"
            r"|(?:die|dying|died) in (?:a |your |my )?dreams? (?:\w+ ){0,3}(?:real life|for real|die)"
            r"|(?:hit|hitting|hits|land|landing|lands) the (?:ground|bottom|floor) (?:\w+ ){0,6}(?:die|dies|dead|death"
            r"|kill\w*)",
     "text": "No, that's a myth: plenty of people dream they hit the ground, or even die, and wake up fine. Most "
             "falling dreams end just before you land because the shock jolts you awake, often with a twitch called "
             "a hypnic jerk, which is likely how the story caught on."},
    {"id": "dreams.landing", "score": 0.74,
     "ask": r"(?:hit|hitting|hits|land|landing|lands|reach|reaching) the (?:ground|bottom|floor)|before (?:i|you|we)"
            r" (?:hit|land)",
     "text": "The shock of falling in the dream jolts you awake, often with a twitch called a hypnic jerk, so most "
             "people surface just before they land. Some do dream they hit the ground and wake up fine, so the old "
             "idea that landing would kill you is only a myth."},
    # "I started a dream journal but most mornings I remember nothing. Is that normal?"
    {"id": "dreams.journal_blank", "score": 0.74,
     "ask": r"(?:can not|cannot|do not|never|barely|hardly|rarely|seldom|not) (?:\w+ ){0,2}(?:remember\w*|recall\w*)"
            r"|(?:remember|recall) (?:nothing|anything)|nothing to (?:write|record|jot)|blank (?:pages?|mornings?)"
            r"|(?:forget|forgot|forgotten) (?:them |it |everything |it all )?(?:by|before)",
     "also": r"journal\w*|diar(?:y|ies)|notebooks?|logs?|writ\w*|jot\w*|record\w*",
     "text": "That's normal at first: everyone dreams several times a night, but recall builds with practice over a "
             "week or two. Write something every morning, even just a feeling or 'nothing', lie still for a minute "
             "before you move, and tell yourself as you drift off that you'll remember."},
    {"id": "dreams.lucid", "score": 0.74,
     "ask": r"lucid|control (?:\w+ ){0,2}(?:dreams?|dreaming)|control what (?:i|you|we) dream\w*|(?:know|aware|realiz\w*"
            r"|realis\w*) (?:that )?(?:i am|you are|we are) dreaming",
     "text": "To try lucid dreaming, keep a dream journal, do reality checks during the day, like asking yourself "
             "whether you're dreaming, and tell yourself as you fall asleep that you'll notice when you're "
             "dreaming. Waking after 5 to 6 hours and then going back to sleep helps too."},
    # "I'm thinking about starting a dream journal", "Should I write down my dreams?": the plan is the
    # point even when the message also says the user sleeps badly, so it outranks the sleep aspect table.
    {"id": "dreams.journal", "score": 0.74,
     "ask": r"dream (?:journals?|diar(?:y|ies)|logs?|notebooks?|notes)|journal\w*|diar(?:y|ies)"
            r"|(?:write|writing|wrote|jot|jotting|record|recording|log|logging|track|tracking|keep track of|note"
            r"|noting) (?:down )?(?:all )?(?:of )?(?:my |your |the |their |our )?dreams?",
     "text": "A dream journal is a great idea: keep a notebook by the bed and write down whatever you remember as "
             "soon as you wake, before you check your phone. Within a few weeks you'll recall more and start to "
             "spot recurring themes and feelings, and noting your bedtime and wake time too shows your sleep "
             "patterns."},
    {"id": "dreams.cultures",
     "ask": r"cultures?|cultural\w*|ancient|histor\w*|traditions?|traditional\w*|religions?|religious|egypt\w*"
            r"|greeks?|greece|romans?|native americans?|indigenous|aborigin\w*|folklore|myths?|mytholog\w*"
            r"|around the world|other countries|different countries|other societies|spiritual\w*",
     "also": r"believ\w*|beliefs?|think|thought|view\w*|see|saw|interpret\w*|mean|meant|meaning|say|said|explain\w*"
             r"|perspectives?|ideas?|differ\w*|different|same|similar|treat\w*|feel|felt|understand\w*|value\w*",
     "text": "Beliefs about dreams vary a lot between cultures. Many Native American and Aboriginal Australian "
             "traditions treat them as guidance from ancestors and spirits, while the ancient Egyptians and Greeks "
             "saw them as signs from the gods that could foretell what was coming. Modern science links them to "
             "memory and emotion."},
    {"id": "dreams.theories",
     "ask": r"freud(?:'s|s|ian)?|jung(?:'s|s)?|jungian|psychoanaly\w*|psychologists?|psychologists'|psychology",
     "text": "Freud saw dreams as disguised wishes and fears from the unconscious, while Jung saw them as messages "
             "from the unconscious, full of shared symbols, that help balance the mind. Modern research mostly "
             "links dreaming to processing memories and emotions rather than hidden codes."},
    {"id": "dreams.future",
     "ask": r"predict\w*|the future|premonitions?|prophe\w*|psychic\w*|deja vu|foresee\w*|foretell\w*|omens?"
            r"|warnings?|happen in real life",
     "text": "There's no scientific evidence that dreams predict the future. They're built from your memories, "
             "worries and hopes, so a dream can seem to come true when it reflects something you already expected "
             "or sensed, and we tend to remember the hits and forget the misses."},
    {"id": "dreams.food", "score": 0.74,
     "ask": r"cheese|spicy (?:food|meals?)|eat\w* (?:\w+ ){0,3}(?:before bed|late|at night)|late (?:night )?(?:snacks?|meals?"
            r"|dinners?)|heavy (?:meals?|dinners?)",
     "text": "Not really: no study shows cheese itself gives you nightmares. A big or spicy meal late in the evening "
             "can make your sleep lighter and more broken, though, so you wake during dreams more often and remember "
             "the strange ones."},
    {"id": "dreams.blind",
     "ask": r"blind",
     "text": "Yes, but not always in pictures: people born blind dream in sounds, touch, smell and feelings, while "
             "people who lost their sight later in life often still see images in their dreams for years."},
    {"id": "dreams.colour",
     "ask": r"black and white|in colou?rs?|colou?r dreams?|grayscale|greyscale",
     "text": "Most people dream in color, but about 1 in 8 say they often dream in black and white, and that share is "
             "higher among people who grew up with black-and-white TV, so it's nothing unusual."},
    {"id": "dreams.length",
     "ask": r"how long (?:do|does|did|can|will) (?:a |my |your |our )?(?:dreams?|nightmares?) (?:\w+ )?(?:last|take|go on)"
            r"|how long (?:is|are) (?:a |my )?(?:dreams?|nightmares?)|(?:dreams?|nightmares?) (?:only )?last\w*"
            r"|length of (?:a )?dreams?",
     "text": "Dreams play out in roughly real time: a REM period lasts about 10 minutes early in the night and up to 30 "
             "to 60 minutes near morning, and you have four to six of them a night, so a long dream really can last "
             "a while."},
    {"id": "dreams.faces",
     "ask": r"(?:faces?|people|person|someone|strangers?) (?:\w+ ){0,3}(?:never (?:seen|met)|do not know)|strangers?",
     "text": "Probably not a brand-new face: your brain builds dream characters from faces you've seen, even in passing "
             "on the street or a screen, so a stranger in a dream is usually a mix of real faces you don't consciously "
             "remember."},
    # "Does everyone dream?", "Do some people not dream at all?", "Is it normal to dream every night?",
    # "How many dreams do we have a night?" (before recall and recurring, which read "every night" as a repeat)
    {"id": "dreams.everyone",
     "ask": r"(?:everyone|everybody|every person|all people|we all|people all) (?:\w+ ){0,2}dreams?"
            r"|(?:people|person|someone|anyone|some people|you|i|he|she) (?:\w+ ){0,2}(?:not|never) dream"
            r"(?! about| of| that)(?: at all)?"
            r"|(?:not|never|stopped|stop) (?:\w+ ){0,2}dreaming(?: at all)?|(?:not|never) dream at all"
            r"|(?:normal|common|okay|ok|possible|healthy) to dream (?:every|each|all) (?:single )?night"
            r"|(?:do|does|can) (?:\w+ ){0,2}dream (?:every|each) (?:single )?night"
            r"|how many dreams|how often (?:do|does) (?:\w+ ){0,2}dream",
     "text": "Everyone dreams, usually four to six times a night, mostly in REM sleep. People who say they never "
             "dream just don't remember: you only recall a dream if you wake during or right after it, so most fade "
             "within minutes. Some medicines, alcohol and short sleep cut REM and make dreams rarer."},
    {"id": "dreams.recall",
     "ask": r"remember\w*|forget\w*|forgot\w*|recall\w*",
     "text": "Most dreams fade within minutes of waking because the brain doesn't store them well, so forgetting them "
             "is normal. To remember more, keep a notebook by the bed, lie still for a moment when you wake and "
             "write down whatever you recall straight away."},
    {"id": "dreams.nightmares",
     "ask": r"nightmares?|bad dreams?|scary dreams?|disturbing dreams?|night terrors?",
     "text": "Nightmares are common, especially during stress, after a scary film or late meal, when you're short on "
             "sleep, or with some medicines. A calm wind-down, no screens or alcohol before bed and talking through "
             "what's worrying you make them less frequent.",
     "stop": "Wind down calmly before bed, skip alcohol, heavy meals and scary shows late in the evening, and keep a "
             "regular sleep schedule. For a nightmare that repeats, write it down and imagine a new, calmer ending "
             "while awake; if they persist, a doctor or therapist can help."},
    {"id": "dreams.recurring",
     "ask": r"recurring|same dream|same nightmare|(?:keep|keeps|kept) (?:having|getting|dreaming)|again and again"
            r"|over and over|every night|for (?:weeks|months|years)",
     "text": "Recurring dreams usually point to an unresolved worry or stress in your waking life; the theme often "
             "hints at what it is. They tend to fade once the issue is dealt with or the stress eases.",
     "stop": "Recurring dreams usually fade once the stress behind them eases. Writing the dream down and imagining "
             "a new, calmer ending while awake helps, as do a calm wind-down and a regular schedule; if they're "
             "upsetting and persistent, a therapist can help."},
    {"id": "dreams.vivid",
     "ask": r"vivid|realistic|so real|(?:so|really|very|incredibly|super|too) (?:\w+ )?real|lifelike|intense|weird"
            r"|strange|crazy|bizarre|odd",
     "text": "Vivid or strange dreams are normal: they happen in REM sleep, when the brain mixes memories and "
             "feelings from the day in odd ways. They get more intense with stress, sleep loss, alcohol wearing off, "
             "pregnancy and some medicines, including melatonin."},
    {"id": "dreams.why",
     "ask": r"why do (?:we|people|humans|you|i) (?:even )?dream|why we dream|purpose of (?:dreams?|dreaming)"
            r"|what are dreams"
            r"|how do dreams work|where do dreams come from|what causes dreams|why do dreams happen",
     "text": "Nobody knows for sure, but dreams seem to help the brain sort and store memories and process emotions "
             "from the day. Most vivid dreams happen in REM sleep, and everyone dreams several times a night, even "
             "people who say they never do."},
    {"id": "dreams.meaning",
     "ask": r"mean|means|meaning|meanings|symboli[sz]\w*|signif\w*|interpret\w*|tell me something|a sign"
            r"|trying to tell",
     "text": "Dreams usually reflect what's on your mind: stress, worries, hopes and leftovers from the day, mixed up "
             "in odd ways. The feeling in a dream is often a better clue than the details, and recurring dreams "
             "tend to point to something unresolved."},
]
