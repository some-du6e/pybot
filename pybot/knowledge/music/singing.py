"""Singing asks the hobby_talk singing row (take, start, hard, high notes) doesn't answer:
finding your range, singing in tune, voice cracks, what to drink, performance nerves, choirs.
Definitions of voice types and registers are glossary/music_terms.py."""

ENTRIES = [
    {"id": "music.singing.improve",
     "any": ["better at singing", "better singer", "improve my singing", "improve my voice", "sing better",
             "singing better", "improve singing", "improve at singing", "improve my vocals", "better vocals",
             "good at singing", "good singer"],
     "not": ["high notes", "range", "choir", "stage fright", "nervous"],
     "ask": "What kind of songs do you like to sing?",
     "answers": ["Warm up for five minutes with humming and lip trills, breathe low from your belly, and practice a "
                 "little every day with songs in a comfortable range. Record yourself to hear what to fix, match "
                 "pitch with a piano or app, and a few lessons with a voice teacher speed things up a lot."]},
    {"id": "music.singing.find_range",
     "any": ["vocal range", "singing range", "voice range", "my range", "voice type", "my voice type"],
     "also": [["find", "figure out", "know", "test", "what is my", "how do i", "determine", "check", "work out",
               "tell"]],
     "ask": "",
     "answers": ["Play notes on a piano or a free app like Vocal Pitch Monitor and sing down from a comfortable note to "
                 "the lowest one you can hold clearly, then up to the highest without straining. Most people span "
                 "about one and a half to two octaves; women are usually soprano, mezzo or alto, men tenor, baritone "
                 "or bass."]},
    {"id": "music.singing.in_tune",
     "any": ["tone deaf", "tone deafness", "amusia", "sing off key", "sing out of tune", "singing off key",
             "singing out of tune", "sing in tune", "singing in tune", "sing on key", "singing on key", "pitchy",
             "sing on pitch", "singing on pitch", "sing flat", "singing flat"],
     "also": [["know if", "am i", "how do i know", "test", "can i", "fix", "help", "improve", "learn", "why", "how",
               "possible", "can a", "can someone", "can people", "really", "think i", "tell"]],
     "ask": "",
     "answers": ["Real tone deafness is rare, only about 1 to 4% of people, and if you can tell when someone else sings "
                 "off key, you almost certainly aren't. Singing out of tune is usually untrained pitch matching: match "
                 "single notes from a piano or app, record yourself, and it improves within weeks."]},
    {"id": "music.singing.voice_cracks",
     "any": ["voice cracks", "voice crack", "voice breaks", "voice keeps cracking", "voice cracking", "voice cracked",
             "voice keeps breaking", "voice flips"],
     "also": [["sing*", "high notes", "song*", "karaoke", "choir"]],
     "ask": "",
     "answers": ["Your voice cracks when it flips suddenly from chest voice to head voice, usually because you push "
                 "too much air or tension into a note near the break. Warm up first, sing those notes a little "
                 "lighter, and practice sliding through the break with lip trills or sirens so the two registers "
                 "blend."]},
    {"id": "music.singing.drinks",
     "any": ["drink", "drinks", "drinking", "eat", "eating", "avoid", "tea", "honey", "water", "food", "foods"],
     "also": [["before singing", "before i sing", "before you sing", "before a performance", "before performing",
               "for singing", "for my voice", "for your voice", "for the voice", "good for singing",
               "singers drink", "singers eat", "for singers", "for a singer", "vocal cords", "before a gig",
               "before karaoke", "before choir"]],
     "not": ["sore throat", "cold", "flu", "sick", "lost my voice", "laryngitis"],
     "ask": "",
     "answers": ["Room-temperature water is best, sipped through the day, since it takes hours to hydrate your vocal "
                 "folds, and warm herbal tea with honey is soothing too. Skip alcohol, lots of caffeine, ice-cold "
                 "drinks and heavy dairy just before singing, which dry out your throat or thicken mucus."]},
    {"id": "music.singing.stage_fright",
     "any": ["stage fright", "nervous", "nerves", "anxiety", "anxious", "scared", "afraid", "shy", "freeze up",
             "panic"],
     "also": [["sing*", "perform*", "recital", "on stage", "audition*", "karaoke", "play in front", "playing in front",
               "open mic", "talent show"]],
     "not": ["public speaking", "presentation*", "speech", "interview*", "date"],
     "ask": "What are you getting ready to perform?",
     "weight": 0.05,
     "answers": ["Nerves before performing are normal, even for pros. Rehearse until the piece is automatic, then try "
                 "it in front of one or two friends before bigger crowds; just before you go on, take slow breaths "
                 "with long exhales and warm up. On stage, focus on the music rather than the faces, since most of "
                 "the audience is rooting for you."]},
    {"id": "music.singing.choir",
     "any": ["choir", "choirs", "chorus", "a cappella group", "glee club", "barbershop"],
     "also": [["join*", "joining", "audition*", "first rehearsal", "tips", "new to", "starting", "start", "advice",
               "nervous", "first time", "beginner*"]],
     "ask": "Do you know which part you'll sing?",
     "weight": 0.12,
     "answers": ["Choirs are a great way to learn: bring a pencil to mark your music, sit near strong singers in your "
                 "section, and listen as much as you sing. Learn your part at home with rehearsal tracks or a piano "
                 "app, warm up before rehearsal, and don't worry if you can't read music yet; plenty of members "
                 "learn by ear."]},
]
