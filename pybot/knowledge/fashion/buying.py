"""Buying one item: "I'm looking for a new X. What color should I get? / What material is best? /
How much should I spend? / What should I look for?". Three aspect entries (color, material,
budget) answer for the item the message names; buying guides cover items shopping.py has none
for (sneakers, sweaters, dresses, dress shoes, belts, T-shirts, heels, sandals, eyeglasses).

Items are checked in order, so "dress shoes" comes before "dress" and "leather jacket" before
"jacket". Each aspect entry triggers only on the words of items it has an answer for, so its
answer function always finds one. Lists of popular styles or brands stay with the examples rows
(LIST_ASK in `not`).
"""

from ._shared import DECOR, has_phrase
from .shopping import LIST_ASK, LOOK

ITEMS = [
    ("dress_shoes", ["dress shoes", "dress shoe", "oxfords", "oxford shoes", "derbies", "derby shoes", "brogues"]),
    ("sneakers", ["sneakers", "sneaker", "trainers", "tennis shoes"]),
    ("boots", ["boots", "boot", "ankle boots", "chelsea boots"]),
    ("heels", ["heels", "pumps", "high heels", "stilettos"]),
    ("sandals", ["sandals", "sandal", "slides"]),
    ("flats", ["flats", "ballet flats", "ballet flat"]),
    ("loafers", ["loafers", "loafer", "penny loafers", "moccasins"]),
    ("slippers", ["slippers", "slipper", "house shoes"]),
    ("leather_jacket", ["leather jacket", "leather jackets", "biker jacket", "moto jacket"]),
    ("winter_coat", ["winter coat", "winter coats", "coat", "coats", "parka", "parkas", "puffer", "puffer jacket",
                     "overcoat", "wool coat", "down jacket", "winter jacket"]),
    ("blazer", ["blazer", "blazers", "sport coat", "sports coat"]),
    ("suit", ["suit", "suits"]),
    ("jacket", ["jacket", "jackets", "bomber jacket", "denim jacket", "jean jacket", "utility jacket",
                "light jacket", "spring jacket"]),
    ("jeans", ["jeans", "jean", "denim", "pair of jeans"]),
    ("hoodie", ["hoodie", "hoodies", "sweatshirt", "sweatshirts", "zip up hoodie"]),
    ("sweater", ["sweater", "sweaters", "cardigan", "cardigans", "jumper", "knitwear", "pullover"]),
    ("tshirt", ["t shirt", "t shirts", "tee", "tees", "tshirt", "tshirts"]),
    ("polo", ["polo shirt", "polo shirts", "polo", "polos"]),
    ("shirt", ["dress shirt", "dress shirts", "button down", "button downs", "button up", "button ups",
               "oxford shirt", "blouse", "blouses", "shirt", "shirts"]),
    ("pajamas", ["pajamas", "pyjamas", "pjs", "pajama set", "sleepwear", "nightgown", "nightgowns"]),
    ("leggings", ["leggings", "yoga pants"]),
    ("trousers", ["trousers", "pants", "slacks", "chinos", "khakis", "dress pants", "work pants"]),
    ("shorts", ["shorts", "chino shorts"]),
    ("skirt", ["skirt", "skirts"]),
    ("socks", ["socks", "sock", "dress socks"]),
    ("backpack", ["backpack", "backpacks", "rucksack", "book bag", "bookbag", "school bag"]),
    ("handbag", ["handbag", "handbags", "purse", "purses", "tote", "totes", "tote bag", "crossbody", "bag", "bags"]),
    ("wallet", ["wallet", "wallets", "card holder", "cardholder"]),
    ("watch", ["watch", "watches", "wristwatch", "timepiece"]),
    ("sunglasses", ["sunglasses", "sunnies", "shades"]),
    ("eyeglasses", ["glasses", "eyeglasses", "frames", "spectacles"]),
    ("belt", ["belt", "belts"]),
    ("tie", ["tie", "ties", "necktie", "neckties", "bow tie", "bow ties"]),
    ("scarf", ["scarf", "scarves"]),
    ("hat", ["hat", "hats", "cap", "caps", "beanie", "beanies", "baseball cap", "fedora", "sun hat", "bucket hat"]),
    ("gloves", ["gloves", "glove", "mittens"]),
    # Last, so "dress shoes", "dress shirt", "dress pants", "dress socks" and "a dress watch" go to their item.
    ("dress", ["dress", "dresses", "gown", "gowns"]),
]
_WORDS = dict(ITEMS)


def _item(turn, keys):
    """The item the ask clause names, else the first one in the message: "I have a navy blazer.
    What color pants should I get?" is about the pants."""
    for text in (" %s " % (turn.focus or ""), turn.padded):
        for key, words in ITEMS:
            if key in keys and any((" " + w + " ") in text for w in words):
                return key
    return ""


def _words(table):
    return [w for key, words in ITEMS if key in table for w in words]


def _aspect(table):
    def answer(turn, ctx):
        return table.get(_item(turn, table), "")
    return answer


COLOR = {
    "jeans": "A dark indigo wash is the most versatile: it dresses up with a blazer and down with sneakers. Add a "
             "mid-blue for weekends and black jeans for evenings; light washes are fun for summer but look the most "
             "casual.",
    "handbag": "Black is the most versatile bag color, with tan or cognac a close second that looks softer with denim "
               "and summer clothes. Navy, burgundy, olive or gray make great second bags, and save bright colors for a "
               "small bag or clutch.",
    "sneakers": "White leather sneakers go with almost everything, from jeans to dresses and casual suits, and black "
                "is the low-maintenance alternative. Gray, beige or a retro colorway works well as a second pair.",
    "boots": "Dark brown is the most versatile boot color, working with jeans, chinos and most colors, while black "
             "suits dark outfits and dressier looks. Tan or a lighter brown suede is great for casual fall outfits.",
    "watch": "A steel case with a black, white or blue dial goes with everything. Wear it on a steel bracelet for "
             "versatility, or a brown or black leather strap matched to your shoes for dressier looks; gold suits warm "
             "skin tones and evening wear.",
    "suit": "Start with navy or charcoal gray: they suit interviews, weddings, funerals and the office and pair with "
            "almost any shirt and tie. Medium gray is the next pick, and save black for evenings and tan or light blue "
            "for summer.",
    "winter_coat": "Camel, navy, charcoal and black are the most versatile coat colors: they go over everything and hide "
                   "wear. Camel looks the most elegant, black is easiest with dark outfits, and a bright coat makes a "
                   "fun second one.",
    "dress": "For one dress that does everything, choose black, navy or a deep jewel tone like emerald or burgundy. "
             "For daytime and summer, soft pastels, florals or blue work well, and skip white or ivory if it's for a "
             "wedding.",
    "sweater": "Navy, gray, cream and camel are the most versatile sweater colors, since they go with jeans, chinos and "
               "every coat. Add a richer shade like forest green, burgundy or rust once you have the basics.",
    "sunglasses": "Black or tortoiseshell frames suit almost every face and outfit. Gray lenses keep colors true, brown "
                  "or amber lenses boost contrast for driving, and mirrored lenses are mostly a style choice.",
    "belt": "Get one black and one dark brown leather belt first, matched to your shoes, then a tan or cognac one for "
            "casual outfits. Keep the buckle in the same metal as your watch.",
    "dress_shoes": "Dark brown is the most versatile dress shoe color, working with navy, gray and brown suits, while "
                   "black is a must for black or charcoal suits and formal evenings. Burgundy or oxblood makes a sharp "
                   "third pair.",
    "tshirt": "White, gray, navy and black tees are the core of any wardrobe; add olive, cream or a soft pastel for "
              "variety once you have those.",
    "heels": "Nude (a shade close to your skin tone) and black are the most versatile heel colors, since they go with "
             "everything and lengthen the leg. Metallic gold or silver is great for evenings and weddings.",
    "leather_jacket": "Black is the classic leather jacket color and goes with everything; dark brown or cognac looks "
                      "softer and more vintage, and suede in tan is a casual alternative.",
    "blazer": "Navy is the most versatile blazer color, going with jeans, chinos and gray trousers, followed by charcoal "
              "and black; camel or tan is a great second blazer for spring and fall.",
    "backpack": "Black is the most versatile backpack color, hiding dirt and suiting work and school,"
                " with navy, gray and olive close behind. Tan or brown leather looks smart for work, "
                "and a bright color is easiest to spot when traveling.",
    "wallet": "Black and dark brown leather are the classics, with tan or cognac looking warmer and "
              "aging into a nice patina. Navy, burgundy or green make a stylish second choice, and a "
              "bright color is easier to find in a bag.",
    "hat": "Black, navy, gray and camel are the most versatile hat colors, going with most coats and "
           "outfits. A tan or natural straw works for summer, and a cream, olive or khaki cap looks "
           "easy and casual.",
    "scarf": "Camel, gray, navy and cream go with almost every coat, and a classic plaid or tartan "
             "adds pattern without clashing. Burgundy, red or forest green add a pop of color in "
             "winter.",
    "jacket": "Navy, black, olive and khaki are the most versatile jacket colors, going with jeans, "
              "chinos and most tops. A mid-blue denim jacket is the classic casual pick, and tan or "
              "brown suede looks great in fall.",
    "trousers": "Navy, charcoal and mid-gray are the most versatile trouser colors for work, and "
                "khaki, stone and olive for chinos. Black suits evenings, and a cream or light gray "
                "pair looks fresh in summer.",
    "loafers": "Dark brown or burgundy leather loafers are the most versatile, going with navy, gray "
               "and khaki, while black loafers suit dark suits and evenings. Tan suede is great for "
               "summer and casual looks.",
    "flats": "Black and nude, a shade close to your skin tone, are the most versatile flats, since "
             "they go with almost everything. Tan, burgundy or metallic flats make a great second "
             "pair.",
    "hoodie": "Heather gray is the classic hoodie color, followed by black, navy and cream, which go "
              "with jeans and joggers alike. Olive, brown or a washed color add some personality.",
    "skirt": "Black, navy and camel are the most versatile skirt colors, pairing with almost any top."
             " Denim is the easy casual pick, and a print or bright color works once you have the "
             "basics.",
}

MATERIAL = {
    "jeans": "Look for mostly cotton denim of about 12 to 14 oz: 100% cotton holds its shape and ages well, and 1 to 2% "
             "elastane adds comfort and stretch. Skip high-stretch blends with lots of polyester, which bag out at the "
             "knees.",
    "sweater": "Merino wool is the best all-rounder: soft, warm, breathable and often machine-washable on a wool cycle. "
               "Cashmere is softer and warmer but pills and costs more, lambswool is cozy and durable, cotton suits "
               "spring, and mostly acrylic sweaters pill and trap sweat.",
    "suit": "Choose 100% wool, ideally a worsted wool of about 9 to 11 oz, which breathes, drapes well and resists "
            "wrinkles year-round. Go for lighter tropical wool, linen or cotton in summer and flannel or tweed in "
            "winter, and skip polyester, which looks shiny and traps heat.",
    "winter_coat": "Down with a fill power of 600 or more is the warmest for its weight, and synthetic fill like "
                   "PrimaLoft stays warm when wet. For wool coats, look for at least 70% wool, and pick a windproof, "
                   "water-resistant shell for snow and rain.",
    "dress": "Cotton, linen and viscose are breathable for summer and daytime, jersey is comfortable and forgiving, and "
             "silk, satin or crepe drape beautifully for evenings and weddings. Check that lighter fabrics are lined, "
             "and avoid thin, clingy polyester.",
    "sneakers": "Full-grain leather sneakers last longest and wipe clean easily, suede looks softer but needs care, and "
                "canvas is light and cheap but wears out sooner. Knit uppers are the most breathable for walking all "
                "day.",
    "boots": "Full-grain leather is the most durable and can be waterproofed, while suede is softer but needs a protector "
             "spray. A Goodyear-welted sole can be replaced, and rubber lug soles grip best in rain and snow.",
    "handbag": "Full-grain or top-grain leather is the most durable and ages well, pebbled leather hides scratches, and "
               "saffiano is stiff and scratch-resistant. Canvas and nylon are light and affordable for travel; check "
               "the stitching and hardware too.",
    "tshirt": "Look for 100% cotton, ideally long-staple Supima or Pima, or a cotton-modal blend for a softer drape. "
              "Heavier tees of 180 gsm or more hold their shape; save thin polyester tees for sport.",
    "watch": "A stainless steel case is durable and easy to care for, titanium is lighter but pricier, and sapphire "
             "crystal resists scratches far better than mineral glass. Steel bracelets last longest, leather straps "
             "look dressier, and rubber or nylon suit sport and water.",
    "belt": "Choose full-grain leather, which lasts for years and ages well, over 'genuine' or bonded leather, which "
            "cracks, and pick a solid brass or steel buckle that won't peel.",
    "dress_shoes": "Full-grain calf leather with Goodyear welting is the gold standard: it lasts for years and can be "
                   "resoled. Suede suits casual looks, and avoid corrected-grain or bonded leather, which creases and "
                   "cracks.",
    "sunglasses": "Polycarbonate lenses are light and shatter-resistant, the best everyday and sports choice, while glass "
                  "lenses are the clearest and most scratch-resistant but heavier. Acetate frames are sturdy and come "
                  "in rich colors, and titanium or steel frames are light and thin.",
    "leather_jacket": "Lambskin is the softest and lightest, cowhide the toughest, and goatskin sits between. Full-grain "
                      "leather ages best, so skip 'genuine' or bonded leather, which peels.",
    "blazer": "Wool is the best all-rounder: it drapes well, breathes and resists wrinkles, with "
              "flannel or tweed for winter. Linen, cotton or seersucker blazers keep you cool in "
              "summer, and a wool blend with a little stretch is great for travel.",
    "heels": "Leather uppers breathe and mold to your feet, suede looks rich but needs care in rain, "
             "and patent leather is shiny but stiff. Look for a leather or cushioned insole and a "
             "rubber heel tip that grips and can be replaced.",
    "sandals": "Leather straps soften and mold to your feet, and a cork or contoured footbed like "
               "Birkenstock's gives the best support. Rubber or EVA soles are light and waterproof "
               "for the beach, and synthetic straps dry fast but can rub.",
    "flats": "Leather is the best all-rounder: it breathes, molds to your feet and lasts, while suede"
             " is softer but needs protecting from rain. Knit and canvas flats are light and washable"
             " for casual wear, and a rubber sole grips better than a slick leather one.",
    "loafers": "Full-grain or calfskin leather is the classic and most durable choice, polished for "
               "office wear, while suede loafers look relaxed and suit warmer, drier days. A leather "
               "sole is dressier, and a rubber or commando sole grips better in rain.",
    "slippers": "Sheepskin and shearling are the warmest and naturally wick moisture, wool felt is "
                "breathable and cozy, and fleece or memory-foam slippers are soft and cheap but trap "
                "sweat. A suede upper with a rubber sole handles quick trips outside.",
    "jacket": "It depends on the job: cotton canvas, denim or waxed cotton for casual jackets, wool "
              "for warmth and polish, leather for durability, and nylon or polyester shells with a "
              "waterproof membrane like Gore-Tex for rain. Down or synthetic fill gives the most "
              "warmth for the weight.",
    "hoodie": "Heavyweight cotton fleece or French terry is the classic: soft, breathable and long-"
              "lasting. A cotton-polyester blend shrinks and wrinkles less and dries faster, while "
              "100% polyester pills and traps sweat. Look for 300 gsm or more for a hoodie that keeps"
              " its shape.",
    "polo": "Cotton pique is the classic: textured, breathable and it holds its shape. Pima or Supima"
            " cotton jersey feels smoother and dressier, and performance polyester blends wick sweat "
            "for golf, tennis or hot days.",
    "shirt": "100% cotton is best for most shirts: oxford cloth is sturdy and casual, poplin or "
             "broadcloth is smooth and crisp for the office, and twill resists wrinkles. Linen keeps "
             "you coolest in summer, and non-iron cotton saves time but breathes a little less.",
    "pajamas": "Cotton is the best all-rounder, breathable and easy to wash, with flannel for winter."
               " Bamboo viscose and modal feel silky and cool if you run hot, silk regulates "
               "temperature and feels luxurious, and polyester fleece is warm but can make you sweat.",
    "leggings": "Look for nylon or polyester blended with about 15 to 25% spandex: nylon feels softer"
                " and lasts longer, and polyester wicks sweat well. Cotton leggings are comfy for "
                "lounging but stretch out and stay damp during workouts.",
    "trousers": "Wool or a wool blend drapes best and breathes for dress trousers, cotton twill is "
                "the go-to for chinos, and linen keeps you cool in summer. 2 to 3% elastane adds "
                "comfort, while mostly polyester trousers look shiny and trap heat.",
    "shorts": "Cotton twill is the classic for chino shorts, linen or seersucker keeps you coolest in"
              " heat, and a cotton blend with a little stretch moves best. For sports, choose "
              "lightweight polyester or nylon that wicks sweat and dries fast.",
    "skirt": "It depends on the style: wool or a wool blend for structured work skirts, cotton or "
             "denim for casual ones, and silk, satin or viscose for flowy midi and slip skirts. A "
             "little stretch makes pencil skirts comfortable, and a lining stops light fabrics "
             "clinging.",
    "socks": "Merino wool is the best all-rounder: warm, breathable and odor-resistant. Cotton "
             "blended with nylon and a little spandex is comfortable and durable for everyday wear, "
             "bamboo viscose feels soft, and polyester or nylon blends wick sweat for running and "
             "sports.",
    "backpack": "Cordura or ballistic nylon is the toughest and most water-resistant, polyester is "
                "lighter and cheaper, canvas looks classic but soaks up water unless it's waxed, and "
                "leather is stylish but heavy. A coated or waterproof base helps protect a laptop.",
    "wallet": "Full-grain leather is the most durable and develops a nice patina, while top-grain "
              "leather is a little thinner and cheaper. Canvas, nylon and recycled fabrics are light "
              "and casual, and aluminum or carbon-fiber card holders are slim but hold fewer cards.",
    "tie": "Silk is the classic: it knots neatly, has a subtle sheen and suits every suit. Wool and "
           "cashmere ties add texture for fall and winter, knit silk looks relaxed, linen and cotton "
           "suit summer, and polyester is cheap but knots stiffly and looks shiny.",
    "scarf": "Cashmere is the softest and warmest for its weight, merino and lambswool are warm and "
             "more affordable, and acrylic is cheap but pills. For lighter scarves, silk is smooth "
             "and elegant, while cotton, linen and modal breathe well in spring and summer.",
    "hat": "Wool felt keeps its shape and sheds light rain for fedoras and wide brims, straw like "
           "toquilla (Panama) or raffia is best for sun, and cotton twill is the go-to for caps. For "
           "beanies, merino or a wool blend is warmer and less itchy than acrylic.",
    "gloves": "Leather, especially lambskin or deerskin, is warm, wind-resistant and smart, best with"
              " a cashmere, wool or fleece lining. Knit wool or merino gloves are cozy for casual "
              "wear, and for snow, look for a waterproof shell with synthetic insulation like "
              "Thinsulate.",
}

PRICE = {
    "jeans": "Around $50 to $120 buys well-made jeans that last, like Levi's, Madewell or Uniqlo's selvedge pairs, and "
             "$150 to $250 gets premium denim like AGOLDE, A.P.C. or Japanese raw selvedge. Below $30, the fabric thins "
             "and the stretch gives out fast.",
    "watch": "A great first watch costs $100 to $300, like a Seiko, Citizen or Orient automatic or a Timex or Casio "
             "quartz. $400 to $1,500 buys Swiss quality from Tissot, Hamilton or Longines, and luxury like Omega or "
             "Rolex starts around $5,000.",
    "suit": "Plan on $300 to $800 for a good off-the-rack wool suit from Suitsupply, J.Crew or Spier & Mackay, plus $50 "
            "to $150 for tailoring, which matters more than the label. Made-to-measure starts around $500 to $1,000.",
    "winter_coat": "A warm, well-made coat usually costs $150 to $400 from brands like Uniqlo, Columbia, L.L.Bean or "
                   "Patagonia, while premium down like Canada Goose runs $1,000 and up. Spend more if you face real "
                   "cold, since a good coat lasts many winters.",
    "boots": "Expect $150 to $400 for leather boots that last years and can be resoled, like Thursday, Blundstone, Dr. "
             "Martens or Red Wing; under $100 usually means glued soles and leather that cracks sooner.",
    "handbag": "A quality leather everyday bag costs about $150 to $500, from brands like Coach, Longchamp, Polene or "
               "Madewell, and designer bags start around $1,500. Pay for full-grain leather, solid hardware and even "
               "stitching rather than a logo.",
    "sneakers": "$60 to $150 covers most quality sneakers from Nike, Adidas, New Balance or Veja, while minimal leather "
                "pairs like Common Projects run $300 or more. Running shoes cost $100 to $160 and should be replaced "
                "every 500 to 800 km.",
    "sunglasses": "Even $20 sunglasses protect your eyes if they're labeled UV400 or 100% UV protection; $100 to $250 "
                  "buys better lenses, polarization and sturdier frames from Ray-Ban, Oakley or Costa.",
    "sweater": "$50 to $150 buys a good merino or cashmere sweater: Uniqlo merino around $40, Quince cashmere around $50 "
               "to $100, and J.Crew or Naadam a little more. Cheap acrylic sweaters pill within a season.",
    "dress": "$50 to $200 covers most everyday and wedding-guest dresses from shops like & Other Stories, Reformation or "
             "J.Crew. For a one-off formal event, renting from Rent the Runway costs a fraction of buying.",
    "dress_shoes": "$150 to $400 buys Goodyear-welted leather dress shoes that can be resoled, like Allen Edmonds, Loake, "
                   "Meermin or Beckett Simonon; cheaper glued shoes rarely last more than a couple of years of regular "
                   "wear.",
    "belt": "$40 to $100 buys a full-grain leather belt that lasts for years, from brands like Tanner Goods, Allen "
            "Edmonds or Levi's, while cheap 'genuine leather' belts tend to crack within a year or two.",
    "leather_jacket": "$300 to $800 buys a quality full-grain leather jacket from AllSaints, Schott or Wilsons, while "
                      "under $200 usually means thin or bonded leather. Good faux leather costs $50 to $150.",
}

# "I'm looking for a new watch. What are some affordable options?": good-value picks by name.
CHEAP = {
    "jeans": "Good-value jeans come from Levi's (often $40 to $60 on sale), Uniqlo, Gap, Lee and Wrangler, with Old "
             "Navy and H&M for the cheapest trendy fits. Mostly cotton denim with just a little stretch keeps its "
             "shape longest.",
    "sneakers": "Affordable classics include Converse Chuck Taylors, Vans Old Skools, Adidas Grand Court and Gazelles "
                "on sale, Puma Suedes, Reebok Club Cs and New Balance 574s, mostly $50 to $90. Outlets and last "
                "season's colors are the cheapest way into the big names.",
    "boots": "Good-value boots are Clarks Desert Boots and Thursday Boot Co. (about $150 and built to last), Dr. "
             "Martens and Timberland on sale, and fashion pairs from Steve Madden or DSW for $50 to $100. Leather "
             "uppers and a stitched sole are worth paying a little more for.",
    "watch": "Great affordable watches are the Casio G-Shock and the classic F-91W, the Timex Weekender and Marlin, "
             "Seiko 5 automatics, Citizen Eco-Drive and the Orient Bambino, from about $20 to $300. A Seiko 5 or an "
             "Orient Bambino looks far pricier than it is.",
    "handbag": "For affordable bags, try Longchamp's Le Pliage, Coach Outlet and Kate Spade Outlet, Michael Kors on "
               "sale, and Mango, Zara or Target's A New Day for the cheapest picks, roughly $30 to $200. A simple "
               "black or tan tote or crossbody goes with everything.",
    "sunglasses": "Affordable sunglasses with full UV protection come from Knockaround, Goodr, Quay and Sunski, all "
                  "under about $70, with Warby Parker and Ray-Ban on sale a step up. Even a $20 pair is fine if it's "
                  "labeled UV400 or 100% UV protection.",
    "eyeglasses": "For affordable glasses, try Zenni (from about $10 with lenses), EyeBuyDirect, Warby Parker (from "
                  "$95 with prescription lenses) and Costco Optical. Copy the width numbers printed inside your "
                  "current frames so the new pair fits.",
    "dress": "For affordable dresses, try H&M, Zara, Mango, ASOS, Old Navy and Target's A New Day, mostly $30 to $80, "
             "and J.Crew or Abercrombie on sale. For a one-off event, renting from Rent the Runway or buying "
             "secondhand on ThredUp or Poshmark stretches the budget further.",
    "suit": "Spier & Mackay and Suitsupply on sale cost about $300 to $500 for wool suits, while H&M, Express, Banana "
            "Republic Factory and Target's Goodfellow run about $150 to $300. Spending $50 to $80 on tailoring makes "
            "a budget suit look twice the price.",
    "winter_coat": "Warm coats that don't cost a fortune include Uniqlo's down parkas and Ultra Light Down, Columbia, "
                   "L.L.Bean and Lands' End, and Amazon Essentials or Old Navy puffers, roughly $60 to $250. Look for "
                   "a hood, a windproof shell and a length that covers your hips.",
    "jacket": "Good affordable jackets come from Uniqlo, Old Navy, Levi's (denim and trucker jackets), Columbia and "
              "Amazon Essentials, plus H&M and Zara for trendier styles, mostly $40 to $120.",
    "leather_jacket": "On a budget, buy real leather secondhand on eBay, Poshmark or at vintage shops for $50 to $150, "
                      "or choose good faux leather from Zara, Mango, BlankNYC or Levi's for $60 to $150. Wilsons Leather "
                      "sales are the cheapest way into new real leather.",
    "sweater": "Good-value knits come from Uniqlo (merino and cashmere), Quince (cashmere from about $50), J.Crew "
               "Factory, Old Navy and H&M, mostly $30 to $100. Wool, cashmere and cotton pill far less than cheap "
               "acrylic.",
    "dress_shoes": "Good-value dress shoes are Meermin and Beckett Simonon (about $200 and Goodyear-welted), Allen "
                   "Edmonds factory seconds, and Cole Haan, Clarks or Florsheim on sale, from about $80 to $250.",
    "heels": "For affordable heels, try Steve Madden, Sam Edelman, Nine West, DSW and Target's A New Day, mostly $40 "
             "to $100. A block heel under 3 inches in black or nude is the most versatile pair.",
    "sandals": "Affordable sandals that last include Teva Originals, Birkenstock's EVA and Arizona styles, Havaianas "
               "flip-flops and Crocs, with Old Navy, Target and Steve Madden for fashion pairs, roughly $20 to $100.",
    "backpack": "Good affordable backpacks are JanSport, Herschel, The North Face Borealis and Jester and the "
                "Fjallraven Kanken, from about $40 to $100. Padded straps and a laptop sleeve matter more than the "
                "brand.",
    "wallet": "Affordable wallets that last include Fossil, Timberland and Buffway, Herschel card holders and "
              "Bellroy's slim wallets on sale, from about $20 to $60. Full-grain leather ages far better than PU.",
    "tshirt": "The best-value tees are Uniqlo's Supima and U crew necks, Hanes Beefy-T, Comfort Colors, Gildan "
              "heavyweights and Costco's Kirkland packs, mostly $5 to $25 each.",
    "leggings": "Affordable leggings that rival Lululemon's are CRZ Yoga and Baleaf on Amazon, Old Navy PowerSoft, "
                "Target's All in Motion and 32 Degrees, mostly $10 to $35.",
    "hoodie": "Good cheap hoodies are Champion, Hanes, Gildan, Russell Athletic, Uniqlo and Old Navy, from about $15 "
              "to $50, and Carhartt's heavyweight hoodies last for years for a bit more.",
    "shirt": "Affordable shirts that look sharp come from Uniqlo, J.Crew Factory, Banana Republic Factory, Old Navy, "
             "H&M and Amazon Essentials, mostly $20 to $50. A tailor can slim a cheap shirt's body for about $20.",
    "trousers": "For affordable trousers and chinos, try Uniqlo, Old Navy, Gap, Dockers, J.Crew Factory and H&M, "
                "mostly $25 to $60. Having them hemmed to the right length makes cheap pants look expensive.",
    "blazer": "For an affordable blazer, try H&M, Zara, Mango, Uniqlo, J.Crew Factory and Banana Republic Factory, "
              "from about $40 to $150. Choose by the shoulders, the one thing a tailor can't fix.",
}

GUIDE = {
    "sneakers": "Fit first: a thumb's width of room at the toe, a heel that doesn't slip and enough width that nothing "
                "pinches. Then check the materials (full-grain leather or a sturdy knit), a cushioned, removable insole "
                "and stitched rather than only glued soles; white leather is the most versatile everyday pick.",
    "sweater": "Check the label first: merino, cashmere or lambswool beat acrylic for warmth and wear. Then look for a "
               "dense knit that springs back when you stretch it, neat linked seams, ribbed cuffs and hem that hold "
               "their shape, and a fit that skims the body without pulling across the chest.",
    "dress": "Start with the occasion and the fit: it should sit right at the shoulders and bust and let you sit and "
             "walk comfortably. Check that the fabric isn't see-through or clingy, that lighter dresses are lined, and "
             "that the length suits the event; a simple shape in a solid color is the easiest to restyle.",
    "dress_shoes": "Look for full-grain leather, a Goodyear-welted or Blake-stitched sole that can be resoled, and a "
                   "snug heel with room to wiggle your toes. Black or dark brown oxfords are the most versatile first "
                   "pair, and buy in the afternoon, when feet are largest.",
    "belt": "Choose full-grain leather about 3 to 3.5 cm (1.25 to 1.5 inches) wide for dress trousers, a bit wider for "
            "jeans, and size up one or two from your waist size so it closes on the middle hole. Match its color and "
            "finish to your shoes.",
    "tshirt": "Look for 100% cotton or a cotton blend in a medium weight that isn't see-through, a collar that lies flat "
              "and springs back, and straight side seams. It should fit at the shoulders and end around the middle of "
              "your fly; pre-shrunk cotton keeps its size.",
    "heels": "Comfort comes from a block or mid heel (5 to 7 cm, or 2 to 3 inches), a cushioned insole, a toe box that "
             "doesn't pinch and a heel that sits under your heel bone. Leather uppers mold to your feet, and shop "
             "late in the day so they fit when your feet are largest.",
    "sandals": "Look for arch support and a contoured or cushioned footbed, like Birkenstock or Teva, adjustable straps "
               "that don't rub, and a grippy rubber sole. Leather straps soften with wear, and your heel shouldn't hang "
               "over the back edge.",
    "eyeglasses": "Pick frames about as wide as your face, with the top line near your brows and lenses centered on your "
                  "eyes, in a shape that contrasts your face shape. Ask for anti-reflective coating, and check they sit "
                  "comfortably on your nose and ears without pinching.",
    "blazer": "Fit at the shoulders comes first, since it's the hardest thing to alter: the seams "
              "should end at your shoulder bone and the buttoned jacket should lie flat without "
              "pulling. Sleeves should show a little shirt cuff, and a navy wool blazer is the most "
              "versatile first pick for jeans, chinos or trousers.",
    "flats": "Look for a cushioned insole with some arch support, a flexible but sturdy sole, and "
             "soft leather or suede that molds to your foot without pinching the toes or gaping at "
             "the sides. Pointed or almond toes look dressier, round toes more casual, and black, "
             "nude or tan go with almost everything.",
    "loafers": "Choose leather or suede with neat, even stitching, ideally on a Blake-stitched or "
               "Goodyear-welted sole that can be resoled. Since loafers don't lace, they should grip "
               "your heel without slipping and feel snug at first, as the leather stretches. Brown or"
               " black penny loafers are the most versatile first pair.",
    "slippers": "Look for a cushioned or memory-foam footbed with some arch support, a warm lining "
                "like wool, shearling or fleece, and a rubber sole if you step outside to get the "
                "mail. Closed-back styles stay on better on stairs, and sheepskin keeps feet warm "
                "without getting sweaty.",
    "jacket": "Start with what you'll wear it for most: a denim, bomber or utility jacket for casual "
              "days, a waterproof shell for rain, and a down or synthetic puffer for real cold. Check"
              " that the shoulders fit with a sweater underneath, the sleeves reach your wrist, and "
              "the zips and stitching feel sturdy.",
    "hoodie": "Look for heavyweight cotton or cotton-rich fleece, around 300 to 400 gsm, which keeps "
              "its shape and feels substantial, plus ribbed cuffs and hem, flat seams and a lined "
              "hood. Pre-shrunk cotton won't surprise you in the wash, and sizing up once gives the "
              "relaxed, oversized look.",
    "polo": "Look for cotton pique or a soft jersey that holds its shape, a collar that lies flat "
            "instead of curling, and sleeves that end mid-bicep. It should skim your body without "
            "clinging and end around the middle of your fly so it looks right untucked. Navy, white "
            "and gray are the most versatile.",
    "shirt": "Check the collar and shoulders first: a finger should slide into the buttoned collar, "
             "and the shoulder seams should sit at your shoulder bone. Look for 100% cotton like "
             "oxford or poplin, sleeves that end at the wrist and enough length to stay tucked in. "
             "White and light blue go with everything.",
    "pajamas": "Choose breathable natural fabrics: cotton jersey or poplin for most of the year, "
               "flannel for cold nights, and bamboo, modal or silk if you sleep hot. A relaxed fit "
               "with a soft elastic or drawstring waist, flat seams and no scratchy tags is the most "
               "comfortable to sleep in.",
    "leggings": "Look for thick, squat-proof fabric, usually nylon or polyester with about 20% "
                "spandex, that stays opaque when you bend, plus a high, wide waistband that doesn't "
                "roll down. A gusset and flat seams prevent chafing, and moisture-wicking fabric is "
                "best for workouts; Lululemon, Athleta and Girlfriend Collective are popular.",
    "trousers": "Fit the waist and seat first: they should sit comfortably without pulling or "
                "sagging, with a straight or slightly tapered leg that just touches your shoes. Wool "
                "or wool blends drape best for work, cotton chinos are the casual choice, and a "
                "little stretch adds comfort. Navy, gray and khaki go with most tops.",
    "shorts": "Pick an inseam that suits your height, about 5 to 7 inches (13 to 18 cm) for most "
              "people, so they end above the knee, and a fit that's neither tight nor baggy at the "
              "thigh. Cotton, linen or a stretch chino breathes well, and navy, khaki, olive and gray"
              " go with almost every top.",
    "skirt": "Start with a shape that suits your plans: a knee-length or midi A-line or pencil skirt "
             "works for the office and dressier days, while a denim or slip skirt is the easy casual "
             "pick. Check that the waist stays comfortable when you sit, light fabrics are lined, and"
             " it goes with tops you already own.",
    "socks": "Choose the fiber for the job: merino wool for warmth and hiking, since it wicks sweat "
             "and resists odor, cotton blended with a little nylon and spandex for everyday wear, and"
             " moisture-wicking synthetics for sports. Reinforced heels and toes make them last, and "
             "dress socks should match your trousers.",
    "backpack": "Look for padded, adjustable shoulder straps and a padded back panel, a laptop sleeve"
                " if you carry one, tough fabric like Cordura nylon, canvas or leather, and sturdy "
                "YKK zips. Around 20 to 30 liters suits school, work and day trips, and a chest strap"
                " helps with heavy loads.",
    "wallet": "Decide what you carry first: a slim card holder suits a few cards, a bifold fits cards"
              " and cash, and a zip-around wallet holds everything, including coins. Full-grain "
              "leather lasts longest and ages well, and a slim wallet in a front pocket is kinder to "
              "your back than a thick one you sit on.",
    "tie": "Choose a 100% silk tie with a little weight, which knots neatly and drapes well, about 7 "
           "to 8 cm (2.75 to 3.25 inches) wide to match standard lapels. Solid navy, burgundy or "
           "gray, or a small pattern, goes with almost every suit and shirt, and the tip should reach"
           " the middle of your belt buckle.",
    "scarf": "Pick the fabric for the season: wool, cashmere or a wool blend for warmth in winter, "
             "and silk, cotton or linen for a light scarf in spring and summer. Around 180 cm (70 "
             "inches) long lets you loop or knot it easily, and camel, gray, navy or a classic plaid "
             "goes with most coats.",
    "hat": "Measure around your head just above the ears and eyebrows to get the size right, then "
           "pick a shape that balances your face: wider brims suit longer faces and taller crowns "
           "suit rounder ones. Wool felt holds its shape in cold weather, straw breathes in summer, "
           "and a cotton cap is the easy everyday pick.",
    "gloves": "Measure around your palm below the knuckles to get the size, since gloves should fit "
              "snugly without straining at the seams. Leather lined with cashmere, wool or fleece is "
              "warm and smart, knit wool suits casual days, and touchscreen fingertips are handy. For"
              " real cold, insulated waterproof gloves or mittens are warmest.",
}

COLOR_Q = ["what color", "what colors", "which color", "which colors", "what colour", "which colour",
           "color should i", "colour should i", "best color", "most versatile color", "color to get", "color to buy",
           "what shade", "which shade", "color is best", "colors are best", "color would", "color goes with most"]
MATERIAL_Q = ["what material", "which material", "best material", "material is best", "materials are best",
              "what fabric", "which fabric", "best fabric", "fabric is best", "made of", "what kind of leather",
              "which leather", "what type of leather", "what wool", "which wool", "type of material",
              "kind of material", "what materials", "fabrics are best"]
PRICE_Q = ["how much should i spend", "how much to spend", "how much should i pay", "how much should i budget",
           "how much is a good", "how much does a good", "how much do good", "how much for a good",
           "worth spending", "price range", "how expensive", "how much money", "budget for", "spend on",
           "how much do i need to spend", "how much do you need to spend", "reasonable price", "good price"]
# Gear for a sport or the outdoors: "a cheap backpack for hiking", "an affordable watch for running" want gear
# picks (Osprey, Garmin), not everyday fashion brands.
SPORT_GEAR = ["hiking", "hike", "hikes", "backpacking", "camping", "trail", "trails", "ski", "skiing", "snowboard*",
              "running", "run", "runs", "jogging", "marathon*", "cycling", "bike", "biking", "golf*", "tennis",
              "basketball", "soccer", "football", "baseball", "climbing", "gym", "workout*", "fishing", "hunting",
              "motorcycle*", "fitness", "sport", "sports", "swim*", "practice", "training", "smartwatch*",
              "smart watch*", "gps", "work boots", "safety", "steel toe*", "waterproof", "rain", "snow", "winter sports"]
CHEAP_Q = ["affordable", "cheap", "cheaper", "cheapest", "inexpensive", "budget", "budget friendly", "low cost",
           "low priced", "reasonably priced", "good value", "great value", "best value", "value for money",
           "bargain", "bargains", "not too expensive", "not expensive", "less expensive", "too expensive",
           "without spending a lot", "without breaking the bank", "break the bank", "on a budget", "tight budget"]
ASKS = LOOK + ["what should i consider", "should i consider", "what do i need to know", "what should i know",
               "any tips", "any advice", "tips", "advice", "help me choose", "help me pick", "what matters",
               "how do i choose"]
# Recommendation asks ("can you recommend some sandals?") want named options: the examples rows.
# "What colors are popular this season?" is a trend ask (pybot/trends/), not a buying one.
TREND = LIST_ASK + ["this season", "this year", "right now", "lately", "these days", "in fashion", "fashionable",
                    "trendy", "trending", "in season", "this fall", "this spring", "this summer", "this winter"]
NOT_ITEM = ["laptop", "gym bag", "trash bag*", "garbage bag*", "sleeping bag*", "tea bag*", "paper bag*", "bag of",
            "bags of", "bean bag*", "punching bag*", "diaper bag*", "lawsuit*", "swimsuit*", "jumpsuit*", "wetsuit*",
            "tracksuit*", "car boot*", "boot camp", "reboot", "to watch", "watch the", "watch a", "watch my",
            "watch out", "movie*", "show*", "tv", "wine glass*", "picture frame*", "bed frame*", "dog", "cat",
            "hair", "paint*", "stain*", "clean*", "wash*", "repair*",
            # "dress" the verb: "I'm trying to dress better. Where should I start?"
            "dress better", "dress well", "dress nicely", "dress nice", "dress nicer", "dress more", "dress up",
            "dress down", "dress code*", "dress appropriately", "dress like", "dress my age", "dress for my",
            "dress for your", "dress for success", "how to dress", "how do i dress", "how should i dress",
            "how can i dress", "what to dress", "dressing", "dressed", "to dress", "i dress", "you dress",
            "we dress", "should dress",
            # "suit" the verb: "How do I know which colors suit me?" is a skin-tone ask (styling.py)
            "suit me", "suits me", "suit you", "suits you", "suit my", "suits my", "suit your", "suits your",
            "suit him", "suit her", "suit them"] + DECOR


# Other things the same words name: "a life jacket", "a tie game", "water polo", "a crypto wallet",
# "flats to rent", "YouTube shorts", "boxing gloves"; and items whose words contain this one's.
GUIDE_NOT = {
    "jacket": ["life jacket*", "yellow jacket*", "dust jacket*", "jacket potato*", "book jacket*", "leather jacket*",
               "winter jacket*", "down jacket*", "puffer jacket*", "suit jacket*", "rain jacket*"],
    "tie": ["tie game*", "tie breaker*", "tiebreaker*", "tie dye*", "tied", "tie my", "tie a", "tie the", "tie up",
            "hair tie*", "zip tie*"],
    "hat": ["hard hat*", "bottle cap*", "ice cap*", "cap and gown", "knee cap*", "salary cap*", "gas cap*",
            "hat trick*"],
    "gloves": ["boxing glove*", "baseball glove*", "golf glove*", "goalkeeper glove*", "goalie glove*",
               "latex glove*", "rubber glove*", "disposable glove*", "oven glove*", "gardening glove*",
               "garden glove*", "work glove*"],
    "polo": ["water polo", "polo match*", "play polo", "playing polo", "polo pony", "polo horse*"],
    "shirt": ["t shirt*", "tshirt*", "tee", "tees", "polo*"],
    "shorts": ["youtube", "video*", "short film*", "swim shorts", "board shorts"],
    "flats": ["rent*", "landlord*", "apartment*", "tenant*", "lease*", "flat tire*", "flat tyre*"],
    "wallet": ["crypto*", "digital wallet*", "apple wallet", "google wallet", "wallet app*", "bitcoin"],
    "socks": ["sock puppet*"],
}


# "I'm looking for tips on how to wear a scarf / take care of my belt": styling and care asks, not buying ones
# (styling.py, care.py and care_items.py answer them).
NOT_BUYING = ["how to wear", "how do i wear", "how should i wear", "how can i wear", "ways to wear", "how to style",
              "how do i style", "how should i style", "how can i style", "ways to style", "how to tie", "how do i tie", "tying", "to tie",
              "take care", "taking care", "care for", "caring for", "look after", "looking after", "maintain*",
              "how to store", "how do i store", "storing", "how to pack", "how do i pack", "how to fold",
              "how do i fold", "break in", "breaking in"]


def _guide(key):
    words = _WORDS[key]
    return {"id": "fashion.buy.guide_" + key, "any": words, "also": [ASKS],
            "not": NOT_ITEM + LIST_ASK + COLOR_Q + MATERIAL_Q + PRICE_Q + NOT_BUYING
            + ["wear with", "go with", "goes with", "wedding", "funeral", "interview*", "prom", "running", "hiking",
               "basketball"]
            + GUIDE_NOT.get(key, []),
            "answers": [GUIDE[key]]}


ENTRIES = [
    {"id": "fashion.buy.color",
     "any": _words(COLOR),
     "also": [COLOR_Q],
     "not": NOT_ITEM + TREND + ["go with", "goes with", "match", "matches", "pair with", "wear with", "wedding",
                                "funeral", "interview*", "prom", "skin tone", "undertone", "hair color"],
     "weight": 0.15,
     "answers": [_aspect(COLOR)]},

    {"id": "fashion.buy.material",
     "any": _words(MATERIAL),
     "also": [MATERIAL_Q],
     "not": NOT_ITEM + TREND + ["hot", "summer", "heat", "humid", "cold", "winter weather", "sweat", "sweaty",
                                "sweating", "sleep", "sleeping", "pajama*"],
     "weight": 0.15,
     "answers": [_aspect(MATERIAL)]},

    {"id": "fashion.buy.budget",
     "any": _words(PRICE),
     "also": [PRICE_Q],
     "not": NOT_ITEM + TREND + ["rent*", "tailor*", "alter*", "repair*", "resell*", "sell*", "worth now",
                                "insurance"],
     "weight": 0.15,
     "answers": [_aspect(PRICE)]},

    # "I'm looking for a new watch. What are some affordable options?": good-value picks for the item.
    {"id": "fashion.buy.affordable",
     "any": _words(CHEAP),
     "also": [CHEAP_Q],
     "not": NOT_ITEM + PRICE_Q + NOT_BUYING + ["rent*", "tailor*", "alter*", "repair*", "resell*", "sell*",
                                               "selling", "insurance", "look cheap", "looks cheap", "looking cheap",
                                               "cheap looking", "cheaply made", "fell apart", "falling apart",
                                               "worth it", "worth the", "is it worth", "difference between", "vs",
                                               "versus", "kids", "kid", "toddler*", "baby", "babies",
                                               # "When are winter coats cheapest?" is shopping.buy.best_time.
                                               "when are", "when is", "when do", "when does", "cheapest time",
                                               "best time", "what month", "time of year", "wait for a sale",
                                               "go on sale", "goes on sale"] + SPORT_GEAR,
     "weight": 0.15,
     "answers": [_aspect(CHEAP)]},
] + [_guide(key) for key in sorted(GUIDE)]
