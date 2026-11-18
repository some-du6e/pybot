"""Outings x aspects: "What should I bring to a water park?", "Where are the best seats for a
musical?", "Is it safe to go to a music festival alone?", "How do films get picked for Sundance?"

Finds the place or event the message is about (theme park, water park, concert, music festival,
virtual concert, live theater, cinema, film festival, escape room) and the aspect the ask wants
(what to bring, crowds, best time, arriving, cost, safety, going alone, kids, height limits, seats,
applause, intermission, photos, food rules, camping, weather, length, history...), then answers from
a venue x aspect table. The tables are data: every file in pybot/knowledge/venues/ with a VENUES
list (format in pybot/knowledge/venues/__init__.py).

Answers only when the message names a venue and the ask wants an aspect that venue has a cell for:
no cell, no answer, so a knowledge entry (pybot/knowledge/entertainment/outings.py, stage.py), the
fashion entries for what to wear, or the topic fallback speaks. Cells exist only where those have
no answer. Asks about one ride, passes, VIP packages and ride records are left to those entries
("defer" below), and live asks (open today, what's playing, line-ups, tickets left, near me) to the
live module. Kinds of entertainment (TV, films, video games, board games, podcasts, in
pybot/knowledge/venues/media.py) answer asks about the kind as a whole: worth it, why popular, cost.

Scores: 0.60 when the aspect comes from the context, 0.64 when the ask names it, 0.68 when the ask
names the venue too, so these beat a list of venues (examples, 0.62), a yes/no verdict about
something else (0.60) or a topic tip, while a knowledge entry that matched two signals in the ask
(0.67+) still wins. General tips cap at 0.58: a knowledge entry about the user's situation ("scared
of roller coasters") is the better answer.
"""

import re

from ..compose.text import cap, pick
from ..core import registry
from ..core.types import Candidate

# Aspect detectors, in priority order: when the ask names several, the first listed wins ("can I
# bring my kids" is a kids ask, "can I bring food" a food ask). Whole words on normalized text.
ASPECTS = [
    ("speed", r"how fast|top speeds?|what speed|how many (mph|miles per hour)|miles per hour"),
    ("business", r"make (their |its )?money|making money|earn (their |its )?money|profits?|profitable|business model|revenue"),
    ("hours", r"what time (do|does|will) (\w+ ){0,3}(open|close)|opening (hours|times?)|closing times?|how late (are|is|do|does)"
              r" (\w+ ){0,3}(open|stay open)|open until|open late|what are (the|their) hours"),
    ("events", r"special events?|seasonal events?|halloween( nights| events?)?|christmas events?|holiday events?|fright"
               r" (fest|nights?)|horror nights|food (and wine )?festivals? at"),
    ("hopper", r"park hopper\w*|hop(ping)? between (the )?parks|(two|2|both|multiple) parks in (a|one|the same) day"),
    ("find_shows", r"(find|find out|hear|know|learn) (about )?(upcoming |new |local |future )?(shows|concerts|gigs|tour dates"
                   r"|tours)|keep (track|up) (of|with) (shows|concerts|tours|tour dates)|get notified|alerts? (for|about)"),
    ("best_performer", r"best (live )?(performers?|acts|bands|artists|singers) (live|in concert|on tour|to see live)"
                       r"|best live (performers?|acts?|bands?|artists?|shows?)|(puts on|has|gives) the best (live )?show"),
    ("merch", r"merch\w*|tour (shirts?|t shirts?)|band (shirts?|t shirts?)|souvenirs?"),
    ("lost_items", r"(lose|lost|drop|dropped|dropping) (my|our|a|the) (phone|glasses|sunglasses|keys|wallet|hat|bag|camera)"
                   r"|lost and found|(phone|glasses|keys|hat|wallet) (falls?|fell|flies|flew) (out|off)"),
    ("besides_rides", r"(besides|other than|apart from|except) (the )?(rides|roller coasters|coasters)|not (really )?into (rides"
                      r"|roller coasters)|(do not|don't|doesn't|does not) (like|ride) (rides|roller coasters|coasters)"
                      r"|non ride|no rides"),
    ("stomach", r"stomach (drop|drops|flip|flips|lurch\w*)|butterflies in|feel(s|ing)? weightless|weightless\w*|airtime"),
    ("motion_sick", r"motion sick\w*|get sick on|gets? (dizzy|nauseous|queasy)|nause\w*|queasy|throw(ing)? up|dizz(y|iness)"),
    ("height", r"(?<!of )height(?! of)|how tall|tall enough|too short|inches tall|cm tall"),
    ("access", r"wheelchairs?|disabilit(y|ies)|disabled|accessib(le|ility)|mobility (scooters?|issues|aids?|problems)"
               r"|autis\w*|sensory|special needs|das pass|limited mobility"),
    ("thrill", r"scariest|scary|spooky|creepy|frightening|jump scares?|most (intense|extreme|thrilling|terrifying|insane)"
               r"|craziest|wildest|biggest (thrills?|drops?)|most adrenaline|(intense|extreme) rides?|thrill seekers?"
               r"|adrenaline junkies?"),
    # Asked about one kind of ride, a pass, VIP or meeting the band: knowledge entries answer these.
    ("defer", r"express pass\w*|fast ?pass\w*|lightning lanes?|flash pass\w*|genie|skip the line (pass|passes|tickets?)"
              r"|vip|meet and greets?|meet (the|my|their|our) (\w+ )?(band|artist|artists|singer|idol|idols)|backstage"
              r"|tallest|fastest|longest|steepest|highest|loops?|g forces?|how high"
              # How a ride, a park's upkeep or a show's crew works: entertainment/ride_facts.py, concert_facts.py.
              r"|not (you |people |riders |we |they |i )?fall(ing)? (out|off)|stay on (the|their|its) tracks?"
              r"|inspect\w*|how (do|does|did) (the |a |an |these |those )?(bumper cars?|dodgems?|water ?slides?"
              r"|wave pools?|launch(ed)? (coasters?|rides?)|wristbands?) (work|go|move)"
              r"|how (do|does|did) (\w+ ){0,3}(build|design|construct)\w* (\w+ ){0,2}(rides?|roller ?coasters?"
              r"|coasters?|attractions?)|how (are|is) (\w+ ){0,3}(rides?|roller ?coasters?|coasters?|attractions?)"
              r" (built|designed|constructed|made)|cost to build|take to build"
              r"|(set|sets|setting) up (the |a )?(concert )?stage|(build|builds|building) (the |a )?stage|roadies?"
              r"|stage crews?"),
    # Which rides to do and in what order (theme parks); rides for kids stay with the outings entries ("defer").
    ("rides", r"(best|top|good|popular|fun|must do|must ride|favorite|recommended|coolest|gentle|calm|easy|mild|great)"
              r" (\w+ )?(rides?|attractions?|coasters?|roller coasters?|slides?)|(which|what) (\w+ )?(rides?|attractions?"
              r"|coasters?|roller coasters?|slides?)|rides? (for|that|to)|order (to do|of|for) the rides|ride first|rides first"
              r"|go on first|do first"),
    ("shows", r"(best|good|popular|fun|must see|great) (\w+ )?(shows|parades?|fireworks|nighttime shows?|entertainment)"
              r"|parades?|fireworks|nighttime (show|spectacular)s?|character (meet|breakfast|dining)\w*"),
    ("getting_there", r"how (do|can|should|would) (i|we) get (there|to the park|to it)|parking|park (my|our|the) car|shuttles?"
                      r"|public transport\w*|by (train|bus|subway)|drive there|getting there"),
    ("lockers", r"lockers?|store (my|our) (bags?|stuff|things|belongings)|bag (storage|check)|where (to|can i|do i) (leave"
                r"|keep|store) (my|our)"),
    ("reentry", r"leave and come back|re ?enter|re ?entry|come back (later|in)|leave the park|hand stamps?"),
    ("food", r"(bring|take|carry|pack|sneak) (in |along )?(my |our |your |some |any )?(own )?(food|snacks?|drinks?|lunch"
             r"|lunches|water|water bottles?|a water bottle|bottled water|coolers?|a cooler|picnic|alcohol|beer|wine"
             r"|candy|sandwiches)|outside (food|drinks?|snacks?)|own (food|snacks?|drinks?)|(food|snacks?|drinks?"
             r"|water bottles?|coolers?|alcohol) (allowed|permitted|inside|in there)|(allowed|allow|permitted) to (eat"
             r"|drink)|can (i|we|you) (eat|drink)|where (to|can i|can we|should i|should we) eat|what (to|should i"
             r"|should we) eat|food (options|prices|rules|policy)|is the food|eat (there|inside|in the)|picnics?"
             r"|(must try|best|good|signature|famous|popular) (\w+ )?(foods?|snacks?|treats?|eats|dishes)"
             r"|(should|do|can) (i|we) eat|eat (before|beforehand|first)"),
    ("camping", r"camp|camping|campsites?|campgrounds?|tents?|glamping|sleeping bags?|sleep (there|on site|onsite)"),
    ("photos", r"photos?|pictures?|pics|take (pics|pictures|photos|videos?|a video)|filming|film (it|the show|the concert)"
               r"|record (it|the show|the concert|videos?|a video)|recording|selfies?|cameras?|(use|using|check|on) (my"
               r"|your|a|the) phones?|phones? (allowed|out|on|off|during)"),
    ("hearing", r"ear ?plugs?|ear defenders?|ear protection|protect (my|your|their) (ears|hearing)|hearing|too loud"
                r"|how loud|loud|decibels?|tinnitus|ears (ring|ringing|hurt)"),
    ("leave_early", r"leave (\w+ ){0,2}(at|during|before) (the )?(intermission|interval|end|encore|curtain call)|leav(e|ing) (\w+ ){0,2}early"
                    r"|walk(ing)? out|leave (in|during) the middle|step out"),
    ("sing_along", r"sing(ing)? along|sing with (the )?(cast|band|crowd|singers?)|join in (the )?singing"),
    ("language", r"(understand|speak|know) (italian|german|french|russian|the language)|surtitles|supertitles|subtitles"
                 r"|in english|translat\w*"),
    ("applause", r"clap|claps|clapping|applaud\w*|applause|standing ovations?|curtain calls?|when (to|do (i|you|we|people)"
                 r"|should (i|we)) (cheer|clap)|bravo"),
    ("submit", r"submit\w*|submission\w*|(get|getting) (my|a|our) (\w+ )?(film|movie|short|documentary)s? (in|into|accepted"
               r"|selected|screened|shown|picked)|enter (my|a|our) (film|movie|short)|(films|movies) (get|are) (selected"
               r"|chosen|picked|accepted)|how (are|do) (the )?(films|movies) (get )?(selected|chosen|picked)"
               r"|selection process|programmers?|selected for|chosen for"),
    ("awards", r"awards?|prizes?|palme d'or|palme|golden (lion|bear)s?|who (won|wins)|winners?|top prize"),
    ("history", r"history|historical|oldest|first (ever|one|film festival|festival|theme park|amusement park|modern)"
                r"|origins?|originat\w*|when did (it|they|the \w+|\w+) (start|begin|open|first)|who (invented|started"
                r"|created|founded|came up with)|how did (it|they|\w+( \w+)?) (start|begin|get started|come about|originate)"
                r"|been around"),
    ("volunteer", r"volunteer\w*|work (at|for) (a|the) (festival|park|theater|theatre)|staff (jobs?|positions?)"),
    ("kids", r"kids?|kiddos?|child(ren)?|toddlers?|bab(y|ies)|infants?|little ones?|my (son|daughter|boy|girl|grandkids"
             r"|grandchildren|grandson|granddaughter)s?|teenage (son|daughter|kids?)|\d+ year olds?|(two|three|four|five|six|seven|eight|nine|ten"
             r"|eleven|twelve|thirteen|fourteen|fifteen) year olds?|teens?|teenagers?|strollers?|prams?|family"
             r"|families|minimum age|age (limits?|requirements?|restrictions?|rules?|minimums?)|how old (do|does|should"
             r"|must) (you|i|kids|children|my \w+|he|she|they) (be|have to be)|too young|all ages"),
    ("alone", r"alone|by myself|on my own|solo|without (any )?(friends|company|anyone)|(nobody|no one) to go with"
              r"|single riders?|introvert\w*"),
    ("safety", r"safe|safer|safest|safety|safely|unsafe|dangerous|danger|risky|risks?|security|(get|gets|getting|got)"
               r" (lost|separated)|lost child|pickpocket\w*|theft|stolen|crowd crush\w*|crush|spik(e|ed|ing)|drugs"
               r"|injur(y|ies)|accidents?"),
    ("weather", r"rain|raining|rainy|rains|wet|mud|muddy|storms?|lightning|thunder\w*|heat|hot (weather|days?|outside)"
                r"|too hot|heatwave|sunburn|sunstroke|heat stroke|cold (weather|nights?)|freezing|weather"),
    ("arrive", r"how early|what time should (i|we) (get|arrive|be|go|leave|show up|head)|when should (i|we) (get there"
               r"|arrive|show up|be there|leave|head over|head out)|(arrive|get there|show up|be there|turn up) (early"
               r"|on time|late)|arriv(e|al|ing)|turn up|latecomers?|(i am|we are|if i am|if we are|if you are|running)"
               r" late|doors open|when do (the )?doors open|before (the )?(show|concert|curtain|doors|opening|it starts)"),
    ("seats", r"seats?|seating|where (should|do|can|to) (i |we )?sit|(place|places|spot|spots) to sit|sit (close|near|at the front|in the front|in the back"
              r"|in the middle|up front)|front rows?|best views?|good views?|(good|best|great) spot|spot in the crowd"
              r"|close to the stage|near the stage|front of the stage|(get|getting|be|stand) (to|at|near|close to) the front"
              r"|front of the crowd|barrier|general admission|ga|standing (room|area"
              r"|tickets?|floor)|the floor|the pit|balcony|mezzanine|orchestra (seats|section)|stalls|dress circle"
              r"|box seats?|nosebleeds?"),
    ("best_time", r"best (time|day|days|month|months|season|week|weeks|times) (to|of|for)|best time|quietest"
                  r"|least (crowded|busy)|less (crowded|busy)|busiest|(what|which) (day|days|month|time of year|season"
                  r"|time of day) (is|are|should|to|would)|time of (year|day) (to|is|should)|crowd calendar|off ?peak"
                  r"|peak (season|times?|days?)|when (is|are) (it|they|the \w+) (least|less|most) (crowded|busy)"
                  r"|weekday or weekend|weekend or weekday|when should (i|we) (go|visit|plan)"
                  r"|(saturday|sunday|friday|monday) or (saturday|sunday|friday|monday)|which day"),
    ("crowds", r"lines?|queues?|queu(e|ing)|wait(ing)? times?|long waits?|waiting in line|crowds?|crowded|busy|packed"
               r"|skip the (lines?|queues?)|rope drop|avoid (the )?(long )?(lines|queues|crowds|waits)"),
    ("cost", r"costs?|costing|how much (is|are|does|do|will|would|should|did) (it|they|a|an|the|tickets?|admission|entry"
             r"|entrance|\w+ tickets?)|prices?|pricey|pricing|expensive|cheap|cheaper|cheapest|inexpensive|affordable"
             r"|afford|save money|saving money|save on|budget|discounts?|deals?|for free|free (entry|admission|days?)"
             r"|(is|are) (\w+ ){1,3}free|free to (watch|attend|enter|join|stream|get in)|spend (on|money)"),
    ("tickets", r"(get|buy|book|find|purchase|order|getting|buying|booking|finding|score|snag) (\w+ ){0,2}tickets?"
                r"|tickets? (for|to|online|in advance)|where (to|can i|do i|should i|can we) (buy|get|find)|presales?"
                r"|pre sale|resale|sold out|ticketmaster|scalpers?|fake tickets?|tickets?"),
    ("length", r"how long|how many hours|how many days (should|do|does|will|would|is|are)|running time|run time|runtime|duration|what time (does|do|will) (it|the show"
               r"|the concert|they|\w+) (end|finish|get out|let out)|how late"),
    ("etiquette", r"etiquette|rules|polite|rude|manners|unwritten|dos and donts|do s and don ts|what not to do"
                  r"|(allowed|ok|okay|acceptable|appropriate) to|not allowed|frowned upon|talk(ing)? during"
                  r"|leave (early|during)|get up during|kick(ing)? (my|the) seat"),
    ("intermission", r"intermissions?|interval|(a |the )?break (in|during) the (show|middle|performance)|halfway break"),
    ("group", r"how many (people|players|of us|friends|persons)|group size|(big|large|small) groups?|team size"
              r"|minimum (players|people)|players"),
    ("dress", r"dress code|dress up|dressed up|formal|black tie|tuxedo|gown|(what|how) (should|do|to|can|would|must)"
              r" (i |we |you )?(wear|dress)|what to wear|wear|outfits?|attire|clothes|clothing"),
    ("how_it_works", r"how (does|do|did|would|will) (it|they|this|that|an? [a-z ]{1,25}|the [a-z ]{1,25}|[a-z]+ [a-z]+)"
                     r" work|how (are|is) (\w+ ){0,3}(designed|built|engineered|tested)|how (it|they|this) works?"
                     r"|what (happens|goes on|do you do|do they do|will i do) (at|in"
                     r"|during|inside)|what (is|are) (it|they) like|what is involved|what to expect|what (should|can|do"
                     r"|will) (i|we) expect|expect"),
    # Asks about the kind itself ("I'm planning to attend a music festival. Is it worth it?"): the kind must be
    # named in the ask or pointed back to ("it", "they"), see KIND_ASPECTS. "Tell me about X" is the glossary's.
    ("why_popular", r"why (is|are|do|does) (\w+ ){0,4}(so )?(popular|big|famous|loved|addictive|successful|a big deal"
                    r"|trendy|in demand)|what makes (\w+ ){0,4}(so )?(popular|fun|addictive|special|appealing|great)"
                    r"|why do (so many )?(people|fans|kids|adults|teens|everyone) (love|like|enjoy|watch|play|go to"
                    r"|listen to|attend)|popularity|the appeal"),
    ("benefits", r"benefits?|advantages?|good for (you|your|my|the brain|the mind|mental health|health|stress)"
                 r"|positive (effects?|impact)|upsides?|the pros|pros of|is it healthy|healthy hobby"),
    ("worth", r"worth (it|going|attending|the money|the price|the cost|the hype|watching|playing|trying|a try|a visit"
              r"|visiting|seeing|paying|buying|spending|the ticket)|is it worth|are they worth|(is|would) (it|that|this) (be )?a good idea|(it|that|this) (is|would be|sounds like) a good idea"),
    ("choose", r"how (do|can|should|would) (i|we|you) (choose|pick|find|select|decide on)|(choosing|picking|selecting)"
               r" (a|an|the|good|my)|what to look for|how to (choose|pick|find a good|select)|what should i look for"),
    ("records", r"biggest|largest|most (famous|attended|visited)|world record|records?|best known|world's (biggest"
                r"|largest|most)|of all time"),
    ("artists", r"(which|what) (artists?|bands?|singers?|musicians?|celebrities|stars)|who (has|have|had) (done|played"
                r"|performed|held)|famous (virtual|online) (concerts?|shows?)"),
    ("things_to_do", r"what (should|to|can|could) (i|we) (see|do)( there| first)?|what is there to (see|do)"
                     r"|things to (see|do)|must sees?"),
    ("when", r"when (is|are|does|do) (\w+ ){0,4}(happen|take place|held|start|begin|usually)|when (is|are) (it|they"
             r"|\w+( \w+)?)$|what (month|time of (the )?year) (is|are|does|do)|what month"),
    ("bring", r"bring|pack|packing|take with|what to take|(what|anything) (should|do|must) (i|we) take|essentials"
              r"|checklist|what do (i|we) need|what (will|would) (i|we) need|need to (bring|have|take)"),
    ("first_time", r"first (time|ever|visit|trip|concert|festival|show|musical|play|gig|opera|ballet)|never been"
                   r"|never (gone|went|attended|seen|visited|done)|newbie|new to|(i|we) have not been"),
    ("tips", r"tips|tip|advice|hacks?|tricks|pointers|anything (i|we) should know|what (should|do|must) (i|we) (know"
             r"|keep in mind|do)|things to (know|keep in mind)|help me (navigate|plan|prepare|get ready|out)"
             r"|navigat\w*|make the most of|get the most out of|prepar\w*|plan (my|our|the) (day|visit|trip)"
             r"|how (do|can|should) (i|we) (enjoy|plan|prepare|survive|make the most)|survive|survival"),
]

# An aspect a venue has no cell for may borrow these, in order.
FALLBACK = {"tips": ("first_time",), "first_time": ("tips",), "how_it_works": ("first_time",),
            "crowds": ("best_time",), "best_time": ("crowds",), "things_to_do": ("rides", "tips")}

# Generic asks ("any tips?", "what should I know?") take a situational aspect from the context when there
# is one: "I'm going to a concert alone. Any advice?" is an alone ask.
GENERIC = frozenset(("tips", "first_time"))
SITUATIONAL = ("access", "kids", "alone", "safety", "weather", "camping", "first_time")

# Asks about the kind as a whole answer only when the ask names the kind or points back to it with a
# pronoun: "Is it worth it?" after "I'm planning to attend a music festival", not "Is Netflix worth it?"
# after "I'm looking for a new TV show". Rows with "kind": True (films, TV, games, podcasts) read every
# aspect this way, since their names turn up in so many messages.
KIND_ASPECTS = frozenset(("why_popular", "benefits", "worth", "choose"))
_PRONOUN = re.compile(r"(?<![a-z])(?:it|they|them|this|that|these|those|one|ones)(?![a-z'])")

# Facts about the kind of venue: "which film festival is the oldest?" is not asking to pick one.
FACT_ASPECTS = frozenset(("history", "records", "awards", "submit"))
# Picks inside a venue: "which roller coasters should I try?" asks for rides, not for parks.
PICK_ASPECTS = frozenset(("rides", "thrill", "shows"))

# Named in the ask with no cell, these end the search: another module or entry has the answer
# (fashion entries for what to wear, outings entries for rides, passes and VIP).
NO_FALLTHROUGH = frozenset(("defer", "dress"))

# Facts only a live feed knows, read in the ask clause: today's hours, what's on, line-ups, tickets
# left, dates, places near the user. The live module answers these. A time word alone is not live:
# "How early should I get to the amusement park this weekend?" is ordinary advice.
_NOW = r"(today|tonight|tomorrow|right now|now|this (year|summer|month|week|weekend|season)|next (week|month|weekend))"
_LIVE = re.compile(
    r"(?<![a-z0-9])(?:open " + _NOW + r"|open on \w+days?|(is|are) (it|they|the \w+( \w+)?) open|what (time|hours) "
    r"(does|do|is|are) (it|they|the \w+( \w+)?) (open|close) " + _NOW +
    r"|showtimes?|show times|what is (playing|on|showing)|(what|which) (\w+ )?(movies|films|shows|musicals|bands"
    r"|artists) (are )?(playing|on|showing)|playing (now|right now|tonight|today|this)|line ?ups?|who is (playing"
    r"|performing|headlining)|headlin\w*|tickets? (left|available|still)|(still|any) (tickets|seats) (left|available)"
    r"|sold out \?|near me|nearby|nearest|closest|in my (area|city|town|neighbou?rhood)|around here"
    r"|(won|wins|winners?|winning|busy|crowded|lines? (look|are)) (\w+ ){0,3}" + _NOW +
    r"|upcoming|coming up|happening|schedule|dates)(?![a-z0-9])")

# A venue named right after a list lead ("what are some good theme parks for kids?", "which festival",
# "recommend a water park") is the thing asked for: lists of parks and festivals are the examples module's.
_PICKY = r"(?: (?:good|great|popular|best|top|fun|nice|cool|famous|biggest|well known|most popular|recommended|other|different))*"
_LIST_LEAD = re.compile(r"(?:^| )(?:(?:what|which) (?:are|is|were|was)(?: (?:some|the|a few|any|a|an))?" + _PICKY
                        + r"|(?:are|is) there (?:any|some|a few|a)" + _PICKY
                        + r"|which|(?:recommend|suggest|name|list)(?: me)?(?: (?:some|any|a few|a|an))?" + _PICKY
                        + r"|(?:know of|know|heard of) (?:any|some|a few|a)" + _PICKY
                        + r"|(?:best|top|good|great|popular|famous|favou?rite|biggest|nicest)) $")

# "How do I find out about upcoming shows?" asks how to keep track, not what's on: not a live ask.
_FIND_SHOWS = re.compile(r"(?<![a-z0-9])(?:%s)(?![a-z0-9])" % dict(ASPECTS)["find_shows"])
# "What's the largest concert crowd ever?" is a record ask; "How do I avoid the biggest crowds?" is not.
_AVOID = re.compile(r"\b(?:avoid|beat|skip|dodge|fewer|less|least|smaller|quiet\w*|busy|wait\w*)\b")

SCORE = 0.62
SCORE_GENERIC = 0.58
SCORE_COMPARE = 0.5


def _rx(body):
    return re.compile(r"(?<![a-z0-9])(?:%s)(?![a-z0-9])" % body)


_ASPECT_RX = [(name, _rx(body)) for name, body in ASPECTS]

_VENUES = None


def _load():
    global _VENUES
    if _VENUES is not None:
        return
    venues = []
    for mod in registry.data_modules("pybot.knowledge.venues"):
        for raw in getattr(mod, "VENUES", ()):
            v = dict(raw)
            # Longest name first: alternation takes the first that matches ("universal studios" over "universal").
            v["_names"] = _rx("|".join(sorted(v["names"], key=len, reverse=True)))
            v["_not"] = _rx("|".join(v["not"])) if v.get("not") else None
            v["_need"] = _rx("|".join(v["need"])) if v.get("need") else None
            v["_defer"] = dict((a, _rx(body)) for a, body in (v.get("defer") or {}).items())
            v["_elsewhere"] = frozenset(v.get("elsewhere", ()))
            venues.append(v)
    _VENUES = venues


def _keywords():
    _load()
    out = set()
    for v in _VENUES:
        out.update(v.get("keywords", ()))
    return frozenset(out)


def find_venues(text):
    """[(start, end, venue)] for every venue named in `text`, overlaps resolved: the longer name
    wins ("water park" over "park", "film festival" over "festival"), then the earlier one."""
    _load()
    spans = []
    for order, v in enumerate(_VENUES):
        if v["_not"] is not None and v["_not"].search(text):
            continue
        if v["_need"] is not None and not v["_need"].search(text):
            continue
        for m in v["_names"].finditer(text):
            spans.append((m.start(), m.end(), order, v))
    spans.sort(key=lambda s: (-(s[1] - s[0]), s[0], s[2]))
    kept = []
    for s in spans:
        if all(s[1] <= k[0] or s[0] >= k[1] for k in kept):
            kept.append(s)
    kept.sort(key=lambda s: s[0])
    return [(s[0], s[1], s[3]) for s in kept]


def find_aspects(text):
    """Aspect names found in `text`, in ASPECTS (priority) order."""
    return [name for name, rx in _ASPECT_RX if rx.search(text)]


def _elsewhere(venue, aspect, text):
    """True when another entry answers this aspect at this venue: it is in the venue's `elsewhere`
    list, or one of its `defer` patterns matches ("height" for roller coasters)."""
    rx = venue["_defer"].get(aspect)
    return aspect in venue["_elsewhere"] or (rx is not None and rx.search(text) is not None)


def _cell(venue, aspect, text):
    """(reply, aspect used) for this aspect at this venue, or (None, None); the asked aspect may borrow
    one along FALLBACK, never an aspect answered elsewhere."""
    queue, i = [aspect], 0
    while i < len(queue):
        a = queue[i]
        i += 1
        if _elsewhere(venue, a, text):
            continue
        if a == aspect:  # only the asked aspect borrows; borrowed ones do not chain further
            queue.extend(b for b in FALLBACK.get(a, ()) if b not in queue)
        cell = venue["cells"].get(a)
        if cell:
            return cell, a
    return None, None


class Venues(object):
    name = "venues"
    priority = 2

    def __init__(self):
        self.keywords = _keywords()

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        text = turn.text
        focus = turn.focus or text
        if _LIVE.search(focus) and not _FIND_SHOWS.search(focus):
            return []
        found = find_venues(text)
        if not found:
            return []
        named = find_venues(focus)
        focus_aspects = find_aspects(focus)
        if "records" in focus_aspects and "crowds" in focus_aspects and not _AVOID.search(focus):
            focus_aspects.remove("crowds")
        if (any(_LIST_LEAD.search(focus[:start]) for start, _, _ in named)
                and not (FACT_ASPECTS | KIND_ASPECTS | PICK_ASPECTS).intersection(focus_aspects)):
            return []
        in_focus = set(v["id"] for _, _, v in named)
        if focus_aspects and all(a in GENERIC for a in focus_aspects):
            context = [a for a in find_aspects(text) if a in SITUATIONAL and a not in focus_aspects]
            order = [(a, False) for a in context] + [(a, True) for a in focus_aspects]
        elif focus_aspects:
            # A specific ask with no cell ("what should I wear?") gets no answer here, not a generic one.
            order = [(a, True) for a in focus_aspects if a not in GENERIC]
        else:
            order = [(a, False) for a in find_aspects(text)]
        if not order:
            return []
        # The venue the ask names first, then the latest one named.
        ranked, seen = [], set()
        for _, _, v in sorted(found, key=lambda f: (f[2]["id"] in in_focus, f[0]), reverse=True):
            if id(v) not in seen:
                seen.add(id(v))
                ranked.append(v)
        comparison = turn.qtype == "comparison" and len(set(v["id"] for v in ranked)) > 1
        pointed = _PRONOUN.search(focus) is not None
        for aspect, direct in order:
            if direct and _elsewhere(ranked[0], aspect, text):
                return []  # "How early should I get to the concert?": pybot/knowledge/entertainment/outings.py
            for v in ranked:
                if (aspect in KIND_ASPECTS or v.get("kind")) and v["id"] not in in_focus and not pointed:
                    continue
                reply, used = _cell(v, aspect, text)
                if reply is None:
                    continue
                reply = pick(ctx.rng, reply)
                if turn.qtype != "yesno" and reply.startswith("Yes, "):
                    reply = cap(reply[5:])
                score = SCORE + (0.04 if v["id"] in in_focus else 0.0) + (0.02 if direct else -0.02)
                if used != aspect:
                    score -= 0.03
                if used in GENERIC:
                    score = min(score, SCORE_GENERIC)
                if comparison:
                    score = SCORE_COMPARE
                return [Candidate(reply, round(score, 3), self.name, "%s.%s" % (v["id"], used))]
            if direct and aspect in NO_FALLTHROUGH:
                return []
        return []


MODULE = Venues()
