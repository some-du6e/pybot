"""Putting outfits together: tie color for a suit or shirt, shoes for a suit or trousers, belts,
socks, colors that go with a color, tying a tie or bow tie, wearing a scarf, mixing patterns and
metals, colors for a skin tone, working trends into your own style, a more sustainable wardrobe
and dressing better in general.

Pairing answers read the colors from the message (_shared.color_of, garment_color), so "what tie
goes with a navy suit?" and "which tie for a gray suit?" get different, specific replies. Pairing
entries carry a small weight so they beat the occasion entries on "what color tie should I wear
to a wedding with a black suit?". Home and design color asks ("colors that go with gray walls")
are kept out by DECOR.
"""

import re

from ._shared import DECOR, colors_in, garment_color, has, has_phrase

# "What are some trendy items right now?", "What should I buy?": the ask wants the trend pieces,
# not advice on blending them in. "What's the best way to...?" and "What are some tips...?" still
# ask how.
_WHAT_TRENDY = re.compile(r"^(?:what|which)\b(?! is the best way| are (?:some |the )?(?:best )?(?:ways|tips))"
                          r"|\b(?:what|which) (?:\w+ )?(?:should|could|can) i (?:buy|wear|get|add|try)\b"
                          r"|\bmust haves?\b")
# "How do I keep up with them?": where to follow trends.
_KEEP_UP = re.compile(r"\b(?:keep(?:ing)? up|stay(?:ing)? (?:on top|up to date|current|in the loop)|find out about"
                      r"|learn about|hear about)\b")


def _trends_into_style(turn, ctx):
    ask = turn.focus or turn.text
    if _WHAT_TRENDY.search(ask):
        return ("Easy trend pieces to add lately are wide-leg or barrel-leg trousers, a suede or barn jacket, a "
                "slouchy shoulder bag, ballet flats or slim retro sneakers like Adidas Sambas, and knits in "
                "burgundy, chocolate brown or butter yellow. Add one or two and wear them with the basics you "
                "already own.")
    if _KEEP_UP.search(ask):
        return ("Follow a few stylists and fashion editors on Instagram, TikTok or Pinterest, skim Vogue, Elle or "
                "Who What Wear, and check the 'new in' pages of stores like Zara, H&M and Uniqlo, which pick up "
                "runway trends fast. Then add only the one or two trends that suit you each season.")
    return ("Keep the classics you already love as your base and add one or two current pieces a season, like "
            "wide-leg trousers, a suede jacket or a burgundy knit, in colors and cuts you know suit you. Start with "
            "easy, low-cost pieces like a bag, shoes or jewelry, and skip any trend you can't picture wearing in a "
            "year, so your style stays yours.")

SUIT = ["suit", "suits", "tuxedo", "tux", "blazer", "sport coat", "jacket"]

_TIE_BY_SUIT = {
    "black": "A black suit pairs best with a white shirt and a silver, light gray or white tie for a classic look, "
             "while burgundy, deep red, navy or emerald adds more personality. At a wedding, a soft pastel or the "
             "couple's theme color is a nice touch.",
    "navy": "A navy suit works with almost any tie: burgundy, deep red and gold are classic contrasts, a lighter or "
            "darker blue looks sleek, and green, pink or a subtle pattern adds personality. Keep the shirt white or "
            "light blue and the shoes brown or black.",
    "charcoal": "Charcoal suits look best with rich ties like burgundy, deep green, navy or purple, or silver for an "
                "evening event, over a white or light blue shirt. Black or dark brown shoes finish it.",
    "gray": "Gray is the easiest suit to match: burgundy, navy, purple, pink and forest green ties all work, with a "
            "white or light blue shirt. Pastels and navy suit light gray, and brown or burgundy shoes keep it warm.",
    "brown": "Earthy tones suit a brown suit: green, burgundy, navy, rust or mustard ties look great over a white, "
             "light blue or cream shirt, with brown leather or suede shoes.",
    "tan": "A tan or beige suit pairs well with navy, burgundy, green or light blue ties, and pastel or floral ties "
           "for summer weddings, over a white or light blue shirt and with brown shoes.",
    "blue": "Bright and medium blue suits look sharp with burgundy, brown, orange, gold or navy ties over a white "
            "shirt, with brown shoes; avoid ties that are too close to the suit's own blue.",
    "green": "An olive or green suit pairs well with burgundy, navy, brown, cream or mustard ties over a white shirt, "
             "with brown shoes.",
}
_TIE_BY_SHIRT = {
    "white": "A white shirt goes with any tie, so match the tie to the suit and the occasion: navy or burgundy for "
             "business, silver or pastels for weddings, and bolder colors or patterns for parties.",
    "blue": "A light blue shirt pairs well with navy, burgundy, red, gold or yellow ties, and darker blue ties for a "
            "tonal look; avoid a tie that's almost the same pale blue.",
    "pink": "A pink shirt looks great with navy, gray, burgundy or purple ties, and a darker pink for a tonal look.",
    "black": "A black shirt pairs with a silver, white, red or deep purple tie for evening events, or skip the tie "
             "and button it up for a sleek look.",
}
_TIE_DEFAULT = ("Pick a tie darker than your shirt that either contrasts with the suit or picks up one of its colors: "
                "navy and burgundy go with almost any suit, silver or pastels suit weddings, and solid or subtly "
                "patterned ties look most formal. The tip should just reach your belt buckle.")


def _tie(turn, ctx):
    c = garment_color(turn, SUIT)
    if c in _TIE_BY_SUIT:
        return _TIE_BY_SUIT[c]
    c = garment_color(turn, ["shirt", "shirts", "dress shirt", "button down", "button up"])
    if c in _TIE_BY_SHIRT:
        return _TIE_BY_SHIRT[c]
    return _TIE_DEFAULT


_SHOES_BY_SUIT = {
    "navy": "Brown is the classic match for a navy suit, from tan or mid-brown for daytime to dark brown or "
            "burgundy for the office, while black oxfords suit the most formal events. Match your belt to the shoes.",
    "charcoal": "Black oxfords are the sharpest choice with charcoal, and dark brown or burgundy leather works for a "
                "slightly softer look. Match your belt to the shoes and keep socks charcoal or navy.",
    "gray": "Light and mid gray suits look great with brown, tan or burgundy leather shoes, while black oxfords suit a "
            "darker gray at formal events. Match your belt to the shoes.",
    "black": "Wear black leather shoes with a black suit, ideally polished oxfords, or patent leather for black tie; "
             "brown looks off against black. Match the belt and keep socks dark.",
    "brown": "A brown suit pairs with darker brown, burgundy or tan leather or suede shoes; avoid black, which looks "
             "heavy against brown.",
    "tan": "Tan and beige suits look best with brown, dark tan or burgundy shoes, or brown suede loafers in summer; "
           "skip black shoes.",
    "blue": "Brown or tan shoes are the go-to with a blue suit, and burgundy works too; save black for navy and "
            "charcoal.",
    "green": "Olive and green suits pair with brown or tan leather or suede shoes.",
}
_SHOES = {
    "chinos": "Brown leather or suede shoes are the go-to with chinos or khakis: loafers, desert boots, derbies or "
              "brogues, plus clean white sneakers for casual looks. Black dress shoes tend to look too formal with them.",
    "jeans": "With jeans, white leather sneakers, Chelsea or desert boots, loafers and brown leather derbies all work; "
             "dark jeans can even take dress shoes for smart casual. Match the formality of the top.",
    "black_dress": "Black heels or pumps are the classic pick with a black dress, while nude or metallic heels or "
                   "strappy sandals lengthen the leg, and ankle boots or white sneakers make it casual.",
    "dress": "Nude or neutral heels, strappy sandals or pointed flats go with almost any dress; match the formality, "
             "with block heels or wedges for outdoor events and ankle boots or white sneakers for casual dresses.",
    "trousers": "Brown and burgundy shoes go with navy, gray, khaki and brown trousers, black shoes with black and "
                "charcoal; loafers and derbies suit smart casual, oxfords formal looks. Match your belt to the shoes.",
}
_SHOES_DEFAULT = ("Match formality and color: brown and burgundy shoes go with navy, gray, khaki and brown, black shoes "
                  "with black, charcoal and formal looks, and white sneakers with casual outfits. Always match your "
                  "belt to your shoes.")


def _shoes(turn, ctx):
    c = garment_color(turn, ["suit", "suits", "tuxedo", "tux", "blazer"])
    if c in _SHOES_BY_SUIT:
        return _SHOES_BY_SUIT[c]
    if has(turn, ["chinos", "khakis", "khaki"]):
        return _SHOES["chinos"]
    if has(turn, ["jeans"]):
        return _SHOES["jeans"]
    if has(turn, ["dress", "dresses", "skirt", "gown"]):
        if garment_color(turn, ["dress", "dresses"]) == "black":
            return _SHOES["black_dress"]
        return _SHOES["dress"]
    if has(turn, ["trousers", "pants", "slacks"]):
        return _SHOES["trousers"]
    return _SHOES_DEFAULT


# Each color: the colors that go well with it, and what to say.
_PAIRS = {
    "navy": (("white", "tan", "gray", "brown", "burgundy", "pink", "yellow", "red", "green", "blue", "orange",
              "black", "charcoal"),
             "Navy pairs well with white, cream, gray, camel and tan for a classic look, and with burgundy, mustard, "
             "coral, pink or light blue for contrast. Brown leather shoes and a crisp white shirt never fail with it."),
    "black": (("white", "tan", "gray", "charcoal", "red", "pink", "green", "blue", "yellow", "purple", "orange",
               "burgundy", "navy", "brown"),
              "Black goes with almost everything: white for crisp contrast, gray, camel and beige for a softer "
              "neutral look, and red, emerald, cobalt or hot pink for a bold pop. Gold or silver accessories finish it."),
    "charcoal": (("white", "blue", "pink", "purple", "burgundy", "black", "navy", "green", "gray"),
                 "Charcoal pairs with white, light blue, pink, lavender and burgundy, and with black or navy for a "
                 "sleek dark look. Black or dark brown shoes suit it best."),
    "gray": (("white", "black", "navy", "charcoal", "burgundy", "pink", "purple", "yellow", "blue", "green", "red",
              "brown"),
             "Gray works with white, black and navy, and comes alive with burgundy, pink, lavender, mustard or cobalt. "
             "Light gray suits pastels and brown shoes, while charcoal looks best with richer colors and black shoes."),
    "brown": (("white", "tan", "navy", "green", "orange", "burgundy", "blue", "pink", "yellow", "gray", "black"),
              "Brown pairs with cream, beige, white and camel for an earthy look, and with navy, olive, rust, "
              "burgundy, light blue or turquoise for contrast. Gold jewelry and tan leather suit it well."),
    "tan": (("white", "black", "navy", "brown", "burgundy", "green", "orange", "blue", "pink", "gray"),
            "Camel, tan and beige go with white, cream, black, navy and brown, and look rich with burgundy, olive, rust "
            "or light blue. A camel coat over black or navy is a timeless pairing."),
    "white": (("navy", "black", "gray", "charcoal", "tan", "brown", "blue", "pink", "red", "green", "yellow",
               "purple", "orange", "burgundy"),
              "White goes with every color, so it's the easiest base: navy and white is crisp and classic, black and "
              "white is sharp, and white with pastels, denim or tan looks fresh."),
    "green": (("white", "tan", "navy", "black", "brown", "orange", "burgundy", "yellow", "pink", "gray", "blue"),
              "Olive and other greens pair with white, cream, beige, camel, navy, black and denim, and with rust, "
              "burgundy or mustard for a warm look. Brown leather shoes and belts suit it well."),
    "burgundy": (("navy", "gray", "charcoal", "tan", "white", "black", "green", "pink", "brown", "blue"),
                 "Burgundy pairs with navy, gray, camel, cream, white, black and denim, and with olive or blush pink "
                 "for a richer look. Brown or black leather accessories both work with it."),
    "red": (("black", "white", "navy", "gray", "tan", "blue", "pink", "burgundy"),
            "Red pairs with black, white, navy, gray, camel and denim; keep it the one bold color in the outfit, or "
            "try it with blush pink or burgundy for a tonal look. Gold accessories warm it up."),
    "pink": (("gray", "navy", "white", "tan", "blue", "burgundy", "red", "green", "black", "charcoal"),
             "Pink goes with gray, navy, white, beige and denim, and with burgundy, red, olive or mint for something "
             "bolder. Soft pink with camel or gray looks especially elegant."),
    "yellow": (("navy", "gray", "blue", "white", "black", "green", "orange", "burgundy", "charcoal"),
               "Mustard and yellow pair with navy, gray, denim, white and black, and with olive, rust or burgundy for "
               "a warm fall look. Keep the rest simple and let the yellow stand out."),
    "purple": (("gray", "white", "navy", "blue", "green", "yellow", "black", "charcoal"),
               "Purple and lavender pair with gray, white, cream, navy and denim, and with olive, mustard or green for "
               "contrast. Deep purple looks rich with black, charcoal and gold."),
    "orange": (("white", "blue", "navy", "green", "brown", "yellow", "burgundy", "tan"),
               "Rust and orange pair with cream, white, denim, navy, olive and brown, and with mustard or burgundy "
               "for a warm autumn palette."),
    "blue": (("white", "navy", "gray", "tan", "brown", "yellow", "pink", "orange", "black", "charcoal"),
             "Light blue goes with white, navy, gray, beige, camel and brown, and with yellow, pink or coral for a "
             "fresh contrast. Denim works as a blue neutral with almost everything."),
}
_PAIR_DEFAULT = ("Build outfits around neutrals like navy, black, white, gray and camel, then add one accent color. "
                 "Colors next to each other on the color wheel, like blue and green, look calm, while opposites like "
                 "navy and orange or purple and yellow make a bold contrast.")


# Pairs people often doubt, with their own answer.
_PAIR_TEXT = {
    frozenset(("black", "navy")): "Yes, navy and black work together when the contrast is clear, like a navy sweater "
                                  "with black trousers, and the look reads sleek and modern. Add a lighter layer or "
                                  "accessory so the two dark shades don't blur together.",
    frozenset(("black", "brown")): "Yes, black and brown can work if it looks intentional: pair a rich dark brown or "
                                   "camel with black, and repeat each color at least once, like brown boots with a "
                                   "brown bag. The old no-brown-with-black rule mostly applies to formal shoes and belts.",
    frozenset(("navy", "brown")): "Yes, navy and brown is a classic pairing: a navy suit with brown shoes, a camel coat "
                                  "over navy, or a navy sweater with brown chinos all look polished.",
    frozenset(("blue", "green")): "Yes, blue and green sit next to each other on the color wheel, so they look calm "
                                  "together, like a navy sweater with olive trousers or an emerald top with denim.",
    frozenset(("pink", "red")): "Yes, pink and red make a bold tonal pairing that's very much in style; keep the cut "
                                "simple and let one of them lead, with neutral shoes and bag.",
}


def _colors(turn, ctx):
    found = colors_in(turn)
    if not found:
        return _PAIR_DEFAULT
    first = found[0]
    partners, text = _PAIRS[first]
    if turn.qtype == "yesno" and len(found) > 1:
        second = found[1]
        special = _PAIR_TEXT.get(frozenset((first, second)))
        if special:
            return special
        if second in partners:
            return "Yes, %s and %s go well together. %s" % (first, second, text)
    return text


def _pair(turn, ctx):
    """Only for asks naming two colors ("does black go with navy?"); "" lets the arbiter skip it."""
    return _colors(turn, ctx) if len(colors_in(turn)) > 1 else ""


COLOR_WORDS = ["navy", "black", "charcoal", "gray", "grey", "silver", "brown", "chocolate", "tan", "camel",
               "beige", "khaki", "taupe", "white", "cream", "ivory", "olive", "sage", "emerald", "green", "mint",
               "burgundy", "maroon", "oxblood", "red", "scarlet", "pink", "blush", "fuchsia", "mustard", "yellow",
               "purple", "lavender", "lilac", "violet", "plum", "orange", "rust", "terracotta", "coral", "peach",
               "blue", "cobalt"]
FOOD = ["food", "wine", "cheese", "sauce", "dish", "dishes", "meal", "dinner", "lunch", "breakfast", "fish", "chicken",
        "beef", "steak", "pork", "pasta", "rice", "salad", "dessert", "cake", "drink", "drinks", "beer", "flavor*",
        "flavour*", "recipe*", "cook*", "bake*", "pepper*", "onion*", "apple*"]

# How to style one piece: the garment phrases and the answer, most specific first.
_STYLE_PIECES = [
    (["denim jacket", "jean jacket", "denim jackets", "jean jackets", "trucker jacket"],
     "A denim jacket works over almost anything: a white tee with black jeans or chinos, a floral or slip dress, or a "
     "hoodie for a relaxed layered look. If you wear it with jeans, pick a clearly different wash, and roll the "
     "sleeves once for a casual finish."),
    (["leather jacket", "leather jackets", "biker jacket", "moto jacket"],
     "Wear a leather jacket over a plain white or black tee or a thin knit with dark jeans and boots for the classic "
     "look, or use it to toughen up a floaty dress or skirt. Keep the rest simple and let the jacket be the statement."),
    (["blazer", "blazers", "sport coat"],
     "For a casual blazer look, pair it with a plain tee or fine knit, dark jeans or chinos and white leather sneakers "
     "or loafers, and push the sleeves up a little. Over a slip dress or with wide-leg trousers it looks polished, and "
     "an oversized blazer belted at the waist adds shape."),
    (["white sneakers", "white trainers"],
     "White sneakers go with nearly everything: jeans and a tee, chinos and an oxford shirt, a casual suit, a midi "
     "skirt or a summer dress. Keep them clean, wear no-show socks with cropped trousers, and use them to dress down "
     "smarter outfits."),
    (["black jeans"],
     "Black jeans pair with almost any top: a white tee or crisp shirt, a gray or camel sweater, a denim or leather "
     "jacket, or a blazer for evenings. Chelsea boots, white sneakers or loafers all work, and an all-black outfit with "
     "one textured piece looks sharp."),
    (["wide leg pants", "wide leg trousers", "wide leg jeans", "palazzo pants", "wide leg"],
     "Balance the volume with a fitted top, like a bodysuit, a tucked-in tee or a cropped knit, and add heels, platform "
     "sneakers or pointed flats so the hem just skims the floor. A cropped jacket or blazer keeps the proportions "
     "right."),
    (["maxi dress", "maxi dresses", "maxi skirt", "maxi skirts"],
     "Pair a maxi with flat sandals or sneakers for the day, or wedges and heels for the evening, and add a denim jacket "
     "or cropped cardigan when it's cool. A belt at the waist adds shape, and a fitted tee or tank keeps a maxi skirt "
     "balanced."),
    (["slip dress", "slip dresses", "slip skirt"],
     "Layer a slip dress over a fitted tee or under a chunky knit for the day, add a blazer or leather jacket for the "
     "evening, and finish with sneakers, ankle boots or strappy heels to suit the occasion."),
    (["chelsea boots"],
     "Chelsea boots go with slim or straight jeans that end just above the boot, chinos and even a slim suit, and with "
     "skinny jeans, midi skirts and dresses. Keep hems from bunching over the boot."),
    (["ankle boots", "booties"],
     "Ankle boots look best with slim or cropped jeans that end just above the boot, with dresses and skirts of any "
     "length, and with tights in winter. Matching the boot to your tights or trousers lengthens your legs."),
    (["cardigan", "cardigans"],
     "Wear a fine-knit cardigan buttoned up as a top, or open over a tee or shirt with jeans. A long cardigan belted "
     "over leggings or slim trousers is cozy and polished, and a cropped one balances a maxi skirt or wide-leg trousers."),
    (["turtleneck", "turtlenecks", "roll neck"],
     "A turtleneck works under a blazer or coat in place of a shirt and tie, under a slip dress or pinafore, or on its "
     "own tucked into high-waisted trousers or jeans with a belt. Black, cream and camel are the most versatile."),
    (["flannel", "flannels", "flannel shirt"],
     "Wear a flannel open over a plain tee or hoodie with jeans and boots, tie it around your waist for a 90s look, or "
     "button it up and tuck it into high-waisted jeans."),
    (["hoodie", "hoodies"],
     "Layer a hoodie under a denim jacket, a bomber or even a wool overcoat for a smart-casual mix, with joggers, cargo "
     "pants or jeans and clean sneakers. A neutral, heavyweight hoodie looks the most polished."),
    (["cargo pants", "cargo trousers", "cargos"],
     "Balance baggy cargos with a fitted top, like a tank, bodysuit or cropped tee, or a tucked-in plain knit, and wear "
     "them with chunky sneakers or boots. Keep the rest of the outfit simple and neutral."),
    (["leggings"],
     "Pair leggings with longer tops that cover your seat, like an oversized sweater, a tunic, a shirt dress or a long "
     "cardigan, and add ankle boots or sneakers. Ponte leggings with a blazer and loafers look smart."),
    (["midi skirt", "midi skirts", "pleated skirt"],
     "Tuck a fitted top or knit into a midi skirt, or knot a tee at the waist, and add ankle boots, sneakers, flats or "
     "heels to suit the day. A denim jacket or cropped cardigan keeps the proportions balanced."),
    (["oversized sweater", "chunky sweater", "oversized hoodie", "oversized shirt"],
     "Balance an oversized top with something slim below, like leggings, skinny jeans or a slip skirt, and try a front "
     "tuck or a belt to show your waist. Ankle boots or sneakers finish the look."),
    (["white shirt", "button down", "button up", "oxford shirt", "white button"],
     "A white button-down goes with everything: tuck it into jeans or chinos with the sleeves rolled, wear it open over "
     "a tee, layer it under a sweater with the collar out, or knot it at the waist over a skirt."),
    (["little black dress", "black dress"],
     "Dress a little black dress up with heels, statement earrings and a clutch, or down with a denim jacket, sneakers "
     "or ankle boots and a crossbody bag. A blazer over it makes it office-ready."),
    (["trench coat", "trench"],
     "Wear a trench open over jeans and a striped tee or a sweater, belt it at the waist over a dress, or throw it over "
     "a suit. Loafers, ankle boots or white sneakers suit it best."),
    (["loafers"],
     "Loafers work with cropped trousers, straight jeans and chinos, and look great with a midi skirt or a slip dress. "
     "Wear them sockless or with no-show socks in summer, or with fine socks in winter."),
    (["bomber jacket", "bomber"],
     "Wear a bomber over a white tee or hoodie with slim jeans or joggers and sneakers, or over a slip dress or a "
     "simple knit for contrast."),
    (["overalls", "dungarees"],
     "Pair overalls with a fitted tee, a striped top or a thin turtleneck, roll the hems once and add sneakers or ankle "
     "boots; leave one strap down or add a cardigan for a relaxed look."),
]
STYLE_PIECES = sorted(set(p for words, _ in _STYLE_PIECES for p in words))


def _style_piece(turn, ctx):
    for words, text in _STYLE_PIECES:
        for w in words:
            if (" " + w + " ") in turn.padded:
                return text
    return ""


TIE_NOT = ["black tie", "white tie", "bow tie*", "bowtie*", "tie a tie", "tie my", "how to tie", "how do i tie",
           "how do you tie", "knot*", "tie the knot", "tie dye*", "zip tie*", "cable tie*", "tie down", "tie up",
           "tie breaker", "tiebreaker", "tied", "family ties", "ties with", "ties to", "score", "game", "tie clip*"]

# "Dress better" with a constraint gets the answer for that constraint: "...but I don't have a lot of
# money", "...at work", "What colors should I wear?", "...but stay comfortable".
_LOOK_RICH = ["look expensive", "look more expensive", "look rich", "look luxurious", "look classy",
              "look more classy", "dress classy", "look elegant", "look more elegant", "quiet luxury", "look high end"]
_BUDGET = ["budget", "cheap", "cheaply", "afford", "affordable", "money", "spend", "spending", "inexpensive",
           "thrift", "thrifting", "broke"]
_WORK = ["work", "office", "job", "workplace", "professional", "professionally", "meetings", "career"]
# Finding your own style is its own ask: the personal-style tip ("save outfits you love, pick three
# words for your style") answers it better than a list of basics.
_OWN_STYLE = ["personal style", "own style", "find my style", "finding my style", "my style is", "what my style",
              "sense of style", "signature style", "develop my style", "discover my style", "define my style",
              "suits me", "suit me", "my aesthetic", "style personality"]


# An ask about accessories or about one piece the user is shopping for ("a new watch to look more put together at
# work", "What accessories make me look more polished?") belongs to that item's rows and the accessories tip.
_ACCESSORIES = ["accessory", "accessories", "jewelry", "jewellery", "watch", "watches", "bag", "bags", "handbag",
                "handbags", "purse", "purses", "scarf", "scarves", "belt", "belts", "sunglasses", "glasses", "hat",
                "hats", "earrings", "necklace", "necklaces", "bracelet", "bracelets"]
_SHOPPING_FOR = re.compile(r"\b(?:looking for|shopping for|need|want|buy|buying|get|getting|find|pick)"
                           r" (?:a |an |some )?(?:new |nice |good )?(?:pair of )?(?:shoes|sneakers|boots|heels|jeans"
                           r"|coat|jacket|blazer|suit|dress|shirt|sweater|trousers|pants)\b")
_STYLE_ASK = ["improve my style", "upgrade my style", "step up my style", "elevate my style", "more stylish",
              "more fashionable", "better style", "my style game", "style game"]
# "I'm trying to dress better for <a situation>": the situation's own advice, checked in order.
_BETTER_FOR = [
    (["look older", "look more mature", "more mature", "maturely", "grown up", "more adult", "less childish"],
     "To look more grown-up and polished, swap graphic tees and hoodies for plain knits, collared shirts and fitted "
     "tees, trade ripped jeans for dark straight jeans or chinos, and add a blazer or a structured jacket and leather "
     "shoes instead of worn sneakers. Good fit and neat grooming do most of the work."),
    (["older woman", "older women", "older man", "older men", "my 30s", "my 40s", "my 50s", "my 60s", "my 70s",
      "my thirties", "my forties", "my fifties", "my sixties", "over 40", "over 50", "over 60", "middle aged",
      "for my age"],
     "At any age, fit and fabric matter more than trends: tailored trousers, dark straight or wide-leg jeans, crisp "
     "shirts, fine knits, a great blazer and a quality coat, in colors that flatter your skin and hair. Add one or two "
     "modern touches, like fresh sneakers or bold glasses, and have a tailor adjust anything that's nearly right."),
    (["body type", "body shape", "my body", "my figure", "my shape", "plus size", "plus sized", "petite", "curvy",
      "my weight", "overweight", "heavier", "skinny"],
     "Dress the body you have now: clothes that skim rather than cling or swamp you look best, so buy for your widest "
     "part and tailor the rest. Structured jackets, dark straight jeans, V-necks and one color head to toe flatter "
     "most figures, and a belt at your natural waist adds shape."),
    (["school", "college", "university", "campus", "class", "classes", "student"],
     "For school or college, aim for neat and comfortable: well-fitting jeans or chinos, plain or striped tees, a "
     "sweatshirt or knit, a denim or utility jacket and clean sneakers. Keep a couple of smarter pieces, like a "
     "button-down and loafers, for presentations and interviews."),
    (["dates", "dating", "date night", "first date", "on a date", "night out", "nights out", "going out", "party",
      "parties", "clubbing"],
     "For dates and nights out, go one notch smarter than everyday: dark jeans or tailored trousers with a crisp shirt, "
     "a fitted knit or a silky top, a good jacket, and clean leather shoes or boots. Add one standout piece, like a "
     "great jacket or bold earrings, and make sure everything fits."),
    (["travel", "traveling", "travelling", "trip", "trips", "vacation", "flying", "airport"],
     "For travel, pack stretchy, wrinkle-resistant pieces in two or three colors that all mix: dark jeans, chinos or "
     "knit trousers, merino tees, a button-down, a light sweater and one versatile jacket, plus comfortable shoes "
     "that still look smart, like clean leather sneakers."),
    (["summer", "heat", "humid", "hot weather", "hot days", "warm weather"],
     "In the heat, choose breathable linen and cotton in relaxed but fitted shapes: linen shirts, chino shorts or "
     "wide-leg trousers, simple dresses, and leather sandals or clean sneakers. Light colors, a crisp tee instead of "
     "a faded one and good sunglasses look polished and keep you cool."),
    (["winter", "cold", "freezing", "chilly"],
     "In the cold, a great coat does most of the work: a wool coat or a sleek puffer over fine knits, turtlenecks and "
     "dark trousers or jeans, with leather boots and a good scarf. Thin merino layers keep you warm without the bulk."),
    (["everyday", "every day", "daily", "day to day", "casual", "weekend", "weekends", "errands"],
     "For everyday, build a small set of basics that all mix: dark jeans or chinos, plain tees in white, gray and "
     "navy, a button-down, a knit sweater, a casual jacket and clean white sneakers or boots. Make sure everything "
     "fits, tuck or half-tuck your tops, and add one piece with color or texture so outfits don't feel samey."),
]


def _dress_better(turn, ctx):
    if has_phrase(turn, _OWN_STYLE) or has(turn, _ACCESSORIES):
        return ""
    ask = set((turn.focus or turn.text).split())
    if has_phrase(turn, _LOOK_RICH):
        return ("Stick to a tight palette of neutrals like navy, camel, cream, gray and black, choose natural fabrics "
                "like wool, cotton, linen and leather, and make sure everything fits, tailoring if needed. Skip big "
                "logos, keep clothes pressed and lint-free, and finish with simple, quality accessories like a "
                "leather bag, a classic watch or small gold jewelry.")
    if has(turn, _BUDGET):
        return ("Fit matters more than price: buy a few versatile basics in neutral colors from Uniqlo, H&M or "
                "second-hand on ThredUp, Vinted or at thrift stores, then spend a little on a tailor to hem trousers "
                "and take in shirts. Keep clothes pressed and shoes clean, and one good belt or watch makes "
                "everything look pricier. What do you wear most days?")
    if ask & {"color", "colors", "colour", "colours"}:
        return ("Neutrals look the most polished, so build around navy, black, gray, white, cream and camel, which "
                "all mix, then add one accent color you love, like burgundy, olive or soft blue. Outfits in shades "
                "of one color look especially put together, and matching your belt to your shoes keeps it sharp.")
    if has(turn, _WORK):
        return ("Tailored basics in neutrals look the most put together at work: well-fitting trousers or a skirt, "
                "crisp shirts or fine knits, and a blazer that goes with everything, plus polished shoes and a "
                "simple bag. Keep everything pressed and fitted, and add personality with one color or accessory.")
    if has(turn, ["comfortable", "comfy", "comfort", "uncomfortable"]):
        return ("You don't have to give up comfort: choose polished pieces with some stretch, like ponte or knit "
                "trousers, dark stretch jeans, soft knit blazers and merino sweaters, and swap worn sneakers for "
                "clean leather ones or loafers. Good fit and neutral colors make comfy pieces look intentional.")
    if has(turn, ["man", "men", "guy", "guys", "male", "husband", "boyfriend"]) or has_phrase(turn, ["for men"]):
        return ("Start with fit: a few well-fitting basics beat anything trendy, so get dark jeans, chinos, an oxford "
                "shirt, plain tees, a crewneck sweater, a navy blazer, white leather sneakers and brown boots or "
                "loafers, and have a tailor hem your trousers. Stick mostly to neutrals and add a good watch and a "
                "leather belt.")
    if _SHOPPING_FOR.search(turn.text):
        return ""   # "I'm looking for new jeans that look more polished": the jeans rows answer
    for words, text in _BETTER_FOR:
        if has(turn, [w for w in words if " " not in w]) or has_phrase(turn, [w for w in words if " " in w]):
            return text
    if has_phrase(turn, _STYLE_ASK):
        # "How can I improve my style?" asks what suits the person, not only how to look neat.
        return ("Start by working out what you like: save outfits you love on Pinterest or Instagram and look for what "
                "they share, like colors, shapes or a mood, then sum it up in three words. Build a few well-fitting "
                "basics in those colors, like dark jeans, a crisp shirt and a good jacket, and add one signature "
                "piece at a time.")
    return ("Start with fit: well-fitting basics in neutral colors look more polished than anything trendy, so have "
            "a tailor hem trousers and take in shirts. Build around a few quality pieces like dark jeans, tailored "
            "trousers, crisp shirts, a blazer, a good coat and clean leather shoes, keep them pressed, and add one "
            "finishing touch like a watch, belt or scarf.")


_MIX = ("mix", "mixing", "mixed", "combine", "combining", "together", "both")


def _metals(turn, ctx):
    # "Gold or silver with my black dress?" picks one; "Can I mix them?" is the default.
    if turn.has_any(("gold or silver", "silver or gold")) and not turn.has_any(_MIX):
        if turn.has_any(("black",)):
            return ("Both work with black: gold looks warmer and more festive, especially for evening or a wedding, "
                    "and silver looks crisp and modern. Pick one and keep it delicate, like small earrings and a thin "
                    "bracelet, so the dress stays the star.")
        return ("Gold flatters warm colors like red, cream, olive, brown and emerald, and silver suits cool ones like "
                "navy, gray, blue, purple and white. When the outfit could go either way, match the metal on your bag "
                "or shoes, or follow your skin: gold for warm undertones, silver for cool.")
    return ("Yes, mixing gold and silver is fine today; make it look intentional by repeating each metal at "
            "least twice, or anchor it with a piece that combines both, like a two-tone watch or ring. If you "
            "prefer one, gold tends to flatter warm skin tones and silver or platinum cool ones.")


ENTRIES = [
    {"id": "fashion.style.tie_color",
     "any": ["tie", "ties", "necktie", "neckties"],
     "also": [["color*", "colour*", "what tie", "which tie", "kind of tie", "type of tie", "style of tie", "go with",
               "goes with", "match*", "pair*", "suit", "suits", "shirt", "shirts", "blazer", "tuxedo", "wedding",
               "interview"]],
     "not": TIE_NOT,
     "weight": 0.15,
     "answers": [_tie]},

    {"id": "fashion.style.shoes_with",
     "any": ["shoes", "shoe", "footwear", "loafers", "oxfords", "boots", "sneakers", "heels", "flats"],
     "also": [["go with", "goes with", "wear with", "match*", "pair with", "pairs with", "pair them with", "with a",
               "with my", "with black", "with navy", "with gray", "with grey", "with brown", "with blue",
               "with khaki", "with chinos", "with jeans", "color*", "colour*"],
              ["suit", "suits", "pants", "trousers", "chinos", "jeans", "dress", "skirt", "khakis", "slacks",
               "tuxedo", "tux", "gown"]],
     "not": DECOR + ["running", "hiking", "gym", "workout", "clean*", "wash*", "smell*", "stretch*", "break in",
                     "size", "sizes", "wide feet", "flat feet", "plantar", "pain", "hurt*", "store*", "polish*",
                     "dress shoes for", "socks", "sock",
                     # "Can I wear sneakers with a dress?" is a yes/no for fashion.goal.sneakers_with_dress
                     "sneakers with a dress", "sneakers with dresses", "sneakers with a skirt", "sneakers with skirts",
                     "sneakers with a sundress", "trainers with a dress", "trainers with dresses"],
     "weight": 0.1,
     "answers": [_shoes]},

    {"id": "fashion.style.belt",
     "any": ["belt", "belts"],
     "also": [["match*", "same color", "go with", "goes with", "color*", "colour*", "should i wear a belt",
               "need a belt", "wear a belt", "brown or black", "black or brown"]],
     "not": ["seat belt*", "seatbelt*", "black belt", "karate", "judo", "taekwondo", "jiu jitsu", "belt sander",
             "timing belt", "serpentine", "conveyor", "asteroid belt", "kuiper", "bible belt", "rust belt",
             "tool belt", "weight belt", "lifting belt"],
     "weight": 0.1,
     "answers": ["Yes, match a leather belt to your shoes: black with black, brown with brown in a similar shade and "
                 "finish, and keep the buckle simple and in the same metal as your watch. With sneakers, jeans and "
                 "casual outfits the rule relaxes, so canvas, woven or contrasting belts are fine."]},

    {"id": "fashion.style.socks",
     "any": ["socks", "sock"],
     "also": [["suit", "suits", "dress shoes", "trousers", "pants", "match*", "color*", "colour*", "loafers",
               "shorts", "go with", "goes with", "chinos"]],
     "not": ["knit*", "crochet", "puppet*", "compression", "running", "hiking", "smell*", "warm socks",
             "cold feet", "christmas", "stocking*", "diabetic", "wool socks for", "sock drawer", "lost sock*",
             "washing machine", "dryer"],
     "weight": 0.1,
     "answers": ["Match dress socks to your trousers rather than your shoes, so navy trousers get navy socks and "
                 "charcoal gets charcoal, which keeps the leg line unbroken; when unsure, go a shade darker. With "
                 "loafers or shorts, no-show socks look cleanest, and fun patterned socks are fine for business "
                 "casual."]},

    {"id": "fashion.style.colors_with",
     "any": ["go with", "goes with", "go well with", "goes well with", "match with", "matches with", "matches",
             "pair with", "pairs with", "pair well with", "wear with", "color combination*", "colour combination*",
             "colors go together", "colours go together", "color go together", "go together", "complement*",
             "coordinate with", "look good with"],
     "also": [COLOR_WORDS,
              ["color*", "colour*", "shade*", "pants", "trousers", "shirt", "shirts", "sweater", "dress", "skirt",
               "jacket", "coat", "jeans", "chinos", "top", "blouse", "outfit*", "wear", "wearing", "hoodie",
               "cardigan", "blazer", "clothes", "clothing", "leggings", "shorts", "jumper", "scarf"]],
     "not": DECOR + FOOD + ["tie", "ties", "necktie*", "shoes", "shoe", "socks", "belt", "belts", "boots", "heels",
                            "sneakers", "eyes", "blonde", "hair"],
     "answers": [_colors]},

    {"id": "fashion.style.color_pair",
     "any": ["go with", "goes with", "go together", "go well together", "match", "matches", "together", "wear",
             "wearing", "combine", "combining", "combination", "mix", "mixing", "clash", "clashes"],
     "also": [COLOR_WORDS],
     "not": DECOR + FOOD + ["tie", "ties", "necktie*", "shoes", "shoe", "socks", "belt", "belts", "eyes", "hair",
                            "team", "teams", "jersey*", "flag*", "car", "cars", "paint*", "dye", "wire*", "cable*"],
     "weight": -0.1,
     "answers": [_pair]},

    {"id": "fashion.style.tie_knot",
     "any": ["tie a tie", "tie my tie", "tie a necktie", "knot a tie", "tie knot*", "windsor knot*", "half windsor",
             "four in hand", "tie a windsor", "tying a tie", "tie his tie", "tie the tie", "knot my tie",
             "tie a proper tie", "tie a simple tie"],
     "not": ["bow tie*", "bowtie*"],
     "answers": ["The four-in-hand is the easiest knot: drape the tie with the wide end about a foot lower than the "
                 "narrow end, cross the wide end over the narrow end, wrap it around behind, bring it across the "
                 "front again, then pull it up through the neck loop and down through the front loop. Tighten by "
                 "holding the knot and sliding it up; the tip should reach your belt buckle."]},

    {"id": "fashion.style.bow_tie_knot",
     "any": ["bow tie", "bow ties", "bowtie", "bowties"],
     "also": [["tie a", "tie my", "tie his", "tying", "how to tie", "how do i tie", "how do you tie", "knot"]],
     "answers": ["Drape it around your collar with one end about two inches longer, cross the long end over the "
                 "short one and pull it up through the neck loop. Fold the short end into a bow shape across your "
                 "collar, drop the long end down over its middle, then fold the long end into a loop and push it "
                 "through the gap behind the front bow. Tug the folded ends to tighten and even it out."]},

    {"id": "fashion.style.scarf",
     "any": ["wear a scarf", "wear my scarf", "wear scarves", "wearing a scarf", "tie a scarf", "tie my scarf",
             "tie scarves", "tying a scarf", "style a scarf", "style my scarf", "style scarves", "wrap a scarf",
             "ways to wear a scarf", "knot a scarf", "drape a scarf", "wear a silk scarf", "tie a silk scarf",
             "wear a blanket scarf",
             # "I just got a new scarf. How do I tie it?": the ask points back at the scarf.
             "tie it", "tie them", "knot it", "wrap it", "drape it", "style it", "style them", "wear it", "wear them",
             "tie one", "wear one"],
     "also": [["scarf", "scarves", "pashmina", "shawl", "bandana"]],
     "not": ["tie it up", "tie them up", "tie it back", "tie it down", "hair"],
     "answers": ["Easy ways to wear a scarf: the Parisian loop (fold it in half, drape it around your neck and pull "
                 "the ends through the loop), a simple drape with both ends hanging in front, a once-around wrap, or "
                 "a loose knot. Silk scarves can be tied as a neckerchief, a headband or on a bag handle, and a "
                 "blanket scarf works as a wrap over a coat."]},

    {"id": "fashion.style.patterns",
     "any": ["mix patterns", "mixing patterns", "mix prints", "mixing prints", "pattern mixing", "print mixing",
             "mix and match patterns", "stripes and florals", "plaid and stripes", "stripes with plaid",
             "two patterns", "patterns together", "prints together", "clashing patterns", "pattern clash*"],
     "not": DECOR,
     "answers": ["Vary the scale: pair a big pattern with a small one, like wide stripes with a tiny floral, keep one "
                 "shared color linking them, and let solid pieces break them up. Stripes, polka dots and leopard "
                 "print act almost like neutrals and mix easily; start with two patterns before trying three."]},

    {"id": "fashion.style.metals",
     "any": ["gold and silver", "silver and gold", "mix metals", "mixing metals", "mixed metals", "gold or silver",
             "silver or gold", "mix gold", "mixing gold"],
     "also": [["jewelry", "jewellery", "rings", "ring", "necklace*", "earrings", "bracelet*", "watch", "wear",
               "wearing", "accessor*", "mix", "mixing", "skin"]],
     "not": ["price*", "invest*", "stock*", "coin*", "bullion", "olympic*", "medal*", "ounce*"],
     "answers": [_metals]},

    {"id": "fashion.style.skin_tone",
     "any": ["skin tone", "skin tones", "undertone*", "complexion", "my coloring", "color season", "color analysis",
             "colour analysis", "colors suit me", "colours suit me", "color suits me", "colors look good on me",
             "colors flatter", "colours flatter", "flattering colors", "flattering colours", "pale skin",
             "fair skin", "dark skin", "olive skin", "tan skin", "colors look best on me", "colors suit my"],
     "also": [["color*", "colour*", "wear", "wearing", "clothes", "outfit*", "shades", "suit me", "look good",
               "flatter*", "palette"]],
     "not": ["makeup", "foundation", "concealer", "lipstick", "blush", "hair dye", "hair color", "dye my hair",
             "sunscreen", "rash", "acne", "eczema", "spots", "mole*", "cancer", "skincare", "skin care", "tanning"],
     "answers": ["Start with your undertone: if the veins on your wrist look greenish and gold jewelry flatters you, "
                 "you're warm, so earthy shades like olive, camel, coral, rust and warm red suit you. Bluish veins "
                 "and a liking for silver mean cool, so try navy, emerald, jewel tones, lavender and icy pastels. "
                 "If you can't tell, you're likely neutral and can wear most colors."]},

    {"id": "fashion.style.trends_into_style",
     "any": ["incorporate", "incorporating", "add trends", "adding trends", "mix trends", "keep up with",
             "trendy pieces", "trendy and classic", "classic and trendy", "trendy with classic", "classic with trendy",
             "mix trendy", "mixing trendy", "trendy items", "trend pieces",
             "keeping up with", "follow trends", "following trends", "stay on trend", "staying on trend",
             "stay trendy", "be trendy", "look trendy", "stay fashionable", "trendy without", "trends without",
             "trendy but", "into my style", "into my wardrobe", "into my personal style", "into my look"],
     "also": [["trend", "trends", "trendy", "fashion", "fashionable", "on trend"]],
     "not": ["tech*", "technology", "market*", "stock*", "industry", "business", "news", "social media marketing"],
     "answers": [_trends_into_style]},

    {"id": "fashion.style.sustainable",
     "any": ["sustainab*", "eco friendly", "eco conscious", "ethical", "ethically", "environmentally friendly",
             "fast fashion", "slow fashion", "greener", "better for the planet", "environment", "environmental",
             "less wasteful", "reduce waste"],
     "also": [["wardrobe", "clothes", "clothing", "fashion", "outfit*", "closet", "jeans", "shoes", "shopping",
               "shop"]],
     "not": ["brand", "brands", "label", "labels", "companies", "stores", "store", "shops", "what is", "what does",
             "mean", "definition", "industry", "food", "grocer*", "kitchen", "home", "house", "garden*", "travel",
             "career", "job", "degree"],
     "answers": ["Start with what you own and buy second-hand first: thrift stores, Vinted, Depop, Poshmark and "
                 "ThredUp have great finds. When you buy new, choose fewer, better-made pieces in durable or "
                 "recycled fibers from brands that share how they make clothes, like Patagonia or Eileen Fisher, "
                 "and make them last by washing cold, air-drying and mending."]},

    {"id": "fashion.style.dress_better",
     "any": ["dress better", "dressing better", "look more put together", "look put together", "more put together",
             "look more stylish", "more stylish", "improve my style", "upgrade my style", "step up my style",
             "more fashionable", "look more polished", "more polished", "elevate my style", "elevate my wardrobe",
             "elevate my look", "look classy", "look more classy", "look expensive", "look more expensive",
             "dress classy", "dress well", "dress more maturely", "look more mature", "upgrade my wardrobe",
             "improve my wardrobe", "better dressed", "well dressed", "dress nicer", "dress nicely", "look sharp",
             "look sharper", "dress stylishly", "more stylishly", "dress more stylish", "dress with more style",
             "always end up in jeans", "always wear jeans and", "wear the same thing every day",
             "wear the same clothes every day", "stuck in a style rut", "in a style rut", "fashion rut"],
     "not": ["website", "home", "house", "room", "resume", "cv", "writing", "garden", "kids", "my son",
             "my daughter", "dog", "cat",
             # other things that can look polished or stylish: grooming, rooms, cars, slides
             "makeup", "make up", "hair", "hairstyle*", "haircut*", "eyebrow*", "brows", "lashes", "nails", "nail",
             "manicure*", "skincare", "beard*", "mustache*", "lipstick*", "kitchen*", "bathroom*", "bedroom*",
             "living room", "patio", "porch", "yard", "backyard", "balcony", "apartment", "car", "cars", "truck",
             "presentation*", "slides", "powerpoint", "instagram", "feed", "blog", "handwriting", "plating"],
     "answers": [_dress_better]},

    {"id": "fashion.style.style_piece",
     "any": ["how to style", "how do i style", "how should i style", "how can i style", "ways to style",
             "how to wear", "how do i wear", "how should i wear", "how can i wear", "ways to wear", "what to wear with",
             "what should i wear with", "what can i wear with", "what do i wear with", "what goes with",
             "what goes well with", "what to pair with", "pair with", "style my", "outfit ideas with",
             "outfits with", "dress up", "dress down", "wear it with", "style it", "style them", "wear them with",
             "wear casually", "casually"],
     "also": [STYLE_PIECES],
     "not": DECOR + ["wedding", "funeral", "interview", "shoes", "socks", "belt", "tie", "ties"],
     "weight": 0.15,
     "answers": [_style_piece]},
]
