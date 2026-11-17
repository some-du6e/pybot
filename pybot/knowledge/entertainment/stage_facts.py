"""How theater, concerts and shows work, as facts: "Why do actors say break a leg?", "What is an understudy?",
"What does off-Broadway mean?", "How do actors remember their lines?", "Why do bands do encores?", "What's
the highest-grossing tour ever?", "When was Woodstock?". These asks used to reach the theater and concert
topic fallbacks (0.05), whose one tip or history fact answers none of them. Etiquette, length, seats,
tickets and what to bring are the venues tables'; "what is improv", "opening act" and "mosh pit" are the
glossary's."""

_STAGE = ["theater", "theatre", "theaters", "theatres", "play", "plays", "musical", "musicals", "broadway",
          "west end", "stage", "actor", "actors", "actress", "actresses", "cast", "show", "shows", "performance*",
          "drama", "opera", "ballet", "rehearsal*", "audition*", "playwright*", "curtain", "matinee*", "scene",
          "scenes", "script", "lines", "understud*", "stagehand*", "production*"]

# Words that only mean the stage. Entries triggered by an everyday word ("swings", "programme", "house
# right", "upstage me") gate on these: _STAGE's "play", "show" and "lines" fit "swings for a backyard
# play area" or "an exercise programme to show progress".
_THEATER = ["theater", "theatre", "theaters", "theatres", "musical", "musicals", "broadway", "west end", "opera",
            "ballet", "playhouse*", "matinee*", "actor", "actors", "actress", "actresses", "playwright*",
            "stagehand*", "understud*", "audition*", "rehearsal*", "curtain call*", "on stage"]

_LIVE_MUSIC =["concert", "concerts", "gig", "gigs", "show", "shows", "tour", "tours", "touring", "band", "bands",
               "singer", "singers", "artist", "artists", "musician*", "festival*", "stadium*", "arena*", "setlist*",
               "set list*", "on stage", "live music"]

# Asks for a fact about the past: "what was the first musical", "who invented the roller coaster".
_PAST = ["what was", "which was", "what is the first", "who invented", "who made", "who created", "who built",
         "invented", "invention", "history", "oldest", "ever", "when was", "when did", "began", "origin*",
         "how did", "start", "started"]

_NOT_MY_FIRST = ["my first", "your first", "our first", "a first", "good first", "best first", "for beginners",
                 "first time", "should i see", "should i watch", "recommend*"]

ENTRIES = [
    # ---- theater ----
    {"id": "ent.stage_facts.break_a_leg",
     "any": ["break a leg", "say macbeth", "saying macbeth", "the scottish play", "ghost light*",
             "theater superstition*", "theatre superstition*", "stage superstition*", "actors superstitious",
             "superstitious actors", "actor superstition*", "superstitions in theater", "superstitions in theatre"],
     "not": ["broke my leg", "broken leg", "leg injury", "in a cast", "cast on my"],
     "answers": ["'Break a leg' is how theater people say good luck, because wishing 'good luck' outright is thought "
                 "to jinx a show; one theory traces it to bowing low at the curtain call. Other stage superstitions: "
                 "never say 'Macbeth' inside a theater (call it 'the Scottish play'), and leave a ghost light "
                 "burning on the empty stage overnight."],
     "ask": ""},
    {"id": "ent.stage_facts.understudy",
     "any": ["understudy", "understudies", "standby", "standbys", "swing", "swings"],
     "also": [_THEATER + ["stage", "performance*", "production*"], ["what is", "what are", "what does", "what do", "who is", "who are", "mean", "meaning",
                       "difference", "how does", "how do", "when do", "why do"]],
     "not": ["golf", "swing dance*", "swing set*", "mood swing*", "swing music", "swing era", "jazz", "swing state*",
             "swinging", "tennis", "baseball", "batting", "flight*", "airport*", "standby mode", "tv standby"],
     "weight": 0.05,
     "answers": ["An understudy learns a lead role and goes on when that actor is sick or away, usually playing a "
                 "smaller part on other nights. A swing covers several ensemble parts, and a standby covers a lead "
                 "without being in the show otherwise. A slip in the program or a lobby sign tells you who's on."],
     "ask": ""},
    {"id": "ent.stage_facts.off_broadway",
     "any": ["off broadway", "off off broadway", "on broadway mean", "broadway mean", "counts as broadway",
             "what is broadway", "what makes a theater broadway", "broadway theater mean"],
     "also": [["what is", "what does", "what are", "mean", "means", "meaning", "difference", "different", "count",
               "counts", "vs", "versus", "how is", "compared"]],
     "not": ["tickets tonight", "playing tonight", "near me"],
     "weight": 0.1,
     "answers": ["Broadway means one of the 41 professional theaters with 500 or more seats in Manhattan's Theater "
                 "District, around Times Square. Off-Broadway houses have 100 to 499 seats and Off-Off-Broadway "
                 "ones fewer than 100. Off-Broadway tickets cost less, and hits like Hamilton, Rent and Little Shop "
                 "of Horrors started there."],
     "ask": ""},
    {"id": "ent.stage_facts.broadway_size",
     "any": ["how many theaters", "how many theatres", "how many broadway", "number of broadway",
             "number of theaters", "number of theatres", "how big is broadway", "biggest broadway theater*",
             "largest broadway theater*", "how many seats", "how many people fit"],
     "also": [["broadway", "west end"]],
     "not": ["near me", "tonight", "tickets left"],
     "weight": 0.1,
     "answers": ["Broadway has 41 theaters, each with 500 or more seats, almost all in the Theater District around "
                 "Times Square; the largest, the Gershwin, seats about 1,900 and is home to Wicked. London's West "
                 "End has about 40 major theaters too."],
     "ask": ""},
    {"id": "ent.stage_facts.rehearsal",
     "any": ["rehearse", "rehearses", "rehearsal*", "rehearsing", "practice for a play", "prepare for a play",
             "prepare for a role", "prepare for their role*", "put on a play", "put on a show", "put together a show"],
     "also": [_STAGE, ["how long", "how many weeks", "how much time", "how do", "how does", "how much rehearsal",
                       "how often", "what happens"]],
     "not": ["wedding*", "dinner", "band practice", "my band", "piano", "recital*", "speech*", "presentation*",
             "interview*", "dance recital*"],
     "weight": 0.1,  # over the venues arrival cell ("before opening night")
     "answers": ["A professional play usually rehearses for three to four weeks and a Broadway musical for about "
                 "four to six, followed by technical rehearsals with lights and sets and then preview performances "
                 "before opening night. Community theater usually rehearses a few evenings a week for six to eight "
                 "weeks."],
     "ask": ""},
    {"id": "ent.stage_facts.actor_pay",
     "any": ["get paid", "paid", "earn", "earns", "make a year", "make a week", "make per", "how much do",
             "how much does", "salary", "salaries", "wage*", "make money", "make good money", "good money",
             "make a living", "earn a living", "well paid", "paid well", "pay well", "make much", "income"],
     "also": [["actor", "actors", "actress", "actresses", "cast", "performer*", "understud*", "ensemble"],
              ["broadway", "theater", "theatre", "west end", "stage", "musical", "musicals", "play", "plays"]],
     "not": ["movie", "movies", "film", "films", "hollywood", "tv", "television", "netflix", "voice actor*",
             "community theater", "community theatre", "amateur*", "volunteer*"],
     "weight": 0.05,
     "answers": ["Broadway actors earn a union minimum of about $2,500 a week, and stars of hit shows can make "
                 "$10,000 to $100,000 or more a week. Off-Broadway and regional theater pay far less, often $600 "
                 "to $1,200 a week, so most stage actors take other jobs between shows."],
     "ask": ""},
    {"id": "ent.stage_facts.first_musical",
     "any": ["first musical", "first musicals", "first broadway musical", "first broadway show", "oldest musical",
             "history of musicals", "history of musical theater", "history of musical theatre",
             "history of broadway", "musicals start", "musicals begin", "musicals began", "invented musicals",
             "invented the musical", "broadway start", "broadway begin", "broadway began", "origin of musicals"],
     "also": [_PAST],
     "not": _NOT_MY_FIRST,
     "weight": 0.1,
     "answers": ["The Black Crook (1866) is usually called the first Broadway musical, a five-and-a-half-hour mix of "
                 "melodrama, songs and ballet. The modern musical, where the songs tell the story, took shape with "
                 "Show Boat in 1927 and Oklahoma! in 1943, and the 1940s to 60s became Broadway's golden age."],
     "ask": ""},
    {"id": "ent.stage_facts.oldest_theater",
     "any": ["oldest theater*", "oldest theatre*", "first theater*", "first theatre*", "oldest playhouse*",
             "oldest opera house*", "first ever theater", "first ever theatre", "where did theater begin",
             "where did theatre begin", "theater originate", "theatre originate", "origin of theater",
             "origin of theatre", "invented theater", "invented theatre", "history of theater", "history of theatre"],
     "also": [_PAST],
     "not": _NOT_MY_FIRST + ["movie theater*", "movie theatre*", "cinema*", "home theater*", "broadway"],
     "weight": 0.1,
     "answers": ["Theater began in ancient Greece, and the Theatre of Dionysus in Athens, from the 500s BC, is the "
                 "oldest known; its stone seats still stand below the Acropolis. The oldest indoor theater still in "
                 "use is the Teatro Olimpico in Vicenza, Italy, from 1585."],
     "ask": ""},
    {"id": "ent.stage_facts.stage_directions",
     "any": ["stage left", "stage right", "upstage", "downstage", "house left", "house right", "stage directions"],
     # "Is it a good time to buy a house right now?" and "my friend keeps trying to upstage me" name no stage.
     "also": [_THEATER + ["stage left", "stage right", "downstage", "stage directions", "audience", "auditorium",
                          "seat", "seats", "seating", "concert", "concerts", "script", "performer*"]],
     "not": ["bride", "wedding*", "coworker*", "co worker*", "boss", "sibling*", "sister", "brother"],
     "weight": 0.1,
     "answers": ["Stage left and stage right are the actor's left and right while facing the audience, so stage left "
                 "is on your right from your seat. Downstage is the front, nearest the audience, and upstage the "
                 "back, from the days when stages sloped up away from the crowd. House left and right are from "
                 "the audience's view."],
     "ask": ""},
    {"id": "ent.stage_facts.matinee",
     "any": ["matinee", "matinees", "matinée", "matinées"],
     "also": [["what is", "what are", "what does", "mean", "meaning", "when is", "when are", "what time", "how is",
               "difference", "why"]],
     "weight": 0.1,
     "answers": ["A matinee is an afternoon performance, from the French word for morning. On Broadway they're "
                 "usually at 2 p.m. on Wednesdays and Saturdays and 3 p.m. on Sundays, and matinee seats are often a "
                 "little cheaper and popular with families."],
     "ask": ""},
    {"id": "ent.stage_facts.west_end",
     "any": ["called the west end", "west end mean", "what is the west end", "where is the west end",
             "why is it called west end", "london s theater district", "london theater district",
             "london theatre district", "london s theatre district", "theatreland"],
     "weight": 0.1,
     "answers": ["The West End is London's theater district, around Shaftesbury Avenue, Covent Garden, Leicester "
                 "Square and the Strand, named simply for lying west of the old City of London. It has about 40 major "
                 "theaters, and The Mousetrap there is the world's longest-running play, open since 1952."],
     "ask": ""},
    {"id": "ent.stage_facts.set_changes",
     # "change the set", not "change the set*": that is "change the settings so my phone shows...".
     "any": ["change the set", "change the sets", "change sets", "set change*", "scene change*", "move the set",
             "move the sets", "sets move", "sets so quickly", "sets so fast", "scenery", "stage crew*", "stagehand*",
             "backstage crew*", "special effects", "how do they fly", "flying effects"],
     "also": [_STAGE],
     # Scenery on a drive or a hike, and effects at theme parks, are not stagecraft.
     "not": ["movie*", "film*", "cgi", "video game*", "camera*", "tv", "television", "series", "netflix", "road trip*",
             "drive", "driving", "car", "hike", "hiking", "view", "views", "nature", "national park*", "theme park*",
             "ride", "rides", "magic", "magician*", "fireworks", "game", "games"],
     "answers": ["Set changes are planned like choreography: stagehands dressed in black move pieces on cue during "
                 "blackouts, scenery flies up above the stage on ropes and counterweights, and big shows add "
                 "turntables, rolling platforms on tracks and lifts run by computer. The stage manager calls every "
                 "cue over a headset."],
     "ask": ""},
    {"id": "ent.stage_facts.playbill",
     "any": ["playbill*", "theater program*", "theatre program*", "theatre programme*", "show program*",
             "programme", "programmes"],
     # A bare "programme" is any plan ("an exercise programme to show progress"), so the theater words
     # are the strict ones; "playbill" names the theater itself ("What is a Playbill?").
     "also": [_THEATER + ["playbill*", "the show", "a show", "stage show*"],
              ["what is", "what are", "what does", "mean", "free", "cost", "buy", "get", "keep", "do i"]],
     "not": ["school program*", "training program*", "tv program*", "computer program*", "software", "degree*"],
     "answers": ["Playbill is the free program handed out at Broadway shows, with the cast list, the creative team, "
                 "the scenes and songs and the actors' bios, and the name is now used for theater programs in "
                 "general. A loose slip inside lists any understudies on that night. In London's West End, "
                 "programmes usually cost a few pounds."],
     "ask": ""},
    {"id": "ent.stage_facts.learning_lines",
     "any": ["remember their lines", "remember all their lines", "remember lines", "remember all the lines",
             "remember the lines", "memorize lines", "memorise lines", "memorize their lines", "memorise their lines",
             "memorize all", "memorise all", "learn their lines", "learn lines", "learn all the lines",
             "learn the lines", "learning lines", "memorizing lines", "memorising lines", "memorize a script",
             "memorise a script", "forget their lines", "forget a line", "forgets a line", "forget lines"],
     "weight": 0.1,
     "answers": ["Actors learn lines by repetition and by understanding why their character says each one: they run "
                 "scenes with a partner or a recording, and rehearse them with the movement, which ties the words to "
                 "actions. If someone blanks during a show, castmates cover with an improvised line, and some "
                 "theaters keep a prompter offstage."],
     "ask": ""},
    # ---- concerts and tours ----
    {"id": "ent.stage_facts.encore",
     "any": ["encore", "encores", "leave and come back", "leave the stage and come back", "come back out",
             "come back on stage"],
     "also": [_LIVE_MUSIC + ["play", "playing", "perform*"]],
     # "Can I leave and come back?" at a festival or park asks about re-entry (venues "reentry").
     "not": ["buick", "car", "cars", "suv", "channel", "encore presentation", "can i leave", "can we leave",
             "allowed to leave", "re entry", "reentry", "re enter", "hand stamp*", "wristband*"],
     "weight": 0.1,
     "answers": ["An encore is the extra song or two after the show seems to end: the band walks off, the crowd "
                 "cheers for more, and they come back. Today it's almost always planned and on the setlist, so the "
                 "headliner often saves its biggest hit for it. The word is French for 'again'."],
     "ask": ""},
    {"id": "ent.stage_facts.general_admission",
     "any": ["general admission", "ga ticket*", "ga floor", "ga pit", "ga standing", "standing ticket*",
             "floor ticket*", "floor seats", "pit ticket*"],
     "also": [["what is", "what are", "what does", "mean", "means", "meaning", "how does", "how do", "difference",
               "worth", "vs", "versus", "better", "or seated", "or seats", "or a seat"],
              ["concert", "concerts", "gig", "gigs", "show", "shows", "festival*", "tour", "band", "arena*",
               "stadium*", "ticket", "tickets", "floor", "pit", "standing"]],
     "not": ["museum*", "zoo*", "aquarium*", "theme park*", "amusement park*", "college", "university", "school",
             "hospital"],
     "weight": 0.2,  # over the live module's tickets reply (0.85)
     "answers": ["General admission means no assigned seat or spot: usually a standing floor in front of the stage, "
                 "where whoever gets there first stands closest. It's the best way to get near the band if you "
                 "line up before doors open, while a reserved seat lets you arrive late and sit down."],
     "ask": ""},
    {"id": "ent.stage_facts.soundcheck",
     "any": ["soundcheck", "soundchecks", "sound check", "sound checks"],
     "weight": 0.1,
     "answers": ["A soundcheck is the rehearsal before doors open: the band plays a few songs so the sound engineer "
                 "can balance every instrument and voice for the room and set the monitors the musicians hear on "
                 "stage. Some VIP packages let fans watch it."],
     "ask": ""},
    {"id": "ent.stage_facts.artist_pay",
     "any": ["artists make", "artist make", "bands make", "band make", "singers make", "singer make",
             "musicians make", "artists earn", "artist earn", "bands earn", "musicians earn", "singers earn",
             "get paid for a concert", "get paid for concerts", "paid per show", "paid per concert", "make per show",
             "make per concert", "earn per show", "earn per concert", "make from a concert", "make from concerts",
             "make from touring", "make from a tour", "earn from touring", "earn from concerts", "make on tour",
             "make touring", "earn on tour", "money from concerts", "money from touring", "money on tour",
             "money from a tour", "how much do bands", "how much do artists", "how much do musicians",
             "how much do singers", "how much does a band", "how much does an artist", "how much does a singer"],
     "also": [["concert", "concerts", "tour", "tours", "touring", "show", "shows", "gig", "gigs", "festival*",
               "stadium*", "arena*", "music", "musician*", "band", "bands", "singer*", "album*", "live"]],
     "not": ["streaming", "spotify", "royalt*", "per stream", "tickets left", "tour dates"],
     "weight": 0.2,  # over the live module's tour-dates reply (0.85), which "on tour" sets off
     "answers": ["After the venue and promoter cover costs, the artist usually takes a guaranteed fee or a large share "
                 "of the ticket money, plus nearly all the merchandise sales. A small club band may earn a few hundred "
                 "dollars a night, while stadium acts gross millions per show; Taylor Swift's Eras Tour brought in "
                 "over $2 billion."],
     "ask": ""},
    {"id": "ent.stage_facts.biggest_tours",
     "any": ["highest grossing tour", "highest grossing tours", "highest grossing concert tour",
             "highest grossing concert tours", "biggest tour", "biggest tours", "most successful tour",
             "most successful tours", "best selling tour", "highest earning tour", "top grossing tour",
             "top grossing tours", "most profitable tour", "most money from a tour", "record for a tour",
             "biggest concert tour", "biggest concert tours", "highest grossing concert", "biggest grossing tour"],
     "not": ["bus tour*", "walking tour*", "city tour*", "house tour*", "tour guide*", "tour de france", "golf"],
     "weight": 0.2,
     "answers": ["Taylor Swift's Eras Tour (2023 to 2024) is the highest-grossing tour ever, at over $2 billion from "
                 "149 shows, and Coldplay's Music of the Spheres tour is next at more than $1 billion. Elton John's "
                 "Farewell Yellow Brick Road tour held the record before them, at about $939 million."],
     "ask": ""},
    {"id": "ent.stage_facts.tour_prep",
     "any": ["prepare for a tour", "prepare for tour", "preparing for a tour", "prepare for their tour",
             "prepare for a world tour", "get ready for a tour", "get ready for tour", "before going on tour",
             "tour rehearsal*", "rehearse for a tour", "prepare for touring"],
     "also": [["artist", "artists", "singer", "singers", "band", "bands", "musician*", "performer*", "concert*",
               "rapper*", "pop star*", "music"]],
     "not": ["walking tour*", "city tour*", "house tour*", "tour guide*", "college tour*", "campus tour*"],
     "weight": 0.1,
     "answers": ["A big tour takes months to prepare: the artist builds a setlist and rehearses it with the band for "
                 "weeks, then holds full production rehearsals in an empty arena with the lights, video and stage. "
                 "Many singers train with vocal coaches and fitness trainers for stamina, and a crew of dozens to "
                 "hundreds packs the stage into trucks for each city."],
     "ask": ""},
    {"id": "ent.stage_facts.woodstock",
     "any": ["woodstock"],
     "not": ["woodstock ga", "woodstock georgia", "woodstock illinois", "woodstock ontario", "woodstock vermont",
             "snoopy"],
     "weight": 0.1,
     "answers": ["Woodstock took place on August 15 to 18, 1969, on Max Yasgur's dairy farm in Bethel, New York, and "
                 "drew more than 400,000 people. Jimi Hendrix, Janis Joplin, The Who, Santana and Creedence "
                 "Clearwater Revival played, and it became the symbol of the 1960s counterculture."],
     "ask": ""},
    # ---- parks, board games, TV ----
    {"id": "ent.stage_facts.disney_size",
     "any": ["how big is disney world", "how big is walt disney world", "how big is disneyland",
             "how large is disney world", "size of disney world", "size of disneyland", "how many acres",
             "how many parks", "how many theme parks"],
     "also": [["disney", "disney world", "disneyland", "walt disney world"]],
     "weight": 0.1,
     "answers": ["Walt Disney World near Orlando covers about 25,000 acres, roughly the size of San Francisco, with "
                 "four theme parks (Magic Kingdom, EPCOT, Hollywood Studios and Animal Kingdom), two water parks "
                 "and more than 25 hotels. Disneyland in California is far smaller, about 500 acres, and its two "
                 "parks sit across a plaza from each other."],
     "ask": ""},
    {"id": "ent.stage_facts.first_coaster",
     "any": ["invented the roller coaster", "invented roller coasters", "invented the rollercoaster",
             "first roller coaster", "first rollercoaster", "history of roller coasters", "roller coasters invented",
             "roller coaster invented", "who invented roller coaster*", "oldest roller coaster*",
             "first ever roller coaster"],
     "not": ["my first", "your first", "first time"],
     "weight": 0.2,  # over the venues history cell (0.68), which answers with the oldest park
     "answers": ["Roller coasters grew out of Russian ice slides of the 1600s, tall wooden ramps covered in ice that "
                 "riders sledded down. LaMarcus Thompson opened America's first, the Switchback Railway at Coney "
                 "Island, in 1884, and is often called the father of the roller coaster. The oldest still running is "
                 "Leap-the-Dips in Pennsylvania, from 1902."],
     "ask": ""},
    {"id": "ent.stage_facts.oldest_board_game",
     "any": ["oldest board game*", "first board game*", "history of board games", "board games invented",
             "first ever board game*", "ancient board game*", "board games start", "board games began",
             "board games come from", "invented board games"],
     "also": [_PAST + ["ancient"]],
     "not": _NOT_MY_FIRST + ["buy", "buying", "collection"],
     "weight": 0.1,
     "answers": ["Senet, played in ancient Egypt from about 3100 BC, and the Royal Game of Ur from Mesopotamia, about "
                 "4,500 years old, are the oldest known board games. Backgammon's ancestors go back about 5,000 years "
                 "and Go was played in China over 2,500 years ago, and both are still played today."],
     "ask": ""},
    {"id": "ent.stage_facts.tv_invented",
     "any": ["tv invented", "television invented", "invented the tv", "invented the television", "invented tv",
             "invented television", "first tv", "first television", "history of television", "history of tv",
             "tv come out", "television come out", "tvs come out", "first tvs"],
     "also": [_PAST],
     "not": ["my first", "first tv show*", "first television show*", "stand", "mount", "buy", "buying"],
     "weight": 0.1,
     "answers": ["John Logie Baird showed the first working television in London in 1926, and Philo Farnsworth "
                 "demonstrated the first all-electronic TV in 1927, the design that won out. Regular broadcasts "
                 "began in the 1930s, color TV spread in the 1960s, and flat screens replaced tube sets in the "
                 "2000s."],
     "ask": ""},
]
