"""How concerts and tours work, as facts: "Why do concerts always start late?", "How does the stage lighting
work?", "Why do singers wear earpieces?", "What does a roadie do?", "Do singers lip sync?", "How do bands
decide which cities to tour?", "What is a residency?", plus a few visit asks no venue cell had (getting home,
which songs they'll play, how to meet the band). These reached the concert topic tip (0.05), a venues cell
for another facet (concert length for "how long does it take to set up a stage") or another sense of a word
(app syncing, what to wear, camera drones). Tour prep, artist pay, encores, soundchecks and general
admission are stage_facts.py's; etiquette, seats, tickets and what to bring are the venues tables'."""

_SHOW = ["concert*", "gig", "gigs", "show", "shows", "tour", "tours", "touring", "band", "bands", "singer*",
         "artist*", "musician*", "festival*", "stage", "live music", "performer*", "rapper*", "pop star*",
         "rock star*", "headliner*", "live show*", "arena*", "stadium*"]
# Acts, without "tour" and "show": "plan a tour of Italy", "a TV show" are not concerts.
_ACTS = ["band", "bands", "artist*", "singer*", "musician*", "rapper*", "concert*", "gig", "gigs", "headliner*",
         "pop star*", "rock star*", "k pop", "kpop", "idol*", "performer*"]
_WORKS = ["how", "why", "who", "what is", "what are", "what does", "what do", "work", "works", "explain*"]

ENTRIES = [
    {"id": "ent.concert_facts.start_late",
     "any": ["start late", "starts late", "started late", "start so late", "starts so late", "always late",
             "running late", "run late", "late start*", "start on time", "starts on time", "never on time",
             "headliner come on", "headliner go on", "headliner start", "headliners come on", "headliners go on",
             "headliner usually", "main act", "come on stage", "comes on stage", "go on stage", "goes on stage",
             "set times", "set time", "come out on stage", "comes out on stage", "wait so long"],
     "also": [_SHOW],
     "not": ["album*", "song", "movie*", "film*", "episode*", "season*", "release*", "flight*", "stage fright",
             "nervous", "scared", "anxiety", "my band", "our band", "my first gig", "comedy", "comedian*"],
     "answers": ["The time on your ticket is usually when doors open, not when the star plays: one or two opening "
                 "acts fill the first hour or two, and the headliner typically comes on 1.5 to 2.5 hours after "
                 "doors, often around 9 p.m. for an evening show. Changeovers between acts take 20 to 40 minutes, "
                 "so starts slip, but venue curfews (often 11 p.m.) make the end time easier to predict."],
     "ask": ""},
    {"id": "ent.concert_facts.stage_lighting",
     "any": ["stage light*", "concert light*", "lighting design*", "lighting rig*", "light show*", "laser*",
             "spotlight*", "lighting", "the lights"],
     "also": [_SHOW, _WORKS + ["control*", "run", "runs", "operate*", "made", "done", "design*", "program*"]],
     "not": ["phone light*", "phone flashlight*", "flashlight*", "lighter", "lighters", "hold up", "holding up",
             "wristband*", "bracelet*", "photo*", "picture*", "camera*", "film*", "home", "house", "room",
             "bedroom", "christmas", "led strip*", "my band", "our band", "church", "wedding*", "school play*"],
     "answers": ["A lighting designer programs every look before the tour on a lighting console, setting the "
                 "color, aim and timing of hundreds of moving-head lights, LED panels and lasers for each song. "
                 "At big shows those cues fire automatically from a timecode track locked to the music, while an "
                 "operator at the desk in the crowd adjusts things live and follow-spot operators perched high in "
                 "the rig keep the singer lit."],
     "ask": ""},
    {"id": "ent.concert_facts.wristbands",
     "any": ["wristband*", "wrist band*"],
     "also": [["festival*", "concert*", "gig", "gigs", "ticket*", "entry", "event*", "show", "shows", "gate*"],
              ["how", "work", "works", "what", "why", "take off", "cut", "remove", "keep", "lose", "lost", "tight",
               "loose", "shower", "swim*", "pay", "payment*", "cashless", "chip*", "rfid", "activate*",
               "register*"]],
     "not": ["light up", "led", "glow*", "flash*", "fitbit", "smart watch*", "smartwatch*", "watch", "watches",
             "fitness", "tracker*", "apple", "garmin", "hospital", "magicband*", "disney*"],
     "answers": ["Festival wristbands work as your ticket: most hold an RFID chip that staff scan at the gate, and "
                 "many festivals let you link a card in their app so you can pay with a tap. The clasp locks when "
                 "you pull it tight and can only be cut off, which stops people passing a band on, so leave a "
                 "finger's width of room before you close it, then keep it on until the festival ends; it's fine "
                 "in the shower."],
     "ask": ""},
    {"id": "ent.concert_facts.fan_lights",
     "any": ["hold up their phone*", "hold up their light*", "hold up lights", "hold up phones", "hold up lighters",
             "holding up phones", "holding up their phone*", "holding up lights", "holding up lighters", "phone light*",
             "phone flashlight*", "flashlight*", "lighters", "lighter", "light up wristband*", "light up bracelet*",
             "led wristband*", "led bracelet*", "glowing wristband*", "xyloband*", "pixmob", "wristbands light up",
             "wristbands that light up", "bracelets that light up", "bracelets light up"],
     "also": [_SHOW + ["crowd", "fans", "audience"]],
     "not": ["camping", "power outage*", "hiking", "emergency", "battery", "charge my phone", "smoking"],
     "answers": ["Holding up lights during a slow song started with cigarette lighters in the 1970s and now means "
                 "phone flashlights: it's the crowd's way of sharing the moment, and it looks stunning from the "
                 "stage. Big tours like Coldplay's and Taylor Swift's also hand out LED wristbands that the "
                 "lighting crew controls by radio, so the whole crowd flashes colors in time with the music."],
     "ask": ""},
    {"id": "ent.concert_facts.in_ear",
     "any": ["in ear*", "earpiece*", "ear piece*", "ear monitor*", "earbud*", "ear buds", "earphone*",
             "things in their ears", "in their ears", "in his ears", "in her ears", "in their ear", "ear thing*"],
     "also": [_SHOW + ["singers", "singer", "performers", "musicians", "drummer*", "guitarist*"]],
     "not": ["earplug*", "ear plug*", "protect my hearing", "my ears", "ringing", "tinnitus", "buy", "airpods",
             "running", "gym", "workout", "cheap", "bring", "can i", "allowed", "take"],
     "answers": ["Those earpieces are in-ear monitors: custom-molded earphones that feed each performer their own "
                 "mix of their vocals, the band and often a click track, sent wirelessly by a monitor engineer at "
                 "the side of the stage. They let singers hear themselves over a roaring crowd so they stay in "
                 "tune and in time, and they protect their hearing far better than the old floor speakers."],
     "ask": ""},
    {"id": "ent.concert_facts.roadies",
     "any": ["roadie*", "road crew*", "stage crew*", "touring crew*", "set up the stage", "sets up the stage",
             "set up a stage", "set up the concert", "setting up the stage", "stage set up", "stage setup",
             "take down the stage", "takes down the stage", "tear down the stage", "load in", "load out",
             "build the stage", "builds the stage", "building the stage", "put up the stage", "stage built",
             "stage get built", "stage gets built", "set up a concert", "set up for a concert"],
     "also": [_SHOW],
     "not": ["film crew*", "flight crew*", "cabin crew*", "crew neck*", "crewneck*", "boat*", "ship*", "cruise*",
             "scenery", "scene*", "musical*", "play", "plays", "theater*", "theatre*", "broadway", "my band",
             "our band", "school"],
     "answers": ["Roadies are the touring crew behind the show: riggers hang the lights and speakers from the roof, "
                 "guitar and drum techs set up, tune and swap instruments, and sound, lighting and video engineers "
                 "run their gear, helped by local stagehands in each city. An arena show takes about 6 to 10 hours "
                 "to build and 3 to 4 to pack into the trucks, and stadium tours leapfrog two or three identical "
                 "stages."],
     "ask": ""},
    {"id": "ent.concert_facts.tour_routing",
     "any": ["which cities", "what cities", "pick cities", "pick the cities", "choose cities", "choose the cities",
             "decide where", "where to tour", "where they tour", "tour route*", "routing", "plan a tour",
             "plan their tour*", "plan the tour", "plan tours", "planning a tour", "book a tour", "book their tour*",
             "come to my city", "skip my city", "skipping my city", "not coming to my city", "come to my town",
             "play my city", "play in my city", "come to my country", "decide tour dates", "pick tour dates",
             "choose tour dates", "never comes to", "never come to"],
     "also": [_ACTS],
     "not": ["walking tour*", "city tour*", "bus tour*", "travel*", "trip", "trips", "vacation*", "holiday*",
             "campus tour*", "house tour*", "museum*", "itinerary", "school tour*", "factory tour*", "tour guide*",
             "wedding band*", "school band*", "my band", "our band"],
     "answers": ["The artist's booking agent and concert promoters plan the route: they pick cities where ticket "
                 "sales, streaming numbers and social media show enough fans to fill a venue, then chain them so "
                 "the trucks drive only a few hundred miles between shows. Free venue dates, festival bookings and "
                 "radius clauses, which stop an act playing near a festival for a few months, decide the rest, "
                 "which is why some cities get skipped."],
     "ask": ""},
    {"id": "ent.concert_facts.lip_sync",
     "any": ["lip sync*", "lip synch*", "lipsync*", "backing track*", "pre recorded", "prerecorded", "playback",
             "auto tune*", "autotune*", "really singing", "actually singing", "really sing", "actually sing",
             "sing live", "singing live", "sang live", "fake sing*", "miming"],
     "also": [_SHOW + ["singer*", "sing", "live", "perform*", "pop star*", "performer*"]],
     "not": ["karaoke", "tiktok", "app", "apps", "zoom", "out of sync", "netflix", "dubbing", "dub", "dubbed",
             "video*", "stream*", "youtube", "twitch", "laptop", "phone", "tv", "spotify", "lecture*", "class",
             "classes", "course*", "webinar*", "meeting*", "interview*", "snl", "saturday night live",
             "talk show*", "news", "episode*", "learn to sing", "my voice", "i sing", "lessons"],
     "answers": ["Most singers really do sing live, but big pop shows with heavy dancing usually run backing tracks "
                 "under the live voice: pre-recorded harmonies, effects and sometimes the hardest lead lines, so "
                 "the sound stays full while the singer moves. Full lip-syncing is rarer and fans usually spot it, "
                 "light pitch correction is common, and rock, country and acoustic acts mostly play and sing it "
                 "all live."],
     "ask": ""},
    {"id": "ent.concert_facts.meet_greet",
     "any": ["meet and greet*", "meet & greet*"],
     "also": [_SHOW + ["vip", "idol*", "favorite artist", "celebrity", "celebrities", "star", "fan", "fans"],
              ["what happens", "what is", "what are", "what do", "expect", "like", "how long", "how does",
               "say", "bring", "wear", "nervous", "photo*", "picture*", "autograph*", "worth"]],
     "not": ["work", "business", "networking", "client*", "first date", "online", "dating", "puppy", "dog*"],
     "answers": ["A meet and greet is usually quick: you line up with the other VIP ticket holders before the "
                 "show, then get a minute or two with the artist for a hello, a photo taken by their photographer "
                 "and sometimes an autograph. Have one thing ready to say and one item to sign, keep your phone "
                 "away unless staff allow it, and expect the photo by email a few days later."],
     "ask": ""},
    {"id": "ent.concert_facts.meet_the_band",
     "any": ["get backstage", "go backstage", "getting backstage", "backstage pass*", "meet the band",
             "meet the artist", "meet the singer", "meet my favorite", "meet my idol", "meet them", "meet him",
             "meet her", "meet the members", "meet a celebrity", "get an autograph", "get their autograph",
             "get his autograph", "get her autograph"],
     "also": [_SHOW + ["idol*", "favorite artist", "vip", "fan", "fans", "celebrity"]],
     "not": ["new people", "make friends", "friends", "date", "dating", "my band", "our band", "job", "interview",
             "work", "parents", "family", "boyfriend*", "girlfriend*"],
     "answers": ["The surest way is a VIP meet-and-greet package, sold on the artist's official site or "
                 "Ticketmaster at presale and gone fast, so join the fan club or mailing list for early access. "
                 "Radio stations and fan clubs also run contests for passes, and at smaller club shows bands often "
                 "hang out at the merch table after their set, which is the easiest place to say hello."],
     "ask": ""},
    {"id": "ent.concert_facts.sound",
     "any": ["sound engineer*", "sound guy*", "sound tech*", "audio engineer*", "mixing desk*", "mixing board*",
             "mixing console*", "soundboard*", "sound board*", "front of house", "control the sound",
             "controls the sound", "controlling the sound", "mix the sound", "mixes the sound", "sound system*",
             "speaker system*", "speakers they use", "sound so good", "pa system*", "line array*"],
     "also": [_SHOW + ["venue*"]],
     "not": ["home", "car", "my speakers", "buy", "bluetooth", "headphone*", "earbud*", "church", "school",
             "wedding*", "dj", "party", "karaoke", "sound check", "soundcheck", "my band", "our band", "tv",
             "laptop", "phone"],
     "answers": ["Big concerts use line-array sound systems: tall, curved columns of speakers hung on each side of "
                 "the stage that throw clear, even sound to the back of the room, with stacks of subwoofers for the "
                 "bass. A front-of-house engineer mixes it all from a desk out in the crowd, a monitor engineer "
                 "mixes what the band hears, and venues often cap the volume around 100 to 105 decibels."],
     "ask": ""},
    {"id": "ent.concert_facts.arena_stadium",
     "any": ["arena", "arenas", "stadium", "stadiums", "amphitheater*", "amphitheatre*"],
     "also": [["difference", "different", "vs", "versus", "compared", "compare", "better", "or a", "or an",
               "bigger"]],
     "not": ["video game*", "game", "gaming", "fortnite", "minecraft", "pokemon", "gladiator*", "roman*",
             "colosseum", "seat*", "seats", "ticket*", "parking", "rink*"],
     "answers": ["An arena is an indoor, roofed venue for about 10,000 to 20,000 people, built for basketball, "
                 "hockey and concerts, like Madison Square Garden or the O2. A stadium is a much bigger, usually "
                 "open-air ground for football, soccer or baseball, holding 40,000 to 100,000, like Wembley; "
                 "stadium concerts are huge spectacles, while arenas sound better and feel closer to the stage."],
     "ask": ""},
    {"id": "ent.concert_facts.stage_design",
     "any": ["stage design*", "design the stage", "design their stage*", "design a stage", "stage set*",
             "stage production*", "production design*", "set design*", "stage cost*", "stages cost",
             "cost to put on a tour", "cost of a tour", "tour cost*", "production cost*", "set pieces"],
     "also": [_SHOW],
     "not": ["theater*", "theatre*", "play", "plays", "musical*", "broadway", "school", "film*", "movie*", "game*",
             "wedding*", "home", "room", "my band", "our band"],
     "answers": ["Stage design for a big tour starts a year or more ahead: the artist works with a show designer, "
                 "such as Es Devlin, on a concept for screens, lifts, runways and lighting, then engineers build it "
                 "to be packed into trucks and rebuilt every night. A stadium production can fill 50 to 100 trucks "
                 "and cost tens of millions of dollars, which is why tours often carry two or three identical "
                 "steel sets."],
     "ask": ""},
    {"id": "ent.concert_facts.opening_acts",
     "any": ["opening act*", "opener*", "support act*", "supporting act*", "opening band*"],
     "also": [_ACTS + ["tour", "tours", "show", "shows"],
              ["choose*", "chosen", "pick*", "select*", "decide*", "how do", "how does", "how did", "get to open",
               "become", "who picks", "paid", "pay", "money", "why"]],
     "not": ["bottle*", "can opener*", "jar*", "eye opener*", "wine", "beer", "garage door*", "letter opener*",
             "conversation*", "chess", "poker", "debate*", "speech", "speeches", "season opener*", "home opener*",
             "baseball", "football", "basketball", "hockey", "soccer", "cricket", "my band", "our band",
             "comedy", "comedian*"],
     "answers": ["The headliner and their management usually pick the opening acts, choosing artists who suit the "
                 "crowd: friends, rising acts on the same label or management, or bands their booking agent also "
                 "represents, and promoters sometimes add a local act. Openers often play for a small flat fee, "
                 "and on some big tours they even pay to join (a 'buy-on'), because playing to the headliner's "
                 "fans is great exposure."],
     "ask": ""},
    {"id": "ent.concert_facts.residency",
     "any": ["residency", "residencies", "vegas residenc*", "concert residenc*", "music residenc*"],
     "also": [_ACTS + ["music*", "vegas", "las vegas", "show", "shows", "perform*", "adele", "celine*", "sphere"],
              ["what is", "what are", "what does", "what s", "mean", "meaning", "how does", "how do", "why do",
               "why are", "explain*"]],
     "not": ["medical", "doctor*", "hospital*", "nurse*", "surgery", "surgeon*", "visa", "permanent residency",
             "tax", "citizenship", "green card", "dental", "pharmacy", "art residency", "writing residency",
             "writer*", "painter*", "painting", "art", "studio*", "artist residenc*", "artists residenc*"],
     "answers": ["A residency is a run of shows at one venue instead of a tour: the artist plays the same theater, "
                 "usually in Las Vegas, a few nights a week for months or years, as Celine Dion and Adele did at "
                 "Caesars Palace and U2 did at the Sphere. There's no travel for the artist, the stage can be "
                 "bigger and more elaborate, and the fans come to them."],
     "ask": ""},
    {"id": "ent.concert_facts.which_songs",
     "any": ["what songs", "which songs", "songs will they play", "songs they play", "songs they will play",
             "songs will be played", "know the songs", "learn the songs", "learn the lyrics", "know the lyrics",
             "songs to listen to before", "prepare for the concert", "get ready for the concert",
             "prepare for a concert", "set list for", "setlist for", "songs will they sing", "songs will she sing",
             "songs will he sing", "songs will she play", "songs will he play"],
     "also": [["concert*", "gig", "gigs", "show", "shows", "tour", "tours", "festival*", "band", "bands",
               "headliner*"]],
     "not": ["write", "writing", "karaoke", "wedding", "first dance", "party", "workout", "sleep", "study",
             "funeral", "audition*", "learn guitar", "learn to sing", "learn to play", "piano", "guitar",
             "woodstock", "live aid", "super bowl", "halftime", "history", "ever", "famous", "my band", "our band",
             "school", "choir", "recital*", "musical*", "broadway", "kids", "baby", "toddler*", "hamilton", "wicked",
             "soundtrack*", "movie*", "film*", "tv", "episode*", "season*"],
     "answers": ["Look up the tour's recent shows on setlist.fm: most artists play nearly the same set every night, "
                 "give or take a song or two, so it shows what to expect and even the order (skip it if you love "
                 "surprises). Making a playlist of that setlist and learning the big choruses is the best way to "
                 "get ready, since singing along with the crowd is half the fun."],
     "ask": ""},
    {"id": "ent.concert_facts.festival_schedule",
     "any": ["which acts", "what acts", "acts to see", "sets to see", "bands to see", "who to see", "which sets",
             "which stages", "plan my day", "plan our day", "plan my schedule", "make a schedule", "schedule",
             "clash*", "see everyone", "see everything", "see all the"],
     "also": [["festival*", "lineup*", "line up"]],
     "not": ["film festival*", "food festival*", "work", "school", "flight*", "train*"],
     "answers": ["Download the festival app as soon as set times come out and star the acts you can't miss, then "
                 "fill the gaps with a few new names. Clashes are inevitable, so pick one act per slot and catch "
                 "the other's last songs if the stages are close, leave 15 to 20 minutes to walk between stages, "
                 "and plan food and toilet breaks during sets you care less about."],
     "ask": ""},
    {"id": "ent.concert_facts.getting_home",
     "any": ["get home", "getting home", "get back home", "go home after", "get back after", "get there",
             "getting there", "get to the venue", "get to the concert", "get to the stadium", "get to the arena",
             "where should i park", "where do i park", "where to park", "where can i park", "parking", "uber",
             "lyft", "rideshare", "ride share", "taxi*", "public transport*", "train home", "bus home",
             "last train", "drive there", "driving there"],
     "also": [["concert*", "gig", "gigs", "show", "shows", "festival*", "venue*", "arena*", "stadium*"]],
     "not": ["theme park*", "amusement park*", "water park*", "national park*", "disney*", "universal",
             "six flags", "drive in", "car show*", "dog*", "trip", "flight*", "airport*", "hotel*", "camp*",
             "tv show*", "comedy", "museum*", "zoo", "game", "match", "sick", "drunk"],
     "answers": ["Plan the trip home before you go, since rideshare prices surge and roads jam right after the "
                 "encore: public transport is usually easiest, so check the last train or bus time, or book a "
                 "parking spot ahead in an app like SpotHero or the venue's own lot. If you need a ride, walk a few "
                 "blocks from the venue before you call it, or wait 20 minutes for the crowd to thin out."],
     "ask": ""},
]
