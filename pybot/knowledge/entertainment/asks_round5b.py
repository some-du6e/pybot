"""Round-5 Entertainment asks, second batch (task #848): more aspects of the dev topics that fell back or
got another topic's answer on main. Parks (multi-day tickets, Christmas decorations, baby care centers,
water shoes, indoor water parks), board games (card sleeves, expansions, protecting an idea, manufacturing
cost, tournament scoring), concerts (ticket fees, transferring tickets, loud bass, seeing the most sets at
a festival), festivals (Burning Man, when to book a hotel), movies (rom-com vs romance, why horror is
popular, why critics and audiences disagree, quiet times at the cinema, recliners, matte paintings),
music (shoegaze, guitar or piano first), social media (who viewed my profile, deleted photos, saves, a
fake birthday, posting after a breakup, birthday wishes online), TV (bingeing vs weekly, prestige TV, a
slow first season), theater (bathroom breaks, why it's called Broadway, a director's concept, shy actors,
choosing a play to stage) and games (esports games, FPS vs third-person, sandbox and open-world games,
silent protagonists, who writes game stories). Each needs its own ask words, so a topic word alone never
fires."""

_BOARD = ["board game*", "boardgame*", "tabletop game*", "card game*", "catan", "monopoly", "scrabble",
          "ticket to ride", "carcassonne", "pandemic", "wingspan", "board gaming", "tabletop"]

_PARK = ["disney*", "disneyland", "magic kingdom", "epcot", "universal", "universal studios", "six flags",
         "cedar point", "busch gardens", "seaworld", "legoland", "dollywood", "knott's", "hersheypark",
         "theme park*", "amusement park*", "park", "parks"]

_WATER = ["water park*", "waterpark*", "water slide*", "waterslide*", "lazy river", "wave pool*", "splash pad*"]

ENTRIES = [
    # --- Amusement parks ---
    {"id": "ent.r5b.multiday_tickets",
     "any": ["multi day", "multiday", "2 day", "3 day", "4 day", "5 day", "two day", "three day", "four day",
             "five day", "single day", "one day ticket*", "per day", "several days"],
     "also": [["ticket*", "pass", "passes"],
              ["disney*", "universal", "theme park*", "amusement park*", "six flags", "seaworld",
               "busch gardens", "legoland", "park"]],
     "not": ["festival*", "coachella", "concert*", "conference", "season pass*", "annual pass*"],
     "answers": ["Usually yes: at Disney World, Universal Orlando and most big resorts, the price per day drops "
                 "with every day you add, so a four- or five-day ticket costs much less per day than buying single "
                 "days. Park hopper or park-to-park options cost extra, so add them only if you'll really switch "
                 "parks, and buy ahead from the park's own site or an authorized seller like Undercover Tourist."],
     "ask": ""},
    {"id": "ent.r5b.christmas_decorations",
     "any": ["christmas decorations", "holiday decorations", "decorate for christmas", "decorated for christmas",
             "christmas decor", "holiday decor", "decorations go up", "decorations up", "put up christmas",
             "put up its christmas", "put up their christmas", "christmas season start*", "holiday season start*",
             "christmas events start", "holidays start", "start decorating", "decorating for christmas",
             "decorating for the holidays", "decorate for the holidays"],
     "also": [_PARK],
     "not": ["home", "house", "my tree", "office", "classroom"],
     "answers": ["Disney World switches over right after Halloween: the Christmas decorations go up around November "
                 "1, and Mickey's Very Merry Christmas Party nights start in early November and run through "
                 "December. Disneyland, Universal and most other parks follow in mid-November, and the season runs "
                 "into early January."],
     "ask": ""},
    {"id": "ent.r5b.baby_care_center",
     "any": ["baby care", "baby care center*", "nursing room*", "nursing area*", "changing table*",
             "change a diaper", "change diapers", "change her diaper", "change his diaper", "breastfeed*",
             "nurse my baby", "pumping", "pump breast milk"],
     "also": [_PARK + _WATER, ["where", "somewhere", "place", "is there", "are there", "can i", "how", "find",
                               "any"]],
     "not": ["airport", "plane", "flight", "mall", "restaurant", "work", "office"],
     "answers": ["Every Disney park has a Baby Care Center, marked on the park map and in the app: Magic Kingdom's "
                 "is beside the Crystal Palace at the end of Main Street, U.S.A. Each has changing tables, quiet "
                 "nursing rooms, a kitchen with a microwave and a small shop for diapers and formula, and most other "
                 "big parks have a similar family or first-aid center near the entrance."],
     "ask": ""},
    {"id": "ent.r5b.water_shoes",
     "any": ["water shoes", "water shoe", "aqua shoes", "flip flops", "sandals", "barefoot", "what shoes",
             "which shoes", "wear shoes", "need shoes", "crocs"],
     "also": [_WATER, ["wear", "bring", "need", "should", "worth", "good idea", "allowed", "okay", "can"]],
     "weight": 0.15,
     "answers": ["Yes, water shoes are a good idea: the pavement between rides gets painfully hot, wet floors are "
                 "slippery, and you can keep them on in the wave pool and lazy river. Many slides ask you to take "
                 "them off or carry them, so pick a pair that slips off quickly, and leave flip-flops for walking "
                 "only, since they come off on rides."],
     "ask": ""},
    {"id": "ent.r5b.indoor_water_parks",
     "any": ["indoor water park*", "indoor waterpark*", "great wolf lodge", "kalahari", "indoor water slide*",
             "indoor pool park*"],
     "also": [["worth", "winter", "good", "fun", "like", "should we", "cold", "best", "recommend*", "how warm",
               "what is"]],
     "answers": ["Yes, they're a great winter escape: indoor parks like Great Wolf Lodge, Kalahari and the DreamWorks "
                 "Water Park at New Jersey's American Dream stay around 84°F all year, with slides, wave pools and "
                 "lazy rivers. Most sell entry with a hotel stay, so go midweek for lower prices, since weekends "
                 "and school holidays get packed."],
     "ask": ""},

    # --- Board games ---
    {"id": "ent.r5b.card_sleeves",
     "any": ["sleeve", "sleeves", "card protector*", "protect my cards", "protect the cards", "protect cards",
             "cards from wearing", "cards wearing out", "cards bending", "worn cards", "card wear",
             "cards getting worn", "cards from getting"],
     "also": [_BOARD + ["deck", "decks", "cards"]],
     "not": ["pokemon", "magic the gathering", "trading card*", "sports card*", "baseball card*", "grading",
             "shirt*", "dress*", "jacket*", "sweater*", "tattoo*", "record*", "vinyl"],
     "answers": ["Sleeve them: clear card sleeves from brands like Mayday, Dragon Shield or Ultra Pro cost a few "
                 "dollars per hundred and stop scuffs, bends and spills; check your game's card size on "
                 "BoardGameGeek first. Store decks flat in the box, keep drinks off the table, and shuffle by "
                 "pushing piles together instead of bending the cards."],
     "ask": ""},
    {"id": "ent.r5b.expansions",
     "any": ["expansion", "expansions", "add on", "add ons", "expansion pack*"],
     "also": [_BOARD, ["worth", "should i buy", "should i get", "good idea", "need", "necessary", "buy", "get"]],
     "not": ["video game*", "dlc", "house", "kitchen", "business"],
     "answers": ["Only once you've played the base game a lot and still love it: a good expansion adds variety, more "
                 "players or a fresh twist, like Catan: Seafarers or Ticket to Ride's new maps. Skip them if the "
                 "base game rarely comes out, and check BoardGameGeek reviews first, since some expansions add "
                 "complexity your group may not want."],
     "ask": ""},
    {"id": "ent.r5b.protect_game_idea",
     "any": ["stolen", "steal my", "steal our", "steal ideas", "stealing", "steal it", "steal the idea",
             "copy my idea", "copy my game",
             "protect my idea", "protect my game", "protect the idea", "copyright*", "patent*", "trademark*",
             "nda", "non disclosure"],
     "also": [_BOARD + ["my game", "game idea", "game design"]],
     "not": ["video game*", "app", "song*", "book*"],
     "answers": ["Game mechanics can't be copyrighted, but your rulebook text and artwork are protected "
                 "automatically, and publishers almost never steal ideas, since they see thousands a year and depend "
                 "on designers' goodwill. Most won't sign an NDA, so don't ask; just keep dated copies of your "
                 "drafts and share the game freely with playtesters, since attention matters more than secrecy."],
     "ask": ""},
    {"id": "ent.r5b.manufacturing_cost",
     "any": ["manufacture*", "manufacturing", "produce it", "produce my", "production cost*", "print run",
             "to print", "printing", "make copies", "mass produce"],
     "also": [_BOARD + ["my game", "game i designed", "game i made"],
              ["cost*", "how much", "price", "expensive", "cheap", "budget"]],
     "not": ["video game*", "buy", "retail", "store"],
     "weight": 0.1,
     "answers": ["For a typical box with cards, a board and some wooden pieces, overseas manufacturers like Panda or "
                 "LongPack charge roughly $5 to $15 a copy, with minimum runs of about 1,500 copies, so a first "
                 "print run often costs $10,000 to $30,000 before freight and storage. For a few prototypes, "
                 "print-on-demand sites like The Game Crafter charge about $20 to $60 a copy."],
     "ask": ""},
    {"id": "ent.r5b.tournament_scoring",
     "any": ["scored", "scoring", "points work", "rankings", "ranked", "who wins", "how do you win", "advance",
             "tiebreak*", "tie breaker*", "swiss system", "swiss format"],
     "also": [["tournament*", "championship*", "qualifier*"], _BOARD],
     "not": ["chess"],
     "answers": ["Most board game tournaments play a few qualifying rounds where you earn tournament points for your "
                 "finishing place at each table, with your in-game score as the tiebreaker; the top scorers move "
                 "on to a semifinal and a final table. Two-player games like Scrabble use Swiss pairings, matching "
                 "players with similar records each round."],
     "ask": ""},

    # --- Concerts ---
    {"id": "ent.r5b.avoid_ticket_fees",
     "any": ["avoid fees", "avoid the fees", "avoid ticketmaster fees", "avoid service fees", "avoid ticket fees",
             "skip the fees", "without fees", "no fees", "save on fees", "get around the fees",
             "get around fees", "ticketmaster fees", "service fees", "service fee", "lower fees", "fewer fees",
             "avoid paying fees"],
     "also": [["ticket*", "ticketmaster", "concert*", "show", "shows", "live nation", "axs", "seatgeek", "stubhub",
               "gig*", "festival*"]],
     "not": ["why", "bank", "atm", "airline*", "baggage", "hotel*", "resort fee*"],
     "answers": ["Buy at the venue's box office in person when you can, since it usually skips most online service "
                 "fees, and compare the all-in price on Ticketmaster, AXS, SeatGeek and StubHub, which in the US now "
                 "have to show the full price up front. Put all your tickets in one order, since some fees are "
                 "charged per order, and pick mobile tickets over paid delivery."],
     "ask": ""},
    {"id": "ent.r5b.transfer_ticket",
     "any": ["transfer my ticket*", "transfer a ticket", "transfer tickets", "transfer the ticket*",
             "transfer it to", "transfer them to", "give my ticket*", "send my ticket*", "send a ticket",
             "send the tickets", "pass my ticket*", "give a ticket", "transferable", "transfer my extra",
             "transfer", "ticketmaster ticket*", "concert ticket*"],
     "also": [["concert*", "show", "shows", "ticketmaster", "ticket*", "gig*", "festival*", "axs", "event*"],
              ["how", "can i", "send", "give", "move", "friend*", "someone", "sister", "brother", "family",
               "partner", "allowed"]],
     "not": ["flight*", "plane", "airline*", "train", "bus", "hotel*", "lottery", "money", "bank", "funds",
             "payment", "credit card", "photos", "contacts", "data", "new phone"],
     "weight": 0.1,
     "answers": ["Usually yes: in the Ticketmaster app, open My Events, pick the show, tap Transfer, choose the seats "
                 "and enter your friend's email or phone number; they accept in their own account and the tickets "
                 "move to their phone. AXS and most other sellers work the same way, but some artists block "
                 "transfers or allow them only close to the show, so check the event page."],
     "ask": ""},
    {"id": "ent.r5b.loud_bass",
     "any": ["bass"],
     "also": [["concert*", "gig*", "festival*", "show", "shows", "venue*", "speaker*"],
              ["why", "so loud", "too loud", "loud", "feel it", "chest", "shake*", "rattle*", "vibrat*"]],
     "not": ["guitar", "fishing", "fish", "car", "headphones", "learn", "lessons"],
     "answers": ["Concert systems push the bass hard on purpose: our ears are less sensitive to low notes, so they "
                 "need far more power to sound as loud, and big subwoofer stacks let you feel the kick drum in your "
                 "chest, which is part of the thrill. Standing right by the subs makes it worse, so move toward "
                 "the middle near the sound desk, and wear earplugs, which lower the volume without killing the "
                 "bass."],
     "ask": ""},
    {"id": "ent.r5b.festival_see_most_sets",
     "any": ["see the most", "see as many", "see more bands", "see every band", "see all the bands",
             "without missing", "not miss", "catch the most", "catch as many", "clashes", "clash", "clashing",
             "overlap", "overlapping", "plan my day", "plan our day"],
     "also": [["festival*", "coachella", "glastonbury", "lollapalooza", "bonnaroo", "stages", "set times",
               "lineup"]],
     "not": ["kid*", "child*", "food", "pack*"],
     "answers": ["Plan around the clashes: when set times come out, star your must-sees in the festival app or on a "
                 "site like Clashfinder, pick one act per clash and note which stages sit close together. Catch the "
                 "start of one set and the end of another, since stages can be a 15-minute walk apart, and leave "
                 "gaps for food and rest so you still have energy for the headliner."],
     "ask": ""},

    # --- Festivals ---
    {"id": "ent.r5b.burning_man",
     "any": ["burning man", "black rock city"],
     "also": [["worth", "like", "what is", "should i", "go", "first time", "how", "cost*", "tickets", "about",
               "experience"]],
     "answers": ["If you want a once-in-a-lifetime experience, yes: Burning Man is a week-long temporary city of "
                 "about 70,000 people in Nevada's Black Rock Desert at the end of August, built around giant art, "
                 "music camps and sharing. It isn't a festival with a lineup: almost nothing is for sale, so you "
                 "bring all your own food, water and shelter, and heat and dust storms are part of the deal."],
     "ask": ""},
    {"id": "ent.r5b.festival_hotel_timing",
     "any": ["how far in advance", "how far ahead", "how early", "when should i book", "when to book",
             "when should we book", "book early", "too late to book"],
     "also": [["hotel*", "accommodation*", "airbnb", "lodging", "room", "rooms", "place to stay"],
              ["festival*", "coachella", "glastonbury", "oktoberfest", "mardi gras", "carnival", "sxsw",
               "burning man", "big event", "concert*"]],
     "answers": ["As soon as the dates are announced, often six to twelve months ahead for big festivals like "
                 "Coachella, Oktoberfest or Mardi Gras, since nearby hotels sell out and prices can triple. Book a "
                 "free-cancellation room early and recheck prices later, and look at towns a short train or "
                 "shuttle ride away if the center is full."],
     "ask": ""},

    # --- Movies ---
    {"id": "ent.r5b.romcom_vs_romance",
     "any": ["rom com", "rom coms", "romcom", "romcoms", "romantic comedy", "romantic comedies"],
     "also": [["romance", "romances", "romantic drama*", "difference", "vs", "versus", "compared", "same thing"]],
     "answers": ["A rom-com is a love story played mainly for laughs, with banter, mix-ups and a happy ending, like "
                 "When Harry Met Sally or Crazy Rich Asians. A romance, or romantic drama, takes the love story "
                 "seriously and can end in heartbreak, like The Notebook, Titanic or Past Lives, so expect more "
                 "tears than jokes."],
     "ask": ""},
    {"id": "ent.r5b.why_horror_popular",
     "any": ["horror", "horror movie*", "horror film*", "scary movie*"],
     "also": [["why do people", "why are", "why is", "so popular", "why do we", "why people", "being scared",
               "getting scared", "like scary", "love scary", "enjoy scary", "appeal"]],
     "not": ["kid*", "child*", "recommend*", "best horror", "too scary", "nightmare*", "can't sleep"],
     "weight": 0.1,
     "answers": ["Horror gives you a safe thrill: your body gets the adrenaline rush of real fear while your brain "
                 "knows you're safe, and the relief afterward feels great, especially with friends screaming "
                 "beside you. It's also cheap to make and reliably profitable, so studios like Blumhouse keep hits "
                 "coming, from Get Out to M3GAN."],
     "ask": ""},
    {"id": "ent.r5b.critics_audiences_disagree",
     "any": ["disagree", "different scores", "so different", "gap between", "don't match", "never agree",
             "different ratings"],
     "also": [["critics", "critic"], ["audience*", "fans", "viewers", "regular people", "moviegoers", "users"]],
     "answers": ["They're judging different things: critics see hundreds of films a year and reward originality and "
                 "craft, while audiences mostly want to be entertained and pick films they already expect to like. "
                 "So critics often pan crowd-pleasing franchise films that fans love and praise slow art films "
                 "casual viewers find dull, and fan campaigns or review-bombing can swing audience scores too."],
     "ask": ""},
    {"id": "ent.r5b.cinema_quiet_times",
     "any": ["avoid crowds", "avoid the crowds", "least crowded", "less crowded", "not crowded", "quietest",
             "empty theater", "fewer people", "best day", "best time", "least busy", "less busy"],
     "also": [["movie*", "cinema*", "movie theater*", "the movies", "film*"]],
     "not": ["theme park*", "disney*", "museum*", "gym", "store", "grocery", "restaurant*", "watch at home",
             "streaming", "release*", "come out"],
     "answers": ["Weekday afternoons are the quietest, especially Monday to Thursday matinees, and weeknight shows "
                 "after 9 p.m. are often nearly empty. Avoid Friday and Saturday evenings and the opening weekend of "
                 "a big release, and note that discount days, often Tuesday at AMC, Regal and Cinemark, can be "
                 "busier than you'd expect."],
     "ask": ""},
    {"id": "ent.r5b.recliner_seats",
     "any": ["recliner*", "reclining seat*", "luxury seat*", "premium seat*", "recliners"],
     "also": [["movie*", "cinema*", "theater*", "theatre*", "amc", "regal", "cinemark"],
              ["worth", "extra", "pay", "cost*", "better", "upgrade"]],
     "answers": ["Usually yes for long films: recliners give you real legroom and a reserved seat, and at many AMC, "
                 "Regal and Cinemark locations they're standard, with no extra charge. Where they cost more, it's "
                 "usually a few dollars, best spent on a long blockbuster rather than a 90-minute comedy."],
     "ask": ""},
    {"id": "ent.r5b.matte_painting",
     "any": ["matte painting*", "matte paint*", "glass shot*", "painted backdrop*", "painted background*",
             "glass painting*"],
     "answers": ["A matte painting is a detailed painting of scenery, once done on glass, that's combined with live "
                 "footage so actors seem to stand in huge places that were never built, like the Emerald City in "
                 "The Wizard of Oz or the giant warehouse at the end of Raiders of the Lost Ark. Today the same job "
                 "is done digitally, with matte paintings blended into CGI."],
     "ask": ""},

    # --- Music ---
    {"id": "ent.r5b.shoegaze",
     "any": ["shoegaze", "shoegazing", "shoegazer*"],
     "answers": ["Shoegaze is dreamy, wall-of-sound rock that began in late-1980s Britain: guitars drenched in "
                 "distortion, reverb and effects pedals, with soft vocals buried in the mix. The name came from "
                 "bands staring down at their pedal boards on stage; start with My Bloody Valentine's Loveless, "
                 "Slowdive's Souvlaki and Ride's Nowhere, and it's had a big revival with younger fans online."],
     "ask": ""},
    {"id": "ent.r5b.guitar_or_piano_first",
     "any": ["guitar or piano", "piano or guitar", "guitar first", "piano first", "start with piano",
             "start with guitar", "start on piano", "start on guitar"],
     "also": [["kid*", "child*", "son", "daughter", "beginner*", "learn*", "start*", "first", "easier", "better",
               "which"]],
     "weight": 0.1,
     "answers": ["Piano is usually the easier first instrument: every note is laid out in a row, you can play a tune "
                 "on day one, and the reading and theory it teaches carry over to anything else. Guitar is portable "
                 "and great for strumming songs, but chords hurt young fingertips at first, so piano is the safer "
                 "start for kids under about 8, and anyone older should pick the one they'll want to practice."],
     "ask": ""},

    # --- Social media ---
    {"id": "ent.r5b.profile_viewers",
     "any": ["who viewed my", "who views my", "who looked at my", "who looks at my", "who visits my",
             "who visited my", "who checks my", "who stalks my", "see who viewed", "see who views", "see who looks",
             "see who visits", "see who visited", "see who looked", "profile viewers", "profile visitors",
             "profile views"],
     "also": [["instagram", "insta", "ig", "facebook", "tiktok", "profile", "page", "account", "stories", "story"]],
     "not": ["linkedin"],
     "answers": ["No: Instagram and Facebook don't show who views your profile, and apps that claim to are scams that "
                 "grab your login. You can see who watched your stories, and TikTok shows profile views from the "
                 "past 30 days if you turn on Profile view history, though only for people who've turned it on "
                 "too."],
     "ask": ""},
    {"id": "ent.r5b.deleted_photos",
     "any": ["delete them", "deleted them", "delete my photos", "deleted photos", "deleted posts", "delete a post",
             "deleted a post", "delete my posts", "after i delete", "after deleting", "when i delete",
             "once i delete", "recently deleted", "really deleted", "gone forever", "delete a photo",
             "deleted a photo"],
     "also": [["instagram", "insta", "facebook", "tiktok", "social media", "snapchat", "online"]],
     "not": ["phone", "iphone", "camera roll", "google photos", "icloud", "computer", "laptop"],
     "answers": ["On Instagram, deleted posts first sit in Recently Deleted for 30 days (stories for 24 hours), so "
                 "you can restore them, and after that they're removed from your account; Meta says copies are cleared from "
                 "its systems within about 90 days. Anyone who screenshotted or downloaded them keeps their copy, "
                 "though, so post as if deleting might not erase everything."],
     "ask": ""},
    {"id": "ent.r5b.instagram_saves",
     "any": ["saves", "save count", "number of saves", "saves mean", "saved posts", "saves number"],
     "also": [["instagram", "insta", "post", "posts", "reel*", "metric*", "analytics", "insights", "tiktok"]],
     "not": ["save money", "saving money", "savings", "how do i save", "save my"],
     "answers": ["Saves count how many people bookmarked your post with the ribbon icon to come back to it later. "
                 "It's one of the strongest signals on Instagram, since it shows the post was useful enough to keep, "
                 "so tips, recipes, guides and checklists that earn saves tend to be shown to more people."],
     "ask": ""},
    {"id": "ent.r5b.fake_birthday",
     "any": ["fake birthday", "fake birth date", "fake date of birth", "real birthday", "real birth date",
             "real date of birth", "my birthday on", "birthday on facebook", "birthday on instagram",
             "birth date", "date of birth", "birthday public", "birthday visible", "hide my birthday", "of birth",
             "birthdate", "dob"],
     "also": [["social media", "facebook", "instagram", "tiktok", "online", "profile", "account*", "app*"],
              ["safe", "should i", "okay", "risky", "risk", "fake", "real", "hide", "show", "share", "public",
               "visible", "dangerous", "put"]],
     "not": ["wish", "happy birthday", "party", "gift*", "post for", "caption"],
     "answers": ["Hiding it is a sensible privacy move: your full birth date, with your name and hometown, is exactly "
                 "what identity thieves and account scammers use. Facebook's rules ask for your real birthday, so the "
                 "safer middle ground is to enter it but set it to Only me, or at least hide the year, and to skip "
                 "quizzes that ask for it."],
     "ask": ""},
    {"id": "ent.r5b.breakup_post",
     "any": ["post about", "posting about", "announce", "announcing", "relationship status", "delete our photos",
             "delete the photos", "archive our photos", "delete pictures", "unfollow my ex", "block my ex",
             "photos of my ex", "pictures of my ex", "photos with my ex", "pictures with my ex"],
     "also": [["breakup", "break up", "broke up", "split", "ex", "divorce", "separation", "separated"],
              ["social media", "instagram", "facebook", "online", "post", "posts", "photos", "pictures", "tiktok"]],
     "not": ["get back together", "win her back", "win him back"],
     "answers": ["There's no rule, but waiting a few weeks helps: post when you're calm rather than to get a reaction, "
                 "and if you share friends, agree with your ex on what you'll each say. Many people skip an "
                 "announcement entirely and just quietly archive couple photos, which saves you a flood of "
                 "questions."],
     "ask": ""},
    {"id": "ent.r5b.birthday_wishes_online",
     "any": ["happy birthday", "birthday wish*", "wish someone", "wish them", "wish her", "wish him",
             "wish my friend"],
     "also": [["facebook", "instagram", "post", "wall", "text", "message", "call", "online", "social media",
               "comment"],
              ["or", "better", "should i", "enough", "rude", "okay", "lazy", "personal"]],
     "not": ["card", "gift*", "party", "cake", "ideas for", "speech", "caption*", "song"],
     "answers": ["Match how close you are: a public post or comment is fine for acquaintances and coworkers, while "
                 "close friends and family appreciate a personal text, voice note or call much more. For someone "
                 "really close, do both: a quick post and a message that mentions something specific you love about "
                 "them."],
     "ask": ""},

    # --- TV ---
    {"id": "ent.r5b.binge_vs_weekly",
     "any": ["binge or", "all at once", "one episode a week", "an episode a week", "weekly", "week by week",
             "each week", "every week", "weekly release*", "dropped all at once"],
     "also": [["binge*", "episode*", "show*", "series", "watch*"]],
     "not": ["how long", "how many", "what day", "what time", "schedule", "when does", "when do", "chore*",
             "workout*", "meal*"],
     "answers": ["Both work, so it depends on the show: bingeing suits twisty thrillers and comedies you want to race "
                 "through, while watching weekly lets a mystery or big drama sink in, gives you time to guess what "
                 "happens next and makes it easier to join the conversation online. Research also suggests weekly "
                 "viewers remember more of a show and enjoy it a little more."],
     "ask": ""},
    {"id": "ent.r5b.prestige_tv",
     "any": ["prestige tv", "prestige television", "prestige drama*", "prestige show*", "golden age of tv",
             "golden age of television", "peak tv"],
     "answers": ["Prestige TV means big-budget, film-quality drama from top writers and stars, usually with one long "
                 "story and serious themes, the kind of show that wins Emmys. The Sopranos kicked it off in 1999, "
                 "followed by The Wire, Mad Men and Breaking Bad, and more recently Succession and The Last of Us; "
                 "'peak TV' means the flood of such shows in the streaming era."],
     "ask": ""},
    {"id": "ent.r5b.slow_first_season",
     "any": ["first season is slow", "season 1 is slow", "season one is slow", "slow start", "slow first season",
             "starts slow", "starts off slow", "does it get better", "get better", "gets better", "give up on",
             "push through", "worth sticking with", "stick with it", "stick with a show", "the first season is boring",
             "first few episodes are slow"],
     "also": [["show", "shows", "series", "season*", "episode*", "tv"]],
     "not": ["relationship", "job", "workout", "diet", "book*", "game*"],
     "answers": ["Give it three or four episodes, or the whole first season if people you trust say it pays off: "
                 "plenty of great shows start slowly while they set up their characters, like Parks and Recreation, "
                 "The Office (US) and The Wire. If you still don't care what happens to anyone by then, stop; there's "
                 "too much good TV to slog through one you don't enjoy."],
     "ask": ""},

    # --- Theater ---
    {"id": "ent.r5b.theater_bathroom",
     "any": ["bathroom", "restroom", "restrooms", "toilet", "toilets", "loo", "pee"],
     "also": [["during the show", "during a show", "during the play", "in the middle of", "mid show",
               "during the performance", "during a performance", "during the musical", "during a play",
               "need to go", "have to go", "leave my seat", "step out"],
              ["theater", "theatre", "show", "play", "musical", "broadway", "performance", "opera", "ballet"]],
     "not": ["kid*", "child*", "toddler", "movie*", "cinema*", "flight", "plane", "bus", "train", "car",
             "road trip", "hike", "camping", "potty", "dog", "puppy", "cat"],
     "answers": ["Go before curtain and at intermission, when the lines are long, so allow time. If you must go "
                 "mid-show, slip out quietly between songs or scenes, and an usher will guide you back in, though "
                 "some theaters hold you at the back until a suitable pause; an aisle seat makes it easy if you "
                 "think you'll need to step out."],
     "ask": ""},
    {"id": "ent.r5b.why_called_broadway",
     "any": ["called broadway", "name broadway", "broadway get its name", "broadway got its name", "broadway named",
             "why broadway", "where is broadway", "broadway mean", "broadway means", "broadway refer",
             "what counts as broadway", "off broadway mean", "off broadway means"],
     "answers": ["It's named after the street: Broadway is one of Manhattan's oldest avenues, and by the early 1900s "
                 "its Times Square stretch was lined with theaters, so the theater district took its name. Today "
                 "'Broadway' means the 41 professional theaters with 500 or more seats in that area, many on side "
                 "streets, while smaller New York stages with 100 to 499 seats are Off-Broadway."],
     "ask": ""},
    {"id": "ent.r5b.director_concept",
     "any": ["director's concept", "directorial concept", "directors concept", "production concept",
             "concept for the show", "concept for a production", "concept for my production", "concept for the play",
             "director's vision", "directorial vision"],
     "answers": ["A director's concept is the big idea that shapes a production: the angle on the story, setting or "
                 "mood that every choice serves, like staging Macbeth in a modern war zone or Romeo and Juliet among "
                 "rival gangs. It tells the set, costume and lighting designers and the actors what world they're "
                 "building, so sum it up in a sentence or two before rehearsals start."],
     "ask": ""},
    {"id": "ent.r5b.shy_actors",
     "any": ["shy", "timid", "self conscious", "introvert*", "quiet actor*", "nervous actor*", "anxious actor*",
             "come out of their shell", "out of their shell"],
     "also": [["actor*", "actress*", "cast", "performer*", "kids in the play", "students in the play"],
              ["direct*", "rehearsal*", "director", "coach*", "help them", "open up", "work with"]],
     "not": ["i am shy", "i'm shy", "my son", "my daughter", "date", "dating", "party", "job interview"],
     "answers": ["Build trust before you push: start rehearsals with games and group warm-ups so no one is singled "
                 "out, run shy actors' big moments in small groups or one-on-one first, and give them clear physical "
                 "tasks, like where to stand and what to do with their hands, so they have less to think about. "
                 "Praise specific things they do well and raise the stakes as their confidence grows."],
     "ask": ""},
    {"id": "ent.r5b.choose_play_to_stage",
     "any": ["choose", "choosing", "pick", "picking", "select", "selecting", "decide on"],
     "also": [["play", "musical", "show"],
              ["community theater", "community theatre", "our theater", "our theatre", "drama club", "school play",
               "our group", "to put on", "to stage", "produce", "production", "our season"]],
     "not": ["see", "watch", "tickets", "seats", "broadway show to see"],
     "weight": 0.1,
     "answers": ["Pick a show that fits your people and budget: count how many actors of each age and gender you can "
                 "count on, check the set and costume demands, and price the rights early through licensing houses "
                 "like Concord Theatricals, Music Theatre International or Dramatic Publishing, since royalties for a "
                 "popular musical cost far more than for a play. Then choose something your director is excited "
                 "about and your audience will buy tickets for."],
     "ask": ""},

    # --- Video games ---
    {"id": "ent.r5b.esports_games",
     "any": ["games are played", "games are in esports", "games do they play", "games do pros play",
             "which games", "what games", "biggest esports games", "most popular esports games",
             "games played in esports", "esports games", "games count as esports"],
     "also": [["esports", "esport", "pro gaming", "professional gaming", "competitive gaming", "pro gamers",
               "professionally"]],
     "not": ["board game*", "olympic*", "kid*", "child*", "age"],
     "answers": ["The biggest esports are League of Legends, Counter-Strike 2, Valorant and Dota 2, followed by "
                 "Fortnite, Rocket League, Call of Duty and Overwatch 2. Fighting games like Street Fighter 6 and "
                 "Tekken 8, sports games like EA Sports FC, and mobile games like Mobile Legends and PUBG Mobile also "
                 "have big pro scenes."],
     "ask": ""},
    {"id": "ent.r5b.fps_vs_third_person",
     "any": ["first person shooter*", "third person shooter*", "first person", "third person", "fps"],
     "also": [["difference", "vs", "versus", "or", "compared", "better", "what is", "mean", "means", "meaning"],
              ["shooter*", "game*", "fps", "camera", "view", "perspective"]],
     "not": ["frames", "frame rate", "monitor", "graphics card", "gpu", "hz", "essay", "writing", "story",
             "novel", "book*", "grammar", "pronoun*"],
     "answers": ["In a first-person shooter (FPS) you see through your character's eyes with just the weapon on "
                 "screen, as in Call of Duty, Valorant or Halo, which makes aiming precise and immersive. A "
                 "third-person shooter puts the camera behind your character's shoulder so you see their whole body, "
                 "as in Fortnite, Gears of War or The Last of Us, which helps with cover and seeing around corners."],
     "ask": ""},
    {"id": "ent.r5b.sandbox_games",
     "any": ["sandbox game*", "sandbox mode", "sandbox"],
     "also": [["game*", "minecraft", "roblox", "terraria", "gaming", "genre"]],
     "not": ["backyard", "sand", "litter", "cat", "playground", "toddler", "kids' sandbox", "security", "test*"],
     "answers": ["A sandbox game gives you a world and tools and lets you set your own goals, with little or no "
                 "required story: Minecraft, Terraria, Roblox and Garry's Mod are classic examples. It overlaps with "
                 "open-world games, but the focus is on building, experimenting and creating rather than following "
                 "quests."],
     "ask": ""},
    {"id": "ent.r5b.open_world",
     "any": ["open world"],
     "also": [["what makes", "what is", "mean", "means", "meaning", "difference", "define", "definition",
               "counts as", "count as", "considered"]],
     "weight": 0.1,
     "answers": ["An open-world game lets you roam one large, connected map freely and take on missions in any order, "
                 "instead of moving through separate levels one by one. The Legend of Zelda: Breath of the Wild, "
                 "Grand Theft Auto V, Red Dead Redemption 2, Skyrim and Elden Ring are well-known examples."],
     "ask": ""},
    {"id": "ent.r5b.silent_protagonist",
     "any": ["silent protagonist*", "silent hero*", "silent main character*", "protagonist does not talk",
             "main character does not talk", "main character never talks", "never speaks", "does not speak",
             "never talks", "does not talk", "silent character*", "ever talk", "ever speak", "never talk",
             "never speak"],
     "also": [["game*", "zelda", "link", "gordon freeman", "half life", "pokemon", "protagonist*", "hero",
               "main character"]],
     "not": ["baby", "toddler", "child", "son", "daughter", "partner", "husband", "wife", "cat", "dog"],
     "answers": ["A silent protagonist lets you put yourself in the hero's shoes, so their reactions are yours: Link "
                 "in Zelda, Gordon Freeman in Half-Life and the trainer in Pokemon are famous examples. It also saved "
                 "on voice acting in older games; today many studios prefer voiced heroes for stronger stories, but "
                 "silent ones still suit games built on exploration and immersion."],
     "ask": ""},
    {"id": "ent.r5b.game_writers",
     "any": ["who writes", "who wrote", "writers", "writer", "narrative designer*", "scriptwriter*",
             "writes the story", "writes the stories", "write the story", "write the stories"],
     "also": [["video game*", "games", "game's story", "game stories", "stories for games", "story for a game",
               "gaming"]],
     "not": ["board game*", "song*", "book*", "become a", "how do i become", "job", "career", "salary"],
     "answers": ["Teams of writers and narrative designers, working with the game's director: a big game may have a "
                 "lead writer, several staff writers and designers who script the quests and dialogue, as Neil "
                 "Druckmann and Halley Gross wrote The Last of Us Part II. Indie games are often written by their "
                 "creator, like Toby Fox with Undertale, and some studios bring in novelists or screenwriters."],
     "ask": ""},
]
