"""More occasions to dress for, in the style of occasions.py: gallery openings and museums,
networking events and client meetings, conferences and giving a talk, flights, rodeos, country
concerts and fairs, quinceaneras and sweet sixteens, South Asian weddings, wine tastings,
casinos, cookouts, pool and beach parties, rehearsal dinners and bachelorette parties, school,
and tips for a first formal event.

Every entry but the last needs a clothes word (GATE), so "I'm going to a networking event, how do
I start a conversation?" stays with the work files.
"""

from ._shared import has, has_phrase
from .occasions import GATE, NOT_CARE, NOT_WEDDING, _casual_item, _occasion


def _gallery(turn, ctx):
    item = _casual_item(turn)
    if item in ("jeans", "sneakers"):
        return ("Yes, neat dark " + item + " are fine for most galleries and museums; pair them with a nice shirt, "
                "knit or blazer and comfortable shoes, since you'll be on your feet.")
    if has(turn, ["museum", "museums"]) and not has(turn, ["gala", "opening", "benefit", "fundraiser", "party",
                                                          "event", "reception"]):
        return ("For a museum visit, wear comfortable walking shoes and easy layers, since galleries are often cool "
                "and you'll be on your feet for hours: jeans or chinos with a tee or sweater, or a casual dress with "
                "sneakers. Bring a small crossbody bag, as many museums make you check big bags and backpacks.")
    return ("Gallery openings call for smart casual with some personality: dark jeans or tailored trousers with a "
            "crisp shirt, a fine knit or a blazer, or a simple dress, plus one interesting piece like a bold color, "
            "an unusual jacket or statement jewelry. Black is the classic art-world choice, and wear comfortable "
            "shoes, since you'll stand for hours.")


def _conference(turn, ctx):
    if has(turn, ["speaking", "speaker", "speech", "presenting", "presentation", "present", "talk", "keynote",
                  "panel", "panelist", "stage"]):
        return ("Dress one notch above your audience: a suit or blazer with trousers, or a tailored dress, in solid "
                "colors like navy, blue, gray or burgundy, which look sharp on stage and on camera. Avoid busy "
                "patterns, noisy jewelry and anything you tug at, wear shoes you can stand in for an hour, and pick a "
                "waistband or lapel that can hold a clip-on mic. How formal is the event?")
    return ("Business casual is the safe default for most conferences: chinos or tailored trousers, a collared shirt, "
            "blouse or fine knit, and a blazer or cardigan you can take off, since meeting rooms swing between hot "
            "and cold. Wear broken-in, comfortable shoes for long days on your feet, and dress a notch up for "
            "evening receptions. Is it a corporate crowd or a more casual one?")


def _western(turn, ctx):
    return ("Go western and practical: bootcut or straight jeans, a plaid or pearl-snap shirt, a denim jacket or a "
            "flowy dress, and cowboy boots or sturdy boots you can walk on dirt and hay in. Add a cowboy hat or cap, "
            "sunglasses and sunscreen for outdoor events, and skip open-toe shoes and anything white you'd mind "
            "getting dusty.")


def _quince(turn, ctx):
    if has_phrase(turn, ["sweet 16", "sweet sixteen"]):
        return ("Most sweet 16 parties are dressy casual: a cute party dress, a skirt or nice trousers with a dressy "
                "top, or a jumpsuit for girls, and chinos or dark jeans with a button-down for guys. Check the invite "
                "for a theme or dress code, and wear shoes you can dance in.")
    return ("Treat a quinceanera like a semi-formal or cocktail party: a cocktail dress or dressy jumpsuit for women, "
            "and a suit or dress trousers with a dress shirt and tie for men; if there's a Mass first, cover your "
            "shoulders. Avoid white and the birthday girl's theme color unless the invite asks for it, and wear "
            "shoes you can dance in, since the party runs late.")


def _outdoor_party(turn, ctx):
    if has(turn, ["pool", "beach", "boat", "lake", "resort"]):
        return ("Wear your swimsuit with an easy cover-up, like a linen shirt, a kaftan, a sundress, or shorts and a "
                "tee, plus sandals or slides, sunglasses and a hat. Bring a dry outfit and a light layer for later, "
                "and pick a swimsuit you can move and sit comfortably in. Will you be swimming or mostly lounging?")
    if has_phrase(turn, ["fourth of july", "4th of july", "july 4th", "july fourth", "independence day"]):
        return ("Go casual and cool: shorts or a sundress, a linen shirt or tee, and sandals or sneakers, and work in "
                "red, white and blue if you like, like a navy top with white shorts or a striped shirt. Bring a hat, "
                "sunglasses and a light layer for the fireworks after dark. Is it at a park or someone's backyard?")
    return ("Keep it casual and cool: shorts or a sundress, a linen shirt, polo or tee, and sandals or sneakers you "
            "can walk on grass in. Bring sunglasses, a hat and a light layer for the evening, and skip white or "
            "anything delicate around the grill and the barbecue sauce. Is it a daytime or evening party?")


def _pre_wedding(turn, ctx):
    if has(turn, ["bachelorette", "bachelor", "hen", "stag"]):
        return ("Follow the organizer's theme first, since bachelorette weekends often have matching tees or a color "
                "for the group, with white usually saved for the bride. Otherwise pack one going-out outfit, like a "
                "dress or a nice top with jeans, comfortable shoes for walking between bars, and something casual "
                "for daytime activities. Is it a weekend away or one night out?")
    return ("Rehearsal dinners and engagement parties are usually cocktail or smart casual, a step below the "
            "wedding: a cocktail dress, jumpsuit or skirt and blouse for women, and a blazer with chinos or dress "
            "trousers, or a suit, for men. Avoid white unless you're the bride, and check the venue, since a "
            "backyard party is more relaxed than a restaurant. Where is it being held?")


BLACK_TIE_OPTIONAL = ["black tie optional", "black tie preferred", "black tie invited", "optional black tie",
                      "black tie is optional", "tuxedo optional", "tux optional"]
_BLACK_TIE_OPTIONAL = ("Black tie optional means a tuxedo is welcome but not required: men can wear a tux or a dark, "
                       "well-cut suit in navy, charcoal or black with a tie and polished shoes, and women a "
                       "floor-length gown, an elegant cocktail dress or dressy separates. Lean toward the formal end, "
                       "since many guests will be in black tie. Is it an evening event?")


ENTRIES = [
    {"id": "fashion.occasion.gallery",
     "ask": "",
     "any": ["art gallery", "art galleries", "gallery opening*", "gallery", "galleries", "art opening*", "art show*",
             "art exhibit*", "exhibition opening*", "exhibition", "art fair*", "museum", "museums", "art museum*",
             "art walk", "gallery event*"],
     "also": [GATE],
     "not": NOT_CARE + ["ticket*", "hours", "free days", "photo gallery", "image gallery", "my gallery",
                        "phone gallery", "gallery app", "gallery wall", "costume*"],
     "weight": 0.2,
     "answers": [_gallery]},

    {"id": "fashion.occasion.networking",
     "any": ["networking event*", "networking", "career fair*", "job fair*", "career expo*", "industry event*",
             "business event*", "business mixer*", "networking mixer*", "meetup*", "professional event*",
             "work event*", "company event*", "corporate event*", "work function*", "business dinner*",
             "client dinner*", "client meeting*", "business meeting*", "meeting with a client", "meeting a client",
             "meeting clients", "meet a client", "meet clients", "work dinner*", "team dinner*", "board meeting*"],
     "also": [GATE],
     "not": NOT_CARE + ["holiday party", "christmas party", "interview*", "costume*"],
     "weight": 0.2,
     "answers": ["Aim for business casual, one notch above the industry's everyday wear: tailored trousers or chinos, "
                 "a button-down shirt or blouse, an optional blazer and polished shoes. In finance, law or sales, wear "
                 "a suit; at a tech or creative meetup, dark jeans with a neat shirt or knit is fine. Choose shoes "
                 "you can stand in for hours and a jacket with a pocket for business cards. What industry is the event in?"]},

    {"id": "fashion.occasion.conference",
     "any": ["conference", "conferences", "convention", "conventions", "trade show*", "tradeshow*", "expo",
             "expos", "summit", "seminar*", "workshop*", "symposium*", "keynote*", "giving a talk", "give a talk",
             "speaking at", "public speaking", "give a speech", "giving a speech", "give a presentation",
             "giving a presentation", "presenting at", "ted talk*", "panel discussion*", "speak on a panel"],
     "also": [GATE],
     "not": NOT_CARE + ["parent teacher*", "comic con", "comic convention*", "comicon", "anime", "cosplay*",
                        "costume*", "fan convention*", "video conference*", "conference call*", "zoom",
                        "wedding", "toast", "best man", "maid of honor", "eulogy", "funeral"],
     "weight": 0.2,
     "answers": [_conference]},

    {"id": "fashion.occasion.flight",
     "any": ["flight", "flights", "plane", "planes", "airplane", "aeroplane", "long haul", "flying", "airport",
             "red eye", "redeye", "layover", "overnight flight", "long flight", "airport outfit*",
             "plane outfit*", "flight outfit*"],
     "also": [GATE],
     "not": NOT_CARE + ["mask", "masks", "face mask*", "pilot*", "flight attendant*", "cabin crew", "uniform*",
                        "fly fishing", "kite*", "drone*",
                        "destination", "when i land", "when i arrive", "trip to", "visiting", "in paris",
                        "in london", "in italy", "in japan", "weather",
                        # socks for a flight have their own answer (gear_wear.py)
                        "sock", "socks", "compression*"],
     "weight": 0.2,
     "answers": ["Wear soft, breathable layers: joggers or stretchy trousers, a cotton or merino tee, and a sweater, "
                 "hoodie or big scarf for the chilly cabin, plus slip-on shoes for security and compression socks on "
                 "long flights. Skip tight jeans, belts and heavy jewelry, and keep a jacket handy as a pillow or "
                 "blanket. How long is the flight?"]},

    {"id": "fashion.occasion.western",
     "ask": "",
     "any": ["rodeo", "rodeos", "country concert*", "country music concert*", "country festival*",
             "country music festival*", "stagecoach", "honky tonk*", "line dancing", "barn dance*", "hoedown*",
             "western theme*", "western themed", "western party", "cowboy theme*", "cowboy party", "stampede",
             "dude ranch*", "barn party"],
     "also": [GATE],
     "not": NOT_CARE + ["costume*", "salad*", "ranch dressing"],
     "weight": 0.2,
     "answers": [_western]},

    {"id": "fashion.occasion.quinceanera",
     "ask": "",
     "any": ["quinceanera*", "quincea era*", "quince", "quinces", "xv party", "sweet 16", "sweet sixteen"],
     "also": [GATE],
     "not": NOT_CARE + ["the birthday girl wear", "my daughter wear", "her dress", "court", "chambelan*",
                        "dama*", "gift*", "present*", "theme*"],
     "weight": 0.2,
     "answers": [_quince]},

    {"id": "fashion.occasion.south_asian_wedding",
     "any": ["indian wedding*", "hindu wedding*", "sikh wedding*", "pakistani wedding*", "bangladeshi wedding*",
             "desi wedding*", "south asian wedding*", "punjabi wedding*", "gujarati wedding*", "tamil wedding*",
             "nepali wedding*", "sri lankan wedding*", "mehndi*", "mehendi*", "sangeet*", "haldi", "nikah",
             "baraat", "indian", "hindu", "sikh", "pakistani"],
     "also": [GATE, ["wedding", "weddings", "mehndi", "mehendi", "sangeet", "haldi", "nikah", "baraat",
                     "reception", "ceremony"]],
     "not": NOT_WEDDING + NOT_CARE + ["red", "wear red", "wearing red"],
     "weight": 0.2,
     "answers": ["Go bright and festive: pink, orange, emerald, royal blue, purple or gold all look right, while black "
                 "and all-white are best avoided and red is usually the bride's color. Women can wear a saree, "
                 "lehenga or salwar kameez (borrowing one is welcome) or a colorful formal dress, and men a kurta or "
                 "a suit with a bright tie; bring a scarf to cover your head at a Sikh ceremony."]},

    {"id": "fashion.occasion.wine_tasting",
     "any": ["wine tasting*", "winery", "wineries", "vineyard*", "wine tour*", "brewery", "breweries",
             "beer tasting*", "distillery*", "whiskey tasting*", "whisky tasting*", "wine country", "napa",
             "sonoma"],
     "also": [GATE],
     "not": NOT_CARE + ["pair*", "food", "cheese"],
     "weight": 0.2,
     "answers": ["Go smart casual in breathable layers: a sundress or flowy midi, or chinos with a linen shirt or "
                 "polo, plus flat sandals, loafers or clean sneakers, since you'll walk on grass and gravel. Skip "
                 "white if you're tasting red wine, bring a light jacket for cool cellars, and leave strong perfume "
                 "at home, since it gets in the way of the tasting. Will you be outdoors for most of it?"]},

    {"id": "fashion.occasion.casino",
     "any": ["casino", "casinos", "vegas", "las vegas", "atlantic city", "monte carlo"],
     "also": [GATE],
     "not": NOT_CARE + ["costume*", "wedding", "show tickets"],
     "weight": 0.2,
     "answers": ["Most casinos are casual, so jeans and a nice top or polo are fine during the day, but dress up for "
                 "evening shows, upscale restaurants and clubs: dark jeans or trousers with a collared shirt and "
                 "leather shoes for men, and a dress or dressy top for women. Clubs often turn away sneakers, "
                 "athletic wear and shorts, and bring a layer for the chilly air conditioning. Are you planning a show too?"]},

    {"id": "fashion.occasion.outdoor_party",
     "any": ["bbq", "barbecue*", "barbeque*", "cookout*", "pool party", "pool parties", "backyard party",
             "backyard parties", "backyard wedding", "fourth of july", "4th of july", "july 4th", "july fourth",
             "independence day", "block party", "beach party", "beach parties", "beach day", "boat party",
             "boat day", "lake day", "lake party", "bonfire*", "pool day", "beach vacation", "beach trip",
             "beach holiday", "to the beach", "at the beach", "beach resort", "day at the beach"],
     "also": [GATE],
     "not": NOT_CARE + ["grill*", "recipe*", "food", "menu", "bring", "my baby", "toddler", "infant", "dog",
                        "costume*"],
     "weight": 0.2,
     "answers": [_outdoor_party]},

    {"id": "fashion.occasion.pre_wedding",
     "any": ["rehearsal dinner*", "engagement party", "engagement parties", "engagement dinner*",
             "bachelorette*", "bachelor party", "bachelor parties", "hen party", "hen do", "stag do",
             "welcome party", "welcome dinner*", "wedding shower*", "couples shower*"],
     "also": [GATE],
     "not": NOT_CARE + ["gift*", "present*", "games", "plan*", "theme ideas", "decorat*", "speech", "toast"],
     "weight": 0.2,
     "answers": [_pre_wedding]},

    {"id": "fashion.occasion.school",
     "any": ["school", "first day of school", "back to school", "high school", "middle school", "college",
             "campus", "university", "lecture*", "freshman year", "senior year"],
     "also": [GATE],
     "not": NOT_CARE + ["uniform*", "teacher*", "teaching", "graduation", "prom", "homecoming", "formal", "dance",
                        "interview*", "photo", "photos", "photograph*", "picture", "pictures", "portrait*", "headshot*",
                        "yearbook", "picture day", "pajama day", "spirit week", "costume*",
                        "field trip", "gym class", "pe class", "swim*", "yoga class*", "dance class*",
                        "ballet class*", "fitness class*", "spin class*", "workout class*", "cooking class*",
                        "class reunion*", "reunion", "dress code", "makeup", "make up", "nail polish", "hair", "jewelry",
                        "piercing*", "earrings", "tattoo*"],
     "weight": 0.1,
     "answers": [_occasion(
         "Go for comfortable, easy pieces you can layer: jeans, wide-leg trousers or a casual skirt with a fitted "
         "tee, a hoodie, cardigan or oversized flannel for chilly classrooms, and clean sneakers. For a first day, "
         "add one favorite piece, like a cool jacket or new shoes, so you feel confident, and check your school's "
         "dress code before you buy. Is it for high school or college?",
         "Usually yes: {item} are fine at most schools and colleges, as long as your dress code allows them. Keep "
         "them clean and pair them with a layer for chilly classrooms.")]},

    # Black tie optional: what to wear (beats the black tie entry's 0.79) and what it means.
    {"id": "fashion.occasion.black_tie_optional",
     "any": BLACK_TIE_OPTIONAL,
     "also": [GATE],
     "not": NOT_CARE,
     "weight": 0.2,
     "answers": [_BLACK_TIE_OPTIONAL]},
    {"id": "fashion.occasion.black_tie_optional_meaning",
     "any": BLACK_TIE_OPTIONAL,
     "not": NOT_CARE,
     "weight": 0.1,
     "answers": [_BLACK_TIE_OPTIONAL]},

    {"id": "fashion.occasion.first_formal",
     "any": ["formal event*", "formal occasion*", "formal dinner*", "formal party", "formal affair*",
             "fancy event*", "fancy dinner*", "formal function*", "black tie event*", "gala"],
     "also": [["first", "never been", "tips", "advice", "etiquette", "nervous", "prepare", "what to expect"]],
     "not": GATE + NOT_CARE + ["host*", "plan*", "organiz*", "menu", "recipe*", "invitation wording", "speech"],
     "answers": ["Check the invitation's dress code and dress a notch up rather than down: a dark suit and tie, or a "
                 "tuxedo for black tie, for men, and a cocktail dress or long gown for women, with shoes you've "
                 "broken in. Arrive on time, follow the host's lead on seating and toasts, use cutlery from the "
                 "outside in, and keep your phone away during dinner."]},
]
