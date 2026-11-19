"""Other angles of the everyday fashion topics, the aspect people ask once they own the thing: watch water
resistance and band sizing, tie width and bow ties, suit buttons, lint and storage, stretching tight shoes
and how long good ones last, scarves that slip, leggings at the office or rolling down, shoes for joggers,
graying whites, a bra for a strapless dress, cleaning running shoes, running versus walking shoes, how
loafers should fit, softening stiff jeans, a zip that slides down, black at a cocktail party, a cover-up for
a cocktail dress, breaking in or airing out a leather jacket, socks for boots, musty closets, stretched
cuffs, K-pop's influence, getting rid of clothes the green way and when to replace running shoes.
Several asks here are taken by other areas at 0.8 (sports for joggers and running shoes, compare for
"running vs walking"), so those entries carry weight.
"""

from ._shared import has_phrase

WATCH = ["watch", "watches", "wristwatch", "rolex", "seiko", "casio", "g shock", "apple watch", "smartwatch",
         "fitbit", "garmin", "dive watch", "omega", "timex", "citizen"]
SUIT = ["suit", "suits", "suit jacket", "blazer", "blazers", "sport coat", "tux", "tuxedo"]
LEGGINGS = ["leggings", "yoga pants", "tights"]
RUNNING_SHOES = ["running shoes", "running shoe", "runners", "running sneakers", "hokas", "brooks", "asics",
                 "trail shoes"]
CLOTHES = ["clothes", "clothing", "wardrobe", "jeans", "shoes", "sweaters", "shirts", "dresses", "garments",
           "outfits", "closet", "t shirts", "tees", "coats", "jackets", "textiles"]


def _water(turn, ctx):
    if has_phrase(turn, ["shower", "showers", "bath", "hot tub", "sauna"]):
        return ("Most water-resistant watches handle splashes and a quick rinse, but hot showers, baths and "
                "saunas are a bad idea: heat and steam make the seals expand and let moisture in, and soap wears "
                "them down. Take it off for hot water, and have the seals checked every couple of years.")
    return ("The meter rating isn't a real depth: 30 m (3 ATM) means splashes and rain only, 50 m is fine for a "
            "swim in a pool, 100 m covers swimming and snorkeling, and 200 m or a dive watch is for diving. Keep "
            "the crown screwed in, don't press buttons underwater, skip hot tubs and saunas, and rinse it in "
            "fresh water after the sea.")


def _band(turn, ctx):
    if has_phrase(turn, ["leather", "strap", "rubber", "silicone", "nato", "fabric"]):
        return ("A strap that's too loose needs another hole: a leather punch, or any watch shop, adds one in a "
                "minute, and a shorter strap length is cheap if the holes run out. If it's between holes, a NATO "
                "or a strap with micro-adjust holes gives a finer fit.")
    return ("A jeweler or watch shop will take out links in a few minutes, often for free if you bought it there, "
            "or you can push the pins out yourself with a cheap link-removal tool, taking links evenly from both "
            "sides of the clasp. For a fine-tune, most clasps have micro-adjust holes you can move with a pin; "
            "leave room for a finger to slip under.")


def _tie_width(turn, ctx):
    return ("Match the tie to your lapels: about 2.5 to 3 inches (6 to 7.5 cm) at the widest point for slim lapels "
            "and slim-fit suits, and 3 to 3.5 inches (7.5 to 9 cm) for standard ones. Skinny ties under about "
            "2.25 inches look trendy and casual, and broad shoulders carry a slightly wider tie.")


def _cocktail_black(turn, ctx):
    return ("Yes, black is always safe for cocktail attire: a little black dress, a black jumpsuit or a dark suit "
            "all fit the dress code. Add life with metallic or colorful shoes, a bold lip or statement jewelry, "
            "and save all-black for evening rather than a sunny daytime party.")


def _yes(turn, text):
    return ("Yes, " + text[0].lower() + text[1:]) if turn.qtype == "yesno" else text


def _leggings_office(turn, ctx):
    return _yes(turn, "In a business-casual or relaxed office, thick, opaque leggings can work under a tunic, a "
                      "long sweater or a dress that covers your bottom, with ankle boots or loafers and a blazer "
                      "or cardigan on top. In a formal office, ponte or knit trousers give the same comfort and "
                      "look tailored.")


def _joggers(turn, ctx):
    return ("Clean, low-profile sneakers suit joggers best: white leather low-tops, retro runners, canvas "
            "slip-ons or minimal trainers, with the hem stopping at or just above the ankle so it doesn't bunch. "
            "For a dressier look, slim tapered joggers work with Chelsea boots or loafers.")


ENTRIES = [
    {"id": "fashion.watch.water_resistance",
     "any": ["water resistant", "water resistance", "waterproof", "water proof", "swim", "swimming", "swim with",
             "shower", "showers", "snorkel*", "diving", "atm", "50m", "100m", "30m", "50 meters", "100 meters",
             "30 meters", "200 meters"],
     "also": [WATCH],
     "not": ["watch the", "watch my", "watch out", "watch them", "watch tv", "watching", "to watch", "watch a",
             "watch it", "watch swimming", "watch diving", "kid*", "child*", "dog*", "phone", "iphone", "earbuds",
             "airpods", "camera"],
     "weight": 0.1,
     "ask": "",
     "answers": [_water]},

    {"id": "fashion.watch.band_fit",
     "any": ["too loose", "too tight", "too big", "too small", "resize*", "resizing", "remove links",
             "take out links", "take links out", "remove a link", "adjust the band", "adjust the strap",
             "shorten the band", "shorten the strap", "band size", "strap size", "slides around", "spins around",
             "loose on my wrist", "tight on my wrist", "another hole", "extra hole"],
     "also": [["band", "bands", "bracelet", "strap", "straps", "links", "link", "clasp"], WATCH],
     "not": ["fitbit", "garmin", "apple watch", "smartwatch", "rubber band", "hair band", "music", "headband"],
     "weight": 0.1,
     "ask": "",
     "answers": [_band]},

    {"id": "fashion.hat.beanie_hair",
     "any": ["hat hair", "flat hair", "flattens my hair", "flatten my hair", "ruin my hair", "ruins my hair",
             "messes up my hair", "mess up my hair", "dents my hair", "static", "frizz*"],
     "also": [["beanie", "beanies", "hat", "hats", "cap", "caps", "toque", "beret", "berets", "hood"]],
     "not": ["baby*", "toddler*", "dog*", "cat*"],
     "ask": "",
     "answers": ["Put it on over completely dry hair, wear it loose and slouchy or set back off your hairline rather "
                 "than pulled down tight, and choose a silk- or satin-lined beanie, which cuts frizz and static. A "
                 "low bun, braid or side part hides dents best, and a little dry shampoo or a quick brush at the "
                 "roots revives it once the hat comes off."]},

    {"id": "fashion.style.tie_width",
     "any": ["tie width", "width of my tie", "width of a tie", "how wide", "skinny tie", "skinny ties", "slim tie",
             "slim ties", "wide tie", "wide ties", "thin tie", "thin ties", "narrow tie", "narrow ties"],
     "also": [["tie", "ties", "necktie", "neckties"], ["wide", "width", "skinny", "slim", "narrow", "thin",
                                                      "inches", "cm"]],
     "not": ["bow tie*", "tie dye", "zip tie*", "tie down", "tie up", "tie a"],
     "weight": 0.1,
     "ask": "",
     "answers": [_tie_width]},

    {"id": "fashion.style.bow_tie_or_tie",
     "any": ["bow tie", "bow ties", "bowtie", "bowties"],
     "also": [["or a tie", "or a regular tie", "or a necktie", "or necktie", "or tie", "instead of a tie",
               "regular tie", "normal tie", "necktie", "vs", "versus", "should i wear", "can i wear", "okay to wear",
               "ok to wear", "appropriate"]],
     "not": ["tie a bow tie", "tie my bow tie", "how to tie", "how do i tie", "kid*", "toddler*", "dog*", "cat*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["A bow tie belongs with a tuxedo, so for black tie wear a black silk one. With a regular suit, a "
                 "necktie is the safer choice; a bow tie still works for a creative, vintage or summer look, as "
                 "long as it's a self-tie or one that looks hand-tied rather than a stiff clip-on."]},

    {"id": "fashion.suit.buttons",
     "any": ["button my", "button the", "button it", "unbutton*", "buttoned", "buttoning", "which buttons",
             "bottom button", "top button", "middle button", "sometimes always never", "when i sit",
             "when sitting", "sit down", "sitting down"],
     "also": [SUIT + ["jacket", "blazer", "sport coat", "two button", "three button", "double breasted"]],
     "not": ["shirt", "collar", "cardigan", "coat in the car", "car seat", "baby*", "kid*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Unbutton your jacket when you sit down and fasten it again when you stand. On a two-button jacket "
                 "do up only the top button, on a three-button the middle one (the top is optional), and never the "
                 "bottom; a one-button jacket stays done up when standing, and a double-breasted one stays "
                 "buttoned, even seated."]},

    {"id": "fashion.suit.lint_hair",
     "any": ["lint", "pet hair", "dog hair", "cat hair", "fluff", "hair off", "fibers off", "dust off",
             "lint roller", "lint brush"],
     "also": [SUIT + ["coat", "coats", "wool coat", "peacoat", "jacket", "trousers", "pants", "black clothes",
                      "dark clothes", "sweater", "sweaters", "dress", "clothes", "clothing", "shirt"]],
     "not": ["dryer", "dryer vent", "lint trap", "belly button", "navel", "couch", "sofa", "carpet", "rug", "car",
             "bed", "sheets", "fuzz on my face", "peach fuzz", "facial"],
     "ask": "",
     "answers": ["A sticky lint roller is the quickest fix, and a stiff clothes brush, stroked downward with the "
                 "grain, lifts lint and hair from wool without wearing it. With nothing to hand, wrap packing or "
                 "masking tape sticky side out around your fingers, or run a slightly damp rubber glove over the "
                 "fabric, which balls pet hair up."]},

    {"id": "fashion.suit.store",
     "any": ["store", "stored", "storing", "storage", "between wears", "keep it sharp", "keep my suit",
             "keep a suit", "hang it", "hang my suit", "hang a suit", "garment bag", "hanger", "hangers"],
     "also": [SUIT],
     "not": ["closet space", "closet bigger", "pack", "packing", "suitcase", "travel*", "wedding dress",
             "bathing suit", "swimsuit", "wetsuit", "kid*", "baby*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Hang it on a wide, shaped wooden hanger with the jacket buttoned, the pockets emptied and the "
                 "trousers clipped by the hem or folded over the bar, and keep it in a breathable cotton garment "
                 "bag rather than the dry cleaner's plastic. Brush it after each wear and give it a day or two to "
                 "rest so the wool recovers; cedar blocks keep moths off."]},

    {"id": "fashion.shoes.stretch_tight",
     "any": ["too tight", "too narrow", "too small", "pinch*", "squeez*", "stretch*", "widen", "a bit tight",
             "little tight", "tight across", "tight in the toe", "tight at the toe", "cramp my toes"],
     "also": [["shoes", "shoe", "dress shoes", "loafers", "oxfords", "heels", "pumps", "flats", "boots", "sneakers",
               "brogues", "derbies", "sandals"], ["stretch*", "widen", "bigger", "loosen*", "give", "bit more room",
                                                  "more room", "can i", "how do i", "how can i", "is there a way"]],
     "not": ["kid*", "child*", "toddler*", "baby*", "socks", "stretch mark*", "hamstring*", "calf stretch*",
             "stretching exercise*", "plantar", "bunion*", "swollen", "swelling", "pregnan*", "laces", "jeans",
             "too big", "slip*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Yes, leather shoes can be stretched a little, mostly in width rather than length: leave a shoe "
                 "stretcher in them overnight, or spray the tight spot with a stretching spray and wear them with "
                 "thick socks. Warming the leather with a hair dryer while you flex your foot helps too, and a "
                 "cobbler can widen them by about half a size; synthetic and patent shoes barely stretch."]},

    {"id": "fashion.shoes.lifespan",
     "any": ["how long", "last", "lasts", "lifespan", "resole*", "re sole*", "new soles", "sole replaced",
             "replace the sole*", "worth repairing", "repair them", "cobbler"],
     "also": [["dress shoes", "leather shoes", "oxfords", "brogues", "derbies", "loafers", "boots",
               "goodyear welted", "welted", "good shoes", "quality shoes"]],
     "not": ["running shoes", "sneakers", "trainers", "break in", "breaking in", "polish*", "kid*", "child*",
             "toddler*", "how long to", "how long does it take", "how long should i wait",
             # "Bought boots online. How long do I have to send them back?": a return window, not wear.
             "return", "returns", "returned", "returning", "send back", "send them back", "send it back", "refund*",
             "exchange*", "receipt", "how long do i have", "ship", "shipped", "shipping", "arrive", "deliver*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Well-made Goodyear-welted leather shoes and boots can last ten years or more and be resoled "
                 "several times by a cobbler, usually for less than half the price of a new pair; cheaper shoes "
                 "with glued, cemented soles are harder to repair. Rotate pairs, use cedar shoe trees and condition "
                 "the leather, and resole before the wear reaches the cork or welt."]},

    {"id": "fashion.scarf.wear_secure",
     "any": ["slip*", "slide*", "falls off", "falling off", "keeps falling", "stay put", "stay in place",
             "stay on", "blanket scarf", "oversized scarf", "big scarf", "wrap scarf", "with a coat",
             "with my coat", "over my coat", "over a coat", "wear a blanket"],
     "also": [["scarf", "scarves", "shawl", "shawls", "pashmina", "pashminas", "blanket scarf", "wrap"],
              ["slip*", "slide*", "fall*", "stay*", "blanket scarf", "oversized", "big", "chunky", "coat", "coats",
               "wear", "style"]],
     "not": ["head scarf", "headscarf", "hijab*", "tie a scarf", "colors", "colour*", "color", "wash*", "clean*",
             "kid*", "dog*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Drape a big blanket scarf over a coat by folding it into a triangle across your shoulders with the "
                 "point at the back, or loop it loosely once around your neck and let the ends hang inside the open "
                 "coat. To stop a scarf slipping, tie a loose knot, belt it at the waist over the coat, or fix it "
                 "with a brooch or scarf pin; wool and cashmere grip better than silk."]},

    {"id": "fashion.leggings.office",
     "any": ["to work", "to the office", "at work", "at the office", "for work", "for the office",
             "business casual", "work appropriate", "office appropriate", "professional"],
     "also": [["leggings", "yoga pants", "jeggings"]],
     "not": ["workout*", "work out", "working out", "gym", "run", "running", "yoga class", "kid*", "toddler*",
             "nurse*", "scrubs", "tights for work boots", "construction"],
     "weight": 0.1,
     "ask": "",
     "answers": [_leggings_office]},

    {"id": "fashion.leggings.roll_down",
     "any": ["roll down", "rolls down", "rolling down", "roll up", "rolling up", "slide down", "slides down",
             "sliding down", "fall down", "falls down", "falling down", "slip down", "slips down", "slipping down",
             "keep pulling", "keeps falling", "pull them up", "pulling them up", "stay up", "stay put"],
     "also": [LEGGINGS + ["bike shorts", "running shorts", "joggers", "sweatpants", "workout pants", "gym shorts"]],
     "not": ["kid*", "toddler*", "baby*", "stockings", "garter*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Leggings roll or slide when the waistband is too narrow, too big or too low, so look for a high "
                 "rise with a wide, flat waistband of 3 inches or more, ideally with a drawcord or silicone grip "
                 "inside. Check the size too: one that's a little big slips, and a too-tight one rolls over at the "
                 "top."]},

    {"id": "fashion.shoes.with_joggers",
     "any": ["joggers", "jogger pants", "jogger", "sweatpants", "track pants", "trackies", "tracksuit bottoms"],
     "also": [["shoes", "shoe", "sneakers", "trainers", "boots", "loafers", "footwear", "kicks"], ["go with",
                                                                                                   "goes with",
                                                                                                   "wear with",
                                                                                                   "pair",
                                                                                                   "with joggers",
                                                                                                   "with my",
                                                                                                   "with them",
                                                                                                   "look good",
                                                                                                   "style"]],
     "not": ["jogging", "jog", "run", "running", "marathon", "5k", "10k", "kid*", "toddler*", "baby*"],
     "weight": 0.2,   # sports.running.skill takes "joggers" for jogging at 0.82
     "ask": "",
     "answers": [_joggers]},

    {"id": "fashion.care.whites_gray",
     "any": ["turning gray", "turn gray", "turned gray", "going gray", "gone gray", "look gray", "looks gray",
             "looking gray", "turning grey", "turn grey", "turned grey", "gone grey", "look grey", "looks grey",
             "grayish", "greyish", "dingy", "dull", "yellowed", "yellowing", "dirty looking", "keep my whites",
             "keep whites white", "whiter", "brighten*", "white again", "stay white", "stays white"],
     "also": [["white clothes", "whites", "white shirts", "white shirt", "white t shirts", "white t shirt",
               "white tees", "white tee", "white socks", "white sheets", "white towels", "white towel",
               "white underwear", "white dress", "white jeans", "white clothing", "white uniform*"]],
     "not": ["sneakers", "shoes", "trainers", "converse", "hair", "teeth", "grout", "paint", "walls", "cat*",
             "dog*", "car", "sweat stain*", "pit stain*", "underarm*", "armpit*", "deodorant"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Whites go gray when dye and dirt from other clothes redeposit, so wash them on their own in warm or "
                 "hot water with a full dose of detergent, without overloading the machine. Add oxygen bleach like "
                 "OxiClean to the wash, or soak dingy pieces in it for a few hours, and dry them in sunlight; save "
                 "chlorine bleach for pure cotton, since it yellows synthetics."]},

    {"id": "fashion.bra.strapless_dress",
     "any": ["bra", "bras", "what to wear under", "wear under", "underneath", "under a strapless",
             "under my strapless", "under a backless", "under my backless"],
     "also": [["strapless", "backless", "open back", "low back", "low cut", "halter", "off the shoulder",
               "off shoulder", "one shoulder", "spaghetti strap*", "thin straps", "sundress", "slip dress",
               "tube top", "bandeau"]],
     "not": ["sports bra*", "nursing", "maternity", "kid*", "teen*", "first bra", "training bra", "surgery",
             "swimsuit", "bikini"],
     "weight": 0.1,
     "ask": "",
     "answers": ["A strapless bra with a silicone grip band, in your true band size or one smaller so it stays up, "
                 "is the classic choice; convertible bras also work for halter and one-shoulder styles. For "
                 "backless or very low-cut dresses, an adhesive stick-on bra or silicone cups suit smaller busts, "
                 "while a dress with a built-in shelf bra or boning needs nothing extra."]},

    {"id": "fashion.care.running_shoes",
     "any": ["clean", "cleaning", "wash", "washing", "washed", "dirty", "muddy", "mud", "stinky", "smell*",
             "stink*", "odor*", "dry them", "drying"],
     "also": [RUNNING_SHOES + ["gym shoes", "athletic shoes"],
              ["clean", "cleaning", "wash", "washing", "washed", "dirty", "muddy", "mud", "smell*", "stink*",
               "odor*", "dry", "drying", "scrub*"]],
     "not": ["replace*", "how often", "how long", "kid*", "toddler*", "white sneakers", "suede", "leather",
             "converse", "vans", "air force"],
     "weight": 0.2,   # sports.running.maintenance takes running-shoe asks at 0.8 with its replace answer
     "ask": "",
     "answers": ["Take out the laces and insoles, brush off dried mud, then scrub the uppers and soles with a soft "
                 "brush and warm water with a little dish soap, and wash the laces and insoles separately. Skip the "
                 "dryer and the radiator, which warp the foam and glue: stuff them with newspaper and let them dry "
                 "at room temperature, and sprinkle baking soda inside overnight if they smell."]},

    {"id": "fashion.shoes.running_vs_walking",
     "any": ["running shoes", "running shoe", "runners"],
     "also": [["walking shoes", "walking shoe", "walking sneakers", "for walking", "walk in", "walking in"],
              ["difference", "different", "vs", "versus", "same", "instead", "or", "can i", "okay", "ok"]],
     "not": ["calories", "burn", "weight loss", "lose weight", "kid*", "toddler*"],
     "weight": 0.2,   # compare's fitness.running_walking (calories) takes "running vs walking" at 0.82
     "ask": "",
     "answers": ["Running shoes have more cushioning, especially in the heel, and a higher heel-to-toe drop to "
                 "absorb landing forces up to three times your body weight; walking shoes are flatter, firmer and "
                 "bend more at the forefoot for a rolling step. Walking in running shoes is perfectly fine, but "
                 "walking shoes are too stiff and flat for regular running."]},

    {"id": "fashion.shoes.loafer_fit",
     "any": ["fit", "fits", "fitting", "should feel", "feel tight", "feel loose", "what size", "size up",
             "size down", "half size", "half a size", "true to size"],
     "also": [["loafers", "loafer", "penny loafers", "moccasins", "drivers", "driving shoes", "slip ons",
               "slip on shoes"]],
     "not": ["slip off", "slips off", "slipping off", "keep slipping", "keeps slipping", "socks", "outfit*",
             "jeans", "suit", "chinos", "kid*", "toddler*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Loafers have no laces to tighten, so buy them snug: firm across the top of your foot, a thumb's "
                 "width or a little less in front of your toes, and your heel lifting only a few millimeters as you "
                 "walk. Leather loafers loosen about half a size as they break in, so don't size up for comfort; "
                 "tight is fine, painful is not."]},

    {"id": "fashion.shoes.penny_horsebit",
     "any": ["penny loafer", "penny loafers", "horsebit", "horse bit", "tassel loafer", "tassel loafers"],
     "also": [["difference", "different", "vs", "versus", "or", "which", "compare*", "dressier", "more formal"]],
     "ask": "",
     "answers": ["Penny loafers have a leather strap across the top with a slot, where students once tucked a coin, "
                 "and are the preppy, more casual classic; horsebit loafers, made famous by Gucci, carry a metal "
                 "snaffle bit instead and look a little dressier, fine with a suit. Tassel loafers sit between "
                 "them, a smart-casual favorite with chinos or a blazer."]},

    {"id": "fashion.jeans.soften",
     "any": ["stiff", "scratchy", "crunchy", "soften*", "softer", "break in", "breaking in", "break them in"],
     "also": [["jeans", "denim", "raw denim", "selvedge"]],
     "not": ["jean jacket", "denim jacket", "shoes", "boots", "kid*", "toddler*", "hard to find", "hard time",
             "fade*", "fading", "shrink*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Wash them inside out in cold water with half a cup of white vinegar or a little fabric softener, "
                 "then tumble on low with a couple of tennis balls to beat the fibers soft. Wearing them is the "
                 "real fix: squats and lunges in the first few wears loosen them fast, and raw denim is meant to "
                 "be worn hard for months before its first wash."]},

    {"id": "fashion.care.zipper_slides",
     "any": ["slides down", "slide down", "sliding down", "keeps coming down", "keeps falling", "falls down",
             "comes undone", "won't stay up", "will not stay up", "does not stay up", "doesn't stay up",
             "creep* down", "keeps opening", "slips down"],
     "also": [["zipper", "zippers", "zip", "fly", "zipper pull"]],
     "not": ["kid*", "toddler*", "baby*", "tent", "sleeping bag", "luggage", "suitcase", "backpack*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["The slider's locking pin has worn, so it no longer holds: zip it up and pinch the slider very "
                 "gently from the sides with pliers to tighten it, testing as you go. A quick fix is a key ring "
                 "through the pull hooked over the button, and a tailor can swap the slider cheaply if it keeps "
                 "dropping."]},

    {"id": "fashion.occasion.cocktail_black",
     "any": ["wear black", "black dress", "all black", "black suit", "in black", "black to a", "wearing black",
             "little black dress", "lbd"],
     "also": [["cocktail", "cocktail party", "cocktail attire", "semi formal", "cocktail dress"]],
     "not": ["wedding", "funeral", "shoes", "heels", "tights", "tie", "kid*"],
     "weight": 0.1,
     "ask": "",
     "answers": [_cocktail_black]},

    {"id": "fashion.occasion.cover_up_cold",
     "any": ["over a", "over my", "over it", "on top", "cover up", "coat", "jacket", "wrap", "shawl", "stole",
             "keep warm", "stay warm", "when it is cold", "cold", "chilly", "freezing", "winter"],
     "also": [["cocktail dress", "formal dress", "evening dress", "gown", "party dress", "wedding guest dress",
               "bridesmaid dress", "dressy dress", "slip dress", "sleeveless dress", "strapless dress"],
              ["wear over", "over a", "over my", "over it", "on top", "cover up", "coat", "jacket", "wrap", "shawl",
               "stole", "keep warm", "stay warm"]],
     "not": ["kid*", "toddler*", "flower girl", "shoes", "heels", "tights only"],
     "weight": 0.15,   # weather_wear.cold takes "when it's cold" at 0.76 with outdoor layers
     "ask": "",
     "answers": ["A tailored wool coat in black, camel or a jewel tone looks polished over a cocktail or evening "
                 "dress, and a faux-fur stole, a cashmere wrap or a cropped velvet or tuxedo blazer keeps your "
                 "arms warm indoors. Sheer black tights and closed-toe heels or sleek heeled boots finish the "
                 "look."]},

    {"id": "fashion.care.leather_jacket",
     "any": ["break in", "breaking in", "break it in", "stiff", "soften*", "softer", "smell*", "stink*",
             "odor*", "odour*", "chemical smell", "musty", "reek*"],
     "also": [["leather jacket", "leather jackets", "leather coat", "biker jacket", "moto jacket",
               "bomber jacket", "suede jacket"]],
     "not": ["shoes", "boots", "sofa", "couch", "car", "seat*", "bag", "purse", "kid*"],
     "weight": 0.1,
     "ask": "",
     "answers": [lambda turn, ctx: (
         "Air it out on a wide hanger in a well-ventilated room, out of direct sun, for a few days, and set it "
         "near an open box of baking soda or in a closed bag with a bowl of it, which soaks up chemical and musty "
         "smells. Wipe the lining with a cloth dampened in one part white vinegar to two parts water, and never "
         "soak or machine-wash leather." if has_phrase(turn, ["smell", "smells", "smelly", "stink", "stinks",
                                                               "odor", "odour", "musty", "reek", "reeks",
                                                               "chemical smell", "smelling"]) else
         "Mostly just wear it: a few weeks of moving your shoulders and arms molds stiff leather to you, and "
         "wearing it in light rain or a little body heat speeds that up. A thin coat of leather conditioner on "
         "the elbows and shoulders softens stiff spots; skip soaking it or baking it with a hair dryer, which "
         "dries leather out.")]},

    {"id": "fashion.socks.with_boots",
     "any": ["socks", "sock"],
     "also": [["boots", "boot", "chelsea boots", "hiking boots", "work boots", "cowboy boots", "ankle boots",
               "winter boots", "combat boots", "doc martens"]],
     "not": ["loafers", "sneakers", "sandals", "kid*", "toddler*", "baby*", "diabetic", "compression", "wet socks",
             "smell*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Wear socks that come up past the top of the boot so the shaft doesn't rub your skin: thin merino or "
                 "dress socks with Chelsea and dress boots, and cushioned wool or merino blends with hiking, work "
                 "and winter boots, which keep feet warm and dry and prevent blisters better than cotton. Match the "
                 "socks to your trousers if they'll show."]},

    {"id": "fashion.care.musty_closet",
     "any": ["musty", "mildew*", "damp smell", "smells damp", "smell damp", "mold", "moldy", "mouldy", "stale"],
     "also": [["closet", "closets", "wardrobe", "drawers", "dresser", "stored clothes", "clothes in storage",
               "storage"], ["clothes", "clothing", "shirts", "sweaters", "jackets", "coats", "linens", "smell*"]],
     "not": ["basement", "bathroom", "shower", "car", "fridge", "washing machine", "washer", "towel*", "carpet",
             "wall*", "ceiling"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Store only clean, fully dry clothes, leave a little space between hangers so air moves, and set a "
                 "moisture absorber like DampRid or silica gel packs plus a few cedar blocks in the closet. Leave "
                 "the doors open now and then, and rewash musty pieces with a cup of white vinegar in the rinse and "
                 "dry them in the sun."]},

    {"id": "fashion.care.stretched_cuffs",
     "any": ["stretched out", "stretched", "lost its shape", "lost their shape", "saggy", "gone loose",
             "got loose", "become loose", "gotten loose"],
     "also": [["cuffs", "cuff", "sleeves", "hem", "neckline", "collar", "waistband", "ribbing", "ribbed"],
              ["sweater", "sweaters", "jumper", "jumpers", "cardigan", "cardigans", "sweatshirt", "hoodie", "knit",
               "t shirt", "tee", "shirt"]],
     "not": ["leggings", "jeans", "kid*", "dog*", "yoga", "exercise*", "muscle*", "stretching"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Dip just the stretched cuffs or hem in hot water, squeeze them out and blast them dry with a hair "
                 "dryer on high; cotton and wool ribbing tighten back up, and you can repeat it. For wool, warm water "
                 "and reshaping by hand while it dries flat is gentler, while acrylic barely recovers, so a tailor "
                 "can run elastic thread through the ribbing instead."]},

    {"id": "fashion.culture.kpop_influence",
     "any": ["k pop", "kpop", "bts", "blackpink", "korean wave", "hallyu", "k drama", "k dramas", "korean pop",
             "korean idols", "k pop idols"],
     "also": [["influence*", "influenced", "changed", "change", "changing", "impact*", "effect*", "shaped",
               "affected", "trend*", "fashion", "wear", "wearing", "style", "styles", "clothes", "outfits", "brands",
               "look"]],
     "not": ["song*", "album*", "concert ticket*", "tickets", "learn korean", "dance*", "lyrics", "music video*",
             "merch"],
     "weight": 0.1,
     "ask": "",
     "answers": ["K-pop made oversized, gender-fluid streetwear mainstream in the West: boxy blazers and suits, "
                 "layered hoodies and wide trousers, bucket hats, chunky sneakers, bold hair colors and makeup on "
                 "men. Idols are now global ambassadors for luxury houses, like Jennie for Chanel, Jisoo for Dior "
                 "and BTS for Louis Vuitton, so their airport outfits sell out fast and Korean labels like Ader "
                 "Error and Gentle Monster gained a Western following."]},

    {"id": "fashion.wardrobe.get_rid_eco",
     "any": ["get rid of", "getting rid of", "dispose*", "throw away", "throw out", "throwing out", "toss",
             "declutter*", "clear out", "clearing out", "do with", "part with", "pass on", "never wear",
             "no longer wear", "do not wear", "old clothes", "unwanted clothes", "outgrown"],
     "also": [CLOTHES, ["eco*", "sustainab*", "environment*", "green", "greenest", "responsib*", "ethical*",
                        "landfill", "planet", "recycl*", "waste", "wasteful", "guilt*", "trash"]],
     "not": ["furniture", "sofa", "couch", "mattress*", "electronics", "phone*", "laptop*", "batter*", "paint",
             "food", "toys", "books", "kid*", "baby*", "smell*", "stain*", "wrinkle*", "odor*", "moth*", "lint",
             "pilling", "bugs", "mildew"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Sell the good pieces first on apps like Vinted, Depop, Poshmark or ThredUp, or swap them with "
                 "friends, then donate what's still wearable. Worn-out or stained items can go to textile recycling "
                 "bins or store take-back programs at H&M, Levi's, The North Face or Patagonia, where they become "
                 "rags, insulation or new fiber, so nothing needs to go in the trash."]},

    {"id": "fashion.shoes.replace_running",
     "any": ["replace", "replacing", "replacement", "last", "lasts", "how long", "how many miles", "how often",
             "wear out", "worn out", "worn down", "lifespan", "mileage", "retire"],
     "also": [RUNNING_SHOES + ["trainers", "sneakers", "athletic shoes", "gym shoes", "walking shoes",
                               "tennis shoes"]],
     "not": ["kid*", "child*", "toddler*", "baby*", "laces", "lace", "smell*", "clean*", "wash*", "squeak*",
             "break in", "breaking in", "brand*", "recommend*", "looking for", "dry", "drying"],
     "weight": 0.15,   # the running-shoe buying guide matches a "my running shoes feel flat" context
     "ask": "",
     "answers": ["Replace running shoes every 300 to 500 miles (about 500 to 800 km), which is roughly every four "
                 "to six months if you run 15 to 20 miles a week. Flattened cushioning, creases in the midsole "
                 "foam, a worn-through tread or new aches in your knees, shins or feet mean they're done, even if "
                 "the uppers still look fine."]},
]
