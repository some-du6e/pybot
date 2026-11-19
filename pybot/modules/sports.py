"""Sports: "I'm learning to play tennis. How does scoring work?", "Can you tell me about Serena
Williams?", "Is rugby a popular sport?", "How can I improve my free throws?"

Finds the sport or famous athlete named in the message and the aspect the ask is about, then
answers from a sport x aspect table. The tables are data in pybot/knowledge/sports/: any file
there may define SPORTS and ATHLETES lists.

    {"id": "tennis",
     "names": ["tennis", "wimbledon"],     # whole words after normalize(); accents are dropped,
                                           # so list "pele" and "pelé" both
     "weak": ["courts"],                   # optional: names that count only with a sport word
     "not": ["table tennis", "tennis elbow"],  # phrases that mean it is not this sport
     "skills": [(["serv(e|es|ing)"], "To improve your serve ...")],   # technique asks, regexes
     "facts": [(["most aces"], "John Isner hit ...")],   # one narrow fact; beats the aspect cells
     "popular": "Yes, tennis is ...", "scoring": "Points go 15, 30, 40 ..."}   # one key per aspect

    {"id": "serena_williams", "names": ["serena williams"], "sport": "tennis",
     "bio": "Serena Williams is ..."}

TEAMS lists use the athlete format ("dallas_cowboys", "bio": history, titles, stadium, legends),
with "weak" names for nicknames that are also ordinary words ("cowboys", "bulls"). A sport may
name a "parent" whose cells fill its gaps (winter_olympics -> olympics).

Aspect keys are the names in ASPECTS below plus "overview" (a bare "Tell me about lacrosse").
The aspect must be in the ask clause (turn.focus); a bare ask ("Any tips?") takes it from the
whole message. GENERIC holds sport-independent answers (nerves before a game, what to eat,
warming up, tryouts) for sports without a cell of their own.

Comparisons are left to the compare module, definitions of terms to the glossary and "what are
some X" lists to examples: this module answers only when it holds the aspect asked about.
"""

import re

from ..core import registry
from ..core.types import Candidate
from ..understanding import senses
from ..understanding.live import is_live
from ..understanding.normalize import normalize
from . import glossary

SCORE_SKILL = 0.82      # a technique ask for a named sport: "how do I improve my serve?"
SCORE_CELL = 0.8        # the sport and an aspect we hold
SCORE_GENERIC = 0.76    # a sport-independent answer for a named sport
SCORE_BIO = 0.84        # the ask is about a named athlete
SCORE_NO_SPORT = 0.7    # a sport-independent answer when only "the big game" says it is sport
SCORE_OVERVIEW = 0.6    # "Tell me about lacrosse."
SCORE_STATEMENT = 0.5   # "I'm interested in learning more about lacrosse."

_OBJECTIVE = r"(objective|objectives|goal|aim|object|point|purpose|idea)"
_WHAT_THE = r"what (exactly |really |actually )?(is|are) (the|their|your) "

# Aspect detectors, run on the normalized ask clause. The aspect whose match starts first wins;
# ties go to the longer match, then to the earlier entry.
ASPECTS = [
    ("controversy", [r"controvers\w*", r"scandals?", r"cheat\w*", r"doping", r"steroids?", r"boycott\w*",
                     r"corrupt\w*", r"match fixing"]),
    ("real", [r"(is|are) (\w+ ){0,3}(real|fake|scripted|staged|rigged|choreographed)",
              r"(is|are) (\w+ ){0,3}(a |an |real |actual |considered (a |an )?)sports?",
              r"count(s)? as (a |an )?sports?", r"considered (a |an )?sports?", r"qualif(y|ies) as (a |an )?sports?"]),
    ("records", [r"records?", r"most (\w+ ){0,3}(gold medals|medals|golds|titles|championships|rings|trophies|wins|victories|awards|mvps"
                 r"|goals|points|home runs|touchdowns|grand slams|slams|majors|world cups|super bowls|stanley cups"
                 r"|runs|wickets|centuries|assists|yards|strikeouts|hits|world titles|races|stage wins)",
                 r"most (\w+ ){0,2}ballons? d'or", r"most decorated", r"most successful (\w+ )?(athlete|athletes|olympian|olympians|player|players|swimmer|gymnast|skier|driver|boxer)",
                 r"all time (leading |top |highest )?(scorer|goalscorer|goal scorer|leader|points leader|run scorer)",
                 r"(highest|top|leading) (\w+ )?(scorer|goalscorer|goal scorer|run scorer|wicket taker)",
                 r"(fastest|longest|highest|farthest|furthest|heaviest|quickest) (\w+ ){0,3}(ever|in history|recorded|of all time)",
                 r"(fastest|quickest) (man|woman|person|human|runner|sprinter|swimmer|time|lap|serve|pitch) (in the world|ever|alive|of all time|in history)",
                 r"(fastest|quickest) (man|woman|person|human)"]),
    ("goat", [r"greatest", r"\bgoat\b", r"best (\w+ ){0,2}(player|players|athlete|athletes|boxer|boxers|golfer|golfers|swimmer|swimmers"
              r"|driver|drivers|cyclist|cyclists|gymnast|gymnasts|skier|skiers|runner|runners|sprinter|sprinters|batsman"
              r"|batter|bowler|pitcher|pitchers|quarterback|quarterbacks|goalkeeper|goalie|striker|fighter|fighters|wrestler"
              r"|surfer|skater|skateboarder|snowboarder|jockey|racer)( of all time| ever| in history)?(?! for)",
              r"best (\w+ ){0,2}(of all time|ever)", r"who is (the )?best", r"number one (\w+ )?(player|of all time)"]),
    ("famous", [r"famous (\w+ ){0,2}(players?|athletes?|names|stars?|people|legends?|olympians?|\w+ers)",
                r"(well known|notable|best known|biggest|top|iconic|legendary|popular) (\w+ ){0,2}(players|stars|athletes|names|legends|olympians)",
                r"(?<!of )legends", r"who (are|were) (some|the) (\w+ )?(best|greatest|top|famous|biggest)(?! (teams?|clubs?|franchises?|nations?|countries|country|places|spots|courses|stadiums|leagues|events|races))",
                r"who (are|were) (some|a few|any) (of )?(the )?(\w+ )?(best|greatest|top|most famous|famous|biggest|well known"
                r"|notable|legendary|most successful|great)(?! (teams?|clubs?|franchises?|nations?|countries|country|places|spots|courses|stadiums|leagues|events|races))"]),
    # "Which country is best at table tennis?", "Which nation dominates Olympic archery?"
    ("nations", [r"(which|what) (country|countries|nation|nations) (is|are) (the )?(best|strongest|most successful|most "
                 r"dominant|dominant|top|greatest)", r"(which|what) (country|countries|nation|nations) (dominates?|rules?|"
                 r"leads?|wins? the most|won the most|has won the most|have won the most|has the most|have the most)",
                 r"(best|strongest|top|dominant|leading|greatest|most successful) (\w+ )?(country|countries|nation|nations)"
                 r"(?= at(?= )|$| \?)"]),
    ("teams", [r"how many teams", r"(which|what) (\w+ ){0,2}(team|teams|club|clubs|franchise|franchises) (is|are|was|were) "
               r"(the )?(best|greatest|strongest|most successful|top|most dominant|winningest)", r"(best|most successful|greatest|biggest|top|most popular|popular|famous|winningest|most decorated"
               r"|dominant|strongest) (\w+ ){0,2}(teams?|clubs?|franchises?|nations?|countries|country)",
               r"(which|what) (team|club|country|nation|franchise) (has|have|won|is the most|holds)",
               r"which (teams|clubs|countries) (have|won)"]),
    ("draft", [r"draft(s|ed|ing)?", r"draft picks?"]),
    ("officiating", [r"(become|becoming|be|being|work as|start as|train as) (a |an )?(\w+ )?(referee|ref|umpire|official|linesman|line judge)",
                     r"officiat\w*", r"referee(ing)? (course|certification|license|licence|training)", r"(get|getting) certified (as|to) (ref|referee|umpire)"]),
    ("qualify", [r"qualif\w*", r"how (do|does|can) (athletes|players|teams|someone|you|i) (get|make it) (in|into|to) the"]),
    ("paid", [r"(get|gets|getting) paid", r"how much (do|does|are) (\w+ ){0,3}(paid|earn|make)", r"prize money", r"salar(y|ies)",
              r"how much (\w+ ){1,3}(earn|make|get paid)", r"(average|typical) (pay|salary|income|earnings)",
              r"(earn|make) money"]),
    ("scholarship", [r"scholarships?", r"(play|playing|recruited|recruiting|recruit) (\w+ )?(in|at|for) (a )?college", r"college recruit\w*",
                     r"get recruited", r"ncaa eligibility"]),
    ("go_pro", [r"(become|becoming|turn|turning|go|going) (a )?pro\b", r"(become|becoming|be) (a )?professional", r"play (\w+ )?professionally",
                r"make it (to the pros|pro|professionally)", r"get scouted"]),
    ("playing_time", [r"playing time", r"(sit|sits|sitting|stuck) on the bench", r"benched", r"(does not|doesn't|won't|will not|never) (let|play|start|put) (him|her|them|my (son|daughter|kid|child))"]),
    ("quit", [r"(wants?|wanted|thinking about|thinking of|decided) to quit", r"quit(ting)? (the|his|her|my|their) (team|sport|club|league)",
              r"(stop|stopping) playing", r"(lost|losing) interest"]),
    ("parents", [r"(difficult|pushy|angry|upset|overbearing|demanding|crazy|helicopter|sideline) parents?", r"deal(ing)? with (the )?parents",
                 r"parents (yelling|complaining|who yell|who complain)"]),
    ("burnout", [r"burn(ed|t)? out", r"burnout", r"(tired|sick) of (playing|training|practicing)"]),
    ("size", [r"what size (\w+ ){0,2}(ball|balls|bat|bats|racket|rackets|racquet|glove|gloves|stick|sticks|club|clubs|bike|board|skis|skates|cleats|shoes|helmet"
              r"|basketball|basketballs|football|footballs|volleyball|volleyballs|softball|baseball|frame|surfboard|snowboard"
              r"|skateboard|deck|paddle|wetsuit)",
              r"how (heavy|big|long|tall|wide) (should|does|do|must) (a|an|the|my|his|her|your|our) (\w+ ){0,2}(ball|bat|racket|racquet"
              r"|stick|club|clubs|bike|frame|board|surfboard|snowboard|skateboard|deck|skis|paddle|glove)s?( be)?",
              r"what (weight|length|size) (\w+ )?(ball|bat|stick|skis|board|club|clubs|racket|paddle|frame)s?",
              r"frame sizes?", r"(size|sizing) (a|my|the|your) (\w+ )?(bike|frame|board|racket|glove|bat|stick|skis)",
              r"(pick|choose|find|get) (the )?right size",
              r"what size (should|do|does|will|would) (i|we|he|she|my \w+|they|kids|a \w+ year old) (get|buy|need|use|have)",
              r"which size", r"what length (bat|stick|skis|board|club|racket)", r"(right|correct|best) size (for|of)?"]),
    ("frequency_train", [r"how (often|many times a week|many days a week|many hours a week) (should|do|can|must) (i|we|you|my \w+|kids|athletes) "
                         r"(train|practice|play|swim|run|ride|lift|work out|go|do|attend|take)"]),
    ("olympic", [r"(is|are|was|were) (\w+ ){0,3}(an |in the |part of the )?olympic (sport|sports|event|events)",
                 r"(is|are|was|were) (\w+ ){0,3}(in|at|part of) the (summer |winter )?olympics",
                 r"(ever )?been (in|at|part of) the (summer |winter )?olympics"]),
    ("places", [r"(best|good|top|great|famous|popular|nice) (\w+ )?(places|spots|beaches|destinations|resorts|courses|locations|countries|waves)"
                r"( in the world)? (to|for|in)", r"(famous|popular|well known|best|top) (\w+ )?(spots|beaches|resorts|courses|breaks|waves)"
                r"(?= \?|$)", r"where (should|can|could|do) (i|we|people|you) (go|surf|ski|snowboard|climb|play golf)",
                r"where (is|are) the best"]),
    ("comeback", [r"(getting|get|coming|come|going|go) back (in|into|to)", r"return(ing)? to (\w+ )?(after|following)",
                  r"after (a|years|a long|some|many|several|a few) (\w+ )?(break|time off|years off|years away|layoff|hiatus)",
                  r"(have not|haven't|hasn't|has not) played (in|for) (years|a while|a long time|ages)", r"(rusty|out of practice)"]),
    ("maintenance", [r"how often (should|do|must|can|would) (i|you|we|one|my \w+|he|she|they|(\w+ )?(players|athletes|skaters|runners"
                     r"|cyclists|riders|golfers|swimmers|skiers|people|pros|teams)) (need to |have to )?(restring|re string|regrip|re grip"
                     r"|sharpen|wax|lube|lubricate|tune|resole)",
                     r"how often (should|do|must|can|would) (i|you|we|one|my \w+|he|she|they|(\w+ )?(players|athletes|skaters|runners"
                     r"|cyclists|riders|golfers|swimmers|skiers|people|pros|teams)) (need to |have to )?(replace|change|clean|wash|oil|service"
                     r"|buy|get) (my |the |a |new |a new |your |his |her |our )?(\w+ ){0,2}(shoes|sneakers|rackets?|racquets?|strings|grips?|clubs|chains?|bikes?|bicycles?|skates|skis|boards?|snowboards?|surfboards?|wetsuits?|gloves?|pads|helmets?|balls?|cleats|boots|goggles|bats?|mitts?|sticks?|tires|tyres|gear|equipment|ropes?|harness|swimsuits?|uniforms?|jerseys?)",
                     r"(when|how) (should|do|can|will) (i|you|we) (know (when|if) (it is time )?to )?(replace|change|restring|regrip"
                     r"|sharpen|wax|resole|retire|get new|buy new|get a new|buy a new)",
                     r"(restring\w*|re string\w*|regrip\w*|re grip\w*|resol(e|ed|ing)|lube|lubricat\w*)",
                     r"(replac\w*|chang\w*|sharpen\w*|wax\w*|clean\w*|wash\w*|oil(ing)?|servic\w*|tune up|tun(e|ing)|maintain\w*"
                     r"|take care of|taking care of|care for|look after|stor(e|ing)|dry(ing)?) (my|the|your|his|her|our|their)"
                     r" (\w+ ){0,2}(shoes|sneakers|rackets?|racquets?|strings|grips?|clubs|chains?|bikes?|bicycles?|skates|skis|boards?|snowboards?|surfboards?|wetsuits?|gloves?|pads|helmets?|balls?|cleats|boots|goggles|bats?|mitts?|sticks?|tires|tyres|gear|equipment|ropes?|harness|swimsuits?|uniforms?|jerseys?)",
                     r"(how long|how many miles|how many hours) (do|does|will|should|can|would) (\w+ ){0,3}(shoes|sneakers|rackets?|racquets?|strings|grips?|clubs|chains?|bikes?|bicycles?|skates|skis|boards?|snowboards?|surfboards?|wetsuits?|gloves?|pads|helmets?|balls?|cleats|boots|goggles|bats?|mitts?|sticks?|tires|tyres|gear|equipment|ropes?|harness|swimsuits?|uniforms?|jerseys?) last"]),
    ("frequency", [r"how often", r"every (how many|few) years", r"how frequently", r"(is|are) (it|they|\w+) (held|played) every"]),
    ("host", [r"host\w*", r"where (are|were|is|was|will) (the )?(\w+ ){0,3}(held|hosted|played|be held|take place|taking place)",
              r"(which|what) (city|cities|country|countries) (will|is|are|has|have|was|were|hosted)(?! (the )?(best|strongest|most"
              r"|top|dominant|better|good|great|known|famous|won|winning|leading)(?= ))",
              r"next (olympics|olympic games|summer olympics|winter olympics|summer games|winter games|world cup|tournament|edition|games)",
              r"(when|where) (is|are|will) (the )?next", r"upcoming"]),
    ("events", [r"(biggest|major|main|famous|important|top|best known|prestigious|popular|big|well known) (\w+ ){0,2}"
                r"(tournaments?|competitions?|events?|championships?|races|trophies|cups|leagues?|majors|grand slams|games"
                r"|contests?|meets?)",
                r"\bmajors\b", r"grand slams?", r"what (tournaments?|competitions?|championships?)",
                r"(tournaments?|competitions?|championships?) (are there|should i watch|to watch|to follow)",
                r"(some|any) (\w+ ){0,2}(competitions|championships|tournaments|meets|contests)"]),
    ("sports_list", [r"(what|which) (sports|events|disciplines|games) (are|is|were) (included|in|part of|played|at|contested|held"
                     r"|featured|on the (program|programme|schedule)|offered|competed)",
                     # "Which sports feature in the Olympic Games?"
                     r"(what|which) (sports|events|disciplines) (feature|featured|are featured|appear) (in|at)",
                     # "What sports will be at the next Olympics?", "Which sports can you watch at the Olympics?"
                     r"(what|which) (sports|events|disciplines) (will be|are going to be|can (you|i|we) watch"
                     r"|do they have|are there) (in|at|during)",
                     r"what are (the|some|all the) (summer |winter )?olympic (sports|events|disciplines)",
                     r"(sports|events) (are )?(in|at|included in|part of) the (summer |winter )?(olympics|games|paralympics)",
                     r"how many (sports|events) (are )?(in|at)"]),
    ("types", [r"(different |main |basic |various |common |popular )?(types|kinds|styles|forms|disciplines|varieties) of",
               r"what (types|kinds|styles|forms|disciplines|varieties) (are there|exist)",
               r"(popular|common|main|different|basic|various) (types|kinds|styles|forms|disciplines)( are there)?",
               r"(different|main|olympic|competitive|various) (events|disciplines|apparatus|formats|shots|strokes)",
               r"(what|which) formats?"]),
    ("players", [r"how many (players|people|athletes|members|guys|girls|kids|men|women|swimmers|riders|drivers)( are| play| do you need| does it take)?"
                 r"( on| in| per| make up| play| for| to)", r"how many (are|play) (on|in) (a|each|the) (team|side|court|field|ice)",
                 r"(number of|how many) players", r"team size", r"players (per|a|on each|on a) (side|team)", r"how many on (a|each) (team|side)"]),
    ("formations", [r"formations?", r"(which|what|best|good) (system|shape|setup|tactics|tactical system|tactical setup) "
                    r"(should|to|for|do|would|works?)", r"(a|the|our|my|this|that|play|playing|run|running|use|using) [2-5]( [1-5]){2,4}",
                    r"[2-5]( [1-5]){2,4} (formation|system|shape|setup)"]),
    ("positions", [r"positions?", r"roles? (on|in) (the|a) (team|field|court)"]),
    ("learn_time", [r"(is|are) (it|\w+) (\w+ )?(hard|difficult|easy|tough|tricky) to (learn|pick up|master|get into|get good at|start)",
                    r"how (hard|difficult|easy|tough) (is|are) (it|\w+)( \w+)? to (learn|pick up|master|get into)",
                    r"how long (does|will|would|did|should|could) it (usually |typically |normally )?take (to|for) (\w+ ){0,3}"
                    r"(learn|get good|master|get better|become|improve|be good|play well|get decent|pick up)",
                    r"how (quickly|fast|soon) (can|could|will|would) (i|you|one|someone|a beginner) (learn|get good|improve|pick)",
                    # "I'm curious about curling. Is it hard?", "How hard is paddleboarding?"
                    r"(is|are) (?!(a|an|the) )(it|\w+) (\w+ )?(hard|difficult|easy|tough|tricky)( for (a )?(beginners?|adults?|kids|children|me))?(?= \?|$)",
                    r"how (hard|difficult|easy|tough) (is|are) (?!(a|an|the) )(it|\w+)( \w+)?(?= \?|$)",
                    r"how long (until|before|till) (i|you|we|one|someone|a beginner|beginners|my \w+) (can|could|will|would|am|are|is)",
                    # "I want to start rowing. What's the hardest part?"
                    r"(hardest|toughest|trickiest|most difficult|most challenging) (part|parts|thing|things|bit|skill|skills|aspect)",
                    r"biggest (challenge|challenges)"]),
    ("dimensions", [r"how (high|far|tall|big|long|wide) (should|does|do|must|would) (a|an|the|my|your|you)? ?(\w+ ){0,2}"
                    r"(dartboard|dart board|hoop|basket|rim|net|oche|throw line|mound) (be|hang|go|stand|sit|from)",
                    r"how (big|large|long|wide|tall|high|heavy|deep|far|thick) (is|are) (a|an|the|each)? ?(\w+ ){0,2}(court|courts|field|fields"
                    r"|pitch|pitches|rink|rinks|hoop|hoops|basket|baskets|rim|net|nets|ball|balls|goal|goals|pool|pools|track|tracks"
                    r"|course|courses|green|wicket|wickets|diamond|ring|table|lane|lap|marathon|half marathon|5k|10k|race|mile|bases|puck"
                    r"|bat|racket|board|mound|base|hole|holes|shuttlecock|end zone|stumps|triathlon|ironman|tour)",
                    r"(size|dimensions|length|width|height|weight|distance|diameter) of (a|an|the)? ?(\w+ ){0,2}(court|field|pitch|rink"
                    r"|hoop|basket|rim|net|ball|goal|pool|track|course|ring|table|marathon|race|puck|bat|racket|board|mound|bases|hole)",
                    r"how (many )?(yards|meters|metres|feet|miles|kilometers|kilometres|km) (is|are|long|in|between)",
                    r"what size (is|are) (a|an|the) (\w+ ){0,2}(court|field|pitch|rink|pool|track|course|ring|table|goal|hoop|basket)",
                    r"how far (is it )?(between|from)", r"how far (do|does|did|will|is|are) (the |a |an |they )?(\w+ ){0,2}(run|race|ride"
                    r"|swim|cycle|travel|go)", r"(what is|whats) (the )?(\w+ ){0,2}(distance|length)( of (a|an|the) \w+)?(?= \?|$)"]),
    ("format", [r"how long (is|are|does|do|will|would|can|did) (a|an|the|each|one|typical|average|most|pro|professional|an average)? ?"
                r"(\w+ ){0,3}(game|games|match|matches|round|rounds|race|races|bout|bouts|fight|fights|inning|innings|period|periods"
                r"|half|halves|quarter|quarters|set|sets|test|tests|event|meet|tournament|grand prix|tour|stage|program|programs"
                r"|routine|routines)( last| take| go)?\b",
                r"how long (does|do|will|would) (it|they|one|a game|a match|games|matches) (usually |typically )?"
                r"(take(?! to (get|earn|reach|become|learn|master|be good|pass|qualify))|last|go on|run)",
                r"how long (is|are) (it|they|that|this)( usually| typically)?( last| take)?( \?|$)",
                r"how many (quarters|periods|innings|halves|sets|rounds|holes|overs|frames|laps|games|ends|downs|outs|stages|minutes|hours)",
                r"(length|duration) of (a|an|the|each)",
                r"how (does|do|is|are) (a|an|the) (\w+ )?(race weekend|weekend|grand prix|race day|meet|swim meet|track meet)"
                r" (work|works|run|structured|set up|organized|organised)",
                r"how (is|are) (a|the) (game|match|tournament|race|season|competition) (structured|organized|organised|set up|divided|played)"]),
    ("scoring", [r"how (do|does|is|are|can|did) (you|they|a team|teams|one|people|players|a player|points|goals|runs"
                 r"|the judges|judges|the referees|referees|the officials|officials)? ?"
                 r"(score|scored|keep score|count|counted|win (a )?points?|get points|earn points|tally)\b",
                 r"scoring", r"keep(ing)? score", r"how many points (is|are|for|does|do|you get|is a|are a)",
                 # "What is a touchdown worth?", "How much is a try worth in rugby?", not "Is golf worth it?"
                 r"(is|are) (a |an |the |one )?(\w+ ){0,2}worth( in (the )?\w+( \w+)?)?( \?)?$",
                 r"points? (system|work|works)", r"how (are|is) (the )?(points|score|scores|goals) (awarded|counted|given|worked out|calculated)",
                 r"how (do|does|can|is) (you|a team|one|a player|someone|a fighter|a boxer|a match|a game|the match|the game) (win|won|decided)",
                 r"win (a|the) (game|match|set|point|bout|fight|race)",
                 r"how (is|are) (\w+ ){0,3}(scored|judged|decided|won|counted|graded)",
                 r"(perfect|maximum|highest possible|best possible|max) (score|game|break|round|mark)"]),
    # "What's the main objective of the game?", "What's the point of curling?": what a side tries to do.
    # A sport without an objective cell answers with its rules (FALLBACK).
    ("objective", [_WHAT_THE + r"(\w+ ){0,2}" + _OBJECTIVE + r" (of|in|when playing|when you play)"
                   r" (the |this |that |a )?(game|games|sport|match|matches|playing)\b",
                   _WHAT_THE + r"(\w+ ){0,2}" + _OBJECTIVE + r" (of|in) \w+( \w+)?( \?)?$",
                   _WHAT_THE + r"(\w+ ){0,2}" + _OBJECTIVE + r"( \?)?$",
                   r"(objective|objectives|goal|aim|object|point|purpose|idea) of (the |this |that )?(game|sport)\b",
                   r"what (are|do|is) (you|players|teams|they|we|i|the players|the teams|a team|a player) (supposed|trying|meant)"
                   r" to (do|achieve|accomplish)"]),
    ("rules", [r"(basic|main|key|simple|important|official|general|major) rules", r"rules", r"how (do|does|can|would) (you|one|people|they|it) play\b",
               r"how is (it|\w+) played", r"how to play", r"how (does|do) (it|the game|a game|the sport|this sport|that sport) work",
               r"(explain|understand) (the )?(game|sport|basics)", r"what (is|are) the basics (of|in)",
               r"\bfouls?\b", r"(most )?important rule"]),
    ("origin", [r"who (invented|created|came up with|founded|started|made up|developed)",
                r"how long (has|have) (it|they|\w+)( \w+)? (been (played|around)|existed)",
                r"(where|when|how|why) (did|was|were) (\w+ ){0,4}(invented|originate|originated|start|started|begin|began"
                r"|come from|came from|created|first played|get its name|get their name|develop|developed|first held)",
                r"history", r"origins?", r"how old is", r"(first|earliest) (ever )?(played|invented|game|games|olympics|olympic|world cup|super bowl"
                r"|match|race|tournament|modern)", r"(when|where) (was|were|did) the first", r"where does (\w+ ){0,3}come from", r"(invented|originated) (in|by|when)",
                r"(when|where) did (it|they|\w+) (start|begin)", r"how did (it|\w+) (start|begin|get started)"]),
    ("popular", [r"(is|are) (\w+ ){1,3}(popular|big|famous|well known|widely played|loved)", r"how popular", r"popularity",
                 r"where (is|are) (\w+ ){0,3}(popular|played|big|most popular|loved)", r"most popular (in|around|outside|among|across)",
                 r"how many (people|fans|players|viewers|countries) (play|watch|follow|enjoy|participate|are there|compete)",
                 r"popular (in|around|outside|among|across)", r"fan ?base", r"viewership", r"why (is|are) (\w+ ){0,3}so (popular|loved|big)"]),
    ("benefits", [r"benefits?", r"good (for (you|me|your|my|health|kids|children|fitness|the body|weight)|exercise|workout|way to (stay|get|keep) (fit|in shape|healthy))",
                  r"(health|fitness|mental) (benefits|perks|advantages|reasons)", r"why (should|would|do) (i|you|people|someone|kids) (play|do|try|take up|start)",
                  r"(is|are) (\w+ ){0,2}(good|great|healthy|a good|a great) (for|exercise|workout|sport for)", r"advantages",
                  r"burn (calories|fat)", r"calories",
                  # "Does Pilates help with posture?", not "Can you help with my serve?"
                  r"(does|do|will|would|could|can|might) (?!you |u |anyone |someone |somebody )(\w+ ){0,2}help "
                  r"(with|build|improve|strengthen|reduce|prevent|tone|relieve|ease)",
                  r"(would|will|could|can|might) (\w+ ){1,3}be (good|great|healthy|a good|a great|beneficial|helpful) (for|exercise|workout)",
                  r"good for (him|her|them|us|seniors|older (people|adults)|the elderly|my (mom|mum|dad|mother|father|grandma|grandpa|parents|kids|son|daughter))"]),
    ("injury_time", [r"how (long|soon) (until|till|before) (i|you|he|she|we|they|my \w+) (can |could |will |would )?(\w+ )?(play|run|train"
                     r"|go back|get back|return|be back|compete|skate|swim|ride|practice)",
                     r"how long (does|will|would|do|did|should) (it|a|an|my|his|her|the|this|that) (\w+ ){0,3}(usually |normally |typically )?"
                     r"(take|need) to (heal|recover|get better|mend)",
                     r"(recovery|healing) (time|times|timeline)",
                     r"when (can|could|will|should) (i|he|she|we|you|they) (\w+ )?(play|run|train|go back|get back|return|start|compete|practice)"
                     r"( \w+){0,3} again"]),
    ("injury_care", [r"(treat|heal|recover from|rehab|deal with|ice|fix) (a |an |my |the |this )?(\w+ ){0,2}(injur\w*|sprain\w*|strain\w*|pulled|torn|tear)",
                     r"(sprained|twisted|rolled|pulled|tore|hurt|injured|jammed|strained|bruised|broke|dislocated|tweaked"
                     r"|banged) (my|his|her|an|a)"]),
    ("injuries", [r"injur\w*", r"(get|getting|got) hurt", r"sprain\w*", r"concussions?", r"shin splints"]),
    ("safety", [r"(is|are) (\w+ ){0,3}(safe|dangerous|risky)", r"how (safe|dangerous) (is|are)", r"safety", r"dangers", r"risks",
                r"(stay|staying|keep|keeping) (\w+ )?safe"]),
    ("made_of", [r"(made|make) (of|from|out of)", r"materials?", r"what (is|are) (\w+ ){0,3}made", r"what (is|is it) inside",
                 r"what (wood|metal)"]),
    # Ahead of equipment, which also takes "what should I wear": a row's wear cell first, then
    # its equipment cell (FALLBACK). Muscles and first outings fall back to benefits and beginner.
    ("wear", [r"what (should|do|does|to|can|would|will|could) (i|you|we|she|he|they|my \w+|kids|beginners|people)? ?wear",
              r"(clothes|clothing|outfits?|attire|dress code)"]),
    ("equipment", [r"(information|info|advice|tips|help) (about|on|with|for) (choosing |buying |picking )?(a |the |some |new |good )?(\w+ ){0,2}"
                   r"(cleats|rackets?|racquets?|clubs|bats?|gloves?|skis|skates|helmets?|paddles?|sticks?|boards?|balls)",
                   r"equipment", r"\bgear\b", r"what (should|do|does|to|can|would) (i|you|we|my \w+|one|kids|beginners|a beginner|he|she) wear",
                   r"what to wear",
                   r"what (\w+ )?(clubs|club|rackets?|racquets?|bats?|balls?|shoes|skates|skis|boards?|gloves?|sticks?|bikes?|helmets?"
                   r"|paddles?|bows?|darts|wetsuit|goggles|cleats|pads) (should|do|does|will|would) (i|you|we|my \w+|one|a beginner"
                   r"|beginners|kids) (need|buy|get|use|start with)",
                   r"what (do|will|would|should|does) (i|you|we|my \w+|one|a beginner|beginners|kids|he|she|they) (need|buy|get)"
                   r"(?! to (know|learn|understand|do|be|remember|consider|think|watch|expect|work|practice))\b",
                   r"what (kind|type|sort|size|brand|weight|length) of (\w+ )?(ball|balls|bat|bats|racket|rackets|racquet|racquets|stick|sticks"
                   r"|club|clubs|shoes|cleats|glove|gloves|skates|helmet|helmets|pads|board|boards|paddle|paddles|goggles|wetsuit|skis|boots"
                   r"|strings|mouthguard|bow|bows|arrows|darts|kart|karts|sword|surfboard|snowboard|skateboard)",
                   r"(choos\w*|pick\w*|buy\w*|get|getting|shop\w*|looking for) (for )?(a|an|the|my|new|first|good|some)? ?(\w+ ){0,2}(ball|bat|racket|racquet|stick|club"
                   r"|clubs|cleats|glove|skates|helmet|board|paddle|skis|boots|wetsuit|goggles|bike|bicycle|surfboard|snowboard|skateboard)s?\b",
                   r"(look|looking) for (in|when buying|when choosing) (a|an|the|my|new|your)? ?(\w+ ){0,2}(ball|bat|racket|racquet|stick"
                   r"|club|clubs|cleats|glove|mitt|skates|helmet|board|surfboard|snowboard|skateboard|paddle|skis|boots|wetsuit|bike|shoes)s?\b", r"(what|which) (size|weight) (ball|bat|racket|glove|stick)",
                   r"what (shoes|boots|gear|equipment|kit) (do|should|will|would|does) (i|you|we|my \w+|she|he|they|one|a beginner|beginners) (need|get|buy|use|wear)",
                   r"(looking for|need|want|buy\w*|get|getting|shop\w*( for)?|choos\w*|pick\w*) (a |an |some |my )?(\w+ )?(pair|pairs|set|sets) of"
                   r" (\w+ ){0,2}(cleats|shoes|skates|skis|gloves|clubs|goggles|boots|sneakers|pads|shin guards|irons|trainers)",
                   r"(do|will|would|should) (i|we|you|he|she|they|my \w+) need (special|any|my own|new|proper|a|an)? ?(\w+ )?"
                   r"(shoes|boots|gear|equipment|clothes|clothing|helmet|board|skis|paddle|kit)"]),
    ("muscles", [r"(what|which) muscles", r"muscles? (does|do|will|would|can) (it|\w+)( \w+)? (work|use|build|target|train|tone|strengthen)",
                 r"(work|works|use|uses|build|builds|target|targets|tone|tones) (\w+ )?muscles"]),
    ("first_time", [r"(for the|my|our|his|her|their) (very )?first time(?! (watching|at a|at the|seeing|going to|attending|to watch|to see))",
                    r"(my|our|his|her|their) first (\w+ )?(lesson|lessons|class|session|ride|outing|dive|hike|climb|swim|paddle)"]),
    ("fear", [r"(afraid|scared|frightened|terrified|fearful|nervous|anxious|worried) (of|about) (the |deep |open |big )?(water|deep water"
              r"|drowning|falling|fall|falls|the ball|getting hit|being hit|heights|height|waves|the ice|crashing|speed|going fast)",
              r"(fear|phobia) of (water|deep water|drowning|falling|heights|the ball|getting hit|waves|speed)",
              r"(afraid|scared) (to|that i will|i will|i might|i would|of) (fall|drown|get hit|crash)"]),
    ("swim_skill", [r"not (a |the )?(very |really )?(strong|good|great|confident) swimmer", r"(weak|poor|bad|nervous) swimmer",
                    r"(can not|cannot|do not know how to|never learned to|never learned how to) swim",
                    r"(not|never been) (very |really )?good at swimming"]),
    ("height", [r"(i am|he is|she is|my \w+ is) (really |very |pretty |quite |kind of |a bit |too |not )?(short|small|not (very )?tall)",
                r"too (short|small) (for|to)", r"(have|need) to be tall", r"tall enough", r"(does|do) (my )?height matter",
                r"height (matter|matters|important|advantage|disadvantage)", r"being (short|small)",
                r"(short|small) (people|players|person|guys|girls|athletes|kids)"]),
    ("position_choice", [r"(what|which) position (should|would|could|do|can) (i|my \w+|he|she|we|a beginner|beginners|you) (play|try|choose|pick|start)",
                         r"(what|which) position (is|would be) (the )?(best|good|right|easiest) for",
                         r"best position for (me|a beginner|beginners|my \w+|someone|kids|a kid)"]),
    ("fitness_level", [r"out of shape", r"not (very |that |really |in )?(fit|athletic|sporty)", r"unfit",
                       r"not in (good |great |the best )?shape", r"never been (very )?(sporty|athletic|active)"]),
    ("join_league", [r"(join|joining|sign up for|signing up for|find|finding|looking for|look for|start|starting) (a |an |the |some )?"
                     r"(local |adult |youth |kids |rec |recreational |beginner |social |coed |women's |men's |weekly )?(\w+ )?"
                     r"(league|leagues|club|clubs)",
                     r"(youth|adult|kids|rec|recreational|local|beginner|social|coed) (\w+ )?(leagues?|clubs?)"]),
    ("late_start", [r"too (old|late) (to|for)", r"(am i|i am|is it) (\w+ ){0,2}too (old|late)", r"never too (old|late)",
                    r"(start|starting|begin|beginning|learn|learning|take up|taking up|pick up|picking up|get into|getting into|try|trying)"
                    r" (\w+ ){0,3}(at|in my|in your|in their) (\d\d|thirties|forties|fifties|sixties|seventies|30s|40s|50s|60s|70s"
                    r"|late \w+|mid \w+|age \d\d|my age|this age)",
                    r"as an? (adult|grown up|older adult|senior|retiree)",
                    r"adults? (can |could )?(\w+ )?(learn|start|take up|pick up|get into|begin)", r"(at|in) my age",
                    r"(can|could) (i|you|someone|one|a person|people) still (learn|start|take up|get into|get good|become)",
                    r"late (starter|starters|bloomer|bloomers)",
                    r"(i am|i'm|im) (\d\d|in my (thirties|forties|fifties|sixties|seventies|30s|40s|50s|60s|70s))"
                    r"(?= (and|but|so|can|could|is|will|would))"]),
    ("age", [r"what age", r"how old (should|do|does|must|can|would) (my|a|kids|children|you|one|he|she) (\w+ )?(be|start|play|begin)",
             r"too young (to|for)", r"(right|best|good|safe|minimum) age", r"(for|start) (kids|children|toddlers) (to|at)",
             r"how old (do|does|must|should) (you|i|one|kids|children|my \w+|he|she|they) (have to|need to|got to) be", r"youngest age",
             r"how young (can|should|do|does|is|are|could)"]),
    ("speed", [r"how fast (do|does|can|is|are|did|will|would) (a |an |the )?(\w+ ){0,2}(cars?|horses?|runners?|sprinters?|swimmers?"
               r"|cyclists?|riders?|bikes?|boats?|skiers?|pitchers?|pitches|balls?|serves?|pucks?|shuttlecocks?|shuttles?|drivers?"
               r"|players?|athletes?|bolt|jockeys?|rowers?|skaters?|karts?|racehorses?|thoroughbreds?|shots?|slapshots?|smash\w*"
               r"|throws?|fastballs?|it|they)( (go|run|swim|ride|drive|travel|throw|hit|serve|skate|move|fly|race|reach|get|bowl))?",
               r"top speeds?", r"(average|maximum|max|record) speeds?", r"what speeds? (do|does|can|is|are)",
               r"how many (mph|miles per hour|miles an hour|km/h|kph|kilometers per hour|kilometres per hour)"]),
    ("cost", [r"expensive", r"how much (does|do|will|would|is|are) (it|\w+)( \w+)? (cost|run|set)", r"(cost|price) (of|to)",
              r"cheap(ly|est)? (way|to)", r"on a budget", r"affordable"]),
    ("season", [r"when (does|is|do|did) (the )?(\w+ ){0,2}season", r"(how long|how many games|how many weeks|how many months) (is|are|in) (the|a) (\w+ )?season",
                r"what (months?|time of year|time of the year) (is|does|do|are)", r"season (start|end|begin|run|last)"]),
    ("watch", [r"(on|available on|watch it on|shown on|air on|airing on) (regular |normal |free |network |cable |live )?(tv|television)\b",
               r"pay per view", r"\bppv\b", r"(tv|television) (channel|network|station)", r"what channel", r"stream\w*",
               r"(where|how) (can|do|could|should) (i|we) (watch|see|catch|follow)", r"broadcast\w*", r"televised"]),
    ("watch_place", [r"(a |some |any )?(place|places|somewhere|spot|spots|bar|bars|pub|pubs) to (watch|see|catch)"]),
    ("tickets", [r"(?<!season )tickets?", r"(buy|get|book|find) (good |cheap )?seats", r"box office"]),
    ("tryouts", [r"try ?outs?", r"trying out", r"try out for", r"make the (team|cut|varsity|squad)"]),
    ("mental", [r"stress(ed|ful)? (out )?(before|about|over|for)", r"nervous", r"nerves", r"anxi\w*", r"(under|handle|handling|deal with|cope with|manage) (the )?pressure", r"pressure",
                r"confiden\w*", r"mentally", r"mental (game|toughness|prep|preparation|side|strength|block)", r"(stay|keep|remain) (calm|focused|composed|relaxed)",
                r"psych\w* (up|out|myself)", r"choke|choking", r"butterflies", r"calm (down|my nerves|myself|the nerves)",
                r"(relax|relaxed) (before|during)", r"get in the zone", r"(focus|concentrate) (better|during|in|on the)"]),
    ("bounce_back", [r"(after|from) (a|the|our|my|this|that) (\w+ )?(loss|losses|defeat|losing streak|bad game|tough loss|bad match)",
                     r"(deal|cope|dealing|coping) with (a |the |our |my )?(\w+ )?(loss|losses|defeat|losing)",
                     r"(lost|losing) (a lot|every|all|again|streak|the game|the match|games|matches|so many)", r"bounce back",
                     r"(get|got|getting) over (a|the|my|our|this) (\w+ )?(loss|defeat)"]),
    ("motivation", [r"motivat\w*", r"(team|player) morale", r"(get|getting|gets|i get) bored", r"boring"]),
    ("hydration", [r"hydrat\w*", r"dehydrat\w*", r"how much (water|fluid|fluids)",
                   r"how many (liters|litres|bottles|cups|glasses|ounces|oz) of (water|fluids?)", r"sports drinks?", r"gatorade", r"powerade",
                   r"electrolytes?", r"what (should|do|can) (i|we|my \w+|he|she|they|players|athletes|kids) drink",
                   r"(drink|drinking) (water|enough|fluids)"]),
    ("nutrition", [r"(eat|eating|food|foods|meal|meals|snack|snacks|drink|drinks|fuel) (before|after|during|for) (a |the |my |our |each |big )?(\w+ )?"
                   r"(game|games|match|matches|practice|training|race|tournament|meet|competition|tryout|tryouts)",
                   r"(pre|post) (game|match|race) (meal|meals|snack|snacks|food)", r"what should (i|we|my \w+|athletes|players|he|she) eat",
                   r"(sports )?nutrition", r"carb (load|loading)",
                   r"(eat|eating) (right |just |shortly |an hour |two hours |the night |the day |the morning )(before|after)",
                   r"(how long|how soon|when) (before|after) (a |the |my |our )?(\w+ )?(game|match|race|practice|tournament|meet)"
                   r" (should|can|do|must) (i|we|you|he|she|they) eat", r"when (should|do) (i|we|he|she|my \w+) eat",
                   r"(breakfast|lunch|dinner) (before|on the day of|for) (a |the |my |our )?(\w+ )?(game|match|race|tournament|meet)",
                   r"game day (meal|meals|food|breakfast|snacks?)", r"(team|halftime|half time) snacks?",
                   r"snacks? (for|to bring for|to bring to) (the|my|our|a) (\w+ ){0,2}(team|kids|players)",
                   r"(good|best|healthy|ideal|quick|light|right) (breakfast|lunch|dinner|meal|meals|snack|snacks) (\?|$|before|for (it|that|the game|the match|the race))"]),
    ("warmup", [r"warm (up|ups)", r"warmups?", r"stretch(es|ing)? (before|for)", r"cool (down|downs)"]),
    ("recovery", [r"recover(y|ing)? (after|from|between|faster|quickly)", r"(sore|soreness) (after|from)", r"recovery"]),
    ("training", [r"how (long|many weeks|many months|much time) (should|do|does|will|would) (i|you|we|it|one|my \w+) (need to |have to )?"
                  r"(train|prepare|take to (train|prepare|get ready))",
                  r"(exercises|workouts?|training|conditioning|strength training|cardio|gym work|weight training|lifting) (for|to (help|improve|get better at|prepare for))",
                  r"(get|stay|be) (in shape|fit|fitter|stronger|faster|in better shape) (for|before)",
                  r"(build|improve|increase|boost|work on) (my |your |our )?(stamina|endurance|speed|agility|strength|fitness|conditioning|power|explosiveness|quickness)",
                  r"(prepare|train|get ready) (for|before) (the |a |my |our |next )?(season|tryouts?|game|match|race|marathon|tournament)",
                  r"how (should|do|does|can|would|could) (i|we|he|she|they|you|my \w+) (best )?(prepare|train|get ready)",
                  r"(run|be|get) faster", r"jump higher", r"vertical( jump)?",
                  r"(structure|plan|organi[sz]e|build|set up|schedule) (my|a|the|your|our) (\w+ )?(training|workouts?|training plan"
                  r"|training schedule|weeks?|program|programme)", r"training (plan|plans|schedule|program|programme|routine)",
                  r"(training|preparing|getting ready) for (my|a|an|the|our) (first |next |big |upcoming )?(\w+ )?(race|marathon"
                  r"|triathlon|ironman|half marathon|5k|10k|season|tournament|meet|competition|tryouts?|fight|bout|century)"]),
    ("team_building", [r"team (building|bonding|chemistry|spirit|activities|traditions)", r"bond(ing)? (as a|with my|with the) team",
                       r"(build|improve|create) (team )?(chemistry|camaraderie|trust)", r"team ?building"]),
    ("spectator", [r"(first|1st) (\w+ ){0,2}(game|match|race|tournament) (as a fan|to watch|at the stadium|in person|live)",
                   r"(going|go|taking \w+|take \w+) to (a|my|our|the|his|her) (first )?(\w+ ){0,2}(game|match|race|tournament|meet)",
                   r"what (should|do) (i|we) (bring|wear|expect|know) (to|at|for|when going to|before going to) (a|the|my|our)"
                   r"(?! (\w+ ){0,2}(class|classes|lesson|lessons|practice|practices|training|session|sessions|workout|course))",
                   r"(attend|attending|watching) (a|my|our|the) (\w+ ){0,2}(game|match|race|tournament) (in person|live)",
                   r"(spectator|fan) etiquette", r"etiquette (at|for|when watching)",
                   r"how early (should|do|to) (i|we|you)? ?(get|arrive|show up|be) (to|at)? ?(the )?(stadium|ballpark|arena|game|match"
                   r"|race|track|venue|park)"]),
    ("etiquette", [r"etiquette", r"(unwritten|unspoken) rules", r"(polite|rude|courteous|good manners|bad manners)"
                   r" (\w+ ){0,3}(on|at|in) (the|a) (course|court|lanes?|alley|slopes?|mountain|wall|gym|water|lineup|range)"]),
    ("coaching", [r"(run|running|plan|planning|lead|leading|organi[sz]e|organi[sz]ing|structure|structuring) (a |my |our |the )?(better |good |fun |great |productive )?"
                  r"(practice|practices|training sessions?|sessions)", r"practice plans?", r"coaching (tips|advice|ideas)",
                  r"(drills|activities|games) for (my|our|the) (team|players|kids|squad)", r"team (building|bonding|chemistry)",
                  r"(tips|advice) (for|on) (coaching|being a coach|a new coach|new coaches)"]),
    ("improve", [r"(how|ways) (can|do|could|should|would|to) (i|we|my \w+|you|one|someone)? ?(get better|improve|become better|be better|play better|step up"
                 r"|level up|get good|up my game|take my game|become a better)",
                 r"(tips|advice|drills|exercises|ways) (to|for|on) (improv\w*|get better|getting better|play better|playing better|up my|my game)",
                 r"improve (my|our|your|his|her|their) (\w+ )?(game|skills?|technique|play|performance|form|level)", r"get(ting)? better at",
                 r"(drills|practice ideas|training tips|practice tips)", r"improv(e|ing) at", r"better (player|golfer|swimmer|runner|skier|boxer)"]),
    ("lessons", [r"(need|take|taking|get|getting|book|booking|have) (\w+ ){0,2}lessons?", r"lessons? (worth|necessary|needed|required"
                 r"|a good idea)", r"(do|should|would|will|must) (i|we|you|my \w+|he|she|beginners) (need|take|get|have) (a |an |some |any )?"
                 r"(lesson|lessons|instructor|coach|class|classes)", r"(teach myself|learn on my own|self taught|without lessons"
                 r"|without a coach|without an instructor)", r"(instructor|coach) (worth it|necessary)",
                 r"worth (it )?(getting|taking|paying for|hiring|booking|having) (a |an |some )?(\w+ )?(lessons?|instructor|coach"
                 r"|class|classes)"]),
    ("beginner", [r"(basic|main|key|first|fundamental|essential|core) (skills|techniques|moves)",
                  # "I want to start curling. What's the most important thing to focus on?", "What's the first step?"
                  r"(most important|number one|biggest|main|first) (thing|things|tip|tips|lesson|lessons|step|steps|fundamental"
                  r"|fundamentals|technique|skill|shot|punch|move|stroke|lift)(?! (about|in|of) (the )?(game|history|rules|world))",
                  r"what (skills|techniques) (should|do|does|must) (i|you|beginners|a beginner|my \w+) (learn|need|practice|know)",
                  r"(how|where) (do|does|can|should|would|could) (i|we|you|one|my \w+|someone|beginners|adults|he|she|they) (start|get started|begin|get into|learn"
                  r"|pick up|take up|try)",
                  r"(tips|advice|suggestions|pointers) (for|to) (a |an |complete |absolute |total )?(beginner|beginners|newbie|newbies|new player|new players"
                  r"|first timer|first timers|getting started|start|starting|begin|beginning|learn|learning|novice|novices)",
                  r"how to (start|get started|begin|learn|get into|pick up|take up)", r"(beginner|beginners|novice|newbie|starter) (tips|advice|mistakes|guide|drills|lessons)",
                  r"what should (i|a beginner|beginners) (know|learn|focus on|start with|practice)( first)?", r"just (starting|started|beginning)( out)?",
                  r"getting started", r"(new to|start|starting|begin|beginning) (playing|learning)",
                  # The context names the plan: "I want to start running. Any tips?", "I'm thinking of taking up golf."
                  r"(want|wants|wanted|would like|planning|plan|plans|thinking|decided|hoping|looking|trying|keen|eager|ready|excited"
                  r"|meaning|considering|aiming|dying) "
                  r"(to |of |about |on )?(start|begin|take up|get into|try|learn|pick up|taking up|getting into|starting|trying"
                  r"|learning|picking up|beginning)(?! (about|more|the|how|what|why|when|who|where|which|tickets?|watching|to watch"
                  r"|following|to follow|my|our|his|her|their)(?= |$))",
                  r"(just|recently|finally) (started|began|took up|picked up|got into|signed up for)",
                  r"(i am|i'm|im) (\w+ )?new to", r"(i am|i'm|im) a (complete |total |absolute )?(beginner|novice|newbie)"]),
]

# Aspects whose answer is about the past or all time: a "right now" ask wants live facts.
TIMELY = frozenset(["records", "goat", "goat_women", "famous", "teams", "events", "season"])
_NOW = re.compile(r"(?:^| )(?:right now|currently|current|this (?:season|year|week|weekend|month)|today|tonight|last night"
                  r"|yesterday|latest|these days|at the moment|this past|last (?:season|year|week|weekend|game|match))(?= |$|\?)")

# Missing aspects fall back along this map: "famous players" can take the greatest-of-all-time cell.
FALLBACK = {"nations": "teams", "famous": "goat", "goat": "famous", "learn_time": "beginner", "improve": "beginner",
            "training": "improve", "teams": "records", "frequency": "format", "size": "equipment",
            "frequency_train": "training", "dimensions": "format", "etiquette": "spectator",
            "speed": "records", "wear": "equipment", "equipment": "wear",
            "muscles": "benefits", "first_time": "beginner", "nutrition_breakfast": "nutrition",
            "nutrition_night": "nutrition", "nutrition_during": "nutrition", "hydration": "nutrition",
            "scoring": "rules", "objective": "rules"}

# Worries a bare follow-up ("Is that okay?", "Can I still be good?") is about, ahead of "I want to start".
CONCERNS = ("fear", "swim_skill", "height", "fitness_level", "late_start")

# Questions of fact that a technique word earlier in the ask does not turn into a skill ask:
# "Who has hit the most home runs?" wants the record, not batting tips.
FACTS = frozenset(["records", "goat", "famous", "teams", "nations", "origin", "olympic", "host", "events", "speed",
                   "popular", "frequency"])

# "I'm going to my first baseball game. What should I know?": the user will watch, not play.
_WATCHING = re.compile(r"(?:^| )(?:(?:going|go|headed|heading|taking \w+|take \w+|bringing \w+) to (?:see |watch )?(?:a|an|my|our|the|his"
                       r"|her) (?:first )?(?:\w+ ){0,3}(?:game|match|race|tournament|meet|grand prix|test match|bout|fight)"
                       r"|(?:watch|watching|see|seeing|attend|attending) (?:a |an |my |our |the )?(?:\w+ ){0,3}(?:games?|match|matches"
                       r"|races?|tournament|meet|grand prix) (?:for the first time|live|in person)"
                       r"|(?:never|first time) (?:been to|going to|watching|at) (?:a |an )?(?:\w+ ){0,3}(?:game|match|race|stadium"
                       r"|ballpark|arena)|tickets (?:to|for) (?:a|the|my|our) (?:\w+ ){0,3}(?:game|match|race|tournament)"
                       r"|(?:going|go|headed|heading) to (?:watch |see )?(?:wimbledon|roland garros|the (?:us|french|australian) open"
                       r"|the masters|augusta|the super bowl|the world series|the world cup|the olympics|the kentucky derby"
                       r"|the derby|royal ascot|ascot|a grand prix|the grand prix|the tour de france|the indy 500|daytona"
                       r"|the daytona 500|wembley|twickenham|lord's|lords|fenway|wrigley|yankee stadium|anfield|old trafford"
                       r"|the stanley cup final|the nba finals|march madness|the final four))(?= |$|\?)")
# "What's a good outfit for a baseball game?", "What do I wear to a hockey game?": dressing to watch one.
_FAN_WEAR = re.compile(r"(?:^| )(?:outfits? for|wear to|wearing to|dress for|dressed for|dress to) (?:a|an|the|tonight s"
                       r"|tomorrow s|today s|this weekend s|next week s|saturday s|sunday s) (?:\w+ ){0,3}(?:game|games"
                       r"|match|race|tournament|grand prix|meet)(?= |$|\?)")
_PLAYING = re.compile(r"(?:^| )(?:play|playing|plays|compete|competing|my team|our team|i coach|coaching|race in|racing in"
                      r"|running in|i am running|swim in|tryouts?|trying out)(?= |$|\?)")
SPECTATE_ASPECTS = frozenset([None, "beginner", "learn_time", "improve", "equipment", "etiquette", "first_time", "wear"])
# A bare ask with one of these aspects keeps it over a situation named in the context.
OWN_ASKS = frozenset(["wear", "muscles"])
SITUATIONS = frozenset(["first_time", "beginner", "late_start"])
# "My daughter has volleyball tryouts next week. How can she prepare?"
_TRYOUT = re.compile(r"(?:^| )(?:try ?outs?|trying out|try out)(?= |$|\?)")
TRYOUT_ASPECTS = frozenset([None, "training", "improve", "beginner"])
# "Why is it important to warm up?" wants the reason (pybot/knowledge/fitness/exercise_science.py),
# not these how-to answers.
_WHY_ASK = re.compile(r"^(?:why|how come)(?= )|(?:^| )(?:important|importance|point of|purpose of|necessary)(?= |$)")
HOWTO_ASPECTS = frozenset(["warmup", "recovery"])
# "What does the setter do?", "What does a center back do?" ask about a role (the glossary), not technique.
_ROLE_ASK = re.compile(r"^(?:what|who) (?:does|do) (?:a|an|the) (?:\w+ ){1,3}do(?= |$|\?)"
                       r"|^what (?:is|are) (?:a|an) (?!(?:good|best|great|right|proper|correct|ideal|easy|fun|basic|common|simple)"
                       r"(?= ))(?:\w+ )?\w+(?: \?)?$")
# Opinion asks about a sport (knowledge/sports/opinions.py): a pick with one reason, then the question back.
_FAV_TEAM = re.compile(r"(?:^| )(?:what|which) (?:is|are) your (?:\w+ ){0,2}favou?rites? (?:\w+ ){0,2}(?:team|teams|club|"
                       r"clubs|franchise|side|country|nation)(?= |$|\?)|(?:^| )(?:do|would) you have (?:a |any )?favou?rites? "
                       r"(?:\w+ ){0,2}(?:team|teams|club|clubs|franchise|side)(?= |$|\?)|(?:^| )(?:which|what) (?:team|teams|"
                       r"club|side) do you (?:like|support|root for|cheer for|follow|pick)(?= |$|\?)")
_FAV_EVENT = re.compile(r"(?:^| )your (?:\w+ ){0,2}favou?rites? (?:\w+ ){0,2}(?:sport|sports|event|events)(?= |$|\?)")
_FAV_PLAYER = re.compile(r"(?:^| )who (?:is|are) your (?:\w+ ){0,3}favou?rites?(?= |$|\?)|(?:^| )(?:do|would) you have (?:a |any )?"
                         r"favou?rites? (?:\w+ ){0,2}(?:player|players|athlete|athletes|driver|drivers|golfer|boxer|fighter|"
                         r"swimmer|runner|cyclist|skater|gymnast|wrestler|star|stars)(?= |$|\?)|(?:^| )(?:what|which) is your "
                         r"(?:\w+ ){0,2}favou?rite (?:\w+ ){0,2}(?:player|athlete|driver|golfer|boxer|fighter)(?= |$|\?)")
_TAKE = re.compile(r"(?:^| )(?:what do you (?:think|feel) (?:of|about)|what is your (?:opinion|take|view|thoughts|verdict) "
                   r"(?:on|of|about)|how do you feel about|what is your favou?rite (?:thing|part) (?:about|of)|what do you "
                   r"(?:like|love|enjoy) (?:most |the most |best )?about) (?P<o>.+?)(?: \?)?$")
_TAKE_FILLER = frozenset("the a an it this that sport game games league these days nowadays lately so far as".split())
# "What is a slap shot in hockey?": a term with the sport after it, answered by its glossary entry if it has one.
_DEFINE_IN = re.compile(r"^what (?:is|are) (?:a |an |the )?(?P<s>(?:\w+ ){0,2}\w+) (?:in|for) (?:\w+ ){0,2}\w+(?: \?)?$"
                        r"|^what (?:is|was) the (?:main )?(?:role|job|purpose|point) of (?:a |an |the )?"
                        r"(?P<r>(?:\w+ ){0,2}\w+)(?: (?:in|on) (?:\w+ ){0,2}\w+)?(?: \?)?$"
                        r"|^what (?:does|do) (?:the )?(?:word |term |phrase )?(?P<m>(?:\w+ ){0,2}\w+) (?:mean|stand for)"
                        r"(?: in (?:\w+ ){0,2}\w+)?(?: \?)?$")
# "Is 30 too old to start soccer?" wants "No, ..."; "Can adults learn to skate?" wants "Yes, ...".
_TOO_LATE = re.compile(r"(?:^| )too (?:old|late)(?= |$|\?)")

# A bare ask ("Any tips?") after a context that names a sport but no aspect: what the person is doing
# says what the tips are for (_situation). Inferred aspects score a little under stated ones.
_SIT_COACH = re.compile(r"(?:^| )(?:coach|coaching|coached) (?:a|an|my|our|the|his|her|their|this|youth|kids|junior)(?= )")
_SIT_COMPETE = re.compile(r"(?:^| )(?:(?:playing|competing|racing|running|swimming|riding|skating|fighting|bowling|golfing|rowing"
                          r"|entered|entering|signed up for|registered for|taking part in|participating in) (?:in )?(?:a|an|my|the"
                          r"|our|this|next) (?:\w+ ){0,3}(?:event|tournament|match|race|competition|meet|championship|scramble"
                          r"|outing|regatta|bout|fight|league game)|(?:my|a|his|her|our) (?:first|big|next|upcoming) (?:\w+ ){0,2}"
                          r"(?:tournament|competition|race|meet|event|bout|fight|regatta))(?= |$|\?)")
_SIT_IMPROVE = re.compile(r"(?:^| )(?:improv\w*|get(?:ting)? better|be better|better at|work(?:ing)? on|struggl\w*|having trouble"
                          r"|trouble with|(?:can not|cannot) seem to|plateau\w*|stuck at|lower my|raise my|up my game"
                          r"|to the next level)(?= |$|\?)")
_SIT_GEAR = re.compile(r"(?:^| )(?:looking for|shopping for|buying|buy|need|getting|choosing|choose|picking|upgrading|replacing)"
                       r" (?:a |an |some |my |new |a new |a good |good |a pair of |a new pair of |new pair of )?(?:(?:good|new|outdoor"
                       r"|indoor|cheap|beginner|kids|youth|decent|first|right|best|used|leather|wooden|lightweight|budget"
                       r"|affordable) )*(?:(?:\w+ )?(?:ball|balls|bike|bicycle|board|surfboard|snowboard|skateboard|racket"
                       r"|racquet|paddle|skis|skates|glove|gloves|bat|clubs|helmet|shoes|sneakers|cleats|wetsuit|goggles"
                       r"|gear|equipment|kayak|stick|bow|darts|hoop)(?= |$|\?)"
                       # a ball named like its sport is the ball only at the end of its phrase ("a good basketball
                       # for outdoors"), not before a noun ("basketball tips", "a football camp")
                       r"|(?:basketball|football|volleyball|baseball|softball)(?=$| \?| (?:for|to|that|which|i|we|and"
                       r"|any|do|can|what|with|or)(?= |$)))")
_SIT_START = re.compile(r"(?:^| )(?:learn\w* (?:to|how to)|new to|beginners?|novice|(?:just|recently) (?:started|began|took up|got"
                        r" into|picked up|joined|signed up)|(?:starting|started|beginning) (?:out|up|to|a|an|with|in|on)?"
                        r"|getting into|get into|got into|taking up|take up|took up|picking up|pick up"
                        r"|(?:sign|signing|signed) (?:\w+ ){0,2}up (?:for|to)|(?:going|want|wants|would like|planning|plan|hoping"
                        r"|decided|thinking about|thinking of|about) (?:to )?(?:try|trying|start|starting|learn|learning|take up"
                        r"|taking up|begin)|first (?:lesson|class|session|practice)|never (?:played|tried|done))(?= |$|\?)")
# What a "What are some popular X?" ask can list from a sport's own cells.
LIST_ASPECTS = frozenset(["types", "events", "famous", "teams", "positions", "places"])
# "What is it?" and "How does it work?" after the same context still want the overview or the rules.
INFER_SKIP = frozenset(["definition", "explain", "statement", "fact", "comparison", "quantity", "when", "why", "used_for",
                        "opinion"])

# A sport's own technique ask beats these broad advice aspects ("how can I improve my serve?"), and a
# worry its rows hold beats the general safety cell ("I'm overweight. Is running safe for me?").
SKILL_BEATS = frozenset(["improve", "beginner", "training", "learn_time", "equipment", "first_time", "safety"])

# "I coach a U10 soccer team. Any drill ideas?": advice for a coach is about running the team.
_COACH = re.compile(r"(?:^| )(?:i coach|we coach|coaching|(?:a|the|new|youth|volunteer|assistant|head|first time|team|soccer"
                    r"|basketball|baseball|football|volleyball|hockey|softball|little league) coach|coach (?:of|for)"
                    r"|my (?:players|team|squad|athletes|kids team)|our (?:players|team|squad))(?= |$|\?)")
COACH_ASPECTS = frozenset(["improve", "training", "beginner", "warmup"])
# Games for kids at a holiday, party or outing are not team practice (task #276).
_FAMILY_GAMES = re.compile(r"(?:^| )(?:easter|christmas|halloween|thanksgiving|holiday|holidays|birthday|party|parties"
                           r"|picnic|picnics|sleepover|rainy day|road trip|family|reunion|camping|beach|wedding|shower"
                           r"|classroom|recess|indoor games|backyard)(?= |$|\?)")
# A captain or someone motivating the others: motivation and bounce-back asks get the team answer.
_LEADER = re.compile(r"(?:^| )(?:captain|co captain|team leader)(?= |$)"
                     r"|motivat\w* (?:my|the|our) (?:\w+ )?(?:team|teammates|players|squad|kids|girls|boys|athletes)(?= |$)"
                     r"|keep (?:my|the|our) (?:\w+ )?(?:team|teammates|players|squad|kids) (?:motivated|going|positive)"
                     r"|(?:team|player) morale|team spirit")

# A child in the message: "Is my 11 year old too old to start gymnastics?" is an age ask.
_KID = re.compile(r"(?:^| )(?:(?:my|our|his|her|their) (?:son|sons|daughter|daughters|kid|kids|child|children|boy|boys|girl"
                  r"|girls|toddler|teen|teenager|grandson|granddaughter|grandkids|nephew|niece)|(?:[2-9]|1[0-7]) (?:year|yr) old"
                  r"|kids|children)(?= |$|\?)")

# "What's popular in esports?", "What are some popular types?" want a list (the examples module).
_LIST_POPULAR = re.compile(r"^(?:what|which) (?:\w+ ){0,3}(?:is|are|were|was) (?:some |the |most )?(?:\w+ )?(?:popular|famous|well known)"
                           r"|popular (?:types|kinds|ones|options|choices|games|events|teams|players|sports|brands|races"
                           r"|styles|moves|tricks|clubs|leagues|positions|drills)")

# Words that say the message is about sport even without a sport's name ("the big game tomorrow").
_GAME_CUES = frozenset("""game games match matches tournament tournaments race races meet tryout tryouts season playoffs
    playoff championship finals team teammates coach league competition sport sports athlete athletes
    referee referees refereeing umpire umpires officiating""".split())
# Work talk that shares only "team" or "coach" with sport ("I freeze when I speak up in team meetings", "my
# team makes rushed decisions"): the no-sport generics (game-day nerves, practice plans) skip it unless a
# game word says it is sport after all.
_WORK_TALK = re.compile(r"(?:^| )(?:meetings?|stand ?ups?|at work|my job|workplace|office|my boss|my manager"
                        r"|coworkers?|co workers?|colleagues?|clients?|deadlines?|projects?|employees?|company"
                        r"|career|emails?|promotion|performance review)(?= |$|\?)")
_GAME_WORDS = frozenset("""game games match matches tournament tournaments race races tryout tryouts playoffs playoff
    championship finals league referee referees umpire umpires""".split())
# Games and matches that are not sport.
_AVALANCHE = re.compile(r"\b(avalanche\w*|snow slides?)\b")
_NOT_SPORT = re.compile(r"(?:^| )(?:video games?|board games?|card games?|game night|gaming|chess|poker|dating|tinder|bumble"
                        r"|a match on|interview|presentation|exam|test|recital|concert|audition|speech|debate|spelling bee"
                        r"|trivia|quiz|game show|hackathon|science fair|play date|playdate|sports cars?|sports drinks?"
                        r"|sports bras?|sports coats?|sports jackets?|sports betting|sports illustrated|sports utility)(?= |$|\?)")
# Pets and animals: "my dog loves tennis balls" is not a tennis question.
_PET = re.compile(r"(?:^| )(?:dog|dogs|puppy|puppies|cat|cats|kitten|kittens|pet|pets|hamster|parrot|bird|birds|horse|horses)(?= |$|\?)")
_PET_OK = frozenset(["horse_racing", "horse_riding", "polo"])
# Films and shows about a sport are knowledge/sports/screen.py's: "the best baseball movies ever made"
# is not a greatest-player ask, nor "a racing film to watch tonight" a live-score one.
_SCREEN_ASK = re.compile(r"(?:^| )(?:movies?|films?|flicks?|biopics?|documentar(?:y|ies)|docuseries"
                         r"|tv (?:shows?|series)|netflix (?:shows?|series))(?= |$|\?)")

# Words a sport-only ask may hold besides the sport's name: "Tell me about cricket."
_BARE = frozenset("""? a about all an and any anything are as at be bit can could do does else explain facts for give
    have hear help how i idea ideas in info information interested into is it know learn learning let like little
    lot me more much my of on one ones please quick share should so some something sport sports tell than that the
    choose pick buy get start bring wear expect pack am really very just always been keen eager excited find out read
    look kind type sort brand consider work works let them him her he she started starting begin
    thing things this to topic understand want was we were what whats which who why will with would you your tips
    advice suggestions pointers recommendations recommend suggest basics basic overview introduction intro
    curious wondering fan big huge love interesting
    okay ok fine problem normal possible still do be good deal handle overcome over past through comfortable worried
    worry concern issue racing looking women's womens men's mens college pro professional youth high school olympic
    international competitive recreational amateur girls boys watching following women men tv television
    tournament tournaments event events""".split())
# An ask that only points back at the context: "My friend said Russia was banned. Why did that happen?",
# "...the flame has ever gone out. Has it?", "Is that true?". Its facts come from the whole message.
_POINTERS = _BARE | frozenset("""has had did true truth happen happened happens mean means meant ever actually real
    right correct case cases example examples those these they their there its person people name word come comes
    from where when story myth rumor not or made up why""".split())
_POINTS_BACK = re.compile(r"(?:^| )(?:it|that|this|those|these|they|them|so|there)(?= |$|\?)")
# Live-looking words in another sense: "How do the judges score it?", "How long until I see results?"
_NOT_LIVE = re.compile(r"(?:^| )(?:(?:see|get|getting|notice|noticing|expect|show|shows|any|real|faster|quick|quicker"
                       r"|visible|lasting) results|(?:judges?|judging|referees?|officials?|they|you|we|i|to) "
                       r"(?:score|scores|scored))(?= |$|\?)")
# An ask about a person already named: "What did she win?", "Is he the greatest?"
_PRONOUN = re.compile(r"(?:^| )(?:he|she|him|her|his|hers|himself|herself)(?= |$|\?)")
_TEAM_PRONOUN = re.compile(r"(?:^| )(?:they|them|their|theirs|the team|the club|this team|that team)(?= |$|\?)")
# "I'm interested in learning more about lacrosse." wants the overview.
_LEARN = re.compile(r"(?:^| )(?:interested in|curious about|want to (?:learn|know)|would like to (?:learn|know)|learning about"
                    r"|learn more about|know more about|tell me about|getting into|new to|looking for (?:some )?(?:information|info)"
                    r"|(?:information|info) (?:about|on)|reading (?:up )?(?:about|on)|researching|(?:big|huge|massive) fan of"
                    r"|(?:love|enjoy|like) (?:watching|following|playing)|really into)(?= |$|\?)")
# "What sport would help my son build confidence?" asks which sport (pybot/knowledge/sports/choosing.py).
_CHOOSE = re.compile(r"(?:^| )(?:what|which|a good|the best|any) (?:\w+ )?(?:sport|sports|activity|activities)(?= |$)")
# A fan sharing what they love: "I'm a big fan of rugby.", "I love watching tennis."
_FAN = re.compile(r"(?:^| )(?:(?:big|huge|massive) fan of|(?:love|enjoy) (?:watching|following)|really into)(?= |$)")
_FAN_OF = dict([(sid, "team") for sid in ("soccer", "basketball", "american_football", "baseball", "hockey", "volleyball",
                                          "rugby", "cricket", "lacrosse", "water_polo", "field_hockey", "softball",
                                          "world_cup", "womens_world_cup")]
               + [("formula1", "driver"), ("nascar", "driver"), ("karting", "driver"), ("cycling", "rider"),
                  ("boxing", "fighter"), ("mma", "fighter"), ("wrestling", "wrestler"), ("sumo", "wrestler"),
                  ("horse_racing", "horse"), ("olympics", "event"), ("winter_olympics", "event"),
                  ("paralympics", "event"), ("figure_skating", "skater"), ("gymnastics", "gymnast")])
# Names in the ask that are an event, league or trophy, not the sport itself ("What is the Ryder Cup?").
_EVENTISH = re.compile(r"(?:^| )(?:cup|open|masters|series|bowl|championships?|league|tour|games|olympics?|derby|classic"
                       r"|grand prix|grands prix|madness|final four|playoffs|draft|nba|wnba|nfl|mlb|nhl|pga|lpga|wwe|aew|ufc|mls"
                       r"|fifa|uefa|ncaa|ipl|ryder|wimbledon|roland garros|daytona|indy|le mans|stanley|super|marathon)(?= |$)")

# American football is the default meaning of "football" (the references are American); these
# words say the message means soccer.
_SOCCER_CUES = re.compile(r"(?:^| )(?:premier league|champions league|la liga|serie a|bundesliga|uefa|fifa|world cup|euros?"
                          r"|footballers?|goalkeepers?|keepers?|strikers?|midfielders?|midfield|wingers?|pitch|offside"
                          r"|football club|fc|england|english|uk|britain|british|europe|european|spain|spanish|italy|italian"
                          r"|germany|german|brazil|brazilian|argentina|france|french|manchester|liverpool|arsenal|chelsea"
                          r"|barcelona|real madrid|juventus|bayern|psg|messi|ronaldo|neymar|mbappe|haaland|pele|maradona"
                          r"|penalty kicks?|free kicks?|corner kicks?|header|headers|5 a side|five a side|kit)(?= |$|\?)")
_AMERICAN_CUES = re.compile(r"(?:^| )(?:nfl|american|college football|high school football|quarterback|touchdowns?|super bowl"
                            r"|flag football|tackle football|fantasy football|linebacker|end zone|field goals?)(?= |$|\?)")
# Sport words that make a weak name count ("I play squash", "squash racket").
_SPORT_WORDS = frozenset("""sport sports play plays playing played player players game games match matches team teams league
    coach coaching athlete athletes tournament tournaments olympic olympics competition compete competitive championship
    club lessons lesson practice training fan fans court racket racquet season pro professional""".split())

# Sport-independent answers; a sport's own cell wins over these.
GENERIC = {
    "mental": ("Nerves before a big game are normal and mean your body is getting ready. Stick to your usual routine, "
               "take a few slow breaths (in for 4, out for 6), and picture yourself making your first few plays well. "
               "Then focus on effort and the next play, not the scoreboard."),
    "motivation": ("Set small goals you control, like a skill to master this month or a fitness target, and track your "
                   "progress so you can see it. Train with friends or teammates who keep you accountable, mix in fun "
                   "games and new challenges, and remember why you started playing."),
    "motivation_team": ("Give the team a clear goal for the season and a small one for each practice, so everyone can see "
                        "progress. Keep practices fun with competitive drills and small-sided games, give every player "
                        "a role and specific praise for effort, and celebrate improvement, not only wins. Lead by "
                        "example with your own energy, especially after mistakes."),
    "bounce_back_team": ("After a loss, give everyone a little time, then talk first about what went well and pick just "
                         "one or two things to fix in the next practice. Set goals the players control, like effort, "
                         "communication and hustle, and celebrate progress, not only wins."),
    "compete": ("Treat it like a normal practice: sleep well the night before, eat a familiar meal two or three hours "
                "ahead, and arrive early to warm up and settle in. Once it starts, stick to your usual routine and think "
                "about the next point, shot or lap rather than the result. Early nerves usually fade after the first few "
                "minutes, so enjoy it."),
    "officiating": ("Most sports train new referees through a short certification course run by the governing body or "
                    "your local association, often online plus a field session, followed by a background check. You "
                    "start with youth games, which pay per match, and a mentor or assessor helps you move up."),
    "scholarship": ("Start early: keep your grades up, since NCAA eligibility needs core courses and a minimum GPA, register "
                    "with the NCAA Eligibility Center, and make a short highlight video. Email college coaches with your "
                    "stats, schedule and video, go to camps and showcases, and look at Division II, NAIA and junior "
                    "colleges too."),
    "go_pro": ("Play at the highest level you can, like a club academy or elite travel team, train every day on skills and "
               "fitness, and get seen at showcases, by scouts or through college sports. Very few players make it, about "
               "2% of college athletes, so keep up your schoolwork as a backup."),
    "playing_time": ("Encourage your child to ask the coach what they can work on to earn more minutes, since coaches "
                     "respond best to players. If you talk to the coach yourself, wait 24 hours after a game, ask for a "
                     "private chat, and keep it about your child's development, not other players."),
    "quit": ("Ask why first: a tough coach, burnout, friends or simply losing interest call for different answers. Many "
             "families ask kids to finish the season they committed to, then let them choose, and a different sport or a "
             "less intense team often brings back the fun."),
    "parents": ("Hold a short preseason meeting to explain playing time, how you'll communicate and a 24-hour rule after "
                "games, then send regular positive updates. Listen calmly when parents raise concerns, keep talks private "
                "and about their own child, and bring in the league if anyone crosses a line."),
    "burnout": ("Take a real break of a few weeks and tell your coach how you feel. Playing one sport all year raises the "
                "risk of burnout and overuse injuries, so experts suggest at least two or three months off from your main "
                "sport each year and trying other activities to keep it fun."),
    "frequency_train": ("Most recreational players improve well with two to four sessions a week, mixing skill practice, "
                        "games and one fitness session, with at least one full rest day. Competitive athletes train five or "
                        "six days a week, with easy days between the hard ones."),
    "comeback": ("Ease back in: start with shorter, lighter sessions two or three times a week, warm up longer than you "
                 "used to, and rebuild your fitness before going all out. Expect a few weeks of rust, focus on the basics "
                 "again, and stop if something hurts sharply instead of playing through it."),
    "bounce_back": ("Losing stings, so give yourself a little time, then look at the game honestly: pick one or two "
                    "things you can work on and one thing you did well. Get back to practice soon, focus on effort and "
                    "improvement rather than the scoreboard, and remember every great player has lost a lot."),
    "team_building": ("Mix fun challenges into practice, like relay races, partner drills and small-sided games with "
                      "rotating teams, and plan time off the field together, such as a team meal, a movie night or "
                      "volunteering. Pairing new players with veterans and celebrating effort build trust quickly."),
    "spectator": ("Get there early to find your seats and soak up the warm-up, check the venue's bag policy, and bring "
                  "layers, sunscreen or rain gear for outdoor games. Learn a couple of the team's star players and "
                  "chants beforehand, cheer for your side without abusing the other, and stay seated during play."),
    "warmup": ("Warm up for 10 to 15 minutes: start with easy jogging to raise your heart rate, then dynamic stretches "
               "like leg swings, high knees, walking lunges and arm circles, and finish with a few drills or sprints at "
               "game speed. Save long static stretches for the cool-down."),
    "recovery": ("Cool down with a few minutes of easy movement and stretching, drink water, and eat carbs and protein "
                 "within an hour or two. Sleep well, foam-roll sore muscles, and keep the next day light with a walk, "
                 "swim or easy ride rather than complete rest."),
    "coaching": ("Build each practice around a short warm-up, one or two skills taught in game-like drills, some "
                 "conditioning that matches the sport's sprints and movements, and small-sided games that teach teamwork "
                 "and tactics, then finish with a scrimmage. Keep everyone moving, give specific praise and one "
                 "correction at a time."),
    "tryouts": ("Show up early, in shape and ready, hustle on every drill, and talk to teammates on the field or court. "
                "Coaches watch attitude as closely as skill, so listen, apply their feedback right away and keep going "
                "after mistakes. In the weeks before, sharpen your basics and your fitness."),
    "injury_care": ("For a sprain or strain, follow RICE for the first two days: rest, ice for 15 to 20 minutes every few "
                    "hours, a compression wrap and keeping it raised. Ease back with gentle movement as the pain allows, and "
                    "see a doctor if you can't bear weight, it's badly swollen or numb, or it isn't better in a week."),
    "injury_time": ("A mild sprain or strain usually takes one to three weeks, a moderate one three to six, and a bad "
                    "tear can take a few months. Go back once you can walk, jog, jump and change direction without pain, "
                    "start with light sessions, and see a doctor or physio if it isn't improving after a week or two."),
    "fear": ("Start where you feel safe and build up in small steps: a beginner class with a patient coach, the right "
             "protective gear, and practicing the scary part in a controlled way. Fear fades fastest with repetition, so "
             "short, regular sessions beat one big push."),
    "swim_skill": ("Take a few adult swimming lessons first, aiming to swim about 100 meters and float calmly; most water "
                   "sports also have you wear a life jacket or stay in shallow water while you learn."),
    "height": ("Yes. Skill, speed and practice matter more than height in most sports, and every sport has positions "
               "where smaller, quicker players shine, so work on your technique and fitness and play to your strengths."),
    "fitness_level": ("You don't need to be fit to start, since the sport will get you fit. Pick a beginner class or a "
                      "relaxed league, keep the first sessions short, take breaks whenever you need them, and add a "
                      "little more each week."),
    "join_league": ("Your city's parks and recreation department and local clubs run leagues for kids and adults by age "
                    "and level, usually with spring, summer and fall seasons. The sport's national association has a club "
                    "finder and Meetup lists social and beginner leagues; ask about skill level, cost and how many games "
                    "a season before you sign up."),
    "late_start": ("Plenty of people take up a sport in their 30s, 40s and later. Join an adult beginner class or a "
                   "recreational league, build fitness gradually with two or three sessions a week, warm up well, and "
                   "judge your progress against yourself, not against people who started as kids."),
    "paid": ("It varies hugely: top stars in the NBA, NFL, MLB and European soccer earn tens of millions a year plus "
             "endorsements, and the average NBA salary is over $10 million, but minor leaguers, most women's pro players "
             "and athletes in smaller sports earn far less, often under $100,000, and many Olympians rely on sponsors."),
    "live": ("I can't see live scores or schedules, but the ESPN app, the league's or team's own app, or a quick web "
             "search shows the latest scores, results and who's playing next, and you can turn on alerts for your team."),
    "watch": ("Big events are usually on a national TV network, with earlier rounds or extra coverage on cable or "
              "streaming. The event's or league's official website and app list the broadcasters in your country, and "
              "searching the event's name with 'TV schedule' shows the times."),
    "watch_place": ("A sports bar or pub showing the game is the classic choice: call ahead to check they'll have it on "
                    "with sound, and book a table for a big final. Many cities also host free public screenings in fan "
                    "zones, or you can host a watch party at home with friends and snacks."),
    "tickets": ("Buy from the team's or event's official website or app, often through Ticketmaster, for face-value "
                "seats, or from resale sites like StubHub, SeatGeek and Vivid Seats, comparing all-in prices with fees. "
                "Weeknight games and upper-level seats are cheapest, and resale prices often drop close to game time."),
    "maintenance": ("Clean and air-dry your gear after every use, store it away from heat and direct sun, and check it "
                    "now and then. Replace protective gear like helmets, mouthguards and pads as soon as it's cracked, "
                    "worn or doesn't fit, and sports shoes once the cushioning goes flat, usually after six months to a "
                    "year of regular use."),
    "lessons": ("A few lessons are worth it for most sports: a coach gets your basic technique and safety right from "
                "the start, which is much easier than unlearning bad habits later. Group lessons cost less than private "
                "ones and are a good way to meet people to play with, and two or three are often enough to get going."),
    # What to eat and drink, by when (_nutrition_kind picks the key): before is the default.
    "nutrition": ("Have a carb-rich meal with a little lean protein two to four hours before, like pasta with "
                  "chicken, a turkey sandwich or oatmeal with a banana, then a light snack such as a banana or a "
                  "granola bar about an hour before if you're hungry. Sip water through the day, and refuel with "
                  "carbs and protein within an hour of finishing."),
    "nutrition_breakfast": ("Have breakfast two to three hours before the start: oatmeal with a banana and honey, toast "
                            "or a bagel with peanut butter, or eggs on toast with fruit, plus a glass of water. For an "
                            "early start, a lighter snack like a banana or yogurt an hour before beats a big meal, and "
                            "skip greasy food and anything new."),
    "nutrition_night": ("Have a normal, carb-rich dinner the night before, like pasta, rice or potatoes with chicken or "
                        "fish and some vegetables, and drink water through the evening. There's no need to stuff "
                        "yourself, so stick to foods you know sit well, and get a good night's sleep, which matters "
                        "just as much."),
    "nutrition_during": ("During a game, water at every break is usually enough, with orange slices, a banana or a "
                         "sports drink at halftime in long or hot games. At a tournament, eat small, easy snacks every "
                         "couple of hours between games, like bananas, grapes, pretzels, granola bars or half a peanut "
                         "butter sandwich, and save heavy or greasy food for after the last game."),
    "nutrition_after": ("Within an hour or so of finishing, have carbs plus some protein to refuel and repair your "
                        "muscles: chocolate milk, a turkey or peanut butter sandwich, Greek yogurt with fruit, or a "
                        "proper meal like rice or pasta with chicken. Drink water to replace what you sweated out, "
                        "with something salty if it was hot."),
    "nutrition_snacks": ("Orange slices and water are the classic halftime snack, and after the game kids love simple "
                         "things like bananas, grapes, apple slices, cheese sticks, pretzels, granola bars or popcorn. "
                         "Check for allergies first, and skip candy and sugary drinks, since water is all most kids "
                         "need."),
    "nutrition_daily": ("Build everyday meals around carbs for energy (rice, pasta, oats, potatoes, bread), a "
                        "palm-sized portion of protein at each meal (chicken, fish, eggs, beans or yogurt) and plenty "
                        "of fruit and vegetables, with water through the day. Athletes who train hard often need more "
                        "food than they think, so don't skip meals, and have a snack an hour or two before training."),
    "hydration": ("For most games and practices under about an hour, water is all you need: drink a glass or two in "
                  "the couple of hours before, sip at every break, and drink more afterwards. In long or hot games, "
                  "or if you sweat a lot, a sports drink like Gatorade helps by replacing salt and carbs. Pale yellow "
                  "urine means you're drinking enough."),
}

# When a what-to-eat ask is for, tested on the ask clause, then the whole message (first match in
# this order wins; none means before the game). Body goals and party food are not game-day fuel.
_NUTRITION_KINDS = [
    ("nutrition_snacks", r"team snacks?|halftime snacks?|half time snacks?|snacks? (for|to bring for|to bring to) (the|my|our|a)"
                         r" (\w+ ){0,2}(team|kids|players)|(in charge of|bringing|bring|turn to bring|turn for) (the )?snacks?"),
    ("nutrition_daily", r"diet|in general|every day|everyday|daily|meal plan|as an athlete|during the season|in season"
                        r"|off season|on a regular basis|on rest days|training days"),
    ("nutrition_after", r"after|afterwards|post|recover\w*|refuel\w*"),
    ("nutrition_during", r"during|between|halftime|half time|in between|all day"),
    ("nutrition_night", r"night before|day before|evening before|dinner before|the night|carb (load|loading)"),
    ("nutrition_breakfast", r"breakfast|morning game|morning match|morning race|early game|in the morning|tomorrow morning"),
]
_NUTRITION_KINDS = [(k, re.compile(r"(?:^| )(?:" + rx + r")(?= |$|\?)")) for k, rx in _NUTRITION_KINDS]
_BODY_GOAL = re.compile(r"(?:^| )(?:bulk\w*|gain (?:weight|muscle|mass)|put on (?:weight|muscle|size|mass)|build (?:muscle|mass)"
                        r"|lose (?:weight|fat)|losing weight|cut weight|make weight|weight class|lean out|get bigger|get leaner)(?= |$)")
_PARTY = re.compile(r"(?:^| )(?:party|parties|tailgat\w*|potluck|appetizers?|dips?|wings|nachos|guests|bbq|barbecue|cook for"
                    r"|recipes?|watch party|viewing party|watch|watching)(?= |$|\?)")
# "I hurt my knee at practice. How should I treat it?": the injury is in the context.
_TREAT_IT = re.compile(r"(?:^| )(?:treat|ice|wrap|tape|heal|rehab|look after|take care of|deal with|fix) (?:it|this|that|them)(?= |$|\?)")
_WOMEN = re.compile(r"(?:^| )(?:female|women|women's|womens|woman|ladies|lady|girls|wnba|lpga|wta|nwsl)(?= |$|\?)")
# "I'm a big fan of women's soccer. Who is the greatest player?": a women's game named anywhere.
_WOMENS_SPORT = re.compile(r"(?:^| )(?:(?:women's|womens|women|female|ladies|girls) (?:\w+ )?(?:soccer|football|basketball|tennis"
                           r"|golf|hockey|cricket|rugby|volleyball|softball|sports?|league|leagues|world cup|national team)"
                           r"|wnba|lpga|wta|nwsl)(?= |$|\?)")
_SPORT_WORD = frozenset(["sport", "sports"])
_LEARN_ASK = " What would you like to know, the rules, the big events or how to get started?"
_COMPETITION = re.compile(r"(?:^| )(?:competitions?|championships?|tournaments?|meets?|contests?|biggest|major|famous"
                          r"|prestigious|important|top|best known|well known|big)(?= |$|\?)")
_EVENTS_ASK = re.compile(r"(?:^| )(?:different|main|olympic|competitive|various) events(?= |$|\?)")
_LIVE_SPORTS = re.compile(r"(?:^| )(?:scores?|results?|standings|who is playing|who plays|playing tonight|schedule|fixtures?"
                          r"|(?:who|which (?:teams?|players?|countries)) (?:is|are|will be) (?:playing|in)"
                          r"|next (?:game|match|race|fight|bout)|tonight|this weekend|last night|yesterday|today|right now"
                          r"|this season|currently|latest|upcoming)(?= |$|\?)")
_BUY_ASK = re.compile(r"(?:^| )(?:buy|get|find|where|cost|costs|price|prices|cheap|cheapest|book|how much)(?= |$|\?)")
# "I'm looking for a new golf shirt. What styles are popular right now?": clothes named after a sport ask
# what is in style, not live scores, so the live reply steps aside for the trend and fashion rows.
_SPORT_GARMENT = re.compile(
    r"\b(?:golf|tennis|football|soccer|baseball|basketball|hockey|ski|skiing|snowboard|snowboarding|rugby"
    r"|cricket|bowling|polo|cycling|running|track|yoga|gym|workout|surf|surfing|swim|varsity|team"
    r"|nfl|nba|mlb|nhl|mls|wnba|college) "
    r"(?:shirts?|polos?|jerseys?|jackets?|coats?|pants|trousers|skirts?|dress|dresses|shorts|caps?|hats?|socks"
    r"|tops?|tees|t shirts?|hoodies?|sweaters?|sweatshirts?|vests?|outfits?|clothes|clothing|apparel|wear"
    r"|attire|leggings|bibs|suits?|gear)\b")
_ITEM_ASK = re.compile(r"(?:^| )(?:worth|value|valuable|appraise\w*|signed|autograph\w*|jersey|jerseys|memorabilia"
                       r"|rookie card|card|cards)(?= |$|\?)")
_TRIVIA_ASK = re.compile(r"(?:^| )(?:mascots?|troph(?:y|ies)|rivalr(?:y|ies)|superstitions?|superstitious|quotes?|hall of fame)(?= |$|\?)")
_COACH_ASK = re.compile(r"(?:^| )(?:coach|coaches|manager|managers|coaching)(?= |$|\?)")
_CHOICE = re.compile(r"(?:^| )(?:or|between|versus|vs|which (?:one|is|would|should|sport|of))(?= |$)")
_KID_CHOICE = ("Both are great choices, and the best one is the sport your child enjoys and wants to keep playing. Let "
               "them try a season or a few practices of %s and %s, ideally with friends, and see which one they ask to "
               "go back to. Many kids play both in different seasons until they're about 12, which builds all-round "
               "skills.")   # "sports drinks" is not a game
_FORMATION_CODE = re.compile(r"(?:^| )([2-5](?: [1-5]){2,4})(?= |$|\?)")
_IT_ASK = re.compile(r"(?:^| )(?:it|they|this|that|them)(?= |$|\?)")


def _nutrition_kind(focus, text):
    """The GENERIC key for a what-to-eat ask: the ask clause says when, else the whole message."""
    for part in (focus, text):
        for key, rx in _NUTRITION_KINDS:
            if rx.search(part):
                return key
    return "nutrition"


def _event_definition(name, wordset):
    """The glossary's definition of an event or league ("ryder cup", "nfl"), or None."""
    glossary.MODULE.warm()
    term = glossary.MODULE._pick(name, wordset)
    return term.definition if term is not None else None


_QUALIFIER = re.compile(r" (?:in|for) (?:the )?(?P<q>(?:\w+ ){0,2}\w+)$")


def _glossary_term(turn, name_words):
    """The glossary's definition of the term a definition ask names ("rbi", "technical foul in
    basketball"), or None when the ask is not a definition or names only the sport itself."""
    if turn.qtype != "definition" or not turn.subject:
        return None
    term = turn.subject
    m = _QUALIFIER.search(term)
    if m and set(m.group("q").split()) <= name_words:
        term = term[:m.start()]
    if not set(term.split()) - name_words:
        return None
    return _event_definition(term, turn.wordset)


def _events_named(sports, sid):
    """Names of events and leagues in the message that point to sport `sid` but are not its own name."""
    core = set(_BY_ID[sid].get("core") or _BY_ID[sid].get("names", ())[:1])
    return [n for _, s, n in sports if s == sid and n and n not in core and _EVENTISH.search(n)]


def _context_event(sports, ranked, focus, wordset):
    """"I'm curious about the Ryder Cup. How does it work?": an event or league named before a
    pronoun ask is what "it" means, so its glossary entry answers rather than the sport's rules."""
    pad = " " + focus + " "
    for n in _events_named(sports, ranked[0]):
        definition = (" " + n + " ") not in pad and _event_definition(n, wordset)
        if definition:
            return Candidate(definition, SCORE_CELL, "sports", "%s.event:%s" % (ranked[0], n))
    return None


_tables = None
_BY_ID = {}
_NAMES = {}          # normalized name -> (kind, id, weak)
_MAXN = 1


def _compile(rxs):
    if not rxs:
        return None
    return re.compile(r"(?<![a-z0-9'])(?:" + "|".join("(?:%s)" % r for r in rxs) + r")(?![a-z0-9'])")


_ASPECTS = [(name, _compile(rxs)) for name, rxs in ASPECTS if rxs]
_ASPECT_RX = dict(_ASPECTS)


def find_aspect(text, skills=()):
    """(aspect, skill answer) for `text`. Among aspects the one whose match starts first wins
    (ties: longer match, then earlier entry). A sport's technique ask ("how can I improve my
    serve?") beats the general advice aspects, and any aspect that starts later in the ask
    ("why do players fake injuries?"), but not an earlier question of fact ("who has the
    fastest serve ever?"). Among skills, the first row in the sport's table that matches wins,
    so tables list narrow asks ("free throws") before broad ones ("shooting")."""
    best = None
    for order, (name, rx) in enumerate(_ASPECTS):
        m = rx.search(text)
        if m:
            key = (m.start(), -(m.end() - m.start()), order)
            if best is None or key < best[0]:
                best = (key, name)
    aspect = best[1] if best else None
    first = None
    for order, (rx, answer) in enumerate(skills):
        m = rx.search(text)
        if m and (first is None or (order, m.start()) < first[0]):
            first = ((order, m.start()), answer)
    if first and (aspect is None or aspect in SKILL_BEATS
                  or (first[0][1] <= best[0][0] and aspect not in FACTS)):
        return "skill", first[1]
    return aspect, None


def _load():
    global _tables, _MAXN
    if _tables is not None:
        return
    sports, athletes, names, maxn = {}, {}, {}, 1
    mods = list(registry.data_modules("pybot.knowledge.sports"))
    defined, extensions = {}, []
    for mod in mods:
        for raw in getattr(mod, "SPORTS", ()):
            if raw.get("names"):
                defined[raw["id"]] = dict(raw)
            else:
                extensions.append(raw)
    for raw in extensions:
        # An entry without "names" extends the sport with that id: its cells fill gaps, and its
        # "aka" (more names), "weak", "not", "skills" and "facts" lists are added after the sport's own,
        # and "skills_first" rows before them.
        base = defined.get(raw["id"])
        if base is None:
            continue
        for key, value in raw.items():
            if key == "aka":
                base["names"] = list(base["names"]) + list(value)
            elif key in ("weak", "not", "skills", "facts"):
                base[key] = list(base.get(key, ())) + list(value)
            elif key == "skills_first":   # narrow rows that a sport's broad rows would shadow
                base["skills"] = list(value) + list(base.get("skills", ()))
            elif key != "id":
                base.setdefault(key, value)
    for mod in mods:
        for raw in getattr(mod, "SPORTS", ()):
            if not raw.get("names") or defined.get(raw["id"], {}).get("_kind"):
                continue
            s = defined[raw["id"]]
            s["_kind"] = "sport"
            s["_not"] = [" " + normalize(p) + " " for p in s.get("not", ())]
            s["_cues"] = frozenset(normalize(w) for w in s.get("cues", ()))
            s["_skills"] = [(_compile(rxs), (answer, s["id"])) for rxs, answer in s.get("skills", ())]
            s["_facts"] = [(_compile(rxs), answer) for rxs, answer in s.get("facts", ())]
            sports[s["id"]] = s
            for n, weak in [(n, False) for n in s.get("names", ())] + [(n, True) for n in s.get("weak", ())]:
                key = normalize(n)
                if key:
                    names.setdefault(key, ("sport", s["id"], weak))
                    maxn = max(maxn, len(key.split()))
        for raw in list(getattr(mod, "ATHLETES", ())) + [dict(t, team=True) for t in getattr(mod, "TEAMS", ())]:
            a = dict(raw)
            a["_kind"] = "athlete"
            a["_not"] = [" " + normalize(p) + " " for p in a.get("not", ())]
            athletes[a["id"]] = a
            for n, weak in [(n, False) for n in a.get("names", ())] + [(n, True) for n in a.get("weak", ())]:
                key = normalize(n)
                if key:
                    names.setdefault(key, ("athlete", a["id"], weak))
                    maxn = max(maxn, len(key.split()))
    by_id = dict(sports)
    by_id.update(athletes)
    _BY_ID.clear()
    _BY_ID.update(by_id)
    _NAMES.clear()
    _NAMES.update(names)
    _MAXN = maxn
    _tables = (sports, athletes)


def _keywords():
    _load()
    out = set(_GAME_CUES)
    for name in _NAMES:
        for w in name.split():
            out.add(w)
            out.add(w + "'s")
    return frozenset(out)


def _words(turn):
    return [w[:-2] if w.endswith("'s") else w for w in turn.words]


def find_names(turn):
    """[(word index, kind, id, name)] for every sport and athlete named, longest names first.
    Weak names count only when a sport word, or one of the entry's own `cues` ("running" needs
    "miles", "pace", "treadmill"...), is in the message, and not where the senses table reads the
    word in another sense ("running a bake sale for the team"); `not` phrases veto an entry."""
    _load()
    words = _words(turn)
    padded = " " + " ".join(words) + " "
    wordset = set(words)
    sporty = bool(_SPORT_WORDS & wordset)
    view = None
    found, i = [], 0
    while i < len(words):
        hit = None
        for n in range(min(_MAXN, len(words) - i), 0, -1):
            key = " ".join(words[i:i + n])
            if key in _NAMES:
                hit = (n, key)
                break
        if not hit:
            i += 1
            continue
        kind, eid, weak = _NAMES[hit[1]]
        e = _BY_ID[eid]
        cued = sporty or bool(wordset & e.get("_cues", frozenset()))
        if weak and cued:
            if view is None:
                view = senses.View(" ".join(words))
            cued = not view.text_for("sports." + eid).split()[i].startswith("~")
        if not (weak and not cued) and not any(p in padded for p in e["_not"]):
            found.append((i, kind, eid, hit[1]))
        i += hit[0]
    return found


def _resolve_football(turn, found):
    """"football" is American football unless the message says soccer."""
    out = []
    for i, kind, eid, name in found:
        if eid == "american_football" and name == "football":
            if _SOCCER_CUES.search(turn.text) and not _AMERICAN_CUES.search(turn.text):
                eid = "soccer"
        out.append((i, kind, eid, name))
    return out


def _bare(text, name_words):
    return not [w for w in text.split() if w not in _BARE and w not in name_words]


def _points_back(focus):
    """True for an ask whose only content is a pointer back at the context: "Is that true?"."""
    return bool(_POINTS_BACK.search(focus)) and all(w in _POINTERS for w in focus.split())


def _situation(text):
    """The aspect a bare ask wants when the context names a sport but no aspect: coaching, watching,
    competing in an event, working on their game, buying gear, or starting out (in that order)."""
    if _COACH.search(text) or _SIT_COACH.search(text):
        return "coaching"
    if _WATCHING.search(text) and not _PLAYING.search(text):
        return "spectator"
    for aspect, rx in (("compete", _SIT_COMPETE), ("improve", _SIT_IMPROVE), ("equipment", _SIT_GEAR),
                       ("beginner", _SIT_START)):
        if rx.search(text):
            return aspect
    return None


def _kinds_or_events(aspect, sport, focus):
    """"The different events in golf" are its tournaments; "the main events" in gymnastics, its apparatus:
    sports marked `events_are_kinds` call their disciplines events unless the ask names competitions."""
    if aspect not in ("types", "events"):
        return aspect
    if sport.get("events_are_kinds") and sport.get("types") and not _COMPETITION.search(focus):
        return "types"
    if _EVENTS_ASK.search(focus) and not sport.get(aspect):
        return "events" if aspect == "types" else "types"
    return aspect


def _first_concern(text):
    """The worry the message states, earliest first: fear, can't swim, height, fitness, age."""
    best = None
    for name in CONCERNS:
        m = _ASPECT_RX[name].search(text)
        if m and (best is None or m.start() < best[0]):
            best = (m.start(), name)
    return best[1] if best else None


def _verdict(cell, focus, qtype):
    """"No, ..." for a too-old or too-late ask, "Yes, ..." for any other yes/no ask ("Can adults
    learn to skate?"), the cell as written otherwise. Late-start cells open with a common word."""
    if _TOO_LATE.search(focus):
        lead = "No, "
    elif qtype == "yesno":
        lead = "Yes, "
    else:
        return cell[:1].upper() + cell[1:]
    return lead + cell[:1].lower() + cell[1:]


def _cell(sport, aspect):
    """(text, direct) for the aspect on this sport, following FALLBACK once."""
    if sport.get(aspect):
        return sport[aspect], True
    alt = FALLBACK.get(aspect)
    if alt and sport.get(alt):
        return sport[alt], False
    return None, False


class Sports(object):
    name = "sports"
    priority = 2

    def __init__(self):
        self.keywords = _keywords()

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        found = _resolve_football(turn, find_names(turn))
        if not found and not (_GAME_CUES & turn.wordset):
            return []
        text = " ".join(_words(turn))
        if _PET.search(text) and not any(eid in _PET_OK for _, _, eid, _ in found):
            return []
        focus = " ".join(w[:-2] if w.endswith("'s") else w for w in (turn.focus or turn.text).split())
        if _SCREEN_ASK.search(focus):
            return []
        sports = []
        athletes = []
        for i, kind, eid, name in found:
            (sports if kind == "sport" else athletes).append((i, eid, name))
        name_words = set()
        for _, _, _, name in found:
            name_words.update(name.split())
        if _KID.search(text) and _CHOICE.search(focus):
            choice = self._kid_choice(sports, athletes)
            if choice is not None:
                return [choice]
        if turn.qtype == "comparison":
            # "Are sports drinks better than water for practice?", "Should I take golf lessons or teach myself?"
            # weigh two options of one piece of advice: the advice answers.
            choice = find_aspect(focus)[0]
            if choice in ("hydration", "lessons") and (sports or (_GAME_CUES - _SPORT_WORD) & turn.wordset):
                for sid in self._rank(sports, focus):
                    if _BY_ID[sid].get(choice):
                        return [Candidate(_BY_ID[sid][choice], SCORE_CELL, self.name, "%s.%s" % (sid, choice))]
                return [Candidate(GENERIC[choice], SCORE_GENERIC, self.name, "generic.%s" % choice)]
            return self._comparison(turn, sports, athletes)
        # The athlete's own sport counts as named.
        for i, aid, name in athletes:
            sid = _BY_ID[aid].get("sport")
            if sid in _BY_ID and sid not in [s for _, s, _ in sports]:
                sports.append((i, sid, ""))
        ranked = self._rank(sports, focus)
        for sid in list(ranked):
            parent = _BY_ID[sid].get("parent")
            if parent in _BY_ID and parent not in ranked:
                ranked.append(parent)
        opinion = None if athletes else self._opinion(focus, ranked, set(n for _, _, n in sports))
        if opinion is not None:
            return [opinion]
        if not athletes and not _NOW.search(focus):
            # "Who is the tallest NBA player ever?", "Who has the most rebounds in NBA history?": one narrow
            # fact the broad cells (records, origin, teams) would miss or bury.
            # A bare list or definition ask takes its fact from the context: "I'm into rhythmic gymnastics.
            # What are the events?"
            texts = [focus]
            if (turn.qtype in ("list", "definition", "explain") and _bare(focus, name_words)) or _points_back(focus):
                texts.append(text)
            for where in texts:
                for sid in ranked:
                    for rx, answer in _BY_ID[sid]["_facts"]:
                        if rx.search(where):
                            return [Candidate(answer, SCORE_SKILL, self.name, "%s.fact" % sid)]
        skills = []
        for sid in ranked:
            skills.extend(_BY_ID[sid]["_skills"])
        aspect, skill = find_aspect(focus, skills)
        bare = _bare(focus, name_words)
        inferred = False
        if not bare and not athletes and aspect != "skill" and _glossary_term(turn, name_words):
            # "I'm going to my first baseball game. What does an RBI mean?", "What's a technical foul?":
            # the glossary defines the term; the spectator tips and the rules overview do not (#808, #847).
            return []
        if bare and _ROLE_ASK.search(focus):
            return []   # "I'm new to soccer. What does a center back do?" is the glossary's
        if bare:
            # "I'm curious about the NBA draft. How does it work?": the context says what it is.
            whole = find_aspect(text, skills)
            if whole[0] in (None, "beginner"):
                # "I want to start basketball, but I'm short. Can I still be good?": the worry is the ask.
                concern = _first_concern(text)
                if concern:
                    whole = (concern, None)
            # "I'm going ice skating for the first time. What should I wear?" still asks what to wear.
            if whole[0] is not None and not (aspect in OWN_ASKS and whole[0] in SITUATIONS):
                aspect, skill = whole
            elif aspect is None and ranked and turn.qtype not in INFER_SKIP:
                aspect = _situation(text)
                inferred = aspect is not None
        elif aspect is None or aspect in SKILL_BEATS:
            # "I'm working on my serve. Any tips to improve?", "I'm worried there won't be enough snow.
            # Will the slopes be open?": the skill is in the context (an earlier aspect there wins).
            context = find_aspect(text, skills)
            if context[0] == "skill":
                aspect, skill = context
        if aspect is None and _TREAT_IT.search(focus) and (_ASPECT_RX["injury_care"].search(text)
                                                           or _ASPECT_RX["injuries"].search(text)):
            aspect = "injury_care"
        # "...worried about avalanches. How do I stay safe?" and "nervous about avalanches. Any advice?"
        # are about the mountain, not the sport's injuries or game nerves: knowledge/weather/mountain_safety.py.
        if aspect in ("safety", "mental") and _AVALANCHE.search(text):
            return []
        if aspect in ("nutrition", "hydration"):
            if _BODY_GOAL.search(text) or _PARTY.search(text):
                return []   # bulking up and Super Bowl party food are not game-day fuel
            if aspect == "nutrition":
                aspect = _nutrition_kind(focus, text)
        if aspect in ("types", "events") and ranked:
            aspect = _kinds_or_events(aspect, _BY_ID[ranked[0]], focus)
        if aspect in ("goat", "famous") and _COACH_ASK.search(focus):
            return []   # the greatest coaches are a knowledge entry; the cells are about players
        if aspect in (None, "popular", "famous", "goat", "records", "teams", "events") and _TRIVIA_ASK.search(focus):
            return []   # "the most famous mascot in baseball": knowledge/sports/fan_culture.py
        if aspect in ("goat", "famous") and (_WOMEN.search(focus) or _WOMENS_SPORT.search(text)):
            aspect = "goat_women"   # the greatest-ever cells lead with men
        if aspect == "places" and _ASPECT_RX["watch_place"].search(focus):
            aspect = "watch_place"   # "Where's the best place to watch the Super Bowl?"
        if aspect in (None, "places") and _ASPECT_RX["tickets"].search(text) and _BUY_ASK.search(focus):
            aspect = "tickets"   # "I'm looking for tickets to see the Yankees. Where's the best place to buy them?"
        if (aspect in TIMELY and _NOW.search(focus)) or (aspect is None and ranked and _LIVE_SPORTS.search(focus)
                                                         and not _NOT_LIVE.search(focus)):
            # "Who's playing in the NBA Finals?", "the score of last night's Lakers game": live facts we can't see.
            if not ranked or _SPORT_GARMENT.search(text):
                return []
            return [Candidate(GENERIC["live"], SCORE_CELL, self.name, "generic.live")]
        if aspect in HOWTO_ASPECTS and _WHY_ASK.search(focus):
            return []
        if aspect == "watch" and turn.qtype == "statement" and _FAN.search(text):
            aspect = None   # "I love watching golf on TV." shares a love, it doesn't ask for a channel
        if aspect == "late_start" and _KID.search(text):
            aspect = "age"
        if aspect in COACH_ASPECTS and _COACH.search(text):
            aspect = "coaching"
        if aspect == "coaching" and _FAMILY_GAMES.search(text) and not (_COACH.search(text) or _SIT_COACH.search(text)):
            return []
        fuel = aspect == "hydration" or (aspect or "").startswith("nutrition") and aspect != "nutrition_snacks"
        if aspect == "wear" and _FAN_WEAR.search(text) and not _PLAYING.search(text):
            return []   # a fan's outfit for the game: fashion.occasion.sports_game, not the players' kit
        if (aspect in SPECTATE_ASPECTS or fuel) and _WATCHING.search(text) and not _PLAYING.search(text):
            aspect = "spectator"
        elif aspect in TRYOUT_ASPECTS and _TRYOUT.search(text):
            aspect = "tryouts"
        if aspect == "popular" and _LIST_POPULAR.search(focus):
            # A list ask names what it lists after "popular" or "famous": tournaments are events, players the
            # famous ones, then teams, types, positions and places. Other lists ("popular brands") go to examples.
            at = min([i for i in (focus.find(w) for w in ("popular", "famous", "well known")) if i >= 0] or [-1])
            listed = find_aspect(focus[at:], skills)[0] if at >= 0 else None
            if listed not in LIST_ASPECTS:
                return []
            aspect = _kinds_or_events(listed, _BY_ID[ranked[0]], focus) if ranked else listed
        # A named athlete: "Who is Usain Bolt?", "Tell me about her." win over the sport's cells.
        if athletes:
            c = self._athlete(turn, focus, athletes, aspect, bare)
            if c is not None:
                return [c]
        if aspect in ("rules", "format", "scoring", "objective") and ranked and _IT_ASK.search(focus):
            event = _context_event(sports, ranked, focus, turn.wordset)
            if event is not None:
                return [event]
        if aspect == "formations":
            # "What is a 4-2-3-1?": a sport's own table of named formations, then its formations cell.
            for sid in ranked:
                codes = _BY_ID[sid].get("formation_codes") or {}
                m = _FORMATION_CODE.search(focus) or _FORMATION_CODE.search(text)
                if m and m.group(1) in codes:
                    return [Candidate(codes[m.group(1)], SCORE_CELL, self.name, "%s.formation" % sid)]
        if aspect == "skill":
            if _ROLE_ASK.search(focus):
                return []
            term = _DEFINE_IN.search(focus)
            if term and _event_definition(term.group("s") or term.group("r") or term.group("m"), turn.wordset):
                return []   # "What is a jump shot in basketball?" wants the glossary's definition, not a drill
            return [Candidate(skill[0], SCORE_SKILL, self.name, "%s.skill" % skill[1])]
        if aspect is not None and aspect != "skill":
            for rank, sid in enumerate(ranked):
                cell, direct = _cell(_BY_ID[sid], aspect)
                if cell and cell.startswith("Yes, ") and turn.qtype != "yesno":
                    cell = cell[5:6].upper() + cell[6:]
                if cell and aspect == "late_start":
                    cell = _verdict(cell, focus, turn.qtype)
                if cell:
                    score = (SCORE_CELL if direct else SCORE_CELL - 0.04) - 0.03 * min(rank, 1) - 0.04 * inferred
                    return [Candidate(cell, score, self.name, "%s.%s" % (sid, aspect))]
            if aspect in ("motivation", "bounce_back") and (_COACH.search(text) or _LEADER.search(text)):
                aspect += "_team"
            if aspect in GENERIC:
                answer = GENERIC[aspect]
                if aspect == "late_start":
                    answer = _verdict(answer, focus, turn.qtype)
                if ranked:
                    # Where to watch and buy tickets are specific answers, which trends' popular-TV list (0.76) took.
                    score = SCORE_CELL if aspect in ("watch", "watch_place", "tickets") else SCORE_GENERIC
                    return [Candidate(answer, score - 0.04 * inferred, self.name, "generic.%s" % aspect)]
                if (_GAME_CUES & set(turn.words) and not _NOT_SPORT.search(text) and not _CHOOSE.search(focus)
                        and (_GAME_WORDS & set(turn.words) or not _WORK_TALK.search(text))):
                    return [Candidate(answer, SCORE_NO_SPORT, self.name, "generic.%s" % aspect)]
            return []
        if not ranked or not bare:
            return []
        # "Tell me about cricket.", "I'm interested in learning more about lacrosse." An event or league
        # named in the ask ("I'm looking for information about the Tour de France.") is not the sport: its
        # glossary entry answers, and with none we stand down. The glossary itself answers "What is it?".
        cell = _BY_ID[ranked[0]].get("overview")
        note = "%s.overview" % ranked[0]
        events = [n for n in _events_named(sports, ranked[0]) if (" " + n + " ") in (" " + focus + " ")]
        if events:
            cell = _event_definition(events[0], turn.wordset)
            note = "%s.event:%s" % (ranked[0], events[0])
        if not cell or turn.qtype not in ("explain", "definition", "statement", "advice"):
            return []
        # "I'm looking for information about the Winter Olympics." reads as advice; it wants the overview.
        if turn.qtype in ("statement", "advice") and not _LEARN.search(text):
            return []
        score = SCORE_OVERVIEW if turn.qtype in ("explain", "definition") else SCORE_STATEMENT
        if turn.qtype == "statement" and _FAN.search(text):
            # "I'm a big fan of rugby.": react, give the overview, ask about their favorite.
            fav = _FAN_OF.get(ranked[0], "player")
            return [Candidate("Nice, that's a great one to follow! %s Do you have a favorite %s?" % (cell, fav),
                              SCORE_STATEMENT + 0.1, self.name, "%s.fan" % ranked[0])]
        if turn.qtype in ("statement", "advice") and "?" not in cell:
            # "I'm looking for information about cricket.": the overview, then what they'd like to know.
            cell += " What would you like to know about it?" if events else _LEARN_ASK
        return [Candidate(cell, score, self.name, note)]

    def _opinion(self, focus, ranked, names):
        """A favorite player, team or Olympic event, or a take on the sport itself, or None."""
        if not ranked:
            return None
        if _FAV_TEAM.search(focus):
            kind = "fav_team"
        elif _FAV_EVENT.search(focus) and "fav_event" in _BY_ID[ranked[0]]:
            kind = "fav_event"
        elif _FAV_PLAYER.search(focus):
            kind = "fav_player"
        else:
            m = _TAKE.search(focus)
            words = set(" ".join(names).split()) | _TAKE_FILLER
            if not m or not set(m.group("o").split()) <= words:
                return None   # "What do you think about the new rule?" is not about the sport itself
            kind = "take"
        for sid in ranked:
            if _BY_ID[sid].get(kind):
                return Candidate(_BY_ID[sid][kind], SCORE_CELL, self.name, "%s.%s" % (sid, kind))
        sport = _BY_ID[ranked[0]]
        base, ask = None, None
        if kind == "fav_player":
            base, ask = _cell(sport, "goat")[0], "Who's your favorite?"
        elif kind == "fav_team" and sport.get("teams"):
            base, ask = sport["teams"], "Which team do you follow?"
        elif kind == "take" and sport.get("overview"):
            return Candidate("I think it's a great one to play and watch. %s Do you play, or mostly watch?"
                             % sport["overview"], SCORE_GENERIC, self.name, "%s.take" % sport["id"])
        if not base:
            return None
        if base.startswith("The "):
            base = "the " + base[4:]
        return Candidate("Hard to pick just one, but %s %s" % (base, ask), SCORE_GENERIC, self.name,
                         "%s.%s" % (sport["id"], kind))

    def _rank(self, sports, focus):
        """Sport ids to answer about, best first: a sport's own name before a weak one ("softball"
        before baseball's "pitching"), then named in the ask, then sports before multi-sport
        events, then message order."""
        pad = " " + focus + " "
        order = []
        for pos, (i, sid, name) in enumerate(sports):
            in_focus = bool(name) and (" " + name + " ") in pad
            weak = bool(name) and _NAMES.get(name, (None, None, False))[2]
            order.append((weak, 0 if in_focus else 1, _BY_ID[sid].get("event", False), pos, sid))
        out = []
        for _, _, _, _, sid in sorted(order):
            if sid not in out:
                out.append(sid)
        return out

    def _athlete(self, turn, focus, athletes, aspect, bare):
        """The athlete's bio when the ask is about them: named in the ask ("Who is Usain Bolt?"),
        or named before a bare or he/she ask ("I love Serena Williams. What did she win?")."""
        if aspect in ("skill", "tickets", "watch", "watch_place", "spectator") or _ITEM_ASK.search(focus):
            return None   # "How much is a signed Michael Jordan jersey worth?" asks about the jersey
        pad = " " + focus + " "
        named = [aid for _, aid, name in athletes if (" " + name + " ") in pad]
        first = _BY_ID[named[0] if named else athletes[0][1]]
        # "How are the Lakers doing this season?", "When do they play next?" want live facts.
        if first.get("team") and (_NOW.search(focus) or is_live(turn)):
            return None
        if named and turn.qtype == "statement" and _FAN.search(turn.text):
            # "I'm a big fan of the Lakers.": react, give the bio, ask about their favorite.
            who = "team" if first.get("team") else "player"
            ask = "Who's your favorite player?" if first.get("team") else "Do you have a favorite match or moment?"
            return Candidate("Great %s to follow! %s %s" % (who, first["bio"], ask), SCORE_BIO, self.name,
                             "%s.fan" % first["id"])
        if named:
            return Candidate(first["bio"], SCORE_BIO, self.name, "%s.bio" % first["id"])
        pronoun = _TEAM_PRONOUN if first.get("team") else _PRONOUN
        if bare or (pronoun.search(focus) and not is_live(turn)):
            return Candidate(first["bio"], SCORE_BIO - 0.04, self.name, "%s.bio" % first["id"])
        return None

    def _kid_choice(self, sports, athletes):
        """"Should my son play soccer or basketball?": two sports to choose between for a child."""
        names = []
        for _, sid, name in sports:
            if sid not in [n for n, _ in names] and not _BY_ID[sid].get("event"):
                names.append((sid, name or _BY_ID[sid]["names"][0]))
        if len(names) == 2 and not athletes:
            return Candidate(_KID_CHOICE % (names[0][1], names[1][1]), SCORE_GENERIC, self.name, "generic.kid_choice")
        return None

    def _comparison(self, turn, sports, athletes):
        """"Who's better, Messi or Ronaldo?": the greatest-of-all-time debate for their sport."""
        sids = set(_BY_ID[aid].get("sport") for _, aid, _ in athletes)
        if len(set(aid for _, aid, _ in athletes)) >= 2 and len(sids) == 1:
            s = _BY_ID.get(sids.pop())
            if s and s.get("goat"):
                return [Candidate(s["goat"], 0.74, self.name, "%s.goat" % s["id"])]
        return []


MODULE = Sports()
