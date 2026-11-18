"""Where, when and what well-known festivals and events are: "Can you tell me where Coachella is
held?", "When is Lollapalooza?", "How long does Glastonbury last?", "What kind of music is at
Tomorrowland?", "How big is Summerfest?", "What is Burning Man?", "Where's the Sundance Film
Festival these days?" (task #751: named-event asks that got the bare fallback, usually the second
question after "Do you know any popular music festivals?").

EVENTS gives each event its aliases and short facts. The ask must be about the event itself: asks
about tickets, the lineup, what to wear or bring, where to stay or park ("Where should I camp at
Bonnaroo?") get nothing here and go to the outing entries. Dates are the usual time of year, and
asks for this year's dates add where to check them."""

import re

from ..core.types import Candidate
from ..understanding.lead_in import strip_acks

SCORE = 0.86
SCORE_ABOUT = 0.72

# key -> (display name, aliases, where, when, what, size); where/when/size may be "".
# "where" follows "is held", "when" follows "runs", "what" follows "is", "size" follows "draws".
EVENTS = {
    "coachella": ("Coachella", ["coachella", "coachella festival", "coachella valley music and arts festival"],
                  "at the Empire Polo Club in Indio, California, in the Coachella Valley desert about two hours "
                  "east of Los Angeles",
                  "over two back-to-back weekends in April, with the same lineup both weekends",
                  "one of the world's biggest music and arts festivals, mixing pop, hip-hop, rock, indie and "
                  "electronic acts with giant art installations",
                  "about 125,000 people a day on each weekend"),
    "stagecoach": ("Stagecoach", ["stagecoach", "stagecoach festival", "stagecoach country festival", "stagecoach music festival"],
                   "at the Empire Polo Club in Indio, California, the same grounds as Coachella",
                   "over a weekend in late April, right after Coachella",
                   "California's big country music festival", ""),
    "lollapalooza": ("Lollapalooza", ["lollapalooza", "lolla"],
                     "in Grant Park in downtown Chicago, beside Lake Michigan",
                     "over four days in late July or early August",
                     "a big multi-genre festival with rock, pop, hip-hop and EDM; it began in 1991 as a touring "
                     "alternative-rock show started by Jane's Addiction singer Perry Farrell",
                     "about 100,000 people a day, roughly 400,000 over the four days"),
    "bonnaroo": ("Bonnaroo", ["bonnaroo"],
                 "on a 700-acre farm in Manchester, Tennessee, about an hour southeast of Nashville",
                 "over four days in mid-June",
                 "a camping festival with rock, indie, hip-hop, jam bands and electronic music",
                 "around 80,000 people"),
    "glastonbury": ("Glastonbury", ["glastonbury", "glastonbury festival", "glasto"],
                    "at Worthy Farm in Pilton, Somerset, in southwest England, near the town of Glastonbury",
                    "over five days in late June, though it takes a fallow year about every five years to rest "
                    "the land",
                    "the UK's biggest music and performing arts festival, with rock, pop, dance, comedy and theatre "
                    "around its famous Pyramid Stage",
                    "about 200,000 people"),
    "tomorrowland": ("Tomorrowland", ["tomorrowland", "tomorrow land"],
                     "in the town of Boom, Belgium, between Antwerp and Brussels",
                     "over two weekends in late July",
                     "one of the world's biggest electronic dance music festivals, famous for its fairytale stage "
                     "designs",
                     "about 400,000 people across both weekends"),
    "summerfest": ("Summerfest", ["summerfest", "summer fest milwaukee"],
                   "at Henry Maier Festival Park on the Lake Michigan shore in Milwaukee, Wisconsin",
                   "over three weekends from late June into early July",
                   "billed as the world's largest music festival, with hundreds of acts on about a dozen stages, "
                   "from big headliners to local bands",
                   "over half a million visitors a year"),
    "ultra": ("Ultra Music Festival", ["ultra music festival", "ultra miami", "ultra festival"],
              "in Bayfront Park in downtown Miami, Florida",
              "over a weekend in March, during Miami Music Week",
              "one of the biggest electronic dance music festivals in the world", ""),
    "edc": ("Electric Daisy Carnival", ["electric daisy carnival", "edc las vegas", "edc vegas", "edc festival"],
            "at the Las Vegas Motor Speedway in Las Vegas, Nevada",
            "over three nights in mid-May, from dusk until dawn",
            "one of North America's biggest electronic dance music festivals, with carnival rides and art cars",
            "over 500,000 people across the three nights"),
    "acl": ("Austin City Limits Music Festival", ["austin city limits", "acl fest", "acl festival",
                                                  "acl music festival"],
            "in Zilker Park in Austin, Texas",
            "over two weekends in early October",
            "a multi-genre festival named after the long-running PBS concert show Austin City Limits", ""),
    "sxsw": ("SXSW", ["sxsw", "south by southwest", "south by south west"],
             "in Austin, Texas, across downtown venues and the convention center",
             "for about a week and a half in March",
             "a mix of music festival, film festival and tech and culture conference, with hundreds of "
             "showcase gigs", ""),
    "govball": ("Governors Ball", ["governors ball", "gov ball", "governor ball"],
                "in Flushing Meadows Corona Park in Queens, New York City",
                "over a weekend in early June",
                "New York City's biggest music festival, with pop, hip-hop, rock and electronic acts", ""),
    "outside_lands": ("Outside Lands", ["outside lands"],
                      "in Golden Gate Park in San Francisco",
                      "over a weekend in August",
                      "a music festival known as much for its food, wine and beer areas as its lineup", ""),
    "burning_man": ("Burning Man", ["burning man"],
                    "in Black Rock City, a temporary city built each year in Nevada's Black Rock Desert",
                    "for nine days ending on Labor Day, from late August into early September",
                    "an art and community gathering more than a music festival, built around self-expression, "
                    "giant art installations and gift-giving, with no vendors selling things; it ends with the "
                    "burning of a giant wooden man",
                    "about 70,000 to 80,000 people"),
    "woodstock": ("Woodstock", ["woodstock", "woodstock festival"],
                  "on Max Yasgur's dairy farm in Bethel, New York, about 40 miles from the town of Woodstock",
                  "from August 15 to 18, 1969",
                  "the legendary 1969 festival of peace and music, with Jimi Hendrix, Janis Joplin, The Who, "
                  "Santana and Creedence Clearwater Revival",
                  "over 400,000 people"),
    "jazz_fest": ("New Orleans Jazz Fest", ["new orleans jazz fest", "new orleans jazz festival", "jazz fest",
                                            "new orleans jazz and heritage festival", "jazzfest"],
                  "at the Fair Grounds Race Course in New Orleans",
                  "over the last weekend of April and the first weekend of May",
                  "a celebration of jazz, blues, gospel, zydeco, rock and Louisiana food", ""),
    "montreux": ("The Montreux Jazz Festival", ["montreux jazz festival", "montreux jazz", "montreux festival"],
                 "in Montreux, Switzerland, on the shore of Lake Geneva",
                 "for about two weeks in early to mid July",
                 "one of the world's most famous music festivals, founded in 1967 and now covering jazz, rock, "
                 "soul and pop", ""),
    "primavera": ("Primavera Sound", ["primavera sound", "primavera festival"],
                  "at the Parc del Forum by the sea in Barcelona, Spain",
                  "over several days in late May or early June",
                  "a big indie, rock, pop and electronic festival", ""),
    "roskilde": ("Roskilde Festival", ["roskilde", "roskilde festival"],
                 "in Roskilde, Denmark, about 30 kilometers west of Copenhagen",
                 "for about a week at the end of June and the start of July",
                 "one of Europe's biggest music festivals, run as a nonprofit that gives its profits to charity",
                 "about 130,000 people"),
    "reading_leeds": ("Reading and Leeds", ["reading and leeds", "reading festival", "leeds festival",
                                            "reading leeds"],
                      "on twin sites in Reading and Leeds, England, which share one lineup",
                      "over the August bank holiday weekend at the end of August",
                      "a rock, indie, pop and rap festival that's a rite of passage for UK teens after exams", ""),
    "fuji_rock": ("Fuji Rock", ["fuji rock", "fuji rock festival"],
                  "at the Naeba ski resort in Niigata Prefecture, Japan",
                  "over a weekend in late July",
                  "Japan's biggest outdoor music festival", ""),
    "rock_in_rio": ("Rock in Rio", ["rock in rio"],
                    "at the City of Rock park in Rio de Janeiro, Brazil",
                    "usually over two weekends in September",
                    "one of the world's biggest music festivals, first held in 1985, with rock, pop and metal "
                    "headliners", ""),
    "osheaga": ("Osheaga", ["osheaga"],
                "in Parc Jean-Drapeau on an island in the St. Lawrence River in Montreal, Canada",
                "over a weekend in late July or early August",
                "Canada's biggest music festival, with indie, rock, pop and hip-hop acts", ""),
    # film
    "cannes": ("The Cannes Film Festival", ["cannes film festival", "festival de cannes", "cannes festival",
                                            "cannes"],
               "in Cannes, on the French Riviera in southern France, at the Palais des Festivals",
               "for about 12 days in May",
               "the world's most prestigious film festival, where films compete for the Palme d'Or; screenings "
               "are mostly for film professionals and press", ""),
    "sundance": ("The Sundance Film Festival", ["sundance", "sundance film festival", "sundance festival"],
                 "in Park City, Utah, though it moves to Boulder, Colorado, starting in 2027",
                 "for about 10 days in late January",
                 "the top US festival for independent film, founded by Robert Redford's Sundance Institute", ""),
    "tiff": ("The Toronto International Film Festival", ["toronto international film festival", "tiff",
                                                         "toronto film festival"],
             "in downtown Toronto, Canada, around the TIFF Lightbox on King Street",
             "for about 11 days in early to mid September, starting just after Labor Day",
             "one of the biggest public film festivals, whose People's Choice Award often points to future Oscar "
             "winners", ""),
    "venice": ("The Venice Film Festival", ["venice film festival", "venice international film festival",
                                            "venice festival", "biennale film festival"],
               "on the Lido, a long island in Venice, Italy",
               "from late August to early September",
               "the world's oldest film festival, started in 1932, which awards the Golden Lion", ""),
    "berlinale": ("The Berlin International Film Festival", ["berlinale", "berlin film festival",
                                                             "berlin international film festival"],
                  "in Berlin, Germany, around Potsdamer Platz",
                  "in February",
                  "one of the big three film festivals with Cannes and Venice, awarding the Golden Bear, and the one "
                  "that sells the most public tickets", ""),
    "tribeca": ("The Tribeca Festival", ["tribeca", "tribeca film festival", "tribeca festival"],
                "in Lower Manhattan, New York City",
                "for about 12 days in June",
                "a film festival founded in 2002 by Robert De Niro, Jane Rosenthal and Craig Hatkoff to help "
                "revive the neighborhood after 9/11", ""),
    "telluride": ("The Telluride Film Festival", ["telluride film festival", "telluride festival"],
                  "in the mountain town of Telluride, Colorado",
                  "over Labor Day weekend",
                  "a small, highly regarded film festival that keeps its lineup secret until it opens", ""),
    # other events
    "oktoberfest": ("Oktoberfest", ["oktoberfest", "october fest", "octoberfest"],
                    "on the Theresienwiese fairground in Munich, Germany",
                    "for 16 to 18 days, from mid or late September to the first Sunday in October",
                    "the world's biggest beer festival, with huge beer tents, Bavarian food, brass bands and "
                    "fairground rides; it began in 1810 to celebrate a royal wedding",
                    "about 6 to 7 million visitors"),
    "mardi_gras": ("Mardi Gras", ["mardi gras"],
                   "most famously in New Orleans, Louisiana, with parades through Uptown and the French Quarter",
                   "on Fat Tuesday, the day before Ash Wednesday, in February or early March, at the end of a "
                   "carnival season that starts on January 6",
                   "a carnival celebration with parades, floats, beads, masks and king cake", ""),
    "rio_carnival": ("Rio Carnival", ["rio carnival", "carnival in rio", "rio de janeiro carnival",
                                      "carnaval in rio", "rio carnaval", "brazilian carnival", "carnival in brazil"],
                     "in Rio de Janeiro, Brazil, with samba school parades in the Sambadrome and hundreds of "
                     "street parties called blocos",
                     "over the days before Ash Wednesday, in February or early March",
                     "the world's biggest carnival, famous for its samba parades and costumes",
                     "millions of people, with about 2 million a day out on the streets"),
    "comic_con": ("San Diego Comic-Con", ["comic con", "comiccon", "san diego comic con", "sdcc"],
                  "at the San Diego Convention Center in San Diego, California",
                  "over four days in July",
                  "the biggest pop-culture convention, with comics, cosplay and film and TV panels and previews",
                  "about 135,000 people"),
    "fringe": ("The Edinburgh Festival Fringe", ["edinburgh fringe", "edinburgh festival fringe",
                                                 "edinburgh festival"],
               "all over Edinburgh, Scotland, in hundreds of venues from theaters to pubs",
               "for about three and a half weeks in August",
               "the world's largest arts festival, open to any performer, with thousands of comedy, theater and "
               "music shows", ""),
    "tomatina": ("La Tomatina", ["la tomatina", "tomatina", "tomato festival in spain", "tomato fight in spain"],
                 "in Bunol, a small town near Valencia, Spain",
                 "on the last Wednesday of August",
                 "a giant tomato fight in the streets, with over 100 tonnes of overripe tomatoes thrown in about an "
                 "hour", ""),
    "san_fermin": ("The Running of the Bulls", ["running of the bulls", "san fermin", "bull run in pamplona",
                                                "pamplona bull run"],
                   "in Pamplona, in northern Spain, during the San Fermin festival",
                   "from July 6 to 14, with a bull run every morning at 8 a.m. from July 7",
                   "a tradition where runners race six bulls through about 875 meters of old-town streets to the "
                   "bullring", ""),
    "balloon_fiesta": ("The Albuquerque International Balloon Fiesta", ["balloon fiesta",
                                                                        "albuquerque balloon festival",
                                                                        "albuquerque balloon fiesta"],
                       "at Balloon Fiesta Park in Albuquerque, New Mexico",
                       "for nine days in early October",
                       "the world's largest hot-air balloon festival, with hundreds of balloons lifting off at "
                       "dawn", "hundreds of thousands of visitors"),
    "sapporo": ("The Sapporo Snow Festival", ["sapporo snow festival", "sapporo festival", "snow festival in sapporo"],
                "in Sapporo, on Japan's northern island of Hokkaido, mainly in Odori Park",
                "for about a week in early February",
                "a winter festival of huge snow and ice sculptures", "about 2 million visitors"),
    "harbin": ("The Harbin Ice and Snow Festival", ["harbin ice festival", "harbin ice and snow festival",
                                                    "harbin snow festival", "harbin festival"],
               "in Harbin, in northeast China",
               "from early January to late February",
               "the world's biggest ice festival, with whole buildings carved from ice and lit up at night", ""),
}

_PAST = frozenset(("woodstock",))

# Asks this module leaves alone: tickets, lineups, outfits, packing, lodging, getting around.
_OTHER = re.compile(r"\b(?:tickets?|cost|costs|price|prices|pricing|how much|expensive|cheap|afford|lineup|line up|"
                    r"headlin\w*|who is playing|who plays|performing|wear|outfit\w*|dress|clothes|pack|packing|"
                    r"bring|stay|hotel\w*|airbnb|lodging|camp|camping|tent|park my|parking|shuttle|uber|"
                    r"safe|safety|tips?|advice|survive|first time|first timer|kids?|children|dog|dogs|"
                    r"food|drinks?|beer prices|volunteer\w*|job|jobs|work at|apply|submit|my film|my movie|"
                    r"compare|better than|versus|vs|file|files|format|image|images|photo|photos|jpeg|jpg|png|bus|buses|coach|"
                    r"film about|western)\b")
_WHERE = re.compile(r"\bwhere\b(?! (?:can|could|should|do|would|will) (?:i|we|you|people) )|\blocated\b|\blocation\b|"
                    r"\bvenue\b|\bwhat (?:city|state|country|town|place)\b|\bwhich (?:city|state|country|town)\b|"
                    r"\bheld in\b")
_WHEN = re.compile(r"\bwhen\b|\bwhat (?:month|months|time of (?:the )?year|dates?|weekend|days?|season)\b|"
                   r"\bwhich (?:month|weekend|dates?)\b|\bhow long (?:does|is|do|will)\b|\bhow many days\b")
_SIZE = re.compile(r"\bhow (?:big|large|huge|many people|many visitors|many attendees|crowded|busy)\b|\battendance\b|"
                   r"\bhow many (?:go|attend|people go|people attend)\b")
_ABOUT = re.compile(r"^(?:so |and |ok |okay |um )?(?:what is|what are|what s|whats|tell me about|tell me more about|"
                    r"can you tell me (?:more )?about|could you tell me (?:more )?about|what do you know about|"
                    r"what happens at|what is the deal with|have you heard of|do you know about)\b")
_KIND = re.compile(r"\bwhat (?:kinds?|types?|sorts?|styles?|genres?) of (?:music|festival|event|acts|artists|bands|films|"
                   r"movies|shows|things?|stuff)\b|\bwhat (?:music|genre|genres)\b|\bwhat is (?:it|that) (?:like|about)\b|"
                   r"\bwhat happens (?:at|during)\b|\bwhat do (?:people|you|they) do (?:at|there)\b")
_DATES_NOW = re.compile(r"\b(?:this year|next year|this summer|next|upcoming|exact|exactly|dates?|20\d\d)\b")
# Aliases that are everyday words too ("When did people travel by stagecoach?", "We had a tiff"): they
# name the event only when the message or an earlier turn talks about festivals, music or film.
_AMBIGUOUS = frozenset(("stagecoach", "tiff"))
_EVENT_TALK = re.compile(r"\b(?:festivals?|fest|concerts?|music|lineup|coachella|films?|movies?|screenings?|"
                         r"premieres?|held|this year|next year)\b")
# One of many, not the famous one: "the jazz fest in my town", "a comic con near me", "a stagecoach".
_LOCAL = re.compile(r"\b(?:near me|nearby|nearest|closest|local|around here|in my (?:town|city|area|state)|"
                    r"in our (?:town|city|area))\b")
_ONE_OF = re.compile(r"\b(?:a|an|any|another|every|each)$")


def _index():
    rows = []
    for key, row in EVENTS.items():
        for alias in row[1]:
            rows.append((alias, key))
    rows.sort(key=lambda r: -len(r[0]))
    rx = re.compile(r"\b(?:%s)\b" % "|".join(re.escape(a) for a, _ in rows))
    return rx, dict(rows)


_ALIAS_RX, _ALIAS = _index()
_KEYWORDS = frozenset(w for row in EVENTS.values() for alias in row[1] for w in alias.split()[:1])


def _clean(text):
    s = (text or "").lower().replace("’", "'").replace("-", " ")
    s = re.sub(r"\b(what|that|it|where|when|who)'s\b", r"\1 is", s)
    s = s.replace("'", " ")
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return " ".join(s.split())


def reply(text, context=""):
    """The facts asked about the event the message names, or "" when it asks something else.
    context is the earlier user turns, which can show that an everyday-word alias names the event."""
    s = _clean(strip_acks(text))
    hits = list(_ALIAS_RX.finditer(s))
    found = {_ALIAS[m.group(0)] for m in hits}
    if len(found) != 1 or _OTHER.search(s) or _LOCAL.search(s):
        return "", 0.0
    if any(_ONE_OF.search(s[:m.start()].rstrip()) for m in hits):
        return "", 0.0
    if all(m.group(0) in _AMBIGUOUS for m in hits) and not _EVENT_TALK.search(s + " " + _clean(context)):
        return "", 0.0
    key = found.pop()
    name, _, where, when, what, size = EVENTS[key]
    past = key in _PAST
    parts = []
    asks_where, asks_when, asks_size = _WHERE.search(s), _WHEN.search(s), _SIZE.search(s)
    if asks_where and where:
        parts.append("%s %s held %s." % (name, "was" if past else "is", where))
    if asks_when and when:
        verb = "ran" if past else "falls" if when.startswith("on ") else "runs"
        lead = "It %s %s" % (verb, when) if parts else "%s %s %s" % (name, verb, when)
        tail = ", so check the official site for this year's exact dates." if _DATES_NOW.search(s) and not past else "."
        parts.append(lead + tail)
    if asks_size and size:
        parts.append("%s %s %s." % ("It" if parts else name, "drew" if past else "draws", size))
    if _KIND.search(s) and not parts:
        parts.append("%s %s %s." % (name, "was" if past else "is", what))
    if parts:
        return " ".join(parts), SCORE
    if asks_where or asks_when or asks_size or not _ABOUT.search(s) or len(s.split()) > 12:
        return "", 0.0
    first = "%s %s %s." % (name, "was" if past else "is", what)
    second = "It %s held %s, %s %s." % ("was" if past else "is", where, "running" if not past else "from",
                                        when) if where and when else ""
    if past:
        second = "It was held %s, %s." % (where, when)
    return (first + " " + second).strip(), SCORE_ABOUT


class EventFacts(object):
    name = "event_facts"
    keywords = _KEYWORDS
    priority = 3

    def propose(self, turn, ctx):
        raw = turn.raw or ""
        if len(raw) > 400:
            return []
        text, score = reply(raw, " ".join(user or "" for user, _ in (ctx.history or [])[-2:]))
        if not text:
            return []
        return [Candidate(text, score, self.name, "event_facts.%s" % _ALIAS[_ALIAS_RX.search(_clean(raw)).group(0)])]


MODULE = EventFacts()
