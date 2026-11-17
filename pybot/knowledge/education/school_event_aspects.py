"""School events asked from a new angle: making a costume for the school play, learning lines, nerves
before a show, practicing one sports day race, sports day nerves and what to pack, posing for senior
photos and when or how much, pricing a bake sale, and a class holiday party that suits every family.

The event entries elsewhere (school_life, senior_year, fundraisers) answer "what is it / give me ideas";
these rows need the event plus an aspect word, so they only take the asks those answers miss."""

def _has(turn, phrases):
    padded = " %s " % turn.text
    return any(" %s " % p in padded for p in phrases)


def _pron(turn):
    if _has(turn, ("daughter", "sister", "niece", "she", "her", "girl")):
        return "she", "her", "her"
    if _has(turn, ("son", "brother", "nephew", "he", "him", "his", "boy")):
        return "he", "him", "his"
    return "they", "them", "their"


def _no_part(turn, ctx):
    he, him, his = _pron(turn)
    return ("Let %s be disappointed first: 'I know you really wanted that part, and it's okay to feel crushed.' "
            "Once the sting fades, talk about what this role still offers, like friends in the cast, learning how "
            "a show comes together and getting known by the director, and mention that plenty of leads started in "
            "the chorus. Giving this part full effort is how %s gets noticed at the next audition." % (him, he))


_PLAY = ["school play", "play", "plays", "musical", "nativity", "pageant", "skit", "school show", "show", "drama",
         "theater", "theatre", "performance", "recital", "concert", "assembly", "book week", "book day",
         "christmas play", "spring play", "class play"]

_ROLES = (
    (("tree", "trees", "bush", "forest"),
     "For a tree, brown clothes make the trunk: a long-sleeved top and trousers or tights. Cut leaves from green "
     "felt or craft foam and safety-pin them along the arms and shoulders, then glue more onto a headband or a "
     "green beanie for the crown. Paper apples or blossoms are an easy extra."),
    (("flower", "flowers", "sunflower", "daisy", "rose", "tulip"),
     "For a flower, green clothes are the stem, and the face sits inside a ring of petals: cut the middle out of a "
     "paper plate, glue felt or card petals around the rim, and tie it on with elastic or fix it to a headband. "
     "Felt leaves pinned to the sleeves finish it."),
    (("sun", "star", "stars"),
     "For a sun or star, dress in yellow, then cut a big ring of rays or points from card, cover it in yellow or "
     "gold paper or foil, and wear it around the face on elastic or a headband. A little gold face paint or glitter "
     "makes it shine under stage lights."),
    (("sheep", "lamb", "lambs"),
     "For a sheep, a white or cream top and leggings with cotton wool balls glued all over the front do the job, "
     "plus white felt ears on a headband and a dab of pink or black face paint on the nose."),
    (("angel", "angels", "fairy", "fairies"),
     "For an angel or fairy, use a white or pale T-shirt dress or an old pillowcase cut into a tunic, a tinsel or "
     "pipe-cleaner halo on a headband, and wings from card covered in foil, or a wire hanger bent into shape with "
     "white tights stretched over it."),
    (("shepherd", "shepherds", "wise man", "wise men", "king", "kings", "queen", "princess", "prince"),
     "Start from a long tunic, dressing gown or old curtain tied with a belt or cord. Kings, queens and wise men "
     "add a card crown wrapped in gold paper and a cape from a length of fabric; shepherds wear a tea towel on the "
     "head held with a headband and carry a stick."),
    (("robot", "robots"),
     "For a robot, cover a cardboard box with foil, cut holes for the arms and head, and stick on bottle tops, "
     "buttons and drawn dials as controls. Grey or black clothes underneath and a foil-covered headband with "
     "pipe-cleaner antennae finish it, and the box stays light enough to move in."),
    (("snowman", "snowflake", "snow"),
     "For a snowman, white clothes plus three black felt circles down the front, a bright scarf, a hat and an "
     "orange felt nose on elastic. Snowflakes can wear white or silver with paper snowflakes pinned on."),
    (("animal", "animals", "cat", "dog", "mouse", "lion", "bear", "rabbit", "bunny", "fox", "frog", "bird", "owl",
      "pig", "cow", "duck", "bee", "butterfly", "monkey", "tiger", "elephant", "wolf", "horse", "donkey"),
     "For an animal, dress in a top and leggings in its main color, make ears from felt or card glued to a "
     "headband, and pin a tail of stuffed tights, rope or yarn to the back. A felt patch on the tummy and a "
     "painted nose and whiskers make it read clearly from the audience."),
)


def _costume(turn, ctx):
    for names, text in _ROLES:
        if _has(turn, names):
            return text
    return ("Build it on plain clothes in the right colors, like a T-shirt and leggings, then add the details with "
            "felt, card or craft foam, since felt needs no hemming and can be safety-pinned or hot-glued on. A "
            "headband carrying ears, leaves or a crown does most of the work, and face paint finishes it. Ask the "
            "teacher what the character needs and whether anything has to come off quickly between scenes.")


_RACES = (
    (("sack race", "sack races", "potato sack"),
     "Have him pull the sack up to his waist, grip the top with both hands, and jump with his feet together, "
     "landing on the balls of his feet. Little quick bounces stay upright far better than big leaps, and looking "
     "at the finish line instead of his feet keeps him balanced. An old pillowcase or duvet cover on the lawn makes "
     "a fine practice sack."),
    (("egg and spoon",),
     "Hold the spoon near the end of the handle with the elbow bent and the hand steady in front, keep eyes on the "
     "egg, and walk fast with smooth, flat steps rather than running. Practice with a potato or a ping-pong ball "
     "first, then go a little faster each round."),
    (("three legged", "3 legged"),
     "Tie the two inside legs together at the ankle, put arms around each other's waist, and agree on a count, "
     "'middle, outside', so the tied legs step together. Start by walking in rhythm, then speed up only when you "
     "stop stumbling; partners of a similar height find it much easier."),
    (("relay", "relays", "baton"),
     "Practice the handover more than the running: the incoming runner calls 'go' as they arrive, and the next "
     "runner is already moving with a hand held out behind. Clean handoffs win more relays than raw speed."),
    (("tug of war",),
     "Spread the team along the rope with the strongest at the back, feet wide and planted, knees bent, leaning "
     "back with the rope low and held palms up. Pull together on a shouted count rather than everyone yanking "
     "at once."),
    (("wheelbarrow",),
     "The walker keeps a straight back and tight tummy and takes small steps on the hands, while the partner holds "
     "the legs near the knees, not the ankles, and keeps pace instead of pushing. Short practice runs on grass "
     "build the rhythm."),
    (("obstacle course",),
     "Walk the course together first so nothing is a surprise, then practice each part slowly before linking them "
     "up. Speed comes from smooth moves between obstacles, so time a few runs and cheer each improvement."),
)


def _race(turn, ctx):
    for names, text in _RACES:
        if _has(turn, names):
            return text
    return ("For a running race, practice a quick start: one foot forward, knees bent, then drive the arms and run "
            "through the finish line instead of slowing before it. A few short dashes in the park and a game of "
            "tag build speed and make race day feel familiar.")


_SENIOR = ["senior photo", "senior photos", "senior picture", "senior pictures", "senior pics", "senior portrait",
           "senior portraits", "senior session", "senior shoot", "senior photoshoot", "senior photo shoot",
           "grad photos", "graduation photos", "graduation pictures", "grad pictures", "grad pics", "yearbook photo",
           "yearbook photos", "yearbook picture", "school photo", "school photos", "school picture",
           "school pictures", "picture day", "photo day", "class photo", "class photos"]


def _senior(turn, ctx):
    if _has(turn, ("cost", "costs", "how much", "price", "prices", "pay", "expensive", "afford", "budget")):
        return ("A senior session with a local photographer usually runs about $150 to $500 in the US, more for "
                "several locations, outfit changes or hair and makeup, and prints or the full set of digital files "
                "are sometimes extra. Compare what each package includes, and check the yearbook's own photo rules "
                "before you book.")
    if _has(turn, ("hair", "makeup", "make up", "nails", "skin", "acne", "breakout", "breakouts")):
        return ("You don't need a professional, but if you book one, do a trial run a week or two before. Keep it "
                "close to how you normally look, just polished: get a haircut about a week ahead rather than the "
                "day before, use matte foundation and powder so you don't shine, and bring blotting papers, a comb "
                "and a lip product for touch-ups between outfits.")
    if _has(turn, ("prop", "props", "bring", "pack", "what should i take")):
        return ("Bring your outfits on hangers, a lint roller, a comb or brush, touch-up makeup and water. A prop or "
                "two that says something about you makes the best shots: a sports ball or jersey, an instrument, "
                "a letterman jacket, your college sweatshirt, or even your dog.")
    return ("Most seniors shoot in the summer before senior year or early in the fall, so the photos are ready for "
            "yearbook deadlines, often October to December, and for graduation announcements. Book a month or two "
            "ahead, since photographers fill up, and aim for the hour before sunset for the softest light.")


ENTRIES = [
    {"id": "education.event.play_costume",
     "any": ["costume", "costumes", "outfit for the play", "dress up as", "dressed as", "dress as"],
     "also": [_PLAY + ["cast as", "playing the", "role", "part"]],
     "not": ["halloween", "cosplay", "comic con", "dog costume", "cat costume", "pet costume", "family costume*",
             "couples costume*", "group costume*", "wedding", "theme party", "costume party", "fancy dress party"],
     "answers": [_costume],
     "ask": "",
     "weight": 0.1},
    {"id": "education.event.play_lines",
     "any": ["lines", "script", "his part", "her part", "my part", "their lines", "his lines", "her lines"],
     "also": [_PLAY + ["audition", "auditions", "rehearsal", "rehearsals", "stage", "lead role", "role"],
              ["learn", "learning", "memoriz*", "memoris*", "remember", "remembering", "forget", "forgets",
               "forgetting", "practice", "practise", "practicing", "rehearse", "rehearsing", "help him", "help her",
               "help my", "know"]],
     "not": ["pickup line*", "pick up line*", "phone line*", "fishing line*", "lines of code", "coding", "punchline*",
             "wrinkle*", "fine lines", "lines on", "waiting in line*", "long lines", "parallel lines", "straight lines",
             "drawing lines", "bus lines", "metro lines", "subway lines", "song", "songs", "lyrics",
             "guitar", "piano", "chords", "rap", "poem"],
     "answers": ["Learn it a short scene at a time, saying each line out loud together with the cue line just "
                 "before it, since knowing the cue is what keeps actors from freezing. Record the other parts on a "
                 "phone so practice works alone, run lines in the car or at bedtime, and add the moves from "
                 "rehearsal, because acting it out makes the words stick. Ten minutes a day beats one long "
                 "session."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.event.show_nerves",
     "any": ["nervous", "scared", "anxious", "worried", "stage fright", "jitters", "butterflies", "terrified",
             "freaking out", "afraid"],
     "also": [["school play", "the play", "a play", "class play", "christmas play", "spring play", "musical",
               "nativity", "skit", "school show", "talent show", "pageant", "on stage", "audition", "auditions"],
              ["son", "daughter", "kid", "kids", "child", "my boy", "my girl", "he", "she", "i am in", "i have",
               "my first", "lead", "role", "part"]],
     "not": ["presentation", "speech", "interview", "date", "flight", "driving", "work", "job", "dog", "cat",
             "play date", "playdate", "play with", "plays with", "playing with", "video game*", "football",
             "soccer", "basketball", "baseball", "game day", "match"],
     "answers": ["Nerves before a show are normal, and they mean it matters. Run the whole part at home a few "
                 "times, in front of family and in costume if there is one, so it feels familiar, and practice a "
                 "calming trick for backstage: three slow breaths, in through the nose and out through the mouth. "
                 "Remind them the audience is on their side, and if a line slips, keep going, since almost nobody "
                 "notices."],
     "ask": "",
     "weight": 0.05},
    {"id": "education.event.no_part",
     "any": ["did not get the part", "did not get the role", "did not get cast", "did not get a part",
             "did not get the lead", "was not cast", "got cast in the chorus", "only got", "small part", "small role",
             "tiny part", "tiny role", "in the chorus", "in the ensemble", "understudy", "background role",
             "wanted the lead", "lost the part", "not the part", "not the role", "a tree", "minor role", "minor part"],
     "also": [_PLAY + ["audition", "auditions", "cast list", "casting", "cast"],
              ["upset", "crushed", "disappointed", "sad", "cried", "crying", "devastated", "heartbroken", "wants to quit",
               "what do i say", "what should i say", "what can i say", "comfort", "cheer him up", "cheer her up",
               "jealous", "embarrassed", "angry", "hurt", "unfair"]],
     "not": ["work", "job", "promotion", "costume", "game", "games", "match", "coach", "team", "bench", "minutes",
             "soccer", "basketball", "football", "baseball", "hockey", "video game*"],
     "answers": [_no_part],
     "ask": "",
     "weight": 0.1},
    {"id": "education.event.record_show",
     "any": ["record", "recording", "film", "filming", "video", "videos", "videotape", "take pictures",
             "take photos", "taking pictures", "taking photos", "photograph", "photographs", "livestream"],
     "also": [["school play", "the play", "musical", "nativity", "school concert", "concert", "recital",
               "performance", "school show", "assembly", "talent show", "christmas show", "spring show"],
              ["allowed", "can i", "okay", "ok", "rules", "permitted", "legal", "should i", "is it", "may i", "policy",
               "banned", "forbidden", "not allowed", "post", "posting", "share", "sharing"]],
     # Fixing the sound of a clip is music.concert.video_audio, not whether filming is allowed.
     "not": ["camera settings", "best camera", "which camera", "lens", "editing", "edit", "distort*", "crackl*",
             "muffled", "audio quality", "sound quality", "sounds terrible", "sounds bad", "better audio",
             "blown out", "clipping"],
     "answers": ["It depends on the school, so check the program or ask the office. Many allow photos and video for "
                 "family use but ask you not to post them, and licensed musicals often ban recording outright under "
                 "the rights agreement; some schools sell an official video instead. If you do film, stay seated, "
                 "skip the flash, dim your screen, and don't post other children without their parents' okay."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.event.grad_cap_secure",
     "any": ["cap", "caps", "graduation cap", "grad cap", "mortarboard", "mortar board"],
     "also": [["fall off", "falling off", "falls off", "fell off", "stay on", "stays on", "keep it on", "keep on",
               "slipping", "slips", "slide off", "secure", "bobby pin", "bobby pins", "pin it", "pins", "fit",
               "too big", "hold it", "attach", "wear it", "wear my", "how to wear", "hairstyle", "hair"],
              ["graduation", "grad", "commencement", "ceremony", "mortarboard", "tassel", "gown", "graduating"]],
     "not": ["decorate", "decorating", "decoration", "decorations", "design", "ideas", "baseball cap", "swim cap",
             "knee cap", "tooth", "teeth", "cap and trade", "salary cap"],
     "answers": ["Wear it flat and level, about an inch above your eyebrows, not tipped back, then cross four to six "
                 "bobby pins in an X through the inside band into your hair at the sides and back. A low ponytail or "
                 "bun sitting under the band gives the pins something to grip; for short or slippery hair, a thin "
                 "headband underneath or a strip of double-sided wig tape works. Try it on at home first."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.event.gown_keep_return",
     "any": ["return", "returning", "give back", "keep", "keeping", "rent", "rented", "rental", "reuse", "sell",
             "donate"],
     "also": [["cap and gown", "caps and gowns", "gown", "gowns", "graduation robe", "graduation robes",
               "regalia", "grad gown"],
              ["graduation", "grad", "commencement", "after", "ceremony", "school", "college", "university"]],
     "not": ["wedding", "bridesmaid", "prom dress", "hospital gown", "wrinkl*", "iron", "ironing", "steam",
             "clean", "wash", "warm", "cool", "under", "wear", "keep it on", "falling off", "fall off"],
     "answers": ["It depends on your school. Most high schools sell the cap and gown, so they're yours to keep, "
                 "along with the tassel. Universities more often rent the gown and hood, and those must go back "
                 "right after the ceremony, sometimes with a late fee. Check the order receipt or ask the "
                 "graduation office, and if you keep yours, some schools collect gowns to donate."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.event.grad_party_invites",
     "any": ["invitation", "invitations", "invites", "invite", "save the date", "save the dates"],
     "also": [["graduation party", "grad party", "graduation open house", "grad open house", "open house",
               "graduation celebration"],
              ["when", "how early", "how far in advance", "how soon", "how many weeks", "send", "sending", "mail",
               "what to say", "what to write", "wording", "word"]],
     "answers": ["Send them three to four weeks ahead, or five to six weeks if the party falls in May or June, when "
                 "families juggle several grad parties on the same weekends. Include the graduate's name and school, "
                 "the date, start and end time for an open house, the address and an RSVP by a week before. A "
                 "save the date in the spring helps relatives who travel."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.event.fundraiser_promo",
     "any": ["advertise", "advertising", "promote", "promoting", "spread the word", "get the word out",
             "get more people", "more people come", "more parents", "publicize", "publicise", "marketing", "turnout",
             "get people to come", "get people to donate", "raise more"],
     "also": [["fundraiser", "fundraisers", "fundraising", "fun run", "bake sale", "car wash", "raffle", "auction",
               "silent auction", "book fair", "carnival", "school event", "pta event", "pto event"]],
     "not": ["business", "my shop", "my store", "etsy", "instagram business"],
     "answers": ["Announce it everywhere parents already look: the school newsletter, parent app and class group "
                 "chats, plus flyers in backpacks and a sign at pickup. Post on the school's and local community "
                 "Facebook pages with a clear goal, like 'new library books', send reminders a week and a day "
                 "before, and ask kids to tell their families, since they're the best salespeople."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.event.race_practice",
     "any": ["sack race", "sack races", "potato sack", "egg and spoon", "three legged", "3 legged", "relay race",
             "relay races", "relay", "baton", "tug of war", "wheelbarrow race", "obstacle course", "running race",
             "sprint", "sprints", "race"],
     "also": [["sports day", "field day", "sport day", "sports carnival", "school", "class", "kindergarten"],
              ["practice", "practise", "practicing", "train", "training", "tips", "tip", "win", "faster", "better",
               "how", "help", "teach", "nervous", "trick", "technique", "at home", "prepare"]],
     "not": ["horse race", "car race", "nascar", "f1", "marathon", "5k", "10k", "half marathon", "race car",
             "rat race", "human race", "election", "arms race"],
     "answers": [_race],
     "ask": "",
     "weight": 0.15},
    {"id": "education.event.sports_day_nerves",
     "any": ["sports day", "field day", "sport day", "sports carnival", "athletics carnival", "swimming carnival"],
     "also": [["nervous", "anxious", "scared", "worried", "hates", "hate", "dreads", "dreading", "does not want",
               "not want to go", "come last", "comes last", "came last", "always last", "not sporty",
               "not athletic", "not very sporty", "slow", "lose", "losing", "embarrass*", "cry", "cries",
               "crying", "upset", "confidence"]],
     "not": ["had a field day", "have a field day", "having a field day"],
     "answers": ["Make it about having a go rather than winning: talk through what will happen on the day, practice "
                 "a couple of the races at home as silly games, and praise trying and finishing over placing. "
                 "Point out the team and fun events where nobody is singled out, plan a small treat afterward "
                 "whatever happens, and ask the teacher to pair them with a friend if that helps."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.event.sports_day_pack",
     "any": ["sports day", "field day", "sport day", "sports carnival", "athletics carnival"],
     "also": [["wear", "wearing", "bring", "pack", "packing", "send him", "send her", "lunch", "snack", "snacks",
               "sunscreen", "water bottle", "clothes", "shoes", "outfit", "dress", "what do i need",
               "what should i take"]],
     "not": ["had a field day", "have a field day", "having a field day"],
     "answers": ["Send them in the PE kit or their team or house color, comfy shorts or leggings, and well-fitted "
                 "sneakers, with sunscreen put on before school. Pack a named water bottle, a sun hat, a snack and a "
                 "spare top. If you're watching, bring a picnic blanket or folding chairs, water and something to "
                 "shade you, since most of the day is outside."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.event.photo_posing",
     "any": _SENIOR + ["photo session", "photo shoot", "photoshoot", "headshot", "headshots", "photos taken",
                       "pictures taken", "in front of the camera", "in front of a camera", "on camera"],
     "also": [["pose", "poses", "posing", "awkward", "natural", "naturally", "stiff", "smile", "smiling",
               "camera shy", "photogenic", "relaxed", "relax", "look good", "what to do with my hands"]],
     "not": ["dog", "cat", "pet", "baby", "newborn", "wedding party", "bridesmaid*", "groomsm*"],
     "answers": ["Stand with your weight on your back leg and your body angled a little away from the camera, with a "
                 "slight bend in your knees and elbows, then turn your face toward the lens with your chin pushed "
                 "slightly forward and down. Give your hands something to do, like a pocket, your hair or a "
                 "jacket. Breathe out just before the click and picture someone who makes you laugh for a real "
                 "smile; the stiffness fades after the first few minutes."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.event.senior_photo_when",
     "any": _SENIOR,
     "also": [["when", "what time", "time of year", "how early", "how soon", "schedule", "book", "booking", "cost",
               "costs", "how much", "price", "prices", "pay", "expensive", "afford", "budget", "prop", "props",
               "bring", "pack", "hair", "makeup", "make up", "nails", "skin", "acne"],
              ["senior", "seniors", "senior year", "graduating", "graduation", "grad", "yearbook", "12th grade",
               "class of"]],
     "not": ["wear", "wearing", "outfit", "outfits", "attire", "dress", "clothes", "where", "location",
             "locations", "spot", "spots", "pose", "poses", "posing"],
     "answers": [_senior],
     "ask": "",
     "weight": 0.1},
    {"id": "education.event.bake_sale_pricing",
     "any": ["bake sale", "bake sales", "bake stall", "cake sale", "cake stall"],
     "also": [["price", "prices", "pricing", "charge", "how much", "cost", "make money", "profit", "raise more",
               "earn", "sell for"]],
     "answers": ["Keep prices low and round, about $1 for a cookie or brownie, $2 for a cupcake or slice, and $8 to "
                 "$15 for a whole cake, pie or loaf, so nobody fumbles for change. Bundles such as a $5 box of six "
                 "move stock fast, a tip jar catches extra, and since the bakes are donated almost everything is "
                 "profit. Take card or app payments too, since many parents carry no cash."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.event.inclusive_party",
     "any": ["inclusive", "include everyone", "all holidays", "different holidays", "every holiday", "other holidays",
             "different religions", "different faiths", "different cultures", "do not celebrate christmas",
             "not celebrate christmas", "do not celebrate", "non religious", "not religious", "every family",
             "all families", "all the kids", "every kid", "every child"],
     "also": [["party", "parties", "celebration", "celebrations", "holiday", "holidays", "christmas", "winter"],
              ["class", "classroom", "school", "room parent", "students", "kids", "grade", "kindergarten",
               "preschool"]],
     "not": ["birthday", "wedding", "office", "work", "coworker*"],
     "answers": ["Make it a winter party instead of a holiday one: paper snowflakes, snowman crafts, cocoa or a "
                 "build-your-own snack, winter bingo and a snowy read-aloud. Leave out Santa, trees and religious "
                 "symbols, invite families to share a tradition of their own if they'd like, and check allergies "
                 "and any child who skips celebrations, with a quiet alternative ready."],
     "ask": "",
     "weight": 0.1},
]
