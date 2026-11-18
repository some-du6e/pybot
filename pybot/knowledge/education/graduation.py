"""Graduation: why caps and gowns, throwing caps, the hood, Pomp and Circumstance, the speech
and the party. What to wear to a graduation is a fashion entry; gifts are a family entry; the
tassel is the fallback topic edu.graduation."""

from .words import HOWTO

_WHY = ["why", "significance", "meaning", "mean", "means", "symbol*", "tradition", "origin", "purpose", "history",
        "where did", "how did", "started", "start", "point of", "reason"]
_GRAD = ["graduation", "graduations", "graduate", "graduates", "graduating", "commencement", "grads"]

_TASSEL_HOW = ("which side", "what side", "which way", "left or right", "right or left", "start on", "starts on",
               "goes on", "go on", "supposed to go", "where does", "where do", "when do i move", "when do we move",
               "when do you move", "when to move", "when should i move", "do i move", "do we move")


def _tassel(turn, ctx):
    padded = " %s " % turn.text
    if any(" %s " % p in padded for p in _TASSEL_HOW):
        return ("It starts on the right side of your cap, then moves to the left when the speaker cues the class, "
                "usually all together right after the degrees or diplomas are conferred; some schools have you "
                "switch it as you cross the stage. If you already hold a degree, it often sits on the left from "
                "the start. Your rehearsal will confirm your school's cue.")
    return ("Moving the tassel marks the moment you officially become a graduate: you start with it on the right "
            "side of the cap and switch it to the left, usually all together once the degrees or diplomas are "
            "conferred. Graduates who already hold a degree, like master's students, often wear it on the left "
            "from the start.")


ENTRIES = [
    {"id": "education.graduation.cap_and_gown",
     "any": ["cap and gown", "caps and gowns", "graduation gown", "graduation gowns", "graduation robe",
             "graduation robes", "mortarboard", "academic dress", "academic regalia", "regalia",
             "wearing caps and gowns", "wear caps and gowns", "wearing a cap and gown", "wear a cap and gown",
             "tradition of wearing"],
     "also": [_WHY],
     "weight": 0.1,  # a why-ask about the gown, which the what-to-wear entry also matches
     "not": ["throw", "throwing", "toss", "tossing", "under", "wear under", "decorate", "decorating", "buy", "rent",
             "where can i", "cost"],
     "answers": ["Caps and gowns go back to medieval European universities in the 1100s and 1200s, where scholars, "
                 "many of them clergy, wore long robes and hoods to stay warm in cold stone buildings. Today the "
                 "outfit marks academic achievement, and since everyone wears the same thing, it puts every graduate "
                 "on equal footing."]},
    {"id": "education.graduation.tassel",
     "any": ["tassel", "tassels", "turning the tassel", "turn the tassel", "move the tassel", "moving the tassel",
             "flip the tassel", "flipping the tassel", "switch the tassel", "move my tassel", "turn my tassel"],
     "not": ["earring*", "loafer*", "corn", "curtain*", "pillow*", "bag", "purse", "keychain", "diy", "make a tassel",
             "making tassels", "yarn", "decorat*"],
     "answers": [_tassel]},
    {"id": "education.graduation.throw_caps",
     "any": ["throw their caps", "throw caps", "throwing caps", "throw their hats", "throw hats", "toss their caps",
             "toss caps", "tossing caps", "caps in the air", "hats in the air", "cap toss", "cap in the air"],
     # Hockey fans throw hats on the ice after a hat trick.
     "not": ["ice", "hockey", "rink", "hat trick", "nhl", "fans", "goal", "goals"],
     "answers": ["The tradition is usually traced to the US Naval Academy in 1912: at graduation the midshipmen became "
                 "officers and were issued new officers' hats, so they no longer needed their old caps and threw them "
                 "in the air. Other schools copied it as a joyful way to celebrate finishing."]},
    {"id": "education.graduation.hood",
     "any": ["hood", "hoods", "hooding", "hooding ceremony", "graduation hood", "academic hood"],
     "also": [_GRAD + ["master's", "masters", "doctorate", "phd", "doctoral", "degree", "gown"]],
     "not": ["car", "engine", "jacket", "hoodie", "neighborhood", "kitchen", "range hood", "stove"],
     "answers": ["The hood shows your degree and field: master's and doctoral graduates wear one, and faculty often "
                 "place it over your head during a hooding ceremony. The velvet trim's color names the field, like "
                 "light blue for education, golden yellow for science and drab for business, and the satin lining "
                 "shows your university's colors."]},
    {"id": "education.graduation.pomp",
     "any": ["pomp and circumstance", "graduation song", "graduation music", "graduation march"],
     "answers": ["The usual march is Pomp and Circumstance March No. 1 by the English composer Edward Elgar, written in "
                 "1901. It became the US graduation tune after Yale played it in 1905 when Elgar received an honorary "
                 "degree there, and other schools soon followed."]},
    {"id": "education.graduation.speech",
     "any": ["graduation speech", "commencement speech", "commencement address", "valedictorian speech",
             "graduation address", "speech at graduation", "speech at my graduation", "speak at graduation",
             "salutatorian speech", "tips for a graduation speech", "tips for my graduation speech",
             "give a graduation speech", "giving a graduation speech", "write a graduation speech",
             "writing a graduation speech", "writing my graduation speech", "my graduation speech"],
     "also": [HOWTO + ["write", "writing", "give", "giving", "start", "begin", "good", "great", "nervous", "ideas",
                       "about", "what to say", "say"]],
     "answers": ["Keep it to about five minutes and build it around one idea, like a lesson your class learned "
                 "together. Open with a short story or memory everyone shares, thank the teachers and families "
                 "briefly, add a light joke or two, and end with a hopeful send-off. Practice it out loud until you "
                 "only need a glance at your notes."]},
    {"id": "education.graduation.party",
     "any": ["graduation party", "graduation parties", "grad party", "grad parties", "graduation open house",
             "graduation celebration", "graduation party ideas", "grad party ideas", "planning a graduation party",
             "plan a graduation party", "throw a graduation party", "throwing a graduation party",
             "host a graduation party", "hosting a graduation party", "graduation party for my"],
     "also": [HOWTO + ["ideas", "idea", "plan", "planning", "throw", "throwing", "host", "hosting", "theme",
                       "themes", "food", "decorations", "decor", "fun"]],
     "not": ["gift", "gifts", "present", "bring", "wear", "outfit", "dress"],
     "answers": ["Popular graduation party ideas are an open house in the backyard or a park, decorations in the "
                 "school colors, a photo board or slideshow from kindergarten to now, a taco or BBQ bar, and a card "
                 "box plus a table where guests write advice for the graduate. Send invitations three to four weeks "
                 "ahead and check the dates of classmates' parties."]},
    {"id": "education.graduation.traditions",
     "any": ["tradition", "traditions", "custom", "customs", "ritual", "rituals"],
     "also": [_GRAD],
     "not": ["why", "origin", "history", "where did", "how did", "started", "meaning", "significance"],
     "answers": ["Common graduation traditions are wearing a cap and gown, walking across the stage for the "
                 "diploma, moving the tassel from right to left, and tossing caps in the air at the end. Families "
                 "usually take photos of the graduate in cap and gown, give a card with money or a keepsake gift, "
                 "and throw a party or open house with a cake for the graduate."]},
]
