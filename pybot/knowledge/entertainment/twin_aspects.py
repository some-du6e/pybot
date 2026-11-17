"""Entertainment asks the dev-shaped entries missed (task #624): taking down a photo of yourself (untag_photo
answers "is it rude to ask?"), Shakespeare-era and Greek theater, mockumentary camera looks, setlists, sold-out
tickets, where a concert sounds best, bag policies, chess events, Scrabble, coaster parks, parks for adults, in
winter and on season passes, sequels, trailers, cinema snack prices, Netflix autoplay, first video games, bought
followers, fake accounts, teens' private accounts, lesson costs, jazz instruments and musicals like Wicked."""


def _musicals_like(turn, ctx):
    """Picks for a fan of Wicked or Hamilton, about whoever the message names."""
    w = turn.wordset
    who = ("he" if w & {"son", "he", "him", "boy", "nephew", "grandson", "brother", "husband", "boyfriend"} else
           "she" if w & {"daughter", "she", "her", "girl", "niece", "granddaughter", "sister", "wife", "girlfriend"}
           else "you")
    if "hamilton" in w:
        return ("If %s loves Hamilton, try In the Heights, Lin-Manuel Miranda's first Broadway show, plus Six, "
                "Hadestown, Come From Away and Dear Evan Hansen, which share its modern scores and big emotions. The "
                "film of tick, tick... BOOM!, which Miranda directed, is a great pick at home." % who).replace(
                    "If you loves", "If you love")
    return ("If %s loves Wicked, try Frozen, Mean Girls, Six, Matilda and Into the Woods for big songs and strong "
            "heroines, and Les Miserables or Hadestown for something darker. The Wizard of Oz and the Wicked films "
            "make a fun double feature at home." % who).replace("If you loves", "If you love")


ENTRIES = [
    {"id": "ent.twin.photo_takedown",
     "any": ["take it down", "take down", "taken down", "take that down", "take them down", "delete it", "remove it",
             "delete the video", "remove the video", "take the video down", "delete that video", "delete the post",
             "remove the post", "embarrassing photo*", "embarrassing picture*", "embarrassing pic*",
             "embarrassing video*", "posted a video of me", "posted a photo of me", "posted a picture of me",
             "posted a pic of me", "posted photos of me", "posted pictures of me", "shared a photo of me",
             "shared a picture of me", "shared a video of me", "posted me", "photo of me", "picture of me",
             "video of me", "pic of me"],
     "also": [["photo", "photos", "picture", "pictures", "pic", "pics", "video", "videos", "post", "posted",
               "story", "reel", "reels", "instagram", "facebook", "tiktok", "snapchat", "online", "shared"],
              ["delete", "remove", "take it down", "take down", "taken down", "take that down", "take them down",
               "get rid of", "untag*", "make them", "make her", "make him", "ask her", "ask him", "ask them"]],
     # "Is it rude to ask?" is social_music_aspects.untag_photo's.
     "not": ["rude", "okay to ask", "ok to ask", "awkward", "weird to ask", "my own", "my account", "i posted", "i shared", "recover*", "restore*", "deleted by accident",
             "accidentally deleted", "revenge", "nude*", "explicit", "blackmail*", "police", "lawyer*"],
     "answers": ["Ask them privately first; a short, friendly message like 'Hey, could you take down that photo of "
                 "me? I'm not comfortable with it being up' works most of the time. You can untag yourself from "
                 "the post's menu straight away, and if they won't remove it, Instagram, Facebook and TikTok let "
                 "you report posts that show you without your consent."],
     "ask": "",
     "weight": 0.1},
    {"id": "ent.twin.elizabethan_theater",
     "any": ["shakespeare's time", "shakespeares time", "shakespeare s time", "time of shakespeare",
             "shakespeare's day", "shakespeares day", "shakespeare's era", "shakespeare era", "elizabethan theat*",
             "elizabethan stage", "elizabethan play*", "elizabethan audience*", "shakespearean theat*",
             "shakespearean audience*", "groundling*", "in shakespeare's", "back in shakespeare*"],
     "also": [["theater", "theaters", "theatre", "theatres", "play", "plays", "playhouse*", "stage", "audience*",
               "actor", "actors", "performance*", "show", "shows", "watch*", "groundling*", "like", "go to"]],
     "not": ["burn*", "fire", "still standing", "rebuilt", "reconstruct*"],
     "answers": ["Playhouses like the Globe were open-air wooden rings: 'groundlings' paid a penny to stand in the "
                 "yard around the stage, while wealthier people paid more to sit in the covered galleries. Plays "
                 "ran in the afternoon by daylight with little scenery, boys played the women's roles, and crowds "
                 "ate, drank and heckled through the show."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.mockumentary_camera",
     "any": ["look at the camera", "looks at the camera", "looking at the camera", "look into the camera",
             "looks into the camera", "talk to the camera", "talks to the camera", "talking to the camera",
             "stare at the camera", "stares at the camera", "staring at the camera", "glance at the camera",
             "glances at the camera", "camera glance*", "talking head*", "confessional*", "camera crew",
             "documentary crew", "film crew"],
     "also": [["the office", "parks and rec*", "modern family", "abbott elementary", "what we do in the shadows",
               "superstore", "jim", "dwight", "michael scott", "characters", "sitcom", "sitcoms", "mockumentar*",
               "show", "shows"]],
     "not": ["photo*", "selfie*", "zoom", "video call*", "webcam*", "interview*", "baby", "toddler", "dog", "cat"],
     "answers": ["The Office is shot as a mockumentary, as if a documentary crew were filming the staff, so the "
                 "characters glance at the camera and sit down for talking-head interviews with that crew. Those "
                 "looks, like Jim's deadpan stares after something absurd, let you in on the joke; Parks and "
                 "Recreation, Modern Family and Abbott Elementary use the same trick."],
     "ask": "",
     "weight": 0.15},
    # Concerts and tours
    {"id": "ent.twin.setlist_choice",
     "any": ["setlist", "setlists", "set list", "set lists", "song order", "order of the songs", "which songs to play",
             "what songs to play", "what songs they play", "which songs they play", "picks the songs",
             "pick the songs", "chooses the songs", "choose the songs", "decides the songs", "songs a band plays",
             "songs the band plays", "songs bands play"],
     "also": [["decide*", "choose", "chooses", "choosing", "pick", "picks", "picking", "plan", "plans", "planned",
               "who decides", "how do", "change", "changes", "same every"]],
     "answers": ["Most bands plan a setlist before each tour: open with a high-energy song, pace slower ones in "
                 "between so the crowd can breathe, put the biggest hits near the end and save one or two for the "
                 "encore. Many tweak it night to night for the city or the crowd, and some, like Bruce Springsteen "
                 "and Pearl Jam, change it every show."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.sold_out_tickets",
     "any": ["sell out", "sells out", "sold out", "selling out", "gone in minutes", "gone in seconds",
             "sell out fast", "impossible to get", "never get tickets", "can not get tickets", "beat the bots"],
     "also": [["ticket", "tickets", "concert*", "tour", "tours", "show", "shows", "gig", "gigs", "band", "artist",
               "singer"],
              ["how", "best way", "get", "chance", "chances", "tips", "beat", "before", "trick*"]],
     "not": ["resale", "resell*", "legit", "scam*", "fake", "real", "stubhub", "triple", "marked up", "restaurant*",
             "flight*", "hotel*", "store", "shop", "stock", "restock*", "product*"],
     "answers": ["Sign up for every presale you can: the artist's fan club or mailing list, Ticketmaster's Verified "
                 "Fan registration and card presales like Amex or Citi, since most seats go before the general sale."
                 " On the day, log in early with your payment saved, join the queue a few minutes before it opens, "
                 "and get a friend to try too; if it sells out, watch for added dates and verified resale."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.concert_best_sound",
     "any": ["best sound", "sounds best", "sound best", "best place to stand", "best spot to stand", "where to stand",
             "where should i stand", "best spot", "best place", "best acoustics", "sound the best"],
     "also": [["concert*", "gig", "gigs", "show", "band", "venue", "arena*", "stadium*", "festival*", "live music"],
              ["sound*", "audio", "hear", "acoustic*", "stand", "standing"]],
     "not": ["seat*", "theater", "theatre", "broadway", "musical", "cinema", "movie*", "film*", "speaker for",
             "headphone*", "car"],
     "answers": ["The best sound is usually near the sound desk, the mixing booth out in the middle of the floor, "
                 "since the engineer tunes the mix for that spot. Stand roughly centered between the left and right "
                 "speakers and back from the very front, where you mostly hear the raw stage sound instead of the "
                 "full mix."],
     "ask": "",
     "weight": 0.15},
    # Board games and chess
    {"id": "ent.twin.chess_tournament",
     "any": ["chess tournament*", "chess competition*", "rated chess", "chess rating*", "us chess", "uscf"],
     "also": [["how", "work", "works", "beginner*", "first", "enter", "join", "sign up", "prepare", "expect",
               "rules", "what happens", "like"]],
     "answers": ["Most chess tournaments use the Swiss system: everyone plays every round, usually four to seven "
                 "games over a day or weekend, and each round pairs you with someone on a similar score, so "
                 "beginners mostly face beginners. A win is 1 point and a draw half, you play with a clock and write "
                 "down your moves, and many clubs run unrated or beginner sections for newcomers."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.chess_sport",
     "any": ["chess"],
     "also": [["a sport", "sport or", "or a sport", "considered a sport", "count as a sport", "mind sport"]],
     "answers": ["Both, really: chess is a board game, but the International Olympic Committee recognizes it as a "
                 "sport, and it has world championships, professional players and ratings like other sports. It's "
                 "called a mind sport, since it takes training and competition rather than physical strength."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.hardest_board_game",
     "any": ["hardest board game*", "most complicated board game*", "most complex board game*",
             "hardest game to learn", "hardest board games", "hardest tabletop game*", "most difficult board game*"],
     "answers": ["Twilight Imperium, Gloomhaven, Mage Knight and Advanced Squad Leader are famous for steep "
                 "learning curves, with long rulebooks and games that can last all day. Among more common games, "
                 "Terraforming Mars, Spirit Island and Root take a few plays to click, and a how-to-play video "
                 "first helps a lot."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.scrabble_tips",
     "any": ["scrabble", "words with friends"],
     "also": [["better", "improve", "win", "winning", "tips", "strategy", "strategies", "good at", "score more",
               "higher score*"]],
     "answers": ["Learn the two-letter words, like QI, ZA, XU and JO, and the Q-without-U words such as QAT, since they "
                 "let you score on a tight board. Aim for premium squares, save an S or a blank for a big play, and "
                 "keep a balance of vowels and consonants, swapping tiles when your rack is bad. Using all seven "
                 "tiles in one turn earns a 50-point bonus."],
     "ask": "",
     "weight": 0.15},
    # Theme parks
    {"id": "ent.twin.coaster_park_pick",
     "any": ["cedar point"],
     "also": [["six flags", "magic mountain", "or", "vs", "versus", "better", "which", "best"]],
     "answers": ["For a coaster fan, Cedar Point in Ohio is the classic pick: record-breakers like Steel Vengeance, "
                 "Millennium Force, Maverick and Top Thrill 2 are packed into one walkable park on Lake Erie. Six "
                 "Flags Magic Mountain in California has even more coasters, about 20, including X2 and Twisted "
                 "Colossus, but it's hillier and lines can be longer."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.parks_for_adults",
     "any": ["without kids", "no kids", "just adults", "as adults", "for adults", "adults only", "kid free",
             "child free", "as a couple", "couples trip", "grown ups", "grownups"],
     "also": [["theme park*", "amusement park*", "disney*", "universal", "six flags", "cedar point", "busch gardens",
               "epcot", "seaworld"],
              ["fun", "worth", "good", "enjoy*", "too old", "weird", "childish", "still"]],
     "answers": ["Absolutely: plenty of adults go without kids, and you'll ride more, since you can do every thrill "
                 "ride and use single-rider lines. Universal and Disney's EPCOT are great for grown-ups, with good "
                 "food and drinks, and Cedar Point or Six Flags are built around big coasters; go midweek outside "
                 "school holidays for shorter lines."],
     "ask": "",
     "weight": 0.1},
    # Films and TV
    {"id": "ent.twin.strongest_avenger",
     "any": ["strongest avenger", "most powerful avenger", "strongest marvel", "most powerful marvel",
             "strongest superhero", "most powerful superhero", "strongest hero in the mcu"],
     "answers": ["It's usually between Thor, Captain Marvel and Scarlet Witch: Marvel Studios' Kevin Feige has called "
                 "Captain Marvel the most powerful hero in the MCU, Scarlet Witch nearly beat Thanos alone in "
                 "Endgame, and Thor is the strongest of the original six. The Hulk wins on pure muscle, but magic and "
                 "cosmic power win the big fights."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.sequel_decisions",
     "any": ["sequel", "sequels", "part 2", "second movie", "next movie", "follow up"],
     "also": [["decide*", "decision*", "choose", "chooses", "pick", "picks", "why do", "why does", "how do",
               "get made", "gets made", "greenlight*", "approve*"],
              ["studio", "studios", "movie", "movies", "film", "films", "hollywood"]],
     "not": ["watch order", "order to watch", "release date", "when is", "when will", "coming out"],
     "answers": ["Mostly by money: if a film earns several times its budget in cinemas or does very well on "
                 "streaming, the studio usually greenlights a sequel, often before the first one has finished its "
                 "run. They also weigh whether the stars and director will return, whether the story can continue, "
                 "and toy and merchandise sales; many franchises plan sequels from the start."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.trailers_made",
     "any": ["trailer", "trailers", "movie trailer*", "film trailer*"],
     "also": [["how do they", "how are", "who makes", "who cuts", "made", "make", "cut", "edit", "edited",
               "not in the movie", "not in the film", "missing from", "spoil*", "give away", "so much"]],
     "not": ["truck*", "tow*", "hitch*", "camper*", "rv", "boat trailer*", "trailer park*", "horse trailer*"],
     "answers": ["Trailers are usually cut by specialist trailer houses, not the film's own editor, who pick the "
                 "best two minutes from the footage, often before the film is finished, which is why some shots "
                 "never appear in the movie. They add music, sound effects and title cards, test versions on "
                 "audiences, and studios release a short teaser first and the full trailer a few months before "
                 "release."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.cinema_popcorn_price",
     "any": ["popcorn", "concession*", "snacks"],
     "also": [["expensive", "so much", "pricey", "overpriced", "cost so", "costs so", "charge", "charges", "price*"],
              ["movie*", "cinema*", "theater*", "theatre*", "amc", "regal"]],
     "not": ["recipe*", "make popcorn", "homemade", "healthy", "calories", "bring my own", "bring our own",
             "sneak", "stadium*", "ballpark*", "airport*"],
     "answers": ["Because snacks are where cinemas make their money: studios take roughly half or more of each "
                 "ticket, especially in a film's first weeks, while a tub of popcorn costs the theater only cents "
                 "to make. Concessions earn most of a cinema's profit, which is also why most ban outside food."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.netflix_autoplay",
     "any": ["autoplay*", "auto play*", "next episode automatically", "plays the next episode",
             "playing the next episode", "auto playing", "autoplaying"],
     "also": [["netflix", "streaming", "next episode", "episodes", "previews"]],
     "answers": ["On Netflix, sign in on a web browser, go to Account, pick your profile, open Playback settings and "
                 "turn off 'Autoplay next episode in a series on all devices' (and autoplay previews too, if you "
                 "like). It applies to that profile everywhere, though it can take a few minutes, or signing out "
                 "and back in, to reach your TV."],
     "ask": "",
     "weight": 0.15},
    # Games
    {"id": "ent.twin.first_game_pick",
     "any": ["first video game", "first game", "first console", "never played", "non gamer", "new to gaming",
             "new to video games", "beginner gamer", "start gaming", "into gaming", "get into video games"],
     "also": [["good", "best", "easy", "easiest", "recommend*", "suggest*", "start with", "should i", "which game",
               "what game"]],
     "not": ["history", "invented", "ever made", "was the first", "first ever", "who made", "who created"],
     "answers": ["Start with something forgiving and fun, like Mario Kart 8 Deluxe with auto-steer on, Animal "
                 "Crossing or Super Mario Odyssey on a Nintendo Switch, Minecraft in creative mode, or Stardew "
                 "Valley. Puzzle games like Tetris or Monument Valley are easy to pick up on a phone, and it's worth "
                 "leaving hard shooters and soulslikes until the controls feel natural."],
     "ask": "",
     "weight": 0.15},
    # Social media
    {"id": "ent.twin.buying_followers",
     "any": ["buying followers", "buy followers", "bought followers", "paid followers", "fake followers",
             "buy likes", "buying likes", "bought likes"],
     "also": [["work", "works", "worth", "good idea", "bad idea", "should i", "safe", "ok", "okay", "legit", "help",
               "does it", "is it", "grow", "ban*", "penal*", "what happens", "happen*", "why", "risk*", "can"]],
     "answers": ["No: bought followers are mostly bots or inactive accounts, so they never like, comment or buy, your "
                 "engagement rate drops, and the algorithm shows your posts to fewer real people. Instagram and "
                 "TikTok also purge fake accounts and can penalize you; slow growth from posts your audience "
                 "actually wants works far better."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.fake_account",
     "any": ["fake account*", "fake profile*", "catfish*", "account is fake", "profile is fake", "account is real",
             "profile is real", "bot account*", "imposter account*", "impersonat*"],
     "also": [["how", "tell", "spot", "know", "signs", "check", "sure"]],
     "answers": ["Red flags are a brand-new account, few or stock-looking photos (a reverse image search often finds "
                 "them elsewhere), far more following than followers, generic comments, and quick requests for "
                 "money, gift cards or crypto. Brands and celebrities usually have a verified badge, and real people "
                 "rarely push you to move the chat to WhatsApp or Telegram."],
     "ask": "",
     "weight": 0.15},
    # Music
    {"id": "ent.twin.music_lesson_cost",
     "any": ["music lesson*", "piano lesson*", "guitar lesson*", "violin lesson*", "drum lesson*", "voice lesson*",
             "singing lesson*", "music class*"],
     "also": [["cost", "costs", "price*", "how much", "expensive", "cheap*", "afford*", "per hour", "fee", "fees",
               "charge*", "budget"]],
     "answers": ["Private lessons in the US usually run about $30 to $60 for 30 minutes and $50 to $100 for an hour, "
                 "depending on the teacher's experience and your area. Group classes and community music schools "
                 "are cheaper, around $15 to $30 a class, and online lessons often cost a little less than in "
                 "person."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.jazz_instruments",
     "any": ["jazz"],
     "also": [["instrument", "instruments", "what is played", "played on", "plays in a", "in a jazz band",
               "jazz band", "jazz combo", "big band"]],
     "not": ["learn", "learning", "lesson*", "beginner*", "best instrument for me", "should i"],
     "answers": ["A classic jazz group has a rhythm section of piano, double bass and drums, often with guitar, and "
                 "horns like trumpet, saxophone and trombone, sometimes with clarinet or a singer. Big bands stack "
                 "whole sections of trumpets, trombones and saxophones, while a small combo might be just piano, "
                 "bass and drums."],
     "ask": "",
     "weight": 0.15},
    # Theater history
    {"id": "ent.twin.first_actor",
     "any": ["first actor", "first actors", "first ever actor", "earliest actor*", "first known actor",
             "where does the word thespian", "thespian", "thespis"],
     "also": [["history", "first", "who", "ever", "word", "mean", "come from", "known"]],
     "answers": ["Thespis of ancient Greece is traditionally called the first actor: around 534 BC in Athens he "
                 "stepped out of the chorus to speak lines as a character, which is why actors are still called "
                 "thespians."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.greek_theater",
     "any": ["greek theater*", "greek theatre*", "greek play", "greek plays", "greek drama", "greek tragedy",
             "greek tragedies", "greek comedy", "greek actor*", "greek mask*", "ancient theater*", "ancient theatre*",
             "theater in ancient greece", "theatre in ancient greece", "plays in ancient greece"],
     "also": [["theater", "theatre", "theaters", "play", "plays", "drama", "actor", "actors", "mask", "masks",
               "stage", "chorus", "tragedy", "tragedies", "comedy", "like", "perform*", "wear", "wore"]],
     "not": ["first theater", "first theatre", "oldest", "built", "food", "recipe*", "restaurant*"],
     "answers": ["Greek plays were staged outdoors in huge hillside theaters, like the Theatre of Dionysus in "
                 "Athens, as part of religious festivals and competitions. All the actors were men wearing large "
                 "masks, which showed the character and let one actor play several roles, and a chorus sang and "
                 "danced between scenes in tragedies like Oedipus Rex and comedies like The Frogs."],
     "ask": "",
     "weight": 0.15},
    # Park passes and seasons
    {"id": "ent.twin.season_pass",
     "any": ["season pass*", "annual pass*", "year pass*", "yearly pass*", "park membership*", "six flags membership*",
             "season ticket*"],
     "also": [["theme park*", "amusement park*", "park", "parks", "disney*", "universal", "six flags", "cedar point",
               "seaworld", "busch gardens", "legoland", "kings island", "knott's", "dollywood", "water park*"],
              ["worth", "pay off", "pays off", "pay for itself", "pays for itself", "good deal", "value", "should i",
               "should we", "get one", "buy one", "how many visits", "how many times"]],
     "not": ["football", "nfl", "baseball", "hockey", "basketball", "soccer", "ski*", "theater", "theatre", "opera"],
     "answers": ["Usually yes if you'll go at least two or three times: at regional parks like Six Flags or Cedar "
                 "Point a season pass often costs about the same as two day tickets, and it adds perks like parking "
                 "and food discounts. Disney and Universal annual passes cost far more, so they pay off around four "
                 "or more visits a year; check the blackout dates on the cheaper tiers."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.parks_in_winter",
     "any": ["winter", "in december", "in january", "in february", "off season", "open all year", "open year round",
             "year round", "all year round", "cold months", "over christmas", "christmas break"],
     "also": [["theme park*", "amusement park*", "disney*", "universal", "six flags", "cedar point", "seaworld",
               "busch gardens", "kings island", "dollywood", "legoland", "roller coaster*", "water park*"],
              ["open", "opened", "closed", "close", "closes", "shut", "operate", "running", "any", "which"]],
     "not": ["crowd*", "busy", "weather in", "what to wear", "pack"],
     "answers": ["Yes: Disney World, Disneyland, Universal's parks, SeaWorld Orlando and Busch Gardens Tampa are open "
                 "all year, and Florida and Southern California stay mild in winter. Most northern parks, like Cedar "
                 "Point and Six Flags Great Adventure, close from about November to April apart from Halloween and "
                 "holiday-lights events, so check the park's calendar before you plan."],
     "ask": "",
     "weight": 0.15},
    # Theater picks
    {"id": "ent.twin.musicals_like",
     "any": ["wicked", "hamilton"],
     "also": [["musicals like", "shows like", "other musicals", "other shows", "similar", "next", "what else",
               "if she likes", "if he likes", "if you like", "if they like", "loves wicked", "love wicked",
               "liked wicked", "loves hamilton", "love hamilton", "liked hamilton", "would she like", "would he like",
               "would they like", "would i like", "recommend*", "suggest*"]],
     "not": ["witch", "halloween", "costume*", "the movie", "the film", "tickets", "seats", "how long", "wicked good",
             "alexander hamilton", "founding", "treasury", "ontario", "new zealand", "lewis hamilton", "formula"],
     "answers": [_musicals_like],
     "ask": "",
     "weight": 0.15},
    # Concert rules
    {"id": "ent.twin.concert_bag_policy",
     "any": ["bag", "bags", "backpack*", "purse", "purses", "clutch", "clear bag*", "bag policy", "fanny pack*",
             "belt bag*", "handbag*", "tote*"],
     "also": [["concert*", "gig", "gigs", "arena*", "stadium*", "venue", "show", "tour", "amphitheater*"],
              ["can i", "can we", "allowed", "bring", "policy", "size", "rules", "permitted", "take", "carry"]],
     "not": ["festival*", "camping", "airport", "flight*", "plane", "carry on", "theme park*", "disney*", "school",
             "gym", "pack for", "packing list"],
     "answers": ["Usually only a small one: most arenas and stadiums now allow a clear bag up to about 12 x 6 x 12 "
                 "inches or a small clutch about the size of your hand, and they turn away backpacks. Smaller clubs "
                 "and theaters are often more relaxed, so check the venue's bag policy on its website before you "
                 "go."],
     "ask": "",
     "weight": 0.15},
    # Teens online
    {"id": "ent.twin.teen_private_account",
     "any": ["private account", "account private", "account be private", "make it private", "private profile",
             "profile private", "public or private", "private or public", "keep it private", "set it to private",
             "go private"],
     "also": [["instagram", "tiktok", "snapchat", "social media", "account", "profile", "youtube", "facebook"],
              ["teen*", "daughter", "son", "kid", "kids", "child", "children", "tween*", "12 year old", "13 year old",
               "14 year old", "15 year old", "16 year old", "grade"]],
     "not": ["how do i make", "how to make", "how can i make", "steps", "settings menu", "business account"],
     "answers": ["Yes, keep it private, at least at first: then only followers she approves can see her posts, "
                 "stories and followers list. Instagram now makes accounts for under-16s private by default as Teen "
                 "Accounts, with messages limited to people they follow, so check the settings together, turn off "
                 "location tags and talk about who she accepts."],
     "ask": "",
     "weight": 0.15},
]
