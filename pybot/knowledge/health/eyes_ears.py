"""Health: earaches and ear infections, and pink eye.

Cleaning ears and earwax belong to school.health.clean_ears, ringing ears to
school.sound.ears_ringing, popping ears on a plane to the travel entries, and screen eye strain to
technology.howto.eye_strain.
"""

from ._shared import CHILDREN, PETS


def _ear(turn, ctx):
    if turn.has_any(CHILDREN):
        return ("Ear infections are very common in young children and often clear up in 2 to 3 days. Children's "
                "paracetamol or ibuprofen and a warm cloth over the ear ease the pain, and sleeping with the head "
                "raised helps. See a doctor if it lasts more than 2 to 3 days, there's a high fever or fluid coming "
                "out, or the child is under 6 months.")
    return ("Most ear infections clear up on their own in 2 to 3 days: rest, a warm or cool cloth over the ear, and "
            "paracetamol or ibuprofen for the pain help, and skip cotton buds or drops unless a doctor suggests them. "
            "See a doctor if it's not better after 3 days, or you have a high fever, fluid or pus coming out, "
            "swelling behind the ear or hearing loss.")


ENTRIES = [
    {"id": "health.ear.ache",
     "any": ["ear infection*", "earache*", "ear ache*", "ear hurts", "ears hurt", "ear pain", "pain in my ear",
             "ear is sore", "sore ear", "swimmer's ear", "swimmers ear", "ear is throbbing", "ear is killing me",
             "pulling at his ear", "pulling at her ear", "tugging at his ear", "tugging at her ear"],
     "not": PETS + ["earwax", "ear wax", "clean my ears", "plane", "flight", "flying", "airplane", "headphone*",
                    "earbud*", "music", "concert", "loud", "pierc*", "earring*"],
     "answers": [_ear],
     "ask": ""},
    {"id": "health.eye.pink_eye",
     "any": ["pink eye", "pinkeye", "conjunctivitis", "eye is crusty", "eyes are crusty", "crusty eye*",
             "goopy eye*", "eye discharge", "eye is goopy", "eye is red and itchy", "red itchy eye*",
             "eyes are red and itchy", "eye infection*"],
     "not": PETS + ["contact lens solution", "makeup", "mascara", "eyeliner"],
     "answers": ["Pink eye is usually viral and clears up by itself in one to two weeks; thick yellow or green "
                 "discharge points to bacteria, which antibiotic drops treat. Wipe the eye from the inside out with "
                 "a clean damp cloth, use cool compresses, skip contact lenses and wash your hands often, since it "
                 "spreads easily while the eye is red and weepy. See a doctor for eye pain, light sensitivity or "
                 "blurred vision."],
     "ask": ""},
]
