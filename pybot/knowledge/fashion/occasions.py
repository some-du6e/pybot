"""What to wear to an occasion: funerals, black tie and formal events, cocktail and holiday
parties, dates, concerts and festivals, graduations, proms, weddings (as a guest), religious
services, daytime events, nights out, the theater and photo shoots.

Every entry needs the occasion (`any`) and a word about clothes (the WEAR group), so "I'm going
to a funeral, how do I comfort my friend?" stays out. A yes/no ask about something casual
("Can I wear jeans to a funeral?") gets a direct yes or no first. Job interviews, first days at
work and office dress codes belong to the work files; definitions of dress codes ("what does
black tie mean?") are glossary terms.
"""

from ._shared import WEAR, color_of, has, has_phrase

COLOR_ASK = ["what color", "what colors", "what colour", "what colours", "which color", "which colors",
             "color to wear", "colors to wear"]
# "I'm going to a funeral and I want to look respectful", "...a business meeting and I want to look
# polished": how the user wants to look asks what to wear. Only the person's look: "I want the tables
# to look elegant" is decor, so each goal needs "want to", "need to", "I" and the like before it.
_GOALS = ["look my best", "look presentable", "look sharp", "look sharper", "look dapper", "look polished",
          "look more polished", "look put together", "look more put together", "look stylish", "look more stylish",
          "look classy", "look respectful", "look chic", "look well dressed"]
_WHO = ["want to", "wants to", "need to", "like to", "trying to", "try to", "hoping to", "hope to", "help me",
        "make me", "i"]
LOOK_GOAL = [w + " " + g for w in _WHO for g in _GOALS] + ["dress well", "dress better", "dress nicely",
                                                            "dress appropriately", "be well dressed"]
# "my college wardrobe", "a wedding guest wardrobe": a wardrobe for the occasion is what to wear to it.
# "I'm going to a graduation as a guest. Is a sundress okay?": a garment named alone asks what to wear too.
# Whole names only: "polo" is also the sport, "maxi*" would match "maximize" and a bare "tie" a tied game.
# No polo shirts: "Planning to get a polo shirt for golf. Any tips?" is a buying ask (fashion.buy.guide_polo).
GARMENTS = ["sundress*", "dresses", "jumpsuit*", "romper*", "sandals", "flip flops", "chinos", "khakis", "pants",
            "trousers", "slacks", "button down*", "blouse*", "t shirt*", "need a tie", "wear a tie",
            "with a tie", "without a tie", "necktie*", "bow tie*", "boots", "loafers", "leggings", "hoodie*",
            "sweater*", "cardigan*", "maxi dress*", "maxi skirt*", "midi dress*", "midi skirt*", "miniskirt*",
            "mini skirt*", "tank top*", "crop top*"]
GATE = WEAR + COLOR_ASK + LOOK_GOAL + GARMENTS + ["wardrobe", "wardrobes"]

CASUAL = {"jeans": "jeans", "denim": "jeans", "shorts": "shorts", "sneakers": "sneakers", "trainers": "sneakers",
          "flip flops": "flip-flops", "sandals": "sandals", "t shirt": "T-shirts", "t shirts": "T-shirts",
          "tee": "T-shirts", "leggings": "leggings", "hoodie": "hoodies", "sweatpants": "sweatpants",
          "joggers": "joggers"}
SMART_CASUAL = ("jeans", "sneakers")      # the casual pieces a relaxed occasion can say yes to
BRIGHT = ("red", "pink", "yellow", "orange", "purple", "green", "blue")
MUTED = ("navy", "charcoal", "gray", "black", "brown")
MEN = ["man", "men", "male", "guy", "guys", "gentleman", "gentlemen", "husband", "boyfriend", "son"]
WOMEN = ["woman", "women", "female", "girl", "girls", "lady", "ladies", "wife", "girlfriend", "daughter"]
DRESS_NOUN = ["a dress", "what dress", "which dress", "dresses", "a gown", "skirt", "kind of dress", "type of dress",
              "style of dress", "dress is appropriate", "dress length", "maxi dress", "midi dress", "cocktail dress",
              "sundress", "my dress"]


def _casual_item(turn):
    """The casual piece a yes/no ask is about ("can I wear jeans to ..."), as a plural, or ""."""
    if turn.qtype != "yesno":
        return ""
    for word, shown in sorted(CASUAL.items()):
        if (" " + word + " ") in turn.padded:
            return shown
    return ""


def _gender(turn):
    """"men" or "women" when the message is about one of them (not both), else ""."""
    m = has(turn, MEN) or has_phrase(turn, ["men's", "mens"])
    w = has(turn, WOMEN) or has_phrase(turn, ["women's", "womens"])
    if m and not w:
        return "men"
    if w and not m:
        return "women"
    return ""


def _occasion(default, casual, bright=None, muted=None, items=None, men=None, women=None):
    """An answer that opens with yes or no for yes/no asks about casual pieces or colors. `casual`
    answers asks about the pieces in `items` (all of CASUAL when None, for a no). `men` and `women`
    answer asks about one of them ("what should men wear to ...")."""
    def answer(turn, ctx):
        item = _casual_item(turn)
        if item and casual and (items is None or item in items):
            return casual.replace("{item}", item)
        if turn.qtype == "yesno":
            c = color_of(turn)
            if c in BRIGHT and bright:
                return bright.replace("{color}", c)
            if c in MUTED and muted:
                return muted.replace("{color}", c)
        g = _gender(turn)
        if g == "men" and men:
            return men
        if g == "women" and women:
            return women
        return default
    return answer


def _wedding_guest(turn, ctx):
    if has(turn, ["beach", "tropical", "destination", "seaside", "island"]):
        return ("For a beach wedding, go light and breathable: a flowy sundress or maxi dress with flat sandals or "
                "wedges for women, and a linen or cotton suit, or chinos with a linen shirt, in tan, light gray or "
                "soft blue for men, with the tie optional. Skip stilettos, which sink into sand, and still avoid white.")
    if has(turn, ["courthouse", "elopement", "backyard", "intimate"]) or has_phrase(turn, _SMALL_WEDDING):
        return ("For a courthouse, city hall or small casual wedding, smart casual to cocktail is right: a nice "
                "sundress, a midi skirt or tailored trousers with a blouse for women, and chinos or dress trousers "
                "with a button-down and maybe a blazer for men, no tie needed. Skip white, jeans and sneakers.")
    if has(turn, ["church", "cathedral", "chapel", "catholic", "religious", "temple", "mosque", "synagogue",
                  "gurdwara"]):
        return ("For a church or religious ceremony, dress a little more modestly: shoulders covered with a cardigan, "
                "shawl or jacket and a hem at or below the knee for women, and a suit or a blazer with a tie for men. "
                "Some faiths ask women to cover their hair, so check with the couple if unsure, and avoid white.")
    if has(turn, ["outdoor", "outdoors", "outside", "garden", "barn", "rustic", "farm", "vineyard", "lawn", "park"]):
        return ("For an outdoor wedding, pick breathable fabrics like cotton, linen or chiffon and shoes that handle "
                "grass or gravel, like block heels, wedges or dressy flats instead of stilettos. Bring a light layer "
                "for the evening and sunglasses for the ceremony; men can wear a lighter suit in tan, gray or blue. "
                "Avoid white.")
    if has(turn, WOMEN) or has_phrase(turn, DRESS_NOUN):
        return ("A cocktail or midi dress, a dressy jumpsuit, or a skirt with a silk blouse suits most weddings, with "
                "heels, wedges or dressy flats. Go light and floaty for daytime, richer colors and fabrics for the "
                "evening, and floor-length only for black tie. Avoid white, ivory and anything too revealing.")
    if has(turn, MEN) or has_phrase(turn, ["for men", "a suit", "what suit"]):
        return ("A suit in navy, gray or charcoal with a dress shirt, a tie and leather shoes is right for most "
                "weddings; go lighter, like tan or light gray, for a summer or daytime one, and save the tuxedo for "
                "black tie. Check the dress code on the invitation, and avoid an all-white look.")
    if has(turn, ["evening", "night", "winter", "december", "january"]):
        return ("For an evening or winter wedding, dress a step up: a dark suit and tie, or a tuxedo if it's black "
                "tie, for men, and a cocktail or floor-length dress in a rich color or velvet, with a wrap or smart "
                "coat, for women. Jewel tones like emerald, burgundy and navy look great, and black is fine at night.")
    if has(turn, ["fall", "autumn", "september", "october", "november"]):
        return ("For a fall wedding, go for rich colors and slightly heavier fabrics: a midi dress in burgundy, "
                "emerald or rust with closed-toe heels and a wrap for women, and a navy, charcoal or brown suit, maybe "
                "in wool flannel, for men. Bring a layer for a chilly evening, and avoid white.")
    if has(turn, ["summer", "spring", "daytime", "morning", "afternoon", "brunch", "june", "july", "august"]):
        return ("For a daytime, spring or summer wedding, go light and bright: a floral or pastel midi dress, a "
                "sundress or a dressy jumpsuit with sandals or block heels for women, and a light gray, tan or blue "
                "suit, or chinos with a blazer, for men. Cotton and linen keep you cool, and avoid white.")
    return ("Check the invitation for the dress code first. Most weddings call for cocktail attire: a midi or "
            "knee-length dress, a dressy jumpsuit, or a skirt and silk top for women, and a suit or a blazer with "
            "dress trousers and a tie for men. Avoid white and ivory, and when unsure, dress up rather than down.")


# "What colors should I wear to a fall wedding?": the shades for the season or time of day, checked in
# order, so a beach wedding in summer gets the beach answer and a winter evening one the jewel tones.
_WEDDING_COLORS = [
    (["beach", "tropical", "destination", "seaside", "island", "coastal", "resort"],
     "For a beach wedding, go bright and breezy: coral, turquoise, aqua, lemon yellow and fuchsia, soft pastels "
     "like blush, lavender and mint, or a tropical floral, in light fabrics like chiffon or linen. Men look great "
     "in light gray, tan or soft blue linen. Skip white and ivory, which are for the bride."),
    (["winter", "wintertime", "december", "january", "february", "christmas", "evening", "night", "nighttime",
      "black tie"],
     "For a winter or evening wedding, go for deep jewel tones: emerald, sapphire, ruby, burgundy, plum and navy, "
     "in velvet, satin or with a touch of metallic, and black is fine at night. Men look sharp in navy, charcoal "
     "or black. Skip white and ivory, which are for the bride."),
    (["fall", "autumn", "september", "october", "november", "rustic", "barn", "vineyard", "harvest"],
     "Fall weddings suit rich, warm shades: burgundy, emerald, forest green, rust, mustard, plum, navy and "
     "chocolate brown, in fabrics like satin, crepe or velvet. For men, a navy, charcoal or brown suit with a "
     "burgundy or rust tie looks right. Skip white and ivory, which are for the bride."),
    (["spring", "springtime", "march", "april", "easter"],
     "Spring weddings suit soft pastels and florals: blush pink, lilac, mint, sage, powder blue and butter "
     "yellow, in light fabrics like chiffon or crepe. For men, a light gray, tan or mid-blue suit with a pastel "
     "tie fits the season. Skip white, ivory and cream, which are for the bride."),
    (["summer", "summertime", "june", "july", "august", "garden", "outdoor", "outdoors", "daytime", "morning",
      "afternoon", "brunch"],
     "Summer and daytime weddings call for light, bright colors: coral, fuchsia, cobalt, turquoise and lemon "
     "yellow, pastels like blush and lavender, and cheerful florals. Men can go for light gray, tan or light "
     "blue, in linen or cotton outdoors. Skip white, ivory and cream, which are for the bride."),
]
_WEDDING_COLORS_MEN = (
    "Navy, charcoal and mid-gray suits work for almost any wedding: go lighter, like tan, light gray or light blue, "
    "for a daytime or summer one, and darker for the evening. Add color with your tie or pocket square, like "
    "burgundy, green or a soft pastel, and skip an all-white look.")
_WEDDING_COLORS_ANY = (
    "Almost any color except white, ivory and cream, which are for the bride. Pastels, bright shades and florals "
    "suit daytime, spring and summer weddings, while jewel tones like emerald, navy, burgundy and plum suit "
    "evening, fall and winter ones, and black is fine at night. If the couple has a color theme, follow it. "
    "Is it a day or evening wedding?")


def _wedding_colors(turn, ctx):
    for words, answer in _WEDDING_COLORS:
        if has(turn, [w for w in words if " " not in w]) or has_phrase(turn, [w for w in words if " " in w]):
            return answer
    if _gender(turn) == "men" or has(turn, ["suit", "suits", "tux", "tuxedo"]):
        return _WEDDING_COLORS_MEN
    return _WEDDING_COLORS_ANY


_SMALL_WEDDING = ["city hall", "civil ceremony", "small wedding", "registry office", "town hall", "casual wedding",
                  "micro wedding", "simple wedding"]
# "We're invited to a cathedral wedding. What's appropriate for the ceremony?": attire, though no clothes word is
# named. Only the wedding entry takes these, since "what's appropriate to say at a funeral" is not attire.
_APPROPRIATE = ["what is appropriate", "what would be appropriate", "what is acceptable", "what is suitable",
                "appropriate attire", "appropriate for a", "appropriate for the"]
_NOT_CONDUCT = ["etiquette", "behav*", "bring", "give", "giving", "say", "card", "cards", "money", "cash", "amount",
                "rsvp", "plus one", "kids", "children", "photo*", "phone*", "drink*", "dance", "dancing", "music",
                "song*", "seat*", "arrive", "late", "leave"]


def _dressy_casual(turn, ctx):
    text = ("Dressy casual is a step above everyday and a step below cocktail: dark jeans or chinos with a "
            "button-down, polo or fine knit for men, and a casual dress, a skirt or good jeans with a dressy top for "
            "women, with loafers, boots or flats. Skip athletic wear, ripped jeans and flip-flops.")
    if has(turn, ["wedding", "weddings"]):
        text += " For a wedding, lean dressier: chinos instead of jeans, and a dress or jumpsuit."
    return text


def _black_tie(turn, ctx):
    if turn.qtype == "yesno" and has(turn, ["suit", "suits"]):
        return ("Only if the invitation says 'black tie optional' or 'formal'. True black tie means a tuxedo with a "
                "white formal shirt, a black bow tie and polished black shoes; if you can't rent one, a well-fitted "
                "black or midnight-navy suit with a white shirt and a dark tie is the closest substitute.")
    g = _gender(turn)
    if g == "men":
        return ("For men, black tie means a tuxedo: a black or midnight-navy dinner jacket with satin lapels and "
                "matching trousers, a white formal shirt, a black bow tie, a cummerbund or waistcoat if you like, and "
                "polished or patent black shoes with black socks.")
    if g == "women":
        return ("For women, black tie means a floor-length evening gown, or an elegant cocktail dress or dressy "
                "separates in a rich fabric, with heels, an evening bag and fine jewelry. Cotton day dresses and flat "
                "sandals are too casual.")
    return ("Black tie means a tuxedo for men: a black or midnight-navy dinner jacket and trousers, a white formal "
            "shirt, a black bow tie and polished black shoes. Women wear a floor-length evening gown, or an elegant "
            "cocktail dress or dressy separates, with heels and fine jewelry. 'Black tie optional' allows a dark suit "
            "and tie.")


# Care, repair and shopping asks about an outfit for an occasion belong to other entries.
NOT_CARE = ["stain*", "spill*", "spilled", "wash*", "clean*", "iron*", "wrinkl*", "shrink*", "shrunk", "smell*",
            "repair*", "sew*", "mend*", "alter*", "tailor*", "where to buy", "where can i buy", "where can i find",
            "where do i buy", "cost*", "price*", "how much", "afford*", "pack my", "packing", "accessoriz*", "accessoris*",
            "keep my dress", "keep the dress", "keep my outfit", "keep my suit", "dress looking", "outfit looking",
            "suit looking",
            # "What are the current trends for resort wear?" asks what is in (pybot/trends), not the dress code
            "trend", "trends", "trending", "in style", "in fashion", "in vogue", "on trend", "latest styles",
            "current styles"]

_BUSINESS = {
    ("formal", "men"): "For men, business attire means a matching suit in navy, charcoal or gray, a white or light "
                       "blue dress shirt, a conservative silk tie, a leather belt and polished dark dress shoes like "
                       "oxfords, with dark socks that match the trousers.",
    ("formal", "women"): "For women, business attire means a tailored pantsuit or skirt suit, or a sheath dress with a "
                         "blazer, in navy, black, gray or another neutral, with a simple blouse, closed-toe pumps or "
                         "smart flats and minimal jewelry. Skirts should reach about the knee.",
    ("casual", "men"): "For men, business casual means chinos or dress trousers with a collared shirt or polo, an "
                       "optional blazer or sweater, and loafers, derbies or clean leather shoes, with no tie needed. "
                       "Skip jeans, T-shirts and sneakers unless your office allows them.",
    ("casual", "women"): "For women, business casual means tailored trousers, a knee-length skirt or a simple dress "
                         "with a blouse, a fine knit or a cardigan, and flats, loafers or low heels. A blazer smartens "
                         "it up, while leggings and flip-flops are usually out.",
    ("smart", "men"): "For men, smart casual means dark jeans or chinos with an oxford shirt, a polo or a fine knit, an "
                      "optional blazer, and loafers, desert boots or clean leather sneakers.",
    ("smart", "women"): "For women, smart casual means dark jeans or tailored trousers with a blouse or a fine knit, or "
                        "a midi skirt or casual dress, maybe a blazer, and loafers, ankle boots, ballet flats or clean "
                        "sneakers.",
}


# "I'm going to a job interview. What is business attire for men?": say whether it suits one.
_FOR_INTERVIEW = {
    "formal": "For an interview it's the safest choice, and navy or charcoal with a white shirt rarely goes wrong; "
              "at a casual company, a blazer with chinos is enough.",
    "casual": "It suits most office interviews, and when in doubt, dress one step up.",
    "smart": "It suits an interview at a relaxed company; add a blazer if you're unsure.",
}


def _business(turn, ctx):
    g = _gender(turn)
    if has_phrase(turn, ["smart casual"]):
        code = "smart"
    elif has_phrase(turn, ["business casual"]):
        code = "casual"
    else:
        code = "formal"
    if not g:
        return ""
    if has(turn, ["interview", "interviews", "interviewing"]):
        return _BUSINESS[(code, g)] + " " + _FOR_INTERVIEW[code]
    return _BUSINESS[(code, g)]


NOT_WEDDING = ["wedding dress*", "wedding gown*", "bride", "brides", "bridal", "bridesmaid*", "groom", "grooms",
               "groomsmen", "my wedding", "our wedding", "my own wedding", "plan* a wedding", "plan* my wedding",
               "keep my suit", "looking good", "look good", "wrinkl*", "clean*", "iron*", "steam*", "stain*",
               "spill*", "care for", "take care", "maintain*", "store", "pack", "packing", "tie", "ties", "necktie*",
               "bow tie*", "gift*", "present", "speech", "toast", "budget", "rent", "renting", "afford", "watch",
               "watches", "wristwatch*", "shoe", "shoes", "footwear", "heels", "flats", "loafers", "oxfords",
               "pumps", "wedges", "sock", "socks", "pocket square*", "belt", "belts", "cufflink*", "tie clip*",
               "tie bar*", "boutonniere*"]

ENTRIES = [
    {"id": "fashion.occasion.funeral",
     "ask": "",
     "any": ["funeral", "funerals", "memorial service*", "memorial", "celebration of life", "a wake", "the wake",
             "burial", "graveside service"],
     "also": [GATE],
     "not": ["plan* a funeral", "plan* the funeral", "cost*", "speech", "eulogy", "flowers", "card",
             "memorial day", "in the wake"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "Stick to dark, muted colors like black, navy, charcoal or dark gray. Men can wear a dark suit, or dress "
         "trousers and a blazer, with a white or light shirt and a plain tie; women a modest dress, or a skirt or "
         "trousers with a blouse or cardigan, and closed-toe shoes. Skip bright colors and loud patterns unless the "
         "family asks for them.",
         "Usually not: {item} are too casual for most funerals. Dark dress trousers or a skirt with a plain shirt, "
         "blouse or sweater, in black, navy or gray, shows respect, unless the family has said casual dress is "
         "welcome.",
         bright="It's best to skip {color} unless the family has asked guests to wear color, as some celebrations "
                "of life do. Black, navy, charcoal and dark gray are the respectful choices, with a muted accent at "
                "most.",
         muted="Yes, {color} is fine for a funeral: dark, muted colors like black, navy, charcoal and gray are all "
               "respectful. Pair it with a white or light shirt or blouse, simple accessories and closed-toe shoes.")]},

    {"id": "fashion.occasion.black_tie",
     "ask": "",
     "any": ["black tie", "white tie", "tuxedo", "tuxedos", "tux", "gala", "galas", "ball gown*", "evening gown*",
             "a ball", "charity ball", "masquerade ball"],
     "also": [GATE],
     "not": ["rent", "renting", "buy", "buying", "cost*", "price*", "how much", "clean*", "wash*", "basketball",
             "football", "soccer", "ball game"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_black_tie]},

    {"id": "fashion.occasion.formal",
     "ask": "Is it an evening event?",
     "any": ["formal event*", "formal occasion*", "formal dinner*", "formal party", "formal parties", "formal affair*",
             "formal function*", "formal wear", "formalwear", "formal attire", "formal outfit*", "something formal",
             "dressy event*", "fancy event*", "awards ceremony", "award ceremony", "awards dinner", "banquet*",
             "charity dinner*", "charity event*", "fundraiser*", "formal reception"],
     "also": [GATE],
     "not": ["business formal", "formal business", "interview*", "office", "work", "rent", "renting"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "For a formal event, men should wear a dark suit in navy, charcoal or black with a crisp white shirt, a silk "
         "tie and polished leather shoes, or a tuxedo if the invitation says black tie. Women can wear a floor-length "
         "gown, an elegant cocktail dress or a tailored dressy jumpsuit with heels. Keep accessories refined and "
         "everything pressed.",
         "No, {item} are too casual for a formal event. Go for a dark suit with a dress shirt and tie, or an elegant "
         "dress or dressy jumpsuit, with polished shoes.",
         men="For a formal event, men should wear a dark suit in navy, charcoal or black with a crisp white shirt, a "
             "silk tie, a leather belt and polished oxfords, or a tuxedo if the invitation says black tie. Make sure "
             "the suit fits well and is pressed.",
         women="For a formal event, women can wear a floor-length gown, an elegant cocktail dress or a tailored dressy "
               "jumpsuit, with heels or dressy flats, an evening bag and refined jewelry. Floor-length is safest if the "
               "invitation says black tie.")]},

    {"id": "fashion.occasion.cocktail",
     "ask": "Is it a daytime or evening event?",
     "any": ["cocktail party", "cocktail parties", "cocktail attire", "cocktail event*", "cocktail hour",
             "semi formal", "semiformal", "dinner party", "dinner parties", "engagement party",
             "anniversary party", "rehearsal dinner", "evening party", "evening reception"],
     "also": [GATE],
     "not": ["recipe*", "menu", "food", "drinks to serve", "host*", "plan*", "guest list", "games"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "Cocktail or semi-formal attire means a knee-length or midi dress, a dressy jumpsuit, or a silky top with a "
         "skirt or tailored trousers and heels for women, and a dark suit, or a blazer with dress trousers, a "
         "collared shirt and leather shoes for men, with the tie optional. It's a step up from business casual but "
         "less formal than black tie.",
         "Usually not: {item} are too casual for cocktail or semi-formal dress. Tailored trousers or a skirt with a "
         "smart top, or a blazer and collared shirt, keep it relaxed but dressy.",
         men="For cocktail or semi-formal attire, men should wear a dark suit, or a blazer with dress trousers, a "
             "collared dress shirt and leather shoes; a tie is optional, and a pocket square adds polish.",
         women="For cocktail or semi-formal attire, women can wear a knee-length or midi dress, a dressy jumpsuit, or a "
               "skirt or tailored trousers with a silky top, with heels or dressy flats and statement jewelry.")]},

    {"id": "fashion.occasion.holiday_party",
     "ask": "Do you know how dressy it is?",
     "any": ["holiday party", "holiday parties", "christmas party", "christmas parties", "office party",
             "holiday outfit*", "christmas outfit*", "festive outfit*", "holiday look*",
             "office christmas party", "work party", "work christmas party", "company party", "company holiday party",
             "end of year party", "new year eve", "new years eve", "new year party", "new years party", "nye party"],
     "also": [GATE],
     "not": ["recipe*", "menu", "food", "games", "host*", "plan*", "gift*", "secret santa"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "Go festive but polished: a jewel-tone or velvet dress, a sequined or satin top with tailored trousers, or "
         "a dark suit or blazer with a nice shirt or fine-knit sweater. For an office party, keep hemlines and "
         "necklines work-appropriate, and add one sparkly or metallic accessory for fun.",
         "Dark, neat {item} can work for a casual office get-together, but for a holiday party, dress them up with a "
         "blazer or a sparkly or velvet top and smart shoes, or choose tailored trousers instead.", items=SMART_CASUAL)]},

    {"id": "fashion.occasion.restaurant",
     "ask": "Is it for a special occasion?",
     "any": ["fancy restaurant*", "nice restaurant*", "upscale restaurant*", "fine dining", "expensive restaurant*",
             "michelin", "steakhouse"],
     "also": [GATE],
     "not": NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "Smart casual to semi-formal is the safe bet: dress trousers or dark jeans with a button-down shirt and a "
         "blazer, or a dress, or a nice top with a skirt or trousers, with leather shoes, loafers or heels. Check "
         "the restaurant's website, since some fine-dining places still require jackets for men.",
         "Dark, neat {item} are fine at many upscale restaurants if you dress them up with a collared shirt or "
         "blouse, a blazer and leather shoes, but check the website, since some still require jackets.", items=SMART_CASUAL)]},

    {"id": "fashion.occasion.date",
     "ask": "Where are you going on the date?",
     "any": ["first date", "a date", "date night", "dinner date", "coffee date", "lunch date", "second date",
             "blind date", "our anniversary", "anniversary dinner", "valentine*"],
     "also": [GATE],
     "not": ["save the date", "due date", "release date", "expiration date", "up to date", "date of birth",
             "gift*", "where to go", "date ideas", "date night ideas", "things to do", "what to do", "restaurant",
             "plan*"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "Wear something you feel confident and comfortable in, one notch smarter than everyday: dark jeans or "
         "chinos with a nice shirt or knit, or a simple dress or a pretty top with jeans, plus clean shoes and a "
         "jacket. Match the venue, relaxed for coffee or a walk and dressier for a nice restaurant, and skip "
         "anything brand new you haven't tested for comfort.",
         "Yes, well-fitting dark {item} are a great date choice. Dress them up with a crisp shirt, a nice top or a "
         "fitted knit, clean shoes and a jacket, and go a notch dressier for a fancy restaurant.", items=SMART_CASUAL)]},

    {"id": "fashion.occasion.concert",
     "ask": "Who are you going to see?",
     "any": ["concert", "concerts", "a gig", "music festival*", "festival", "festivals", "rave", "raves",
             "coachella", "glastonbury", "lollapalooza", "rock show", "outdoor show"],
     "also": [GATE],
     "not": ["film festival*", "food festival*", "beer festival*", "wine festival*", "diwali", "holi",
             "religious", "cultural", "christmas", "renaissance", "orchestra", "symphony", "classical", "pack",
             "packing", "bring", "earplug*", "ear plug*", "ear protection", "earpiece*", "ear piece*",
             "in ear*", "ear monitor*"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "Go for comfortable layers you can stand and dance in: jeans or shorts, a band tee or simple top, a light "
         "jacket or flannel you can tie around your waist, and broken-in closed-toe shoes or boots. Carry a small "
         "crossbody bag, and add a hat and sunscreen for outdoor shows or an extra layer for after dark.",
         "Yes, {item} are perfect for a concert. Pair them with a band tee or simple top, a light layer for later "
         "and comfortable closed-toe shoes you can stand in for hours.", items=SMART_CASUAL)]},

    {"id": "fashion.occasion.graduation",
     "ask": "Is the ceremony indoors or outdoors?",
     "any": ["graduation", "graduations", "graduation ceremony", "commencement", "convocation", "graduation party"],
     "also": [GATE],
     "not": ["interview*", "job*", "office", "gift*", "speech", "cap and gown rental", "decorate"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "Smart casual to semi-formal is right for a graduation: a sundress, a skirt and blouse or dressy trousers "
         "for women, and chinos or dress trousers with a button-down shirt, plus a blazer or tie if you like, for "
         "men. If you're the graduate, wear something light under the gown and comfortable shoes you can walk "
         "across the stage in.",
         "Neat, dark {item} can pass at a casual party, but for the ceremony itself, chinos or dress trousers with a "
         "button-down, or a dress or skirt and blouse, look more respectful in photos.", items=SMART_CASUAL)]},

    {"id": "fashion.occasion.prom",
     "ask": "Do you have a color in mind?",
     "any": ["prom", "proms", "homecoming", "formal dance", "school dance*", "winter formal", "spring formal",
             "senior ball", "school formal", "military ball"],
     "also": [GATE],
     "not": ["ask* her", "ask* him", "date to", "promise", "promote", "promotion"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "Most people wear a floor-length or cocktail-length gown, or a tux or a slim dark suit with a tie or bow tie. "
         "Pick a color you love, coordinate your corsage or boutonniere with your date if you like, and break in your "
         "shoes beforehand, since you'll dance for hours. Renting a tux or buying a gown second-hand saves money.",
         "Not usually: {item} are too casual for most dances unless the theme is casual. A cocktail dress, a suit or a "
         "tux is the norm, but a dressy jumpsuit or smart separates are fine too.")]},

    {"id": "fashion.occasion.wedding_guest",
     "any": ["wedding", "weddings", "wedding guest*", "wedding reception", "wedding ceremony"],
     "also": [GATE + _APPROPRIATE],
     "not": NOT_CARE + NOT_WEDDING + _NOT_CONDUCT + ["wear white", "wearing white", "white dress", "wear black", "wearing black", "black dress",
                           "jeans", "denim", "wear red", "wearing red", "red dress"],
     "weight": 0.2,
     "answers": [_wedding_guest]},

    {"id": "fashion.occasion.wedding_white",
     "any": ["wear white", "wearing white", "in white", "white dress", "white outfit", "all white", "wear ivory",
             "wear cream", "white suit"],
     "also": [["wedding", "weddings", "wedding guest*"]],
     "not": ["bride", "bridal", "my wedding", "our wedding", "wedding dress*", "wedding gown*"] + NOT_CARE,
     "weight": 0.2,
     "answers": ["It's best not to: white, ivory and cream are traditionally saved for the bride, and very pale "
                 "outfits can read as white in photos. Choose any other color, or a print where white isn't "
                 "the main shade, unless the couple has asked guests to wear white."]},

    {"id": "fashion.occasion.wedding_black",
     "any": ["wear black", "wearing black", "in black", "black dress", "all black", "black outfit", "a black suit"],
     "also": [["wedding", "weddings", "wedding guest*"]],
     "not": ["black tie", "bride", "bridal", "my wedding", "our wedding", "tie", "ties", "necktie*", "shoes",
             "keep my suit", "wrinkle*", "clean*"] + NOT_CARE,
     "weight": 0.2,
     "answers": ["Yes, black is fine at most weddings today, especially evening and formal ones, and a black "
                 "cocktail dress or a black suit looks elegant. For a daytime or summer wedding, brighten it with "
                 "colorful accessories, and check the dress code, since a few traditions see black as mourning."]},

    {"id": "fashion.occasion.wedding_jeans",
     "any": ["jeans", "denim"],
     "also": [["wedding", "weddings", "wedding guest*", "wedding reception"]],
     "not": ["bride", "my wedding", "our wedding", "denim jacket"] + NOT_CARE,
     "weight": 0.2,
     "answers": ["Usually not: jeans are too casual for most weddings, even relaxed ones, unless the couple says "
                 "the dress code is casual. Chinos or dress trousers with a nice shirt and a blazer, or a simple "
                 "sundress or midi skirt, look relaxed but still respectful."]},

    {"id": "fashion.occasion.wedding_red",
     "any": ["wear red", "wearing red", "red dress", "red outfit", "in red"],
     "also": [["wedding", "weddings", "wedding guest*"]],
     "not": ["bride", "my wedding", "our wedding"] + NOT_CARE,
     "weight": 0.2,
     "answers": ["Usually yes: red is fine at most Western weddings, especially in a classic cut. At Chinese, Indian "
                 "and some other weddings red is the bride's color, so skip it there unless the couple says "
                 "otherwise; a deeper shade like burgundy or red accessories are a safe middle ground."]},

    # "I'm going to a fall wedding. What colors should I wear?": shades for the season or time of day.
    # The color of a tie, shirt, shoes or socks for a given suit stays with styling.py and outfits.py.
    {"id": "fashion.occasion.wedding_colors",
     "ask": "",
     "any": COLOR_ASK + ["which colour", "which colours", "colour to wear", "colours to wear", "best color",
                         "best colors", "best colour", "best colours", "what shade", "what shades", "which shade",
                         "which shades", "popular colors", "popular colours", "colors are popular",
                         "colours are popular", "colors are in", "colors are appropriate", "color is appropriate",
                         "colors are acceptable", "colored dress", "coloured dress", "color dress", "colour dress",
                         "colors for a", "colours for a", "guest colors", "guest colours"],
     "also": [["wedding", "weddings", "wedding guest*", "wedding reception", "wedding ceremony"]],
     "not": NOT_CARE + ["bride", "brides", "bridal", "bridesmaid*", "groom", "grooms", "groomsmen", "my wedding",
                        "our wedding", "my own wedding", "plan* a wedding", "plan* my wedding", "theme", "themes",
                        "decor*", "decorat*", "centerpiece*", "flower*", "bouquet*", "cake", "invitations",
                        "table*", "napkin*", "balloon*", "color scheme", "colour scheme", "tie", "ties",
                        "necktie*", "bow tie*", "shirt", "shirts", "shoe", "shoes", "heels", "sock", "socks",
                        "belt", "belts", "pocket square*", "cufflink*", "watch", "nail*", "makeup", "lipstick",
                        "hair", "eyeshadow", "go with", "goes with", "match", "matches", "pair with"],
     "weight": 0.2,
     "answers": [_wedding_colors]},

    {"id": "fashion.occasion.dressy_casual",
     "ask": "",
     "any": ["dressy casual", "casual chic", "elevated casual", "dressy but casual"],
     "also": [GATE],
     "not": NOT_CARE,
     "weight": 0.2,
     "answers": [_dressy_casual]},

    {"id": "fashion.occasion.religious",
     "ask": "",
     "any": ["church", "mass", "temple", "mosque", "synagogue", "religious service*", "worship service",
             "bar mitzvah", "bat mitzvah", "christening", "baptism", "first communion", "easter service",
             "sunday service", "gurdwara"],
     "also": [GATE],
     "not": ["wedding", "funeral", "history", "built", "architecture"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "Dress neatly and modestly: trousers or a knee-length skirt or dress with a blouse, sweater or collared "
         "shirt suits most churches and synagogues, with shoulders covered and nothing too short or low-cut. Mosques "
         "and many temples also ask you to cover your arms and legs, women to cover their hair, and everyone to "
         "remove shoes, so bring a scarf.",
         "It depends on the place: many churches are relaxed about neat, dark {item}, but for a ceremony, a formal "
         "service or a mosque or temple, trousers or a long skirt with a modest top is the respectful choice.", items=SMART_CASUAL)]},

    {"id": "fashion.occasion.daytime",
     "ask": "Do you know how dressy it is?",
     "any": ["baby shower*", "bridal shower*", "brunch", "garden party", "garden parties", "tea party",
             "afternoon tea", "high tea", "luncheon", "kentucky derby", "derby party", "day party", "picnic"],
     "also": [GATE],
     "not": ["recipe*", "menu", "food", "games", "host*", "plan*", "gift*", "guest list", "decorat*", "theme*"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "Daytime events like a shower, brunch or garden party call for smart casual: a sundress, a midi skirt or "
         "nice trousers with a blouse for women, and chinos with a button-down or polo for men. Light colors and "
         "florals suit the mood, and flats, block heels or wedges are easier than stilettos on grass.",
         "Yes, neat {item} are fine for a relaxed daytime event. Dress them up with a pretty blouse, a button-down or "
         "a light blazer and nice flats or loafers.", items=SMART_CASUAL)]},

    {"id": "fashion.occasion.night_out",
     "ask": "Where are you headed?",
     "any": ["night out", "nightclub", "nightclubs", "clubbing", "the club", "a club", "dance club", "bar hopping",
             "girls night", "girls night out", "a bar", "the bar", "rooftop bar", "going out tonight",
             "going out outfit*", "going out clothes", "going out look*", "going out top*"],
     "also": [GATE],
     "not": ["book club", "golf", "country club", "chess club", "running club", "club meeting", "club soda",
             "chocolate bar", "granola bar", "bar exam", "mitzvah"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "Pair one standout piece with simple basics: dark jeans or leather trousers with a silky top or a sharp "
         "shirt, or a slip dress or little black dress, plus a jacket and shoes you can stand in all night. Check "
         "the dress code first, since many clubs turn away sneakers, sportswear and shorts.",
         "Dark, fitted {item} are fine at most bars, but many clubs turn away sneakers, shorts and sportswear, so "
         "pair them with a sharp top and leather shoes or boots, and check the dress code.", items=SMART_CASUAL)]},

    {"id": "fashion.occasion.party",
     "ask": "Is there a theme or dress code?",
     "any": ["party", "parties", "birthday party", "house party", "housewarming"],
     "also": [GATE],
     "not": ["costume*", "halloween", "theme*", "themed", "kids party", "child*", "toddler*", "my son", "my daughter",
             "recipe*", "food", "menu", "games", "host*", "plan*", "gift*", "decorat*", "guest list", "political",
             "pool party", "pool parties", "third party"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "For most parties, aim for smart casual with one fun piece: dark jeans or nice trousers with a silky top, a "
         "patterned shirt or a fitted knit, or a simple dress, plus a jacket and shoes you can stand in for hours. "
         "Check the invite or ask the host about a dress code or theme, and dress up a notch for evening parties.",
         "Yes, dark, well-fitting {item} are fine for most parties. Dress them up with a nice top or shirt, a jacket "
         "and clean shoes, or ask the host if it's dressier.", items=SMART_CASUAL)]},

    {"id": "fashion.occasion.theater",
     "ask": "What are you going to see?",
     "any": ["theater", "theatre", "the opera", "opera", "ballet", "symphony", "broadway", "a play", "a musical",
             "the orchestra", "philharmonic", "west end", "classical concert"],
     "also": [GATE],
     "not": ["home theater", "movie theater", "movie theatre", "cinema", "ticket*", "costume*", "dancer*",
             "ballet class*", "ballet shoes", "leotard*", "play date*", "playdate*"] + NOT_CARE,
     "weight": 0.2,
     "answers": [_occasion(
         "Smart casual is fine for most performances today: dark jeans or trousers with a nice shirt or sweater, or "
         "a dress or skirt, and comfortable smart shoes. Dress up a notch for the opera, the ballet, opening nights "
         "and evening galas, with a suit or a cocktail dress, and bring a light layer, since theaters are often "
         "chilly.",
         "Yes, neat dark {item} are fine at most theaters today; pair them with a nice shirt, blouse or sweater and "
         "smart shoes, and dress up more for the opera or an opening night.", items=SMART_CASUAL)]},

    {"id": "fashion.occasion.photos",
     "ask": "Will the photos be indoors or outdoors?",
     "any": ["family photo*", "family picture*", "photo shoot*", "photoshoot*", "photo session*", "headshot*",
             "engagement photo*", "engagement picture*", "picture day", "maternity photo*", "senior photo*",
             "senior picture*", "portrait*", "holiday photo*", "holiday picture*", "christmas photo*",
             "christmas picture*", "christmas card*", "group photo*", "family portrait*", "professional photo*",
             "linkedin photo*", "profile picture*", "graduation photo*", "graduation picture*", "family pics",
             # "I'm trying to look good in photos, but I never know what to wear": photos in general
             "in photos", "in pictures", "in photographs", "in pics", "photogenic", "on camera"],
     "also": [GATE],
     "not": ["camera*", "edit*", "lighting", "pose", "poses", "posing", "photographer* cost"] + NOT_CARE,
     "weight": 0.2,
     "answers": ["Choose solid colors or subtle patterns in coordinating, not matching, tones like navy, cream, olive, "
                 "rust or dusty blue, and skip neon, big logos, busy prints and stark white, which can glare. Make "
                 "sure everything fits and is pressed; for headshots, a solid top with a simple neckline keeps the "
                 "focus on your face."]},

    {"id": "fashion.occasion.cruise",
     "ask": "Which cruise line are you sailing with?",
     "any": ["cruise", "cruises", "cruise ship", "formal night", "elegant night", "captain dinner",
             "captain's dinner"],
     "also": [GATE],
     "not": NOT_CARE + ["which cruise", "cruise line*", "book*", "seasick*", "excursion*", "cruise control"],
     "weight": 0.2,
     "answers": ["Days on a cruise are casual: shorts, sundresses, swimwear with a cover-up, sandals and a light layer "
                 "for windy decks. Smart casual works for most dinners, like chinos and a collared shirt or a casual "
                 "dress, and on formal or 'elegant' nights men wear a suit or a jacket and tie (a tux is optional) "
                 "and women a cocktail dress or dressy separates."]},

    {"id": "fashion.occasion.golf",
     "ask": "Is it at a private club?",
     "any": ["golf", "golfing", "golf course*", "driving range"],
     "also": [GATE],
     "not": NOT_CARE + ["golf ball*", "golf club* to buy", "lesson*", "swing", "handicap", "tv", "watch golf",
             "green jacket"],
     "weight": 0.2,
     "answers": [_occasion(
         "Most courses expect a collared polo or golf shirt tucked in, tailored golf trousers, chinos or knee-length "
         "golf shorts, and golf shoes or clean soft-soled sneakers; denim, cargo and athletic shorts are usually out. "
         "Women can wear a polo or sleeveless collared top with a skort, golf skirt or trousers. Check the club's "
         "dress code, since private clubs are stricter.",
         "Usually not: most golf courses don't allow {item}. Go for tailored golf trousers, chinos or golf shorts "
         "with a collared polo and golf shoes or clean soft-soled sneakers.")]},

    {"id": "fashion.occasion.court",
     "ask": "",
     "any": ["court date", "court hearing", "court appearance", "to court", "in court", "jury duty", "courtroom",
             "custody hearing", "traffic court"],
     "also": [GATE],
     "not": NOT_CARE + ["basketball", "tennis", "volleyball", "food court", "badminton", "squash"],
     "weight": 0.2,
     "answers": [_occasion(
         "Dress as you would for a conservative job interview: a suit, or dress trousers with a collared shirt (a "
         "tie and blazer for men if you have them), or a modest dress, skirt or trousers with a blouse or sweater, in "
         "dark or neutral colors. Skip ripped jeans, shorts, hats, slogans and anything revealing, since looking "
         "respectful matters in court.",
         "It's best not to: {item} can look disrespectful in court. Wear dress trousers or chinos with a collared "
         "shirt or blouse, or a modest dress, in dark or neutral colors.")]},

    {"id": "fashion.occasion.sports_game",
     "ask": "Which team are you rooting for?",
     "any": ["football game", "baseball game", "basketball game", "hockey game", "soccer game", "soccer match",
             "football match", "rugby match", "cricket match", "sports game", "ball game", "ballgame", "tailgate",
             "tailgating", "stadium", "nfl game", "nba game", "mlb game", "college game", "the game"],
     "also": [GATE],
     "not": NOT_CARE + ["game night", "board game*", "video game*", "play*", "my son", "my daughter", "kids",
                        "uniform", "cleats", "referee", "coach*"],
     "weight": 0.2,
     "answers": ["Wear the team's colors or a jersey if you have one, with comfortable jeans or shorts and sneakers you "
                 "can walk and climb stairs in. Dress in layers for an outdoor stadium, since it gets cold after dark: a "
                 "hoodie or jacket, plus a hat, gloves and a blanket for late-season games, or sunscreen and a cap for "
                 "day games."]},

    {"id": "fashion.occasion.theme_park",
     "ask": "Which park are you visiting?",
     "any": ["theme park*", "disney*", "disneyland", "disney world", "amusement park*", "universal studios",
             "six flags", "water park*", "fair", "state fair", "zoo", "aquarium"],
     "also": [GATE],
     "not": NOT_CARE + ["costume*", "princess", "character*", "fair price", "fair share", "not fair", "unfair",
                        "is it fair", "fair to", "science fair", "job fair", "career fair", "craft fair", "book fair",
                        "college fair", "trade fair",
                        # "fair" the coloring: "I have fair skin. What colors look good on me?"
                        "fair skin*", "fair skinned", "fair complexion*", "fair hair*", "fair haired", "fairly"],
     "weight": 0.2,
     "answers": ["Go for comfort: broken-in sneakers with cushioned socks (you may walk 10 miles), breathable shorts or "
                 "leggings, a moisture-wicking tee, a light rain jacket or poncho, sunglasses and a hat. Skip "
                 "flip-flops, loose hats and dangly jewelry, which come off on rides, and carry a small crossbody "
                 "bag."]},

    {"id": "fashion.occasion.family_gathering",
     "ask": "Is it at someone's home or a restaurant?",
     "any": ["thanksgiving", "family reunion", "family dinner", "family gathering", "meeting her parents",
             "meeting his parents", "meet her parents", "meet his parents", "meeting the parents", "meet the parents",
             "meeting my boyfriend's parents", "meeting my girlfriend's parents", "meet my boyfriend's parents",
             "meet my girlfriend's parents", "in laws", "christmas dinner", "easter dinner", "easter brunch",
             "passover", "friendsgiving"],
     "also": [GATE],
     "not": NOT_CARE + ["recipe*", "menu", "food", "games", "host*", "plan*", "gift*", "cook*", "bake*", "dish*",
                        "argument*", "fight*", "conversation*", "politics"],
     "weight": 0.2,
     "answers": ["Aim for smart casual and comfortable: nice jeans or chinos with a sweater, button-down or blouse, or "
                 "a casual dress, plus clean shoes. When meeting a partner's parents, go one notch neater than usual "
                 "and skip anything ripped, revealing or loud; for a holiday dinner, a cozy knit or a festive color "
                 "suits the mood."]},

    {"id": "fashion.occasion.business_gendered",
     "any": ["business attire", "business professional", "business formal", "professional attire", "office attire",
             "work attire", "corporate attire", "business casual", "smart casual", "business dress", "office wear",
             "professional dress"],
     "also": [MEN + WOMEN + ["men's", "women's", "mens", "womens"]],
     "weight": 0.2,
     "answers": [_business]},
]
