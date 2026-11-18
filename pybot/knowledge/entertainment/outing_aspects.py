"""Aspects of going-out topics beyond "what's on" and "what should I pack": arriving late to a show,
directing a community play, the Globe Theatre, kids at theme parks (getting separated, free toddler entry,
Halloween events), festivals on a budget, a food festival with kids, resale tickets and concerts in VR.
venues.py and venues/*.py hold the general park, festival and theater guides; these answer narrower asks
that those guides answered with the wrong aspect."""

_THEATER = ["theater", "theaters", "theatre", "theatres", "broadway", "west end", "play", "musical", "show",
            "opera", "ballet", "curtain", "performance", "matinee"]
_PARK = ["park", "parks", "theme park*", "amusement park*", "water park*", "disney*", "universal", "six flags",
         "legoland", "seaworld", "busch gardens", "cedar point", "knott*", "dollywood", "hersheypark", "zoo",
         "zoos", "fair", "fairs", "festival*", "carnival*"]
_KIDS = ["kid", "kids", "child", "children", "son", "daughter", "toddler*", "little ones", "year old",
         "year olds", "family", "grandkids", "boys", "girls"]
_FESTIVAL = ["festival", "festivals", "fest", "coachella", "glastonbury", "bonnaroo", "lollapalooza",
             "burning man", "governors ball", "electric daisy carnival", "edc", "outside lands", "download festival",
             "reading festival", "leeds festival"]

ENTRIES = [
    {"id": "ent.outing_aspects.theater_late",
     "any": ["late", "after the curtain", "curtain goes up", "curtain has gone up", "curtain went up", "latecomer*",
             "after it starts", "after the show starts", "after it has started", "miss the start", "missed the start",
             "late seating", "stuck in traffic", "running behind", "already started", "already begun", "has started",
             "after the start", "miss the beginning", "missed the beginning", "missing the beginning",
             "missing the start", "curtain up", "after it begins", "after it began", "late arrival*",
             "arriving late", "get there late", "get there after"],
     "also": [_THEATER, ["what happens", "will they", "let us in", "let me in", "still get in", "allowed in",
                         "can we", "can i", "arrive after", "arrive late", "running late", "be late", "miss",
                         "seated", "if we", "if i"]],
     "not": ["late night", "stay up late", "too late to", "late fee*", "late shows", "late show", "concert*",
             "gig*", "movie*", "cinema*", "film*"],
     "answers": ["Ushers usually hold latecomers in the lobby until a natural pause, such as a scene change or the end"
                 " of the opening number, and then lead you in as quietly as possible, sometimes to spare seats at the"
                 " back until intermission. A few productions admit nobody until the interval, so phone the theater if"
                 " you're running well behind; tickets aren't refunded for missing the start."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.outing_aspects.directing_community_theater",
     # The user is the one directing: a bare "director" is often an actor quoting one ("I got cast and the
     # director says to cheat out"), which this answer does not fit.
     "any": ["directing", "to direct", "direct a", "direct my", "direct our", "direct the", "direct this",
             "i am the director", "i am a director", "be the director", "be a director", "as the director",
             "as director", "new director", "first time director", "first time directing", "never directed",
             "directed before", "asked me to direct"],
     "also": [["theater", "theatre", "play", "musical", "show", "production", "drama club", "school play",
               "community theater", "community theatre"],
              ["first rehearsal", "rehearsal", "rehearsals", "prepare", "preparing", "first time", "tips",
               "start", "how do i", "how should i", "never directed", "asked to direct", "advice", "nervous"]],
     "not": ["film*", "movie*", "video*", "music director*", "musical director*", "funeral director*",
             "director of", "board of directors", "directions"],
     "answers": ["Read the script again and again until you know what the play means to you, then break it into scenes"
                 " and sketch rough blocking, who moves where, on a floor plan. Meet your stage manager and designers "
                 "to agree on the schedule and the look of the show, and at the first rehearsal share your vision, do "
                 "a full read-through and set clear expectations for attendance and lines-off dates."],
     "ask": "What's the show?",
     "weight": 0.15},
    {"id": "ent.outing_aspects.blocking",
     "any": ["blocking"],
     "also": [_THEATER + ["actor*", "actors", "stage", "scene", "rehearsal*", "director"],
              ["what is", "what does", "mean", "means", "meaning", "how do", "how to", "explain"]],
     "answers": ["Blocking is the plan for where actors stand and move on stage in each moment: entrances, exits, "
                 "crosses and who faces where, so everyone is seen and the picture tells the story. The director "
                 "sets it in early rehearsals, and actors and the stage manager pencil it into their scripts using "
                 "stage directions like downstage left."],
     "ask": ""},
    {"id": "ent.outing_aspects.audition_community_theater",
     "any": ["audition", "auditions", "auditioning", "try out", "tryout", "tryouts"],
     "also": [["community theater", "community theatre", "local theater", "local theatre", "play", "musical",
               "theater", "theatre", "drama"]],
     "not": ["film*", "movie*", "band", "orchestra", "choir", "tv", "talent show"],
     "answers": ["Pick a short monologue, about a minute, or 16 to 32 bars of a song for a musical, that suits the "
                 "show's style, and know it cold. Read the script or a synopsis beforehand, arrive early, and be "
                 "friendly and flexible if the director asks you to try it differently; community theaters love "
                 "reliable, eager newcomers, and joining the crew is a great way in too."],
     "ask": ""},
    {"id": "ent.outing_aspects.globe_theatre",
     "any": ["globe theatre", "globe theater", "the globe", "shakespeare's globe", "shakespeares globe"],
     "also": [["shakespeare*", "theatre", "theater", "elizabethan", "playhouse", "london", "burn*", "fire",
               "original", "still standing", "happened", "built"]],
     "not": ["snow globe*", "around the globe", "across the globe", "golden globe*", "globe trotter*"],
     "answers": ["The first Globe went up on London's South Bank in 1599, built by Shakespeare's company, the Lord "
                 "Chamberlain's Men. In 1613 a cannon shot during Henry VIII sent sparks into its thatch and the whole"
                 " building burned in about an hour; it was rebuilt in 1614, shut by the Puritans in 1642 and "
                 "demolished soon after. The Shakespeare's Globe you can visit now was rebuilt from old records and "
                 "opened in 1997, a short walk from the original site."],
     "ask": "",
     "weight": 0.2},

    # Kids at parks and events
    {"id": "ent.outing_aspects.lost_kids_meeting_spot",
     "any": ["get lost", "gets lost", "got lost", "getting lost", "lost child", "lost kid*", "get separated",
             "separated", "meeting spot", "meeting point", "meeting place", "meet up spot", "wander off",
             "wanders off", "lose each other", "lose sight", "lose track"],
     "also": [_PARK + ["crowd", "crowds", "crowded", "busy", "map"]],
     # Malls and stores take shopping.kids.lost_at_the_mall (a park map and castle don't fit them).
     "not": ["phone", "luggage", "bag", "wallet", "dog", "cat", "puppy", "mall", "malls", "store", "stores",
             "supermarket", "department store", "shopping center"],
     "answers": ["Pick one big landmark on the park map, like the castle, carousel or main gate, as your meeting "
                 "spot, walk the kids past it and snap a photo so they remember it. Teach them to stay put and "
                 "find a staff member in uniform if they get lost, and write your phone number on a wristband "
                 "or on their arm in marker. Dressing everyone in the same bright color makes them easy to "
                 "spot."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.outing_aspects.toddler_ticket",
     "any": ["toddler*", "baby", "babies", "infant*", "under 3", "under three", "under 2", "under two",
             "2 year old", "3 year old", "two year old", "three year old", "turned 3", "turned three", "turns 3",
             "turns three", "age 3", "age three", "little one", "little ones", "turns 2", "turned 2", "turning 2",
             "turning 3", "turns two", "turned two", "turning two", "turning three", "age 2", "age two", "1 year old",
             "one year old", "what age", "at what age", "how old", "age limit", "age cutoff", "kids go free",
             "kids get in free", "children go free", "free for kids", "free for children", "child ticket*",
             "kids ticket*", "kid ticket*", "children's ticket*"],
     "also": [["ticket", "tickets", "admission", "pay", "free", "cost", "costs", "price", "charge", "charged",
               "entry", "get in"],
              ["park", "parks", "theme park*", "amusement park*", "water park*", "disney*", "universal", "six flags",
               "legoland", "seaworld", "busch gardens", "cedar point", "dollywood", "hersheypark"]],
     "not": ["parking", "free time", "stroller rental"],
     "answers": ["At most big parks, including Disney, Universal, SeaWorld and Legoland, children under 3 get in "
                 "free, and from their third birthday they need a child ticket, which is usually a little cheaper "
                 "than an adult's. Six Flags and many smaller parks let kids 2 and under in free too, but cutoffs "
                 "vary, so check the park's ticket page for its exact age rule."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.outing_aspects.halloween_park_kids",
     "any": ["halloween", "fright fest", "horror nights", "scary farm", "haunt", "haunts", "haunted", "scream",
             "spooky"],
     "also": [["park", "parks", "theme park*", "amusement park*", "disney*", "universal", "six flags",
               "busch gardens", "knott*", "seaworld", "cedar point", "horror nights", "fright fest", "scary farm",
               "howl o scream", "not so scary", "boo bash", "oogie boogie"],
              _KIDS + ["too scary", "scary", "age", "ages", "young"]],
     "answers": ["Daytime Halloween events are made for kids: Mickey's Not-So-Scary Halloween Party at Disney World, "
                 "Disneyland's Oogie Boogie Bash and daytime trick-or-treating at many parks suit school-age children "
                 "well. The after-dark haunts, like Universal's Halloween Horror Nights, Six Flags Fright Fest at "
                 "night and Knott's Scary Farm, use live scare actors in mazes, and Universal itself advises against "
                 "bringing children younger than 13."],
     "ask": "",
     "weight": 0.15},

    # Festivals
    {"id": "ent.outing_aspects.festival_budget",
     "any": _FESTIVAL,
     "also": [["cheap", "cheaper", "budget", "save", "saving", "money", "afford*", "costs down", "keep costs",
               "tight", "spend", "spending", "overspend*", "broke", "expensive"]],
     "not": ["film festival*", "food festival*", "how much", "ticket price*", "cost of"],
     "answers": ["Grab early-bird tickets the moment they go on sale, since many festivals also offer payment plans, "
                 "and carpool and share camping gear and groceries with your friends. Pack your own food and an empty "
                 "water bottle to fill at the free water points, because food on site often costs $15 or more a meal, "
                 "and set yourselves a daily spending cap. Working a few volunteer shifts can even get you in for "
                 "free."],
     "ask": "",
     "weight": 0.1},
    {"id": "ent.outing_aspects.food_festival_tips",
     "any": ["food festival", "food festivals", "food fest", "food fair", "food truck festival", "taste of",
             "wine festival", "beer festival", "food and wine festival"],
     "also": [["tips", "first", "kids", "children", "overspend*", "budget", "money", "prepare", "bring",
               "overwhelmed", "advice", "plan", "how do", "how should", "make the most", "spend"]],
     "answers": ["Agree on a spending limit first and carry some cash, then walk the whole festival once before buying"
                 " anything. Order a few dishes to pass around rather than a full meal each, so the kids can taste "
                 "more stalls, and get there right at opening when queues are short. Pack water, wet wipes and a snack"
                 " for anyone who gets hungry in line, pick a meeting point, and take shady breaks before anyone melts"
                 " down."],
     "ask": "",
     "weight": 0.15},

    # Tickets
    {"id": "ent.outing_aspects.resale_legit",
     "any": ["resale", "resell*", "reseller*", "scalp*", "secondhand", "second hand", "stubhub", "viagogo", "seatgeek",
             "vivid seats", "craigslist", "facebook marketplace", "fake ticket*", "ticket scam*", "triple the price",
             "double the price", "sold out", "legit"],
     "also": [["ticket", "tickets"],
              ["legit", "legitimate", "real", "fake", "scam", "scams", "scammed", "safe", "trust", "genuine",
               "tell if", "verify", "counterfeit", "worth it", "avoid"]],
     "answers": ["Buy only through a resale site with a buyer guarantee, such as Ticketmaster's verified resale, "
                 "StubHub, SeatGeek or the venue's own exchange, so you're refunded if the tickets don't work. "
                 "Walk away from sellers who want bank transfer, Zelle or gift cards, or who send screenshots for "
                 "a show with mobile-only tickets, and pay by credit card so you can dispute the charge."],
     "ask": "",
     "weight": 0.15},

    # Concerts in VR
    {"id": "ent.outing_aspects.vr_concert",
     "any": ["vr", "virtual reality", "headset", "quest", "meta quest", "oculus"],
     "also": [["concert", "concerts", "gig", "gigs", "live music", "show", "shows", "performance", "performances",
               "festival", "festivals"]],
     "not": ["buy*", "which headset", "best headset", "recommend*"],
     "answers": ["On a Meta Quest, download AmazeVR, which has full VR concerts filmed with artists like Megan "
                 "Thee Stallion, or open Meta Horizon Worlds and check its events and music section for live "
                 "shows. Pick a scheduled live performance or a recorded one, put on headphones, and join; many "
                 "are free, and a few cost a few dollars."],
     "ask": "",
     "weight": 0.15},
    # More park and concert asks
    {"id": "ent.outing_aspects.ride_sickness",
     "any": ["motion sick*", "nausea*", "nauseous", "queasy", "dizzy", "throw up", "throwing up", "vomit*",
             "puke", "puking", "get sick on", "getting sick on", "feel sick on", "feeling sick on", "get sick from",
             "sick on rides", "sick on roller coasters", "sick after rides", "sick on the rides"],
     "also": [["ride", "rides", "roller coaster*", "coaster*", "theme park*", "amusement park*", "teacups",
               "spinning ride*", "fair ride*", "carnival ride*", "simulator ride*", "drop tower*"]],
     "not": ["car ride*", "car rides", "boat*", "cruise*", "plane*", "flight*", "bus", "train", "bike ride*",
             "horse*", "video game*", "vr", "headset", "pregnan*"],
     "answers": ["Eat a light, plain meal an hour or two before, not a big greasy one, and take ginger or a motion "
                 "sickness tablet like Dramamine or Bonine half an hour to an hour before you ride. Skip spinning "
                 "rides like the teacups and motion simulators, the worst triggers, sit near the front or middle "
                 "of coasters, keep your head back and eyes on a fixed point ahead, and rest with water between "
                 "big rides."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.outing_aspects.single_rider",
     "any": ["single rider*", "single riders", "solo rider*"],
     "answers": ["A single rider line fills the odd empty seats left when groups don't divide evenly into a ride "
                 "vehicle, so the wait is often a half or a third of the regular line. The catch is that your group "
                 "is split up and rides separately, and only some rides offer it, like Test Track at EPCOT, "
                 "Radiator Springs Racers at Disneyland and Harry Potter and the Forbidden Journey at Universal."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.outing_aspects.ga_arrival",
     "any": ["general admission", "ga", "ga floor", "ga ticket*", "the pit", "standing area", "standing ticket*",
             "floor ticket*", "floor section"],
     "also": [["concert*", "show", "shows", "gig*", "festival*", "tour", "band", "set", "stage", "venue", "arena"],
              ["early", "arrive", "get there", "line up", "lining up", "queue*", "camp out", "camping out",
               "how long before", "when should", "what time", "good spot", "close to the stage", "near the stage",
               "barricade", "front row"]],
     "not": ["seated", "seat number*", "parking", "how much", "price*", "cost*", "worth it", "georgia"],
     "answers": ["For a spot near the stage at a big general admission show, fans often line up hours before doors "
                 "open, sometimes from the morning, while arriving around doors time, usually 60 to 90 minutes "
                 "before the opener, still gets you a decent view further back. Check the venue's rules on early "
                 "queuing, eat beforehand, and bring water, a portable charger and earplugs, then use the restroom "
                 "before you claim your spot."],
     "ask": "",
     "weight": 0.2},
    # Stage door, presales and concert sound
    {"id": "ent.outing_aspects.stage_door",
     "any": ["stage door", "stagedoor", "stage dooring", "stage doors", "autograph*", "signed playbill*",
             "meet the cast", "meet the actors"],
     "also": [["stage door", "stagedoor", "stage doors", "broadway", "west end", "theater", "theatre", "musical",
               "musicals", "play", "cast", "actor*", "actress*", "performer*", "playbill*", "curtain"]],
     "not": ["baseball", "football", "basketball", "hockey", "soccer", "nba", "nfl", "mlb", "card*", "authentic*",
             "worth", "value", "sell", "selling", "frame*"],
     "answers": ["After most Broadway and West End shows, some of the cast come out of the stage door, a side or "
                 "back entrance, about 10 to 20 minutes after the curtain to sign Playbills and pose for photos. Ask "
                 "an usher where it is, wait behind the barriers with your Playbill and a Sharpie ready, and be "
                 "patient: stars don't have to come out, and many skip it on two-show days or when unwell."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.outing_aspects.presale",
     "any": ["presale", "pre sale", "presales", "pre sales", "verified fan", "presale code*"],
     "also": [["ticket*", "concert*", "tour", "show", "shows", "ticketmaster", "live nation", "axs", "code", "codes",
               "how", "work", "works", "what is", "get", "access", "sign up"]],
     "not": ["house*", "home*", "condo*", "car", "cars", "phone*", "presale inspection"],
     "answers": ["A presale opens tickets a day or two before the general sale to a smaller group: fans who signed "
                 "up for the artist's Verified Fan registration or mailing list, fan club members, cardholders like "
                 "Amex or Citi, and venue or Live Nation members. You get a code or a link by text or email, so log "
                 "in early, save your payment details and join the queue a few minutes before it opens."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.outing_aspects.concert_sound",
     "any": ["sound", "sounds", "audio", "acoustic*", "muddy", "echo", "echoes", "echoey", "mix"],
     "also": [["concert*", "gig*", "arena*", "stadium*", "venue*", "live show*"],
              ["back", "far", "muddy", "bad", "terrible", "awful", "echo*", "best place", "best spot", "where to stand",
               "where should i stand", "best seats", "clearest", "worse", "better"]],
     "not": ["sound check*", "soundcheck*", "machine*", "noise complaint*", "neighbor*", "neighbour*", "ear*",
             "hearing", "deaf*", "headphone*", "speaker for home", "car"],
     "answers": ["The sound is mixed at the desk in the middle of the floor, so standing near it, or in line with it "
                 "a little to either side, gets you the clearest, most balanced sound. Further back, especially in "
                 "arenas and stadiums built for sport, echoes off the roof and walls blur the bass and vocals, and "
                 "the delay speakers can only partly fix it; seats facing the stage beat side views."],
     "ask": "",
     "weight": 0.15},
]
