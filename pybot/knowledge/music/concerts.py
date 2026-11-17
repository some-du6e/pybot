"""Concert and orchestra asks the venues and entertainment entries leave open: how long an
orchestra concert lasts, what's in an orchestra, jazz clubs, what to pack for a music festival,
and the excitement of just getting tickets. What to wear is fashion.occasion.*; first concerts,
hearing and phone filming are the venues module's."""

ENTRIES = [
    {"id": "music.concert.orchestra_length",
     "any": ["orchestra concert*", "symphony concert*", "classical concert*", "orchestra performance*", "symphony",
             "orchestra", "philharmonic", "the symphony"],
     "also": [["how long", "last", "lasts", "length", "intermission", "hours", "minutes"]],
     "not": ["school", "kids", "children", "piano lessons", "practice"],
     "ask": "",
     "answers": ["Most orchestra concerts last about 1.5 to 2 hours with one 15 to 20 minute intermission. A typical "
                 "program has two or three pieces: an overture or shorter work, a concerto with a soloist, then a "
                 "symphony after the break."]},
    {"id": "music.concert.orchestra_instruments",
     "any": ["orchestra", "orchestras", "symphony orchestra"],
     "also": [["instrument*", "sections", "section", "families", "who plays", "what plays", "made up of"]],
     "not": ["learn*", "beginner*", "join*", "play in"],
     "ask": "",
     "answers": ["A symphony orchestra has four sections: strings (violins, violas, cellos and double basses, the "
                 "biggest group), woodwinds (flutes, oboes, clarinets and bassoons), brass (trumpets, French horns, "
                 "trombones and tuba) and percussion (timpani, drums and cymbals), often with a harp and piano. A full "
                 "orchestra has about 70 to 100 players."]},
    {"id": "music.concert.orchestra_size",
     "any": ["how many musicians", "how many players", "how many people", "how many members", "how big is",
             "how large is", "how big are", "size of", "number of musicians", "number of players"],
     "also": [["orchestra", "orchestras", "symphony", "symphony orchestra", "philharmonic"]],
     "not": ["seat*", "hall", "audience", "ticket*", "attend*", "watch*", "come to", "go to", "venue"],
     "ask": "",
     "answers": ["A full symphony orchestra has about 70 to 100 musicians: roughly 60 strings, plus woodwinds, brass "
                 "and percussion, all led by a conductor. Chamber orchestras are smaller, around 15 to 40 players, "
                 "and big works by Mahler or Strauss can call for more than 100."]},
    {"id": "music.concert.jazz_club",
     "any": ["jazz club*", "jazz bar*", "jazz lounge*", "jazz night", "jazz show"],
     "also": [["expect", "first time", "etiquette", "tips", "like", "going to", "never been", "how does",
               "what happens", "rules"]],
     "not": ["wear", "outfit", "dress"],
     "ask": "",
     "answers": ["Jazz clubs are relaxed and intimate: there's often a cover charge plus a one or two drink minimum, "
                 "sets last about an hour, and people talk quietly between songs rather than during them. It's "
                 "polite to clap after each solo, and smart casual clothes fit right in."]},
    {"id": "music.concert.jazz_club_wear",
     "any": ["jazz club*", "jazz bar*", "jazz lounge*", "jazz night", "jazz show", "jazz concert*", "jazz brunch"],
     "also": [["wear", "dress", "outfit", "dress code"]],
     "ask": "",
     "answers": ["Smart casual is perfect for a jazz club: dark jeans or trousers with a nice shirt, or a simple "
                 "dress, plus a blazer or light jacket for a dressier room. Clubs are usually dim and cozy, so "
                 "comfortable shoes and a layer for the air conditioning are all you need."]},
    {"id": "music.concert.festival_packing",
     "any": ["music festival*", "festival", "festivals"],
     "also": [["bring", "pack", "packing", "take with", "essentials", "packing list", "what do i need",
               "what should i take", "need to take"]],
     # "Can I bring my own food?" is the venues food-rules cell, not a packing list.
     "not": ["film festival*", "food festival*", "wine festival*", "book festival*", "beer festival*", "wear",
             "outfit", "own food", "outside food", "bring food", "food into", "own snacks", "outside drinks"],
     "ask": "",
     "answers": ["Pack a clear bag if the festival requires one, your ticket or wristband, ID, a refillable water "
                 "bottle, sunscreen, earplugs, a portable phone charger, a light rain poncho and shoes you can stand "
                 "in all day; for camping add a tent, sleeping bag and headlamp. Check the festival's banned-items "
                 "list before you go."]},
    {"id": "music.concert.got_tickets",
     "any": ["got tickets", "bought tickets", "scored tickets", "got tix", "just got tickets", "managed to get tickets",
             "finally got tickets", "got us tickets"],
     "also": [["band", "concert", "show", "tour", "singer", "artist", "see", "festival", "gig"]],
     "not": ["how do i", "how can i", "where can i", "where do i", "refund*", "scam*", "fake", "sell", "resell*",
             "lost", "cancel*", "movie", "game", "flight", "plane", "train"],
     "ask": "",
     "answers": ["That's exciting, seeing a favorite act live is the best! Check the venue's bag and camera rules "
                 "ahead of time, plan to arrive early for merch and a good spot, and bring earplugs and a charged "
                 "phone. Who are you going to see?"]},
    {"id": "music.concert.photography",
     "any": ["photo*", "picture*", "pics", "camera*", "shoot", "shooting", "film", "filming", "record video*"],
     "also": [["concert*", "gig", "gigs", "live show*", "live music", "on stage", "festival*", "performance*"]],
     # Whether filming is rude or a camera is allowed in is the venue's photos cell (venues/live_music.py).
     "not": ["ticket*", "allowed to bring", "how much", "price*", "sell", "selling", "photo booth*", "wedding*",
             "film festival*", "film fest*", "film screening*",
             "rude", "annoying", "etiquette", "polite", "allowed", "permitted", "banned", "policy", "bring",
             "whole concert", "whole show", "entire concert", "entire show"],
     "weight": 0.15,
     "ask": "",
     "answers": ["For concert photos, use a fast shutter speed (1/250 s or faster) to freeze movement and a wide "
                 "aperture like f/1.8 to f/2.8 for the low light, raise the ISO as needed and skip the flash, which "
                 "is usually banned. On a phone, tap the performer to set exposure, avoid digital zoom and shoot "
                 "bursts during the brightest stage lighting."]},
]
