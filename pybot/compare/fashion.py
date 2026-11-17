"""Clothing, shoe and fabric pairs that leisure.py does not cover: knits, coats, boots, dress
lengths, dress codes, tops, vests, heels and loafers, leathers and synthetics, loungewear,
one-pieces and suit fits. Jewelry metals, denim fits, blazers and tuxedos are in leisure.py."""

PAIRS = [
    {"id": "clothes.cardigan_sweater",
     "sides": [["cardigan"], ["sweater", "pullover", "jumper", "pullover sweater"]],
     "not": ["sweatshirt", "hoodie"],
     "answer": "A cardigan opens down the front with buttons or a zip, so you can wear it open as a light layer, "
               "while a sweater (a pullover or jumper) has no opening and goes on over your head. Cardigans are "
               "easier to take on and off indoors; pullovers are a little warmer."},
    {"id": "clothes.dress_casual_shirt",
     "sides": [["dress shirt", "formal shirt"], ["casual shirt", "casual button down", "casual button up",
                                                   "everyday shirt"]],
     "answer": "A dress shirt has a stiffer collar (often with collar stays), long tails that stay tucked, sleeves "
               "sized to the cuff and smooth fabrics like poplin or twill, made to wear with a suit and tie. A casual "
               "shirt has a softer or button-down collar, a shorter, straight hem to wear untucked and textured "
               "fabrics like oxford cloth, chambray, linen or flannel."},
    {"id": "clothes.sweater_sweatshirt",
     "sides": [["sweater", "knit sweater", "jumper"], ["sweatshirt", "crewneck sweatshirt"]],
     "not": ["hoodie", "cardigan"],
     "answer": "A sweater is knitted from yarn like wool, cotton or cashmere, while a sweatshirt is cut and sewn from "
               "cotton jersey or fleece, usually with ribbed cuffs and hem. Sweaters look dressier and layer over "
               "shirts; sweatshirts are casual and easy to machine-wash."},
    {"id": "clothes.parka_puffer",
     "sides": [["parka"], ["puffer", "puffer jacket", "puffer coat", "down jacket", "down coat", "puffy jacket"]],
     "answer": "A parka is a longer coat, hip to thigh length, with a hood and a weatherproof shell over the "
               "insulation, built for wind, rain and snow. A puffer is a quilted jacket whose puffy sections hold down "
               "or synthetic fill; it's lighter and packs small but is often shorter and less weatherproof. A puffer "
               "parka combines both."},
    {"id": "shoes.chelsea_chukka",
     "sides": [["chelsea boot", "chelsea boots", "chelsea"], ["chukka", "chukka boot", "chukka boots"],
               ["desert boot", "desert boots"]],
     "not": ["football", "soccer", "polo", "fc", "london"],
     "answer": "Chelsea boots slip on, with elastic side panels and no laces, while chukkas are ankle boots with two or "
               "three pairs of eyelets for laces. Desert boots are a type of chukka with a crepe rubber sole, made "
               "famous by Clarks. Chelseas look sleeker and dressier; chukkas are more casual."},
    {"id": "dress.lengths",
     "sides": [["midi", "midi dress", "midi skirt", "midi length"], ["maxi", "maxi dress", "maxi skirt"],
               ["mini", "mini dress", "mini skirt", "miniskirt"], ["knee length", "knee length dress"],
               ["tea length", "tea length dress"]],
     "not": ["cooper", "van", "pad", "pads", "keyboard", "controller", "fridge", "itx", "golf", "mac", "imac",
             "macbook", "ipad", "iphone", "drone", "dji", "pc", "computer", "countryman", "bike", "fan", "split",
             "speaker", "camera"],
     "answer": "It's the length: a mini ends above the knee, a knee-length dress just at it, a midi between the knee "
               "and the ankle (usually mid-calf, with tea length just below), and a maxi at the ankle or the floor. "
               "Midis are the most versatile for work and weddings, maxis suit summer and the beach, and minis are "
               "the most casual or party-ready."},
    {"id": "dress.formal_semi_formal",
     "sides": [["formal", "formal attire", "formal wear", "formalwear"],
               ["semi formal", "semi formal attire", "semiformal", "semi formal wear"]],
     "not": ["letter", "letters", "email", "emails", "english", "language", "writing", "speech", "greeting",
             "spanish", "french", "grammar"],
     "answer": "Formal usually means black tie or close to it: a tuxedo or dark suit and tie for men, and a "
               "floor-length gown or a very elegant cocktail dress for women. Semi-formal is a step down: a suit, with "
               "or without a tie, and a knee-length or midi cocktail dress, a dressy jumpsuit or a skirt and dressy "
               "top."},
    {"id": "clothes.blouse_shirt",
     "sides": [["blouse"], ["shirt", "button down", "button up", "dress shirt"]],
     "not": ["t shirt", "tee shirt", "polo shirt"],
     "answer": "A blouse is a woman's top, usually in a soft, drapey fabric like silk, chiffon or crepe, often with "
               "details like ruffles, bows or gathered sleeves. A shirt usually means a collared, button-front top in "
               "crisper cotton, cut for men or women. Many people use the words loosely."},
    {"id": "clothes.vest_waistcoat",
     "sides": [["vest"], ["waistcoat"], ["gilet"]],
     "not": ["life vest", "safety vest", "life jacket"],
     "answer": "In American English a vest is the sleeveless layer worn over a shirt, which the British call a "
               "waistcoat; in British English a vest is an undershirt or tank top. A gilet is a padded, quilted or "
               "fleece sleeveless jacket worn for warmth."},
    {"id": "clothes.jacket_coat",
     "sides": [["jacket"], ["coat", "overcoat"]],
     "not": ["paint", "painting", "primer", "fur", "dog", "cat", "suit jacket", "sport coat", "sports coat",
             "life jacket", "lab coat", "top coat", "base coat", "clear coat", "coat of"],
     "answer": "A coat is longer, usually reaching the hips, thighs or knees, and is made to go over other clothes for "
               "warmth, while a jacket is shorter, ending at the waist or hips, and lighter. Blazers and denim "
               "jackets are jackets; overcoats, parkas and trench coats are coats."},
    {"id": "clothes.trench_raincoat",
     "sides": [["trench coat", "trench"], ["raincoat", "rain jacket", "rain coat", "mac", "mackintosh"]],
     "not": ["war", "warfare", "ww1", "world war", "foot"],
     "answer": "A trench coat is one style of raincoat: double-breasted and belted, usually in water-resistant cotton "
               "gabardine with a storm flap and epaulettes, first made for First World War officers. A raincoat is "
               "any waterproof coat, from rubberized macs to packable nylon shells; most trenches handle showers "
               "rather than downpours."},
    {"id": "shoes.loafers_moccasins",
     "sides": [["loafer", "loafers"], ["moccasin", "moccasins", "driving moccasin", "driving shoes"]],
     "answer": "Loafers are slip-on shoes with a separate, stiff sole and a heel, so they can be dressy, like penny or "
               "horsebit loafers. Moccasins are softer, with the leather wrapping under the foot in one piece and a "
               "thin sole or none, so they're more casual, like driving moccasins and slippers."},
    {"id": "shoes.pumps_heels",
     "sides": [["pumps", "court shoes"], ["heels", "high heels"], ["stilettos", "stiletto heels"],
               ["block heels", "block heel"], ["wedges", "wedge heels"]],
     "not": ["breast pump", "breast pumps", "water pump", "pool pump", "heat pump", "fuel pump"],
     "answer": "Heels is the broad word for any shoe with a raised heel. Pumps (court shoes in the UK) are one classic "
               "type: closed, low-cut and slip-on, with no straps. Stilettos have a very thin, tall heel, block heels "
               "a wide, steady one, and wedges a sole that rises all the way from toe to heel, the easiest to walk "
               "in."},
    {"id": "fabric.suede_nubuck",
     "sides": [["suede"], ["nubuck"]],
     "answer": "Both are buffed leathers with a soft nap. Suede comes from the inner side of the hide, so it's softer "
               "and more delicate, while nubuck is sanded on the tougher outer side, so it's thicker and more "
               "durable. Both need a brush and a protector spray and should be kept dry."},
    {"id": "fabric.polyester_nylon",
     "sides": [["polyester"], ["nylon"]],
     "not": ["string", "strings", "guitar", "rope", "tent", "carpet", "rug"],
     "answer": "Both are strong synthetic fibers made from petroleum. Nylon is softer, stretchier and more "
               "abrasion-resistant, so it's used for tights, swimwear and outdoor gear, but it absorbs a little water. "
               "Polyester dries faster, holds its color and shape better and resists sun damage, so it's common in "
               "activewear and everyday clothes."},
    {"id": "fabric.wool_acrylic",
     "sides": [["wool", "merino", "lambswool", "wool sweater"], ["acrylic", "acrylic sweater", "acrylic yarn"]],
     "not": ["paint", "painting", "nails", "canvas", "sheet", "plexiglass", "glass"],
     "answer": "Wool is warmer for its weight, breathes, resists odor and lasts for years with care, but it costs more "
               "and needs gentle washing. Acrylic is a cheap synthetic that's soft and machine-washable but pills, "
               "holds smells, isn't as warm, and can feel sweaty. For sweaters you'll keep, wool or a wool-rich blend "
               "is worth it."},
    {"id": "clothes.joggers_sweatpants",
     "sides": [["joggers", "jogger pants"], ["sweatpants", "sweats", "track pants", "trackies", "tracksuit bottoms"]],
     "not": ["leggings", "yoga pants"],
     "answer": "Joggers are slimmer and tapered, with cuffed ankles and often lighter fabric, so they look neater out of "
               "the house. Classic sweatpants are looser and straighter, usually in thick fleece-backed cotton, made "
               "for lounging and warmth."},
    {"id": "clothes.tights_leggings",
     "sides": [["tights", "pantyhose", "nylons", "stockings", "hosiery"], ["leggings"]],
     "not": ["yoga pants", "joggers", "sweatpants"],
     "answer": "Tights are thin hosiery with feet, sheer to opaque, worn under skirts and dresses, while leggings are "
               "thicker, footless and opaque, made to be worn as pants on their own. Pantyhose are very sheer tights, "
               "and stockings stop at the thigh."},
    {"id": "clothes.romper_jumpsuit",
     "sides": [["romper", "rompers", "playsuit", "playsuits"], ["jumpsuit", "jumpsuits", "boiler suit", "boilersuit"],
               ["overalls", "dungarees"]],
     "not": ["baby", "babies", "newborn", "toddler", "infant"],
     "answer": "All are one-piece outfits joining a top and a bottom. A romper (playsuit) has shorts, a jumpsuit has "
               "full-length trousers, and overalls (dungarees) are trousers with a bib and shoulder straps worn over a "
               "top. Rompers are casual and summery, while a jumpsuit can be dressed up for weddings and dinners."},
    {"id": "clothes.suit_fits",
     "sides": [["slim fit", "slim cut", "slim fitting", "slim fit suit", "slim fit shirt"],
               ["classic fit", "regular fit", "standard fit", "classic cut", "regular cut", "classic fit suit",
                "regular fit shirt"],
               ["modern fit", "tailored fit", "athletic fit", "modern cut"]],
     "also": [["suit", "suits", "shirt", "shirts", "dress shirt", "blazer", "jacket", "trousers", "slacks",
               "chinos", "tux", "tuxedo"]],
     "not": ["jeans", "denim"],
     "answer": "Slim fit is cut closest to the body, with a narrower chest, waist, sleeves and legs, so it looks sharp "
               "on slimmer builds. Classic or regular fit has the most room through the chest and waist for comfort "
               "and broader builds, and modern or tailored fit sits in between. Pick the one that lets you move "
               "without the fabric pulling or billowing."},
]
