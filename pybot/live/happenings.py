"""Nights out and local happenings: comedy, open mics, trivia and quiz nights, networking events,
and museum, zoo and gallery visits (exhibits, free days). Each need says where the listings are
and gives one tip; never a date, a lineup or a venue name that only the user's town could know.
"""

# A "local" in the message makes it live, but an advice ask about the place ("What should I bring
# to my local shelter?", "Should I use a local groomer or do it myself?") wants the advice, which
# other modules give; these needs only answer where-is-one asks.
_ADVICE = [r"what should (?:i|we) (?:ask|bring|expect|consider|know|look for|wear|pack|say|check)",
           r"what (?:do|does|should) (?:i|we) need to (?:know|bring|ask)", r"should (?:i|we) (?:\w+ ){0,6}or",
           r"how (?:do|can|should) (?:i|we) (?:choose|pick|prepare|get ready|tell|know)", r"what are the rules",
           r"is it (?:safe|ok|okay|worth it|a good idea|normal)", r"what to (?:expect|bring|look for|ask)"]

NEEDS = [
    {"id": "events.comedy",
     "any": [r"comedy (?:shows?|clubs?|nights?|gigs?|specials? live|events?)", r"stand ?up(?: comedy)?(?: shows?| nights?| gigs?)?",
             r"comedians? (?:performing|playing|coming|touring|on tour)", r"improv(?: shows?| comedy| nights?)?",
             r"(?:see|watch) (?:some )?(?:live )?comedy"],
     "not": _ADVICE + [r"netflix", r"streaming", r"on tv", r"specials? to (?:watch|stream)", r"improv (?:classes?|lessons?)",
             r"stand ?up desks?", r"stand ?up meetings?", r"stand ?up paddle\w*", r"funny movies?"],
     "answers": [
         "Comedy clubs post their lineups on their own websites, and Eventbrite, Ticketmaster or a Google search for "
         "'comedy shows near me' list stand-up and improv nights this week. Many clubs have a two-drink minimum, "
         "and open mic nights are a cheap way to see new comics.",
     ]},
    {"id": "events.open_mic",
     "any": [r"open mics?(?: nights?| events?)?", r"open mike(?: nights?)?", r"poetry (?:slams?|readings?|nights?)",
             r"slam poetry", r"(?:places?|somewhere) to (?:perform|play|sing|read) (?:my|our)? ?(?:music|songs?|poetry|poems|comedy|set)"],
     "not": _ADVICE,
     "answers": [
         "Coffee shops, bars and bookstores host most open mics, and searching 'open mic' on Google Maps, Eventbrite "
         "or Facebook Events shows the ones near you and the night they run. Sign-up usually opens 30 to 60 minutes "
         "before the start, so arrive early to get a slot.",
     ]},
    {"id": "events.trivia",
     "any": [r"trivia(?: nights?| events?| games?| contests?)?", r"pub quiz(?:zes)?", r"quiz nights?", r"bar trivia",
             r"(?:bingo|board game|game) nights?"],
     "not": _ADVICE + [r"trivia (?:questions?|facts?|about)", r"fun facts?", r"quiz me"],
     "answers": [
         "Bars and breweries post their trivia and quiz nights on their website or Instagram, and searching 'trivia "
         "night' on Google or Facebook Events shows the ones near you. Most are free, run weekly on the same night, "
         "and take teams of four to six, so arrive early for a table.",
     ]},
    {"id": "events.networking",
     "any": [r"networking (?:events?|groups?|opportunit(?:y|ies)|meetups?|nights?|mixers?|breakfasts?|lunches?)",
             r"(?:business|professional|industry|career|tech|startup) (?:events?|mixers?|meetups?|networking)",
             r"mixers?", r"(?:meet|connect with) (?:other )?(?:professionals|people in my (?:field|industry))"],
     "not": _ADVICE + [r"cement mixers?", r"stand mixers?", r"hand mixers?", r"kitchen", r"baking", r"dough"],
     "answers": [
         "Meetup, Eventbrite and LinkedIn Events list networking events near you, and your local chamber of "
         "commerce and professional associations hold regular mixers. Have a one-line intro ready about what you "
         "do, and follow up on LinkedIn within a day or two.",
     ]},
    # "What time does the show start tonight?", "Is the fair still on this weekend?", "Has the parade been
    # postponed?": one event's timing, posted by whoever runs it.
    {"id": "events.timing",
     "any": [r"what time (?:does|do|will) (?:the |tonight's |today's |this )?(?:\w+ ){0,2}(?:start|begin|end|finish|kick off)",
             r"when (?:does|do|will) (?:the |tonight's |today's |this )?(?:\w+ ){0,2}(?:start|begin|end|finish|kick off)",
             r"(?:is|are) (?:the |tonight's |today's |this )?(?:\w+ ){0,2}still (?:on|happening|going ahead)",
             r"(?:been |be |is |was )?(?:cancel\w*|postponed|rescheduled|called off|rained out)",
             r"how long (?:will|does|is) (?:the |tonight's |today's |this )?(?:\w+ ){0,2}(?:last|run|go on|take)"],
     "also": [[r"games?", r"match(?:es)?", r"shows?", r"concerts?", r"parades?", r"fireworks", r"festivals?", r"fairs?", r"markets?",
               r"plays?", r"musicals?", r"races?", r"events?", r"performances?", r"gigs?", r"screenings?", r"exhibitions?",
               r"tournaments?", r"recitals?", r"ceremon(?:y|ies)"]],
     "not": _ADVICE + [r"meetings?", r"appointments?", r"classes", r"school", r"work", r"shift", r"flights?", r"trains?", r"bus(?:es)?"],
     "answers": [
         "The organizer's or venue's website and social accounts post start times, changes and cancellations first, "
         "and your ticket or confirmation email has the details. Doors usually open 30 to 60 minutes before the "
         "start, so check that too if you want a good spot.",
     ]},
    # Moon phases, eclipses and meteor showers: when, not whether the sky will be clear (weather.sky).
    {"id": "sky.events",
     "any": [r"(?:full|new|half|crescent|gibbous|super|blood|blue|harvest|strawberry|wolf) moons?", r"moon phases?",
             r"phase of the moon", r"(?:what|which) phase", r"(?:solar |lunar |total )?eclipses?", r"meteor showers?", r"supermoons?",
             r"perseids", r"geminids", r"leonids", r"comets?"],
     "also": [[r"when", r"next", r"upcoming", r"tonight", r"today", r"tomorrow", r"phase", r"dates?", r"what time", r"which night",
               r"calendar", r"schedule", r"this (?:week|weekend|month)", r"is there"]],
     "not": [r"clear", r"cloud\w*", r"overcast", r"weather", r"forecast", r"how (?:do|does|is|are)", r"why", r"what (?:causes|is a)"],
     "answers": [
         "A full moon comes about every 29.5 days, and timeanddate.com shows tonight's moon phase and the dates of "
         "upcoming full moons, eclipses and meteor showers for your location. Never look at a solar eclipse without "
         "certified eclipse glasses.",
     ]},
    {"id": "events.museum",
     "any": [r"museums?", r"art galler(?:y|ies)", r"galler(?:y|ies)", r"exhibits?", r"exhibitions?",
             r"free (?:museum )?(?:days?|admission|entry|nights?)", r"science cent(?:er|re)s?", r"planetariums?"],
     "not": _ADVICE + [r"photo galler(?:y|ies)", r"phone galler(?:y|ies)", r"school", r"science fair", r"famous", r"most popular",
             r"in (?:paris|london|rome|new york|washington|florence|madrid|amsterdam|berlin|tokyo)"],
     "answers": [
         "The museum's website lists current exhibits, ticket prices and any free days or evenings, and many "
         "museums are free one day a month. Your library may lend free museum passes, and in the US, Bank of "
         "America cardholders get free entry at many museums the first full weekend of each month.",
     ]},
    {"id": "events.zoo",
     "any": [r"zoos?", r"aquariums?", r"wildlife parks?", r"safari parks?", r"petting zoos?", r"animal parks?"],
     "not": _ADVICE + [r"aquariums? (?:for|at home|tank|fish|setup|set up)", r"fish tanks?", r"my aquarium"],
     "answers": [
         "The zoo's or aquarium's website lists hours, ticket prices and feeding times, and buying tickets online "
         "is often cheaper and skips the line. Go right at opening, when animals are most active and crowds are "
         "thin, and look for free or discount days and annual passes.",
     ]},
]
