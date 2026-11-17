"""Weather talk: weather shared without a question. "It snowed last night! I love snow.", "It's so hot
today, I can barely stand it.", "I love the fall weather.", "It's a beautiful sunny day today."

React in kind, add one useful point and ask one natural question. Anything that asks, states a need
or a worry ("I need to...", "I'm looking for...", "I'm worried about the storm") is left to the
knowledge entries (pybot/knowledge/weather/) and the fallback, and so are messages about a pet, a
child or a trip, where the weather is only the setting.
"""

import re

from ..compose.text import pick
from ..core.types import Candidate

# Over the live module's 0.85 "I can't see live conditions" reply, which doesn't fit a statement.
SCORE = 0.86

_ASKING = re.compile(r"\b(?:need|needs|want to|wants to|would like|looking for|trying to|planning|plan to|how|"
                     r"what|which|where|why|when|who|should|could you|can you|any|tips|ideas|advice|help|"
                     r"recommend\w*|suggest\w*|wondering|not sure|do not know|worried|worry|worries|scared|"
                     r"scares|afraid|nervous|anxious|anxiety|panic\w*|fear|fears|terrif\w+|frighten\w*|"
                     r"forecast\w*|tell me|let me know|is it|are there|will it)\b")
_OTHER = re.compile(r"\b(?:dog|dogs|puppy|cat|cats|kitten|pet|pets|baby|son|daughter|kids|wedding|flight|trip|"
                    r"vacation|holiday|game|match|race|garden|plants|lawn|car|roof|power|pipes|allerg\w*|sick|"
                    r"headache|migraine|asthma|joints?|knees?|arthritis|hot chocolate|hot tub|hot dog|hot sauce|"
                    r"cold brew|cold drink|a cold|my cold)\b")

_SEASON = re.compile(r"\bi (?:really |just |absolutely )?(?:love|like|enjoy|adore|hate|dislike|do not like|"
                     r"can not stand|cannot stand) (?:the )?(fall|autumn|spring|summer|winter)\b|"
                     r"\b(fall|autumn|spring|summer|winter) is (?:my favou?rite|the best|finally here|here|coming|"
                     r"the worst|so long|too long)\b")
_KINDS = (
    ("snow", re.compile(r"\b(?:snow|snowed|snowing|snowy|snowfall|snowstorm|blizzard|snowflakes)\b")),
    ("storm", re.compile(r"\b(?:storm|storms|stormy|thunderstorm|thunderstorms|thunder|lightning)\b")),
    ("rain", re.compile(r"\b(?:rain|raining|rained|rainy|drizzl\w*|pouring|downpour|gloomy|gray day|grey day|"
                        r"overcast|dreary|cloudy)\b")),
    ("fog", re.compile(r"\b(?:fog|foggy|misty)\b")),
    ("wind", re.compile(r"\b(?:windy|so much wind|the wind|gusty|blustery)\b")),
    ("heat", re.compile(r"\b(?:it is|it was|it has been|it is getting|it got|so|too|really|very|super) "
                        r"(?:so |really |too |very |super |way too |incredibly )?(?:hot|humid|muggy|sweltering|"
                        r"boiling|scorching)\b|\bheat ?wave\b|\bthe heat\b")),
    ("cold", re.compile(r"\b(?:it is|it was|it has been|it is getting|it got|so|too|really|very|super) "
                        r"(?:so |really |too |very |super |way too |incredibly )?(?:cold|freezing|chilly|frigid|"
                        r"icy)\b|\bthe cold\b")),
    ("sun", re.compile(r"\b(?:sunshine|sunny|the sun is out|sun is shining|beautiful day|gorgeous day|lovely day|"
                       r"nice day|perfect day|beautiful weather|gorgeous weather|lovely weather|nice weather|"
                       r"great weather|perfect weather|blue skies|blue sky|clear skies)\b")),
)
# "What a gloomy day." parses as a question of fact; without a "?" it is an exclamation.
_EXCLAIM = re.compile(r"^(?:oh |wow |ah |man |gosh )?what (?:an? )?(?=(?:\w+ ){0,3}(?:day|weather|morning|afternoon|"
                      r"evening|night|storm|rain|snow|sunshine|heat|wind)\b)")
_NEGATIVE = re.compile(r"\b(?:hate|hates|do not like|does not like|dislike|can not stand|cannot stand|"
                       r"can barely stand|barely stand|sick of|tired of|fed up|miserable|awful|terrible|horrible|"
                       r"depressing|gloomy|dreary|ugh|unbearable|exhausting|exhausted|too hot|too cold|so hot|"
                       r"so cold|freezing|boiling|scorching|sweltering|stuck inside|stuck indoors|bored|annoying|"
                       r"the worst|so long|too long|again|loud|kept me up|kept me awake|woke me|woke us|"
                       r"could not sleep|scary|intense)\b")

_REPLIES = {
    ("snow", True): ["Snow days are the best! Sledding, a snowman or a snowball fight, then hot chocolate to warm "
                     "back up. If you head out, waterproof boots, gloves and a few layers keep it fun. Are you going "
                     "to get out in it?"],
    ("snow", False): ["Snow is pretty for about a day, then it's all slush and shoveling. Take it slow on icy paths, "
                      "shovel little and often, and leave extra time if you have to drive. Did you get a lot?"],
    ("storm", True): ["There's something cozy about a good thunderstorm when you're safe inside: the rumble, the "
                      "flashes, the rain on the windows. Just watch from a window rather than the porch, since "
                      "lightning can strike miles from the storm. Do you like to watch them, or just listen?"],
    ("storm", False): ["Storms can be quite a show. Stay inside away from the windows while there's thunder and "
                       "lightning, and keep your phone charged in case the power flickers; most thunderstorms pass "
                       "within an hour. Did it keep you up?"],
    ("rain", True): ["There's something lovely about a rainy day: the sound on the windows, that fresh earthy smell, "
                     "and a good excuse to stay in with tea and a book. Do you like being out in it, or watching it "
                     "from inside?"],
    ("rain", False): ["Gray, rainy days can really drag. A cozy plan helps: a good book or a movie, baking something, "
                      "or a walk anyway in a proper rain jacket, since even dull daylight lifts your mood. Is the rain "
                      "getting in the way of something you'd planned?"],
    ("fog", True): ["Foggy days have their own mood: quiet, soft and a little mysterious. If you're driving in it, "
                    "use low beams and leave extra space, since fog can hide cars until they're close. Is it lifting "
                    "yet where you are?"],
    ("wind", True): ["Windy days can be wild! Bring in or tie down anything loose outside, like patio furniture or "
                     "bins, and if you have a kite, it's the perfect day for it. Is it stormy, or just breezy?"],
    ("heat", True): ["Hot days are made for the beach, the pool or an ice cream! Just keep drinking water, wear "
                     "sunscreen and a hat, and take it easy in the midday sun. What are you up to today?"],
    ("heat", False): ["That kind of heat is exhausting. Keep a water bottle with you, stay in the shade or somewhere "
                      "air-conditioned in the afternoon, and a cool shower or a damp cloth on the back of your neck "
                      "helps a lot. Do you have AC or a fan where you are?"],
    ("cold", True): ["Crisp, cold days can be wonderful: clear air, cozy layers and a hot drink when you come back "
                     "in. Are you heading out, or staying in where it's warm?"],
    ("cold", False): ["Brr, cold days are hard to love. Layers help most: a thermal base layer, a warm sweater and a "
                      "windproof coat, plus a hat and gloves, and a hot drink or soup when you get in. Do you have to "
                      "be out in it today?"],
    ("sun", True): ["Sunshine really does lift the mood, so enjoy it! Getting outside in daylight boosts your energy "
                    "and even helps you sleep better tonight, and if you're out for more than about 20 minutes "
                    "around midday, sunscreen is worth it. What are you planning to do with the day?"],
    ("fall", True): ["Fall is such a great season: crisp air, colorful leaves, apple picking and cozy sweaters. A "
                     "walk somewhere with lots of trees is the best way to enjoy it. What do you like most about it?"],
    ("spring", True): ["Spring is lovely: longer days, blossoms everywhere and the first warm sunshine after winter. "
                       "It's a great time to get outside or start a few seeds for a garden. What do you like most "
                       "about it?"],
    ("summer", True): ["Summer is hard to beat: long evenings, beach days, barbecues and ice cream. Just keep up the "
                       "sunscreen and water on the hot days. Any summer plans?"],
    ("winter", True): ["Winter has real charm: snow days, cozy nights in, hot chocolate and the holidays. Getting "
                       "outside in daylight helps keep the winter blues away too. What do you love most about it?"],
    ("winter", False): ["Winter can feel endless. Getting outside in daylight every morning, staying active and "
                        "planning something to look forward to make a big difference. Is it the cold or the dark "
                        "that gets to you most?"],
    ("summer", False): ["Summer heat isn't for everyone. Early mornings and evenings are the best time to get out, "
                        "and a fan, cool showers and light cotton clothes help a lot. Is it the heat or the bugs "
                        "that bother you more?"],
}


def kind_of(text):
    """(kind, liked) for a weather statement, or None. A season the user loves or hates comes first,
    then the weather words in the order of _KINDS."""
    m = _SEASON.search(text)
    if m:
        season = m.group(1) or m.group(2)
        season = "fall" if season == "autumn" else season
        liked = not _NEGATIVE.search(text)
        return season, liked
    for kind, rx in _KINDS:
        if rx.search(text):
            return kind, not _NEGATIVE.search(text)
    return None


class WeatherTalk(object):
    name = "weather_talk"
    keywords = frozenset("""snow snowed snowing snowy snowfall snowstorm blizzard snowflakes storm storms stormy
        thunderstorm thunderstorms thunder lightning rain raining rained rainy drizzle drizzling pouring downpour
        gloomy gray grey overcast dreary cloudy fog foggy misty windy wind gusty blustery hot humid muggy
        sweltering boiling scorching heat heatwave cold freezing chilly frigid icy sunshine sunny sun beautiful
        gorgeous lovely nice perfect weather skies sky fall autumn spring summer winter""".split())
    priority = 2

    def propose(self, turn, ctx):
        exclaim = None if "?" in turn.raw else _EXCLAIM.match(turn.text)
        if not exclaim and (turn.qtype != "statement" or turn.question or "?" in turn.raw):
            return []
        text = turn.text[exclaim.end():] if exclaim else turn.text
        if len(turn.words) > 28 or _ASKING.search(text) or _OTHER.search(text):
            return []
        found = kind_of(text)
        if not found:
            return []
        kind, liked = found
        replies = _REPLIES.get((kind, liked)) or _REPLIES.get((kind, True))
        return [Candidate(pick(ctx.rng, replies), SCORE, self.name, "weather_talk.%s.%s"
                          % (kind, "like" if liked else "dislike"))]


MODULE = WeatherTalk()
