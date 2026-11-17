"""Running worries, as an extension of the running row in exercise.py (format in
pybot/modules/sports.py).

"I want to start running, but I get bored so easily. Any tips?" names the sport and a worry, and
the bare ask takes its aspect from the whole message, where "start running" made it the walk-run
primer. These `skills_first` rows go ahead of the row's broad ones (breathing, knees, shoes, weight
loss), so the stated worry answers instead: asthma before breathing, being overweight before weight
loss, the dark before music. Their answers live in pybot/knowledge/fitness/running_worries.py, whose
entries take the phrasings that name no sport cue ("How can I make running less boring?").
"""

from ..fitness import running_worries as W
from ..fitness.injuries import _SHIN_SPLINTS

_MUSCLE = r"(legs?|calves|calf|thighs?|quads?|hamstrings?|glutes|muscles?|butt|whole body|body|everything)"
_SURFACE = r"(grass|pavement|concrete|asphalt|tarmac|sand|dirt|gravel|trails?|roads?|track|sidewalks?)"
_RACE_LATER = r"(?!.* (marathon|5k|10k|race|races|ultra))"

SPORTS = [
    {"id": "running",
     "skills_first": [
         ([r"asthma\w*", r"inhalers?", r"wheez\w*"], W.ASTHMA),
         ([r"overweight", r"obes(e|ity)", r"plus sized?",
           r"i am (a bit |a little |quite |very |really |pretty |kind of )?(heavy|heavier)(?! (legs|breathing|rain|traffic))",
           r"(a lot of|lots of|some|extra) weight to lose", r"carrying (a lot of |lots of |some )?(extra )?weight",
           r"(heavy|heavier|bigger) (person|guy|girl|woman|man|build|frame)"], W.HEAVY),
         ([r"in the dark", r"after dark", r"at night", r"night ?time", r"night (runs?|running|jogs?|jogging)",
           r"when it (is|gets) dark", r"gets dark", r"dark (mornings|evenings|nights)", r"before (sunrise|dawn)",
           r"after (sunset|dusk)", r"headlamps?", r"head torch(es)?", r"reflective"], W.DARK),
         ([r"music", r"playlists?", r"songs?", r"headphones", r"earbuds", r"earphones", r"podcasts?",
           r"audiobooks?", r"spotify"], W.MUSIC),
         ([r"((i|we|you) )?(get|gets|getting|got) (\w+ )?bored", r"bor(ed|ing|edom)", r"monotonous", r"tedious", r"dull", r"(more|less) (fun|interesting|enjoyable|exciting)",
           r"same (old )?(route|routes|loop|loops)", r"spice (it|things|my runs?) up",
           r"(make|making) (it|running|jogging|my runs?) (fun|interesting|enjoyable)"], W.BORED),
         ([r"motivat\w*", r"stick (with|to) (it|running|jogging|a routine|the plan|my plan)",
           r"(keep|stay|staying|being) consistent", r"consistency", r"lazy", r"procrastinat\w*", r"give up",
           r"giving up", r"(make|making) (it|running|jogging) a habit", r"get (myself )?out the door"], W.MOTIVATED),
         ([r"self conscious", r"embarrass\w*", r"intimidat\w*",
           r"(people|everyone|others|neighbors|neighbours|strangers) (\w+ ){0,2}(see|seeing|watch|watching|stare"
           r"|staring|judge|judging|laugh|laughing|look at|looking at)",
           r"judg(e|ing) me", r"(look|looking|feel|feeling) (silly|stupid|ridiculous|foolish|awkward|weird)", r"shy",
           r"in public"], W.SHY),
         ([r"(do not|never|barely) have (much |a lot of |enough |the |any )?time", r"no time", r"short on time",
           r"not much time", r"(busy|hectic|packed|full) (schedule|life|job|week|days|lifestyle)",
           r"i am (so |really |very |too |pretty )?busy", r"only have (\d+|a few|ten|fifteen|twenty|thirty) minutes",
           r"only have half an hour",
           r"how (long|short) (does|do|should) (a|my|each) (run|runs|jog|jogs|session) (need|have) to be",
           r"(is|are) (a )?(short|quick|\d+ minute) (run|runs|jog|jogs) (worth|enough|good)",
           r"find (the )?time"], W.TIME),
         ([r"apps?", r"(gps|running|sports|fitness|smart) ?watch(es)?", r"garmin", r"fitness trackers?",
           r"track (my|your) (runs|running|distance|pace|progress|miles)"], W.APP),
         ([_MUSCLE + r" (\w+ ){0,3}(sore|achy|aching|ache|aches|stiff|hurt|hurts|hurting|killing me)",
           r"(sore|achy|aching|stiff) " + _MUSCLE, r"soreness", r"doms", r"muscle (pain|ache|aches)"], W.SORE),
         ([r"shin splints?", r"shins? (are |is |get |gets )?(pain|painful|hurt|hurts|hurting|ache|aches|aching|sore|killing me)",
           r"(sore|painful|aching|achy) shins?", r"pain in (my |the )?shins?"], _SHIN_SPLINTS),
         ([r"rain(s|ing|y)?", r"wet (weather|days|conditions)", r"drizzl\w*", r"downpours?",
           r"what (should|do|to|can|would) (i |you |we )?(wear|dress in|put on) (\w+ ){0,5}(rain|raining|rainy|wet)"],
          W.RAIN),
         ([_SURFACE + r" or (on )?(the |a )?" + _SURFACE, r"surfaces?",
           r"on (the )?(grass|pavement|concrete|asphalt|tarmac|sand|beach)", r"(softer|harder|soft|hard) ground"],
          W.SURFACE),
         ([r"where (should|can|could|do|would) (i|we|you|beginners|a beginner) (go )?(run|jog|go running|go jogging)",
           r"where to (run|jog|go running|go jogging)", r"(safe|good|best|nice|quiet) (places?|spots?|areas?) to (run|jog)",
           r"traffic", r"busy (roads?|streets?)", r"no (sidewalks?|pavements?|footpaths?)"], W.WHERE),
         ([r"(beginner|beginners|starter|weekly|simple|easy|good|running|jogging) (running |jogging |training )?"
           r"(plans?|schedules?|programs?|programmes?)" + _RACE_LATER,
           r"(plans?|schedules?|programs?|programmes?) for (a )?(beginner|beginners|new runners?|starting out)" + _RACE_LATER,
           r"week by week"], W.PLAN),
     ]},
]
