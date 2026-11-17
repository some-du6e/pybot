"""Arts asks a definition can't answer: how a beginner gets better at drawing.

Art forms, movements, instruments and music terms are glossary terms (pybot/glossary/music_arts.py);
famous artists and composers belong to task #62 and who made a famous work to task #136."""

ENTRIES = [
    {"id": "hobbies.art.learn_drawing",
     "any": ["better at drawing", "learn to draw", "learn drawing", "learning to draw", "improve my drawing",
             "improve my drawings", "drawing tips", "tips for drawing", "start drawing", "get into drawing",
             "draw better", "practice drawing", "teach myself to draw", "good at drawing", "drawing skills",
             "learn how to draw"],
     "not": ["kid", "child", "toddler", "my son", "my daughter", "tablet", "ipad", "procreate", "digital", "app",
             "software", "anime", "manga", "portrait*", "face", "faces", "hands", "realistic", "cartoon*", "animal*",
             "horse", "cat", "dog", "blood", "bath", "conclusion*", "attention", "salary", "lottery", "straws",
             "curtains", "drapes", "cards"],
     "answers": ["Draw a little every day, even 15 minutes in a cheap sketchbook, and draw from real life: mugs, "
                 "shoes, your hand, a houseplant. Start by breaking objects into simple shapes like circles, boxes "
                 "and cylinders, then learn basic shading with one light source. Free courses like Drawabox, or "
                 "Proko's YouTube videos, give you a step-by-step path."]},

    {"id": "hobbies.music.learn_piano",
     "any": ["learning the piano", "learn piano", "learn the piano", "learn to play the piano", "learn to play piano",
             "start playing piano", "start playing the piano", "start learning piano", "start learning the piano",
             "teach myself piano", "teach myself the piano", "piano for beginners", "beginner piano",
             "learn how to play the piano", "learn how to play piano"],
     "not": ["kid", "child", "son", "daughter", "toddler", "buy", "which piano", "best piano", "recommend*", "how long",
             "too old", "adult"],
     "answers": ["Start with a keyboard that has weighted keys, ideally 88 but at least 61, learn where middle C is, and "
                 "practice simple pieces with each hand before putting them together. Fifteen to thirty minutes a day "
                 "beats one long weekly session, and even a few lessons with a teacher set up good hand position early; "
                 "apps like Simply Piano or free YouTube courses help between lessons."]},
]
