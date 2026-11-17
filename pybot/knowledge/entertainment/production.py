"""How a concert is put on: "I'm going to a concert and I was wondering about the sound system they use", "How
do concert lights work?", "Why do singers wear earpieces?", "How do they set up a stadium stage?", "Do
singers lip-sync at concerts?". These used to get the concert ticket tips (the ent.concerts fallback) or the
ask-for-details reply. Soundcheck, encores and tours are stage_facts.py's; how loud a concert is and what
to bring are the venues tables'."""

_CONCERT = ["concert", "concerts", "gig", "gigs", "tour", "tours", "festival", "festivals", "stadium*", "arena*",
            "live music", "live show*", "on stage", "stage", "band", "bands", "singer", "singers", "performer*",
            "musician*"]

_HOW = ["what", "how", "why", "which", "wondering", "wonder", "curious", "do they", "does it", "kind of", "type of",
        "use", "used", "uses", "work", "works", "called", "about"]

# What to wear or bring to a show is the venues tables' ask, whatever the show has in it.
_NOT_OUTING = ["wear", "wearing", "outfit*", "dress", "dressed", "clothes", "clothing", "shoes", "bring", "pack",
               "packing", "allowed", "tent*", "camp*", "chair*", "blanket*", "parking", "group chat*"]

_NOT_GEAR_BUY = _NOT_OUTING + ["buy", "buying", "budget", "for my", "my band", "home", "my room", "car", "bluetooth", "party",
                 "rent", "renting", "wedding", "church", "school play", "earplug*", "hearing", "deaf"]

ENTRIES = [
    {"id": "ent.production.concert_sound",
     "any": ["sound system*", "speaker*", "pa system*", "line array*", "subwoofer*", "sound equipment",
             "audio equipment", "audio system*", "sound setup", "sound set up", "mixing desk*", "mixing board*",
             "sound board*", "soundboard*", "good sound", "sound so good", "sound so clear", "sound quality",
             "acoustics", "amplifier*", "amps"],
     "also": [_CONCERT, _HOW],
     "not": _NOT_GEAR_BUY + ["guest speaker*", "keynote", "motivational speaker*", "public speaker*"],
     "focus": [["sound*", "speaker*", "audio", "acoustics", "amplifier*", "amps", "mix*", "pa system*", "line array*",
                "subwoofer*", "soundboard*"]],
     "weight": 0.1,
     "answers": ["Most big concerts use a line array system: tall, curved columns of speakers hung on each side of "
                 "the stage that throw clear, even sound all the way to the back, plus stacks of subwoofers for the "
                 "bass and delay speakers further out in big fields. A front-of-house engineer mixes it live from a "
                 "desk in the crowd, on gear from makers like L-Acoustics, d&b audiotechnik and Meyer Sound."],
     "ask": ""},
    {"id": "ent.production.concert_lighting",
     "any": ["lights", "lighting", "light show*", "lighting rig*", "spotlight*", "lasers", "laser show*",
             "led screen*", "led wall*", "video screen*", "big screens", "visuals", "pyro", "pyrotechnic*", "fireworks",
             "flames", "confetti", "fog machine*", "smoke machine*", "haze", "stage effects", "special effects"],
     "also": [_CONCERT, _HOW],
     "not": _NOT_GEAR_BUY + ["phone", "flashlight*", "christmas lights", "fairy lights", "allowed", "bring"],
     "focus": [["light*", "laser*", "led", "screen*", "visuals", "pyro*", "fireworks", "flames", "confetti", "fog",
                "smoke", "haze", "effects", "spotlight*"]],
     "weight": 0.1,
     "answers": ["Concert lighting is designed ahead by a lighting designer and run from a console at the "
                 "front-of-house desk, with cues for every song, often triggered by timecode so they lock to the "
                 "music. Rigs mix moving-head lights, LED video walls, lasers and haze that makes the beams "
                 "visible, and big tours add pyrotechnics, flames and confetti cannons run by licensed crews."],
     "ask": ""},
    {"id": "ent.production.in_ear_monitors",
     "any": ["earpiece*", "ear piece*", "in ear monitor*", "in ears", "ear monitor*", "things in their ears",
             "thing in their ear", "in their ears", "in his ears", "in her ears", "in their ear", "singers ears", "musicians ears",
             "ears on stage", "ear on stage", "stage monitor*",
             "monitor speaker*", "monitor mix*", "wedges", "earbuds on stage", "headphones on stage"],
     "also": [["singer*", "musician*", "band", "bands", "on stage", "stage", "perform*", "concert*", "artist",
               "artists", "drummer*", "guitarist*", "rapper*", "pop star*", "gig", "gigs", "tour"]],
     "not": _NOT_OUTING + ["infection*", "wax", "ear pain", "hearing aid*", "my ear", "my ears", "earring*", "piercing*"],
     "focus": [["earpiece*", "ear piece*", "ear", "ears", "monitor*", "wedges", "earbuds", "headphones"]],
     "weight": 0.1,
     "answers": ["Those earpieces are in-ear monitors: custom-molded earphones that feed each singer or player their "
                 "own mix of the band, a click track and their own voice, so they stay in tune and in time over the "
                 "crowd and the big speakers. They also protect their hearing, and a monitor engineer at the side of "
                 "the stage adjusts every musician's mix live."],
     "ask": ""},
    {"id": "ent.production.stage_setup",
     "any": ["set up the stage", "set up a stage", "setting up the stage", "setting up a stage", "stage set up",
             "stage setup", "build the stage", "build a stage", "building the stage", "stage built", "stages built",
             "load in", "load out", "set up for a concert", "set up a concert", "take down the stage",
             "tear down", "teardown", "assemble the stage", "stage construction", "build a concert stage",
             "to set up", "set up a stadium", "set up a concert", "set up the concert", "set up concert stage*"],
     "also": [["concert", "concerts", "tour", "tours", "stadium*", "arena*", "show", "shows", "festival*", "band",
               "bands", "gig", "gigs"]],
     "not": _NOT_OUTING + ["home", "school play", "wedding", "my band", "church"],
     "focus": [["set up", "setup", "setting up", "build*", "built", "load in", "load out", "tear down", "teardown",
                "assemble", "construction", "take down"]],
     "weight": 0.1,
     "answers": ["Big stadium tours often carry two or three identical steel stages that leapfrog between cities, "
                 "because building one takes several days. Local riggers and stagehands hang the lights and "
                 "speakers from the roof or a steel frame, the band's own gear goes in on show day, and after the "
                 "encore everything comes down overnight and rolls out in dozens of trucks."],
     "ask": ""},
    {"id": "ent.production.live_or_recorded",
     "any": ["lip sync*", "lip synch*", "lipsync*", "live or recorded", "recorded or live", "live or prerecorded",
             "backing track*", "playback", "pre recorded", "prerecorded", "really singing", "actually singing",
             "really sing", "actually sing", "singing live", "sing live", "really live", "actually live"],
     "also": [_CONCERT + ["halftime show*", "award show*", "performance*"]],
     "not": _NOT_OUTING + ["karaoke", "app", "tiktok", "lip sync battle*", "stream", "streaming", "livestream*"],
     "focus": [["lip sync*", "lip synch*", "lipsync*", "live", "recorded", "prerecorded", "pre recorded",
                "backing track*", "playback", "singing", "sing"]],
     "weight": 0.1,
     "answers": ["Most concerts really are live: the band plays and the singer sings into a real microphone, mixed "
                 "on the spot. Many pop shows add backing tracks for extra harmonies, synths or effects, a few "
                 "dance-heavy performers lip-sync parts, and TV events like the Super Bowl halftime show often use "
                 "prerecorded music to be safe."],
     "ask": ""},
]
