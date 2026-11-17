"""Senior year and the graduation ceremony: what happens at the ceremony and rehearsal, what to wear
under the gown, what gown, hood and cord colors mean, why it's called commencement, senior
traditions, yearbook messages and senior quotes, what to wear for senior portraits and where to take
them, decorating the cap and graduation announcements. Caps and gowns, the tassel, throwing caps, hoods, the march, speeches and
parties are in graduation.py; outfits for photos and for guests are fashion entries."""

from .words import HOWTO

ENTRIES = [
    {"id": "education.graduation.ceremony",
     "any": ["graduation", "graduation ceremony", "graduation ceremonies", "commencement ceremony", "graduation day",
             "my graduation", "the ceremony", "graduation rehearsal", "commencement rehearsal", "walk at graduation",
             "walking at graduation", "walk the stage", "walking the stage", "cross the stage"],
     "also": [["expect", "happens", "what happens", "how long", "go like", "order", "nervous", "first time",
               "rehearsal", "how does", "how do", "what do i do", "what to do", "work", "last", "take"]],
     "not": ["speech", "speeches", "speaker", "wear", "wearing", "outfit", "dress", "gift", "gifts", "party",
             "parties", "photo", "photos", "pictures", "tickets", "invite", "announcement*", "tassel", "throw",
             "decorate", "fail", "failing", "credits", "requirements", "if i", "after graduation", "before graduation",
             "until graduation", "to graduate"],
     "answers": ["Most ceremonies run about two hours. Graduates line up and march in to 'Pomp and Circumstance', "
                 "then come welcome remarks and speeches, the reading of names as each graduate crosses the stage "
                 "for a diploma or diploma cover, and finally everyone moves their tassel from right to left "
                 "together. Rehearsal covers the lineup and where to walk, so arrive early and wear comfortable "
                 "shoes."],
     "ask": ""},
    {"id": "education.graduation.under_gown",
     "any": ["under my gown", "under the gown", "under my graduation gown", "under a graduation gown",
             "under my cap and gown", "under a cap and gown", "beneath my gown", "under the robe", "under my robe",
             "underneath my gown", "underneath the gown", "under graduation gowns", "under your gown",
             "graduation gown", "graduation gowns", "cap and gown", "grad gown", "gown", "robe"],
     "also": [["under", "underneath", "beneath"],
              ["wear", "wearing", "put on", "dress", "outfit", "outfits", "clothes", "what to"]],
     "not": ["wedding", "bridal", "bride", "bridesmaid*", "prom", "evening gown", "ball gown", "hospital",
             "bath robe", "bathrobe", "dressing gown", "night gown", "nightgown"],
     "answers": ["Wear something light, since gowns get hot: a simple dress, a skirt and top, or dress pants with a "
                 "shirt and maybe a tie, in neutral or dark colors that won't show through or clash. Keep hems shorter "
                 "than the gown, and choose shoes you can stand in and walk the stage in, like block heels, flats or "
                 "loafers."],
     "ask": ""},
    {"id": "education.graduation.colors",
     "any": ["colors", "colours", "color", "colour", "different colors", "colored"],
     "also": [["gown", "gowns", "regalia", "hood", "hoods", "cords", "cord", "stole", "stoles", "sashes"],
              ["mean", "meaning", "means", "represent", "represents", "signify", "stand for", "why", "symbol*",
               "significance"]],
     "not": ["school colors are", "what color is", "what color are", "match", "matching", "dress", "outfit"],
     "answers": ["Gowns and stoles usually come in the school's colors, while cords and stoles in other colors mark "
                 "honors and groups, like gold for honor societies or Latin honors. On a college hood, the lining "
                 "shows the university's colors and the velvet trim shows the field: white for arts, golden yellow "
                 "for science, light blue for education, drab (tan) for business, purple for law and green for "
                 "medicine."],
     "ask": ""},
    {"id": "education.graduation.cords",
     "any": ["honor cord*", "graduation cord*", "cords", "cord", "stoles", "stole", "medallion*", "sash", "sashes"],
     "also": [["graduation", "graduate", "graduates", "graduating", "commencement", "gown", "honor", "honors"],
              ["why", "wear", "wearing", "mean", "meaning", "earn", "get", "for", "what are", "what do"]],
     "not": ["extension cord*", "power cord*", "phone cord", "charger", "vocal cord*", "spinal cord", "umbilical",
             "colors", "colours", "color", "colour", "stolen", "buy", "where can i"],
     "answers": ["Cords, stoles and medallions show what a graduate achieved or belonged to: gold cords often mean "
                 "honor roll or Latin honors, and other colors mark the National Honor Society, a club, a language, "
                 "military service or volunteer hours. Each school sets its own colors and rules, so ask your "
                 "counselor or adviser which ones you've earned."],
     "ask": ""},
    {"id": "education.graduation.commencement_name",
     "any": ["commencement"],
     "also": [["why", "called", "name", "named", "mean", "meaning", "word", "means"]],
     "not": ["speech", "speeches", "address", "speaker", "what to wear", "wear"],
     "answers": ["Commencement means 'beginning'. The name comes from medieval universities, where finishing a degree "
                 "meant you could commence, or start, teaching as a master. Today it marks the start of life after "
                 "school, which is why speakers love the line that it's a beginning, not an end."],
     "ask": ""},
    {"id": "education.graduation.senior_traditions",
     "any": ["senior tradition*", "senior year tradition*", "traditions for seniors", "senior activities",
             "senior year activities", "senior year ideas", "fun senior", "senior class traditions",
             "senior year bucket list", "senior bucket list", "senior year fun", "senior week", "senior events",
             "things to do senior year", "things to do in senior year", "last year of high school"],
     "not": ["senior citizen*", "seniors center", "retire*", "elderly", "grandparent*", "older adults"],
     "answers": ["Popular senior-year traditions are a senior sunrise and sunset, painted parking spots, decorating "
                 "your graduation cap, college decision day where seniors wear their future school's shirt, a "
                 "harmless senior prank, prom, signing yearbooks, a senior trip or grad night, and a 'senior walk' "
                 "through the elementary school you went to."],
     "ask": "What does your school usually do?"},
    {"id": "education.graduation.yearbook",
     "any": ["yearbook*", "year book", "year books"],
     "also": [["write", "writing", "sign", "signing", "message", "messages", "say", "put in", "note", "notes"]],
     "not": ["quote", "quotes", "yearbook club", "yearbook committee", "yearbook staff", "yearbook class",
             "yearbook photo*", "yearbook picture*", "yearbook theme*", "make a yearbook", "design"],
     "answers": ["For a close friend, bring up a specific memory or inside joke and wish them luck with what's next. "
                 "For a classmate you know less, a quick 'So glad we had chemistry together, good luck at State!' "
                 "works, and classics like 'Stay cool' and 'Have a great summer' never fail. Sign with your full name "
                 "so they remember who you were in twenty years."],
     "ask": ""},
    {"id": "education.graduation.senior_quote",
     "any": ["senior quote*", "yearbook quote*", "quote for my yearbook", "quote for the yearbook",
             "quotes for my yearbook", "quote for my senior", "graduation quote*", "grad quote*", "quote for my cap",
             "quote for my graduation"],
     "answers": ["Good senior quotes are short and sound like you: a funny line ('I'd like to thank Google, Wikipedia "
                 "and whoever invented copy and paste'), a lyric or movie line you love, or a classic like Dr. "
                 "Seuss's 'Today is your day! You're off to great places!' Check your school's length limit, and skip "
                 "anything you'd cringe at in ten years."],
     "ask": "Do you want something funny or meaningful?"},
    {"id": "education.graduation.senior_photo_attire",
     # "senior photos/pictures" outfits are mostly fashion.occasion.photos (0.77+); this takes the class and
     # yearbook portrait shapes it misses ("our senior class photos... what's the usual attire?").
     "any": ["senior photo*", "senior picture*", "senior portrait*", "senior pics", "class photo*", "class picture*",
             "class portrait*", "yearbook portrait*", "senior session", "senior photoshoot", "senior photo shoot"],
     "also": [["wear", "wearing", "attire", "outfit", "outfits", "dress", "dressed", "clothes", "clothing",
               "dress code", "put on"],
              ["senior", "seniors", "senior year", "graduating", "graduation", "12th grade", "twelfth grade",
               "cap and gown"]],
     "not": ["where", "location", "locations", "spot", "spots", "poses", "makeup", "hair"],
     "answers": ["The formal senior portrait is usually taken in a cap and gown or in the photographer's drape, a "
                 "velvet wrap for girls and a tux top for boys, so wear a plain top underneath that won't peek out. "
                 "For extra shots, bring two or three outfits in solid colors: one casual that feels like you and "
                 "one dressier."],
     "ask": ""},
    {"id": "education.graduation.senior_photo_places",
     "any": ["senior photo*", "senior picture*", "senior portrait*", "senior pics", "senior photoshoot",
             "senior photo shoot", "senior session", "graduation photo*", "graduation picture*", "grad photo*",
             "grad pics", "cap and gown photo*", "cap and gown pictures"],
     "also": [["where", "location", "locations", "place", "places", "spot", "spots", "backdrop*", "setting",
               "settings", "ideas", "idea", "poses", "pose"]],
     "not": ["wear", "wearing", "outfit*", "clothes", "dress", "color*", "makeup", "hair"],
     "answers": ["Great senior photo spots are a park or botanical garden, an open field at golden hour (the hour "
                 "before sunset), a downtown street with brick walls or murals, your school or its football field, "
                 "and somewhere tied to your hobbies, like a music room, barn or ballpark. One location with two or "
                 "three backdrops keeps the session relaxed."],
     "ask": "What do you love doing outside school?"},
    {"id": "education.graduation.decorate_cap",
     "any": ["grad cap", "grad caps", "graduation cap", "graduation caps", "mortarboard", "mortarboards",
             "my cap", "cap decoration*", "cap design*", "cap ideas"],
     "also": [["decorat*", "design", "designs", "designing", "ideas", "idea", "glue", "paint", "painting",
               "personalize", "customize", "put on"]],
     "not": ["baseball", "hat", "hats", "snapback", "trucker", "beanie", "swim cap", "knee cap", "kneecap",
             "tooth", "teeth", "bottle", "gas cap", "hubcap", "spending cap", "budget"],
     "answers": ["Check your school's rules first, since some ban decorated caps. Sketch the design, cut a cardstock "
                 "square to fit the top, and decorate that with paint pens, flowers, photos, glitter or a quote about "
                 "your plans or your college, then attach it with double-sided tape or hot glue so the cap survives. "
                 "Leave the center button clear for the tassel."],
     "ask": "",
     # +0.15 (0.74) beats the party-decor answer of the occasions module (0.72) on "decorate my graduation cap".
     "weight": 0.15},
    {"id": "education.graduation.announcements",
     "any": ["graduation announcement*", "grad announcement*", "graduation invitation*", "graduation invite*",
             "grad invitation*", "grad invite*", "announcements for graduation", "invitations for graduation"],
     "also": [HOWTO + ["when", "send", "sending", "mail", "what to write", "write", "wording", "who",
                       "how many", "where", "order", "include"]],
     "answers": ["Send graduation announcements two to four weeks before the ceremony, or up to two weeks after if "
                 "you're only sharing the news. Include your full name, school, diploma or degree and date, plus "
                 "party details if you're inviting people. Order them through your school's supplier or a site like "
                 "Shutterfly or Minted, and send them to family, family friends and mentors."],
     "ask": ""},
]
