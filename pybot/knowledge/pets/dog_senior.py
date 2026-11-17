"""Older dogs, one ask at a time: end of life, confusion at night (cognitive dysfunction), hearing
and sight loss, getting around (stairs, slippery floors, comfort) and exercise. Without these,
pets.dogs.getting_old (slower pace, graying muzzle) answered all of them; it now vetoes their words
and keeps the general "my dog is getting old" asks. Health problems of older dogs are
pets.dogs.senior_health (dog_life.py)."""

from .words import DOG, NOT_DOG, PUPPY

SENIOR = ["senior", "seniors", "older", "old", "elderly", "aging", "ageing", "geriatric", "old age", "getting on",
          "slowing down"]

ENTRIES = [
    {"id": "pets.dogs.end_of_life",
     "any": ["put down", "put to sleep", "euthan*", "time to say goodbye", "say goodbye", "quality of life",
             "end of life", "when is it time", "when it is time", "time to put", "put him down", "put her down",
             "put my dog down", "put my old dog down", "put our dog down", "let him go", "let her go",
             "how will i know when", "is it time"],
     "also": [DOG],
     # "Put him down" can mean setting him down; "can barely walk" is a sign that it may be time, so
     # only walks that are outings veto it.
     "not": NOT_DOG + PUPPY + ["passed away", "died", "lost my dog", "lost our dog", "pick him up", "pick her up",
                               "calm", "crate", "after a walk", "on a walk", "on walks", "for a walk", "walk him",
                               "walk her", "walking him", "walking her", "food", "bowl", "feed*", "toy*",
                               # after the goodbye: pets.loss.grief
                               "had to put", "grief", "griev*", "mourn*", "cope with the loss"],
     "answers": ["There's rarely a perfect moment, but a quality-of-life check helps: is your dog still eating, "
                 "drinking, getting up, keeping clean, enjoying a favorite thing, and having more good days than bad? "
                 "When the bad days win or pain can't be controlled, talk to your vet; many owners choose a calm "
                 "at-home goodbye through a service like Lap of Love. Letting him go gently is a last act of "
                 "kindness."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.dogs.cognitive_decline",
     "any": ["confused", "confusion", "disoriented", "dementia", "senile", "cognitive", "gets lost", "stares at the wall",
             "staring at the wall", "staring at walls", "stuck in corners", "pacing at night", "paces at night",
             "wanders at night", "restless at night", "up all night", "barks at night", "howls at night"],
     "also": [DOG, SENIOR],
     "not": NOT_DOG + PUPPY,
     "answers": ["Confusion, pacing or restlessness at night, staring at walls or getting stuck in corners often point "
                 "to canine cognitive dysfunction, a kind of doggy dementia. See your vet to rule out pain, sight loss "
                 "or other illness; selegiline (Anipryl), a brain-support diet like Purina Pro Plan NeuroCare, a night "
                 "light, a steady routine and gentle puzzle games can all help."],
     "ask": "How old is your dog, and when did you first notice it?",
     "weight": 0.1},
    {"id": "pets.dogs.hearing_sight",
     "any": ["deaf", "deafness", "going deaf", "hearing", "blind", "blindness", "going blind", "losing his sight",
             "losing her sight", "losing sight", "losing his eyesight", "losing her eyesight", "eyesight", "vision",
             "cataract*", "can not see", "can not hear", "cloudy eyes", "bumps into things", "bumping into things"],
     "also": [DOG],
     "not": NOT_DOG + ["hearing aid*", "my hearing", "i am deaf", "i am blind", "blind date", "blinds", "window*",
                       "colorblind", "color blind", "see in color", "what colors"],
     "answers": ["Dogs adapt to hearing or sight loss better than people expect, since they lean on their nose. For a "
                 "deaf dog, switch to hand signals and get his attention with a gentle touch or a flick of the "
                 "lights; for a blind dog, keep furniture where it is, gate the stairs, talk as you approach and mark "
                 "rooms with rugs or scents. Have the vet check sudden changes, since causes like cataracts can be "
                 "treated."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.dogs.senior_mobility",
     "any": ["stairs", "steps", "slipping", "slips", "slippery floor*", "hardwood floor*", "ramp*", "pet stairs",
             "jump on the bed", "jump on the couch", "jump into the car", "get into the car", "get up", "getting up",
             "wobbly", "back legs", "hind legs", "weak legs", "comfortable", "comfort", "more comfortable"],
     "also": [DOG, SENIOR],
     "not": NOT_DOG + PUPPY + ["arthritis", "limp*", "stiff*", "crate", "bed for", "first steps", "steps to"],
     "answers": ["Help an older dog get around with rugs or yoga mats on slippery floors, a ramp or pet stairs for the "
                 "car, couch and bed, and an orthopedic memory foam bed. Toe grips like Dr. Buzby's or a support "
                 "harness like the Help 'Em Up steady wobbly back legs, and your vet can add pain relief and joint "
                 "supplements if arthritis is the cause."],
     "ask": "How old is your dog, and what does he struggle with most?",
     "weight": 0.1},
    {"id": "pets.dogs.senior_exercise",
     "any": ["exercise", "exercises", "active", "walk", "walks", "walking", "activity", "activities", "play", "toys",
             "toy", "games", "keep him busy", "keep her busy", "mental stimulation", "fit"],
     "also": [DOG, SENIOR],
     "not": NOT_DOG + PUPPY + ["older owner*", "senior citizen*", "for seniors", "for a senior", "for an older",
                               "my older", "elderly mom", "elderly mother", "elderly dad", "elderly father",
                               "elderly parent*", "dog walker*"],
     "answers": ["Older dogs still need daily exercise, just gentler: two or three shorter walks at their own pace with "
                 "plenty of sniffing, swimming if they enjoy it, and easy brain games like hide-and-seek with treats, "
                 "a snuffle mat or a food puzzle. Skip hard jumping and long runs, start slowly, and watch for limping "
                 "or heavy panting afterwards."],
     "ask": "How old is your dog?",
     "weight": 0.1},
]
