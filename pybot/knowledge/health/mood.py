"""Health: low mood and loneliness. Feeling down, sad, low or blue and how to lift it, whether
sadness is normal, the winter blues, and feeling lonely (also after a move).

Grief, a breakup and a pet's death have their own topics (topics/other_senses.py, family.*) and
are kept out; so is feeling physically run down. Lonely relatives belong to
family.support.lonely, which names them and scores higher."""

from ._shared import KIDS, PETS, has, is_yesno

GRIEF = ["died", "passed away", "pass away", "death", "lost my", "grief", "grieving", "funeral", "breakup",
         "broke up", "break up", "divorce", "miscarriage", "put down", "put to sleep"]

ILL = ["run down", "under the weather", "a cold", "the flu", "fever", "feeling sick", "got sick", "am sick",
       "being sick", "nausea", "dizzy"]

WINTER = ("winter", "winters", "dark", "darker", "season", "seasons", "seasonal", "fall", "autumn",
          "daylight", "gloomy", "grey", "gray", "november", "december", "january", "february")


RAIN = ("rain", "raining", "rainy", "rained", "cloudy", "overcast", "drizzle", "weather")


def _down(turn, ctx):
    if turn.wordset & frozenset(RAIN) and not turn.wordset & frozenset(WINTER):
        return ("Gray, rainy spells really do drag your mood down, mostly because you get less daylight and stay in "
                "more. Get outside for a walk when there's a break, sit by a bright window, keep moving indoors, and "
                "plan something cozy to look forward to, like a movie night or cooking with a friend.")
    if turn.wordset & frozenset(WINTER):
        return ("That's really common, and it has a name: the winter blues, or seasonal affective disorder when it's "
                "strong. Get outside in daylight every morning, even when it's cloudy, keep exercising and seeing "
                "people, and try a 10,000-lux light box for 20 to 30 minutes after you wake up. If it drags on for "
                "weeks, see your doctor.")
    if is_yesno(turn) and has(turn, "normal", "okay", "ok", "common", "natural"):
        return ("Yes, everyone feels sad or low sometimes, often after a setback, a stressful stretch or a few bad "
                "nights' sleep, and it usually lifts within days. Be kind to yourself, get outside and talk to "
                "someone you trust. If it lasts more than two weeks or gets in the way of daily life, see your "
                "doctor.")
    return ("I'm sorry you're feeling low. Small things help more than you'd expect: get outside for a walk in "
            "daylight, move your body for 20 minutes, message or call someone you like, and finish one small task "
            "today. Keep regular sleep and meals too. If the low mood lasts more than two weeks, talk to your "
            "doctor.")


def _lonely(turn, ctx):
    if has(turn, "moved", "move", "moving", "new city", "new town", "new area", "new place", "relocated",
           "new country", "abroad"):
        return ("Moving somewhere new is lonely at first, so give it a few months and say yes to every invitation. "
                "Join something that meets every week, like a running club, a class, a volunteer group or a Meetup "
                "for your hobby, since seeing the same faces is what turns strangers into friends. Apps like Bumble "
                "BFF help too.")
    return ("Loneliness is really common, and small, regular contact is the fix: message one friend or family member "
            "today, set up a weekly call or coffee, and join something that meets regularly, like a class, a club, "
            "a volunteer group or a gym. Seeing the same people again and again is what builds friendships.")


ENTRIES = [
    {"id": "health.mood.down",
     "any": ["feeling down", "feel down", "felt down", "been down", "so down", "a bit down", "really down",
             "feeling low", "feel low", "feeling a bit low", "feeling so low", "low mood", "in a low mood",
             "feeling blue", "feel blue", "feeling sad", "feel sad", "felt sad", "been sad", "so sad", "really sad",
             "feeling unhappy", "feel unhappy", "been unhappy", "in a funk", "of a funk", "snap out of", "feeling empty", "feeling flat",
             "in a slump", "cheer myself up", "cheer me up", "lift my mood", "boost my mood", "improve my mood",
             "lift my spirits", "mood booster*", "feeling gloomy", "feeling miserable", "winter blues",
             "unmotivated and down", "down and unmotivated", "unmotivated and sad", "sad and unmotivated",
             "down and tired", "tired and down", "sad and tired", "tired and sad", "sad all the time",
             "down all the time", "sad for no reason", "down for no reason", "feeling like myself",
             "feel like myself", "not feeling myself"],
     "not": GRIEF + ILL + PETS + KIDS + ["my friend", "my partner", "my husband", "my wife", "my boyfriend",
                                         "my girlfriend", "my mom", "my dad", "my mother", "my father",
                                         "music", "song*", "playlist*", "movie*", "film*", "book*",
                                         "food*", "eat", "snack*", "color*", "colour*", "sport*", "tv show*",
                                         "team", "game", "match", "vacation", "holiday is over", "trip is over",
                                         "weather forecast", "what is seasonal affective disorder"],
     "answers": [_down],
     "ask": "Do you know what's been getting you down?"},

    {"id": "health.mood.lonely",
     "any": ["lonely", "loneliness", "feel alone", "feeling alone", "feel so alone", "feel isolated",
             "feeling isolated", "no one to talk to", "nobody to talk to", "have no friends", "do not have any friends",
             "do not have many friends"],
     "not": PETS + KIDS + GRIEF + ["my mom", "my dad", "my mother", "my father", "my parents", "my grandma",
                                   "my grandpa", "my grandmother", "my grandfather", "my grandparents", "elderly",
                                   "senior*", "my friend is", "only child", "what is loneliness", "song*", "movie*",
                                   "book*", "travel*", "solo trip*", "traveling alone", "travelling alone"],
     "answers": [_lonely],
     "ask": "Is it more that you're missing people, or that you'd like to meet new ones?"},
]
