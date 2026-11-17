"""Clothes, shoes, bags and accessories: what has been in style lately. Rank 2 rows name one item;
the rank-0 rows answer for fashion overall and per season."""

_SEASON_OK = ["women", "womens", "women's", "ladies", "girls", "work", "office", "school", "college",
              "everyday", "casual", "street", "streetwear", "celebrities", "influencers", "runways",
              "young", "adults", "dress", "dressing", "wear", "wearing", "worn", "pieces", "piece",
              "colors", "fall", "autumn", "winter", "spring", "summer", "world", "industry", "season's"]
_FASHION = ["fashion", "fashions", "clothes", "clothing", "outfit*", "wardrobe", "runway*", "wear",
            "wearing", "in style", "in fashion", "in vogue", "fashionable", "stylish", "personal style", "trends",
            "trend", "trending", "styles", "style", "looks", "items", "pieces", "must have*", "essentials",
            "staples"]
# Leads with the colors, so it also answers "I'm looking for a new scarf. What colors are in?"
_SCARVES = ("Lately the big scarf colors are camel, cream, gray and classic plaid, with burgundy, "
            "chocolate brown and butter yellow as the standout shades. Oversized blanket scarves and "
            "chunky knits are the cozy picks, and silk squares tied at the neck, worn as a headscarf "
            "or knotted on a bag are big too.")

TRENDS = [
    {"id": "fashion.overall", "rank": 0, "any": _FASHION, "ok": _SEASON_OK,
     "not": ["hair*", "nail*", "makeup", "decor*", "interior*", "kitchen*", "music", "song*",
             "game*", "tech*", "food*", "diet*", "workout*", "fitness",
             # audiences with rows of their own: "the latest fashion trends for teenagers. What's in style?"
             "teen", "teens", "teenager*", "tween*", "gen z", "high school*", "middle school*"],
     "answer": "Lately the big looks are relaxed, 90s-inspired shapes like wide-leg trousers and baggy "
               "jeans, oversized blazers, quiet-luxury basics in cream, camel and chocolate brown, and "
               "ballet flats or slim retro sneakers, with burgundy and butter yellow as standout colors. "
               "The easy way in is to add one trend piece to basics you already love.",
     "howto": "Keep a base of classics you already love, then add one or two trend pieces a season, like "
              "wide-leg trousers, a suede jacket or a burgundy sweater, instead of overhauling everything. "
              "Pick trends that suit your shape and lifestyle, try cheap or thrifted versions first, and "
              "follow a few stylists or stores' 'new in' pages for ideas.",
     "still": [
         {"any": ["leopard*", "animal print*", "cheetah print", "zebra print"],
          "answer": "Yes, leopard print is very much in style lately, on coats, skirts, shoes and bags. "
                    "Treat it like a neutral: one leopard piece with black, cream or denim looks current."},
         {"any": ["oversized", "baggy clothes", "loose fit*", "baggy fit*"],
          "answer": "Yes, oversized and relaxed fits are still in style lately, from baggy jeans to big "
                    "blazers and hoodies. Balance one loose piece with something fitted so the outfit "
                    "keeps its shape."},
         {"any": ["athleisure", "leggings", "yoga pants", "sweatpants"],
          "answer": "Yes, athleisure is still everywhere lately, though it has gone more polished: matching "
                    "sets, flared leggings and wide-leg sweatpants worn with a long coat or clean "
                    "sneakers. It's fine for errands and travel, just not for dressy occasions."},
         {"any": ["fanny pack*", "belt bag*", "bum bag*"],
          "answer": "Yes, belt bags are still popular lately, mostly worn crossbody over a jacket or "
                    "hoodie rather than around the waist. Lululemon's Everywhere Belt Bag made them a "
                    "staple, and they're great for travel and errands."},
         {"any": ["bucket hat*"],
          "answer": "Bucket hats are still around, especially for festivals and summer, though washed "
                    "baseball caps have become the more popular everyday hat lately."},
         {"any": ["scrunchie*", "claw clip*", "hair clip*"],
          "answer": "Yes, claw clips and scrunchies are still popular lately, especially for easy "
                    "updos. Big tortoiseshell or matte claw clips are the most current choice."},
         {"any": ["plaid", "flannel*", "tartan"],
          "answer": "Yes, plaid is a classic that keeps coming back every fall and winter, in flannel "
                    "shirts, scarves, skirts and blazers. Pair one plaid piece with solid neutrals."},
         {"any": ["floral*", "flower print*"],
          "answer": "Yes, florals are always in for spring and summer, and lately ditsy prints, big "
                    "romantic blooms and 3D flower details are all popular. A floral midi dress is the "
                    "easiest way to wear the trend."},
         {"any": ["polka dot*"],
          "answer": "Yes, polka dots are in style lately, on dresses, skirts and blouses. Black and "
                    "white dots look the most classic and go with almost anything."},
         {"any": ["bows", "bow", "ribbons", "ribbon"],
          "answer": "Yes, bows have been a big trend lately, on hair clips, tops, shoes and bags. "
                    "One small bow detail looks sweet; lots of them reads as costume."},
         {"any": ["sweater vest*", "vest", "vests", "waistcoat*"],
          "answer": "Yes, vests are in style lately, especially tailored waistcoats worn as a top and "
                    "knit sweater vests over a shirt. A fitted waistcoat with wide-leg trousers looks "
                    "very current."},
     ]},
    {"id": "fashion.spring", "rank": 0, "any": _FASHION, "ok": _SEASON_OK,
     "also": [["spring", "springtime"]],
     "not": ["hair*", "nail*", "makeup", "decor*", "kitchen*", "music"],
     "answer": "For spring, the big looks lately are trench coats, ballet flats, butter yellow and soft "
               "pastels, sheer and lace layers, barrel jeans, and floral or polka-dot prints. A light "
               "trench over jeans and a striped tee is an easy outfit that looks current."},
    {"id": "fashion.summer", "rank": 0, "any": _FASHION, "ok": _SEASON_OK,
     "also": [["summer", "summertime", "hot weather", "warm weather", "beach"]],
     "not": ["hair*", "nail*", "makeup", "decor*", "kitchen*", "music"],
     "answer": "For summer, the big looks lately are linen sets and breezy button-downs, flowy midi skirts "
               "and sundresses, crochet tops, boho details like lace and fringe, and fisherman sandals or "
               "slim sneakers. A linen shirt over a tank with relaxed shorts or trousers looks current "
               "and stays cool."},
    {"id": "fashion.fall", "rank": 0, "any": _FASHION, "ok": _SEASON_OK,
     "also": [["fall", "autumn"]],
     "not": ["hair*", "nail*", "makeup", "decor*", "kitchen*", "music", "fall asleep"],
     "answer": "For fall, the big looks lately are suede jackets and slouchy suede boots, chocolate brown "
               "and burgundy, barn jackets, leopard print, oversized blazers and chunky knits, with "
               "knee-high boots over jeans or under skirts. A brown suede jacket instantly makes an "
               "outfit look current."},
    {"id": "fashion.winter", "rank": 0, "any": _FASHION, "ok": _SEASON_OK,
     "also": [["winter", "wintertime", "cold weather"]],
     "not": ["hair*", "nail*", "makeup", "decor*", "kitchen*", "music"],
     "answer": "For winter, the big looks lately are long wool coats in camel or chocolate brown, faux fur "
               "and shearling, chunky cable knits, knee-high and slouchy boots, and burgundy accents, "
               "finished with an oversized scarf. A long camel coat over a cream knit looks current and "
               "keeps you warm."},
    {"id": "fashion.mens", "rank": 2,
     "colors": "Lately the big colors in menswear are earthy: chocolate brown, olive, tan, cream and camel, "
               "with navy and gray as the base and burgundy or forest green for a pop. A navy, gray or brown"
               " piece in a good fabric goes with almost everything.",
     "any": ["men", "mens", "men's", "guys", "guy", "menswear", "male", "him", "boyfriend", "husband"],
     "also": [["fashion", "style", "styles", "clothes", "clothing", "wear", "wearing", "outfit*",
               "look", "looks", "trend*", "dress", "wardrobe"]],
     "not": ["hair*", "haircut*", "beard*", "gift*", "present*", "shoe*", "sneaker*", "boot*",
             "jean*", "watch*", "cologne*", "fragrance*", "coat*", "jacket*",
             # items with a men's row of their own (fashion_mens.py)
             "shirt", "shirts", "tee", "tees", "t shirt*", "polo shirt*", "polos", "pants", "trousers", "chinos",
             "khakis", "jewelry", "jewellery", "necklace*", "bracelet*", "ring", "rings", "bag", "bags",
             "backpack*", "swimwear", "swim trunks", "swimsuit*", "blazer*", "activewear", "gym clothes",
             "workout clothes"],
     "answer": "Lately men's style is relaxed and a bit retro: straight or baggy jeans, pleated or relaxed "
               "trousers, overshirts and chore jackets, knit polos and quarter-zips, and slim retro "
               "sneakers like Adidas Sambas or New Balance, plus loafers, in earthy browns, olive and "
               "cream. A good overshirt over a plain tee is an easy upgrade."},
    {"id": "fashion.teens", "rank": 2,
     "any": ["teen*", "tween*", "gen z", "high school*", "middle school*", "kids", "college students",
             "young people", "students", "my son", "my daughter"],
     "also": [["fashion", "style", "styles", "clothes", "clothing", "wear", "wearing", "outfit*",
               "look", "looks", "dress", "brands", "shoes", "sneakers"]],
     "answer": "Lately teens are wearing baggy jeans and cargo pants, oversized hoodies and graphic tees, "
               "retro sneakers like Adidas Sambas and Nike Dunks, mini Uggs, and sporty pieces from "
               "Lululemon and Nike, plus lots of thrifted and vintage finds. A relaxed fit matters more "
               "than any one label."},
    {"id": "fashion.jeans", "rank": 2, "any": ["jean", "jeans", "denim"],
     "colors": "Lately the big denim washes are mid-blue and light vintage washes, with dark indigo still "
               "the dressiest and most versatile, plus black, ecru and even brown denim for something "
               "different. A mid-blue straight leg goes with almost everything.",
     "not": ["jean jacket*", "denim jacket*", "denim skirt*", "jean skirt*"],
     "answer": "Lately straight-leg, wide-leg and baggy jeans have taken over from skinny jeans, usually "
               "high-waisted, with barrel and horseshoe cuts as the newer shapes and light or mid washes "
               "very popular. If you want just one pair, a high-rise straight leg in a mid-blue wash goes "
               "with almost everything.",
     "still": [
         {"any": ["skinny*"],
          "answer": "Skinny jeans aren't the go-to anymore: straight-leg, wide-leg and baggy fits have "
                    "taken over lately. A dark skinny pair still works tucked into knee-high boots, so "
                    "there's no need to throw yours out."},
         {"any": ["mom jeans", "mom jean", "mom fit"],
          "answer": "Yes, mom jeans are still in. High-waisted, relaxed fits that taper a little have "
                    "stayed popular for years, and they look great with a tucked-in tee or a cropped "
                    "sweater."},
         {"any": ["bootcut", "boot cut", "flare*", "flared", "bell bottom*"],
          "answer": "Yes, bootcut and flared jeans are back in style lately, especially high-rise pairs "
                    "worn with boots, loafers or platforms. They balance a fitted top and make your "
                    "legs look longer."},
         {"any": ["ripped", "distressed", "holes"],
          "answer": "Heavily ripped skinny jeans feel dated now, but light distressing still looks current "
                    "lately, like a frayed hem or a worn knee on a straight or baggy pair."},
         {"any": ["low rise", "low waisted", "low waist"],
          "answer": "Low-rise jeans have made a comeback with the 2000s revival, mostly in baggy and "
                    "straight fits, though high-rise is still the more common and easier choice."},
         {"any": ["baggy", "wide leg", "wide legged", "straight leg", "loose"],
          "answer": "Yes, baggy, wide-leg and straight-leg jeans are very much in style lately, and they "
                    "are the defining denim shapes of the last few years. Balance the volume with a "
                    "fitted top or a cropped jacket."},
         {"any": ["denim on denim", "double denim", "canadian tuxedo", "all denim"],
          "answer": "Yes, denim on denim is in style lately. Two different washes, like a light jacket "
                    "over dark jeans, looks the most intentional, or go fully matching for a bolder "
                    "look."},
         {"any": ["white jeans"],
          "answer": "Yes, white jeans are a classic, and lately wide-leg and straight white or cream "
                    "pairs are especially popular, year-round and not just in summer."},
     ]},
    {"id": "fashion.sneakers", "rank": 2,
     "colors": "Lately the big sneaker colors are white, off-white and cream, black-and-white retro styles, "
               "and brown or tan suede, with burgundy, green and metallic silver as the standout pops. Clean"
               " white leather sneakers are still the pair that goes with everything.",
     "any": ["sneaker*", "trainers", "tennis shoes", "kicks", "nikes", "adidas", "new balance*",
             "converse", "jordans", "air jordan*", "air force*", "sambas", "vans"],
     "answer": "Lately the big sneakers are slim retro styles like Adidas Sambas, Gazelles and Spezials, "
               "Onitsuka Tiger Mexico 66s, New Balance 550s and 9060s, and Nike Dunks and Air Force 1s, "
               "with clean white leather pairs as the forever classic. A white or suede low-top goes "
               "with jeans, trousers and even dresses.",
     "still": [
         {"any": ["chunky", "dad shoe*", "dad sneaker*", "platform*"],
          "answer": "Chunky dad sneakers are still around, especially New Balance and Asics runners, but "
                    "slimmer retro styles like Adidas Sambas and Onitsuka Tigers have taken the spotlight "
                    "lately."},
         {"any": ["white sneaker*", "white shoes", "white trainers"],
          "answer": "Yes, white sneakers are still a staple. Clean leather pairs like Adidas Stan Smiths, "
                    "Nike Air Force 1s or Veja go with jeans, trousers and dresses, and they rarely look "
                    "dated."},
         {"any": ["converse", "chuck*"],
          "answer": "Yes, Converse are still a classic. Chuck Taylors and the platform versions never "
                    "really go out of style, and they work with jeans, shorts and dresses."},
         {"any": ["jordans", "air jordan*", "jordan*"],
          "answer": "Yes, Air Jordans are still hugely popular, especially classic colorways of the "
                    "Jordan 1 and Jordan 4, which sell out regularly."},
         {"any": ["sambas", "samba*", "gazelle*"],
          "answer": "Yes, Adidas Sambas and Gazelles are still popular, and they've become a modern "
                    "classic rather than a passing fad. Black or white pairs go with almost anything."},
     ]},
    {"id": "fashion.boots", "rank": 2,
     "colors": "Lately the big boot colors are chocolate and dark brown, black, and tan or taupe suede, with"
               " burgundy and cream leather as the standout shades. A dark brown leather boot goes with "
               "jeans, chinos and dresses alike, so it's the safest pick.",
     "any": ["boot", "boots", "booties", "chelsea*", "uggs", "ugg", "doc martens", "dr martens", "docs"],
     "not": ["boot camp", "boot up", "reboot", "car boot", "booting", "bootcut", "boot cut"],
     "answer": "Lately the big boots are knee-high boots (sleek leather or slouchy suede), lug-sole Chelsea "
               "boots, western and cowboy boots, and pointed or kitten-heel ankle boots, mostly in brown, "
               "black or burgundy. Brown leather Chelsea or knee-high boots are the most versatile, since "
               "they work with jeans, dresses and skirts.",
     "still": [
         {"any": ["ugg*"],
          "answer": "Yes, Uggs are back in style lately, especially the ultra-mini and platform versions "
                    "worn with leggings, flared pants or even skirts. The short styles are more popular "
                    "than the tall classic ones."},
         {"any": ["cowboy boot*", "western boot*", "cowboy"],
          "answer": "Yes, cowboy boots are in style lately, worn with jeans, flowy dresses or even shorts. "
                    "A brown or black pair with a pointed toe is the easiest to style."},
         {"any": ["combat boot*", "doc martens", "dr martens", "docs", "doc marten*", "combat"],
          "answer": "Yes, combat boots and Doc Martens are still popular, especially chunky lug-sole "
                    "pairs. They're a classic that goes with jeans, skirts and dresses."},
         {"any": ["knee high*", "tall boot*", "over the knee"],
          "answer": "Yes, knee-high boots are one of the big boot trends lately, in sleek leather or "
                    "slouchy suede. Wear them over straight jeans or with a midi skirt."},
     ]},
    {"id": "fashion.shoes", "rank": 2,
     "colors": "Lately the big shoe colors are classic black and brown leather, white and cream for "
               "sneakers, and burgundy, chocolate brown and metallic silver or gold for flats and sandals, "
               "with red and leopard-print flats having a moment. Black or brown leather in a simple shape "
               "is the most versatile buy.",
     "any": ["shoe", "shoes", "footwear", "flats", "ballet flat*", "heels", "loafer*", "sandal*", "mules",
             "slingback*", "mary jane*", "clogs", "crocs", "birkenstock*", "slides", "flip flops"],
     "not": ["running shoe*", "horse*", "shoe rack*"],
     "answer": "Lately the big shoes are ballet flats (including Mary Janes and mesh styles), chunky "
               "loafers, slim retro sneakers like Adidas Sambas, kitten heels and slingbacks, with "
               "fisherman sandals and slides for summer. Loafers and ballet flats are the easiest to wear "
               "every day.",
     "still": [
         {"any": ["crocs"],
          "answer": "Yes, Crocs are still very popular, especially with Jibbitz charms, platform styles and "
                    "fun collaborations. They're a comfort-first casual shoe, great for errands, "
                    "gardening and travel rather than dressy plans."},
         {"any": ["birkenstock*", "bostons", "boston clog*", "clogs"],
          "answer": "Yes, Birkenstocks are still in style lately, and the suede Boston clog has been one of "
                    "the most wanted shoes of the last few years. Wear them with socks and jeans in fall "
                    "or barefoot with shorts in summer."},
         {"any": ["socks with sandals", "sandals with socks", "socks and sandals"],
          "answer": "Yes, socks with sandals are in style lately, especially crew socks with clogs or "
                    "Birkenstocks. Keep the socks plain and the rest of the outfit simple so it looks "
                    "intentional."},
         {"any": ["ballet flat*", "flats", "mary jane*"],
          "answer": "Yes, ballet flats are one of the biggest shoe trends lately, including Mary Janes, "
                    "mesh pairs and pointed styles. They work with jeans, trousers and midi skirts."},
         {"any": ["loafer*"],
          "answer": "Yes, loafers are very much in style lately, especially chunky lug-sole pairs and "
                    "classic penny loafers. Wear them with white socks and straight jeans or a skirt."},
     ]},
    {"id": "fashion.sweatshirts", "rank": 2,
     "colors": "Lately the big hoodie and sweatshirt colors are heather gray, cream and oatmeal, black, navy"
               " and chocolate brown, with washed, faded shades like sage, dusty blue and burgundy. Heather "
               "gray is the classic that goes with everything.",
     "any": ["hoodie*", "sweatshirt*", "crewneck*", "sweatpant*", "quarter zip*", "half zip*", "joggers",
             "sweatsuit*", "tracksuit*"],
     "answer": "Lately the big hoodies and sweatshirts are oversized and boxy, in neutrals like heather "
               "gray, cream, black and brown, with quarter-zips, vintage-style college crewnecks and "
               "washed graphic prints all popular. Go a size up for the relaxed look, or pick heavyweight "
               "cotton so it keeps its shape."},
    {"id": "fashion.sweaters", "rank": 2,
     "colors": "Lately the big sweater colors are cream and oatmeal, camel, chocolate brown and gray, with "
               "burgundy, forest green and butter yellow as the standout shades. A cream or camel knit pairs"
               " with everything from jeans to tailored trousers.",
     "any": ["sweater*", "cardigan*", "knitwear", "jumper*", "knits", "turtleneck*"],
     "not": ["sweater vest*"],
     "answer": "Lately the big sweaters are chunky cable knits, cardigans worn buttoned up as a top, "
               "polo-collar and quarter-zip knits, and soft cashmere or merino crewnecks in cream, camel, "
               "gray and burgundy. A cream cable-knit is the one piece that goes with everything."},
    {"id": "fashion.tops", "rank": 2,
     "colors": "Lately the big colors for tops are crisp white, cream and black basics, blue-and-white "
               "stripes for shirts, and butter yellow, burgundy, baby blue and pale pink as the standout "
               "shades. A white or light blue shirt and a few neutral tees go with everything.",
     "any": ["top", "tops", "blouse*", "shirt", "shirts", "tee", "tees", "t shirt*", "tank top*", "tanks",
             "crop top*", "camisole*", "cami", "button down*", "button up*"],
     "not": ["top 10", "top ten", "top of", "on top", "top rated", "top picks", "laptop*", "tabletop*",
             "desktop*", "rooftop*", "top up"],
     "answer": "Lately the big tops are fitted baby tees and ribbed tanks, crisp oversized button-downs, "
               "lace-trimmed camisoles, knit polos, and off-the-shoulder or one-shoulder tops for going "
               "out. A fitted tee or a crisp white shirt with wide-leg trousers is an easy current look.",
     "still": [
         {"any": ["crop top*", "cropped", "crop*"],
          "answer": "Yes, crop tops are still in style lately, usually with high-waisted jeans, trousers or "
                    "skirts so only a sliver of skin shows. Fitted baby tees and cropped cardigans are "
                    "the newer take on it."},
         {"any": ["graphic tee*", "graphic t shirt*", "band tee*", "band t shirt*"],
          "answer": "Yes, graphic and band tees are still popular lately, especially vintage-style or "
                    "washed ones worn slightly oversized with jeans or tucked into a skirt."},
     ]},
    {"id": "fashion.pants", "rank": 2,
     "colors": "Lately the big trouser colors are black, charcoal and navy for tailoring, with chocolate "
               "brown, camel, khaki, cream and olive for wide-leg and cargo styles, and pinstripes for "
               "something sharper. Black or navy tailored trousers are the most versatile pair.",
     "any": ["pants", "trousers", "slacks", "cargo*", "leggings", "chinos", "yoga pants", "culottes"],
     "not": ["sweatpant*"],
     "answer": "Lately the big pants are wide-leg and pleated trousers, relaxed cargo pants, barrel and "
               "baggy cuts, and flared leggings or yoga pants for casual days, in black, cream, gray and "
               "brown. Wide-leg trousers with a fitted top are the easiest way to look current.",
     "still": [
         {"any": ["cargo*", "parachute*"],
          "answer": "Yes, cargo pants are still in style lately, mostly in relaxed, baggy or parachute "
                    "fits. Pair them with a fitted top or a cropped jacket so the look stays balanced."},
         {"any": ["leggings", "yoga pants"],
          "answer": "Leggings are still everywhere, though flared leggings and wide-leg yoga pants have "
                    "become just as popular lately. Wear them with an oversized sweatshirt or a long coat "
                    "and clean sneakers."},
         {"any": ["skinny*"],
          "answer": "Skinny trousers aren't the go-to anymore: wide-leg, straight and barrel shapes have "
                    "taken over lately. Slim cigarette trousers still look sharp for work."},
     ]},
    {"id": "fashion.skirts", "rank": 2, "any": ["skirt*", "skort*"],
     "colors": "Lately the big skirt colors are black, cream and chocolate brown, with burgundy, butter "
               "yellow and soft pastels for satin and slip skirts, plus classic denim. A black or brown midi"
               " skirt is the easiest to wear all year.",
     "answer": "Lately the big skirts are satin slip skirts, long denim maxi skirts, pleated and lace-trimmed "
               "midis, and bubble or ruffled minis. A satin midi skirt with a chunky sweater and boots is "
               "an easy current outfit."},
    {"id": "fashion.dresses", "rank": 2, "any": ["dress", "dresses", "sundress*", "maxi*", "midi*"],
     "colors": "Lately the big dress colors are black, chocolate brown and burgundy, with butter yellow, "
               "red, soft blue and pastels for daytime, plus florals and polka dots. A black or deep jewel-"
               "tone dress works for almost any event.",
     "not": ["dress code", "dress up", "dress for", "dress like", "how to dress", "dress my", "dress your",
             "wedding dress*", "bridal", "dress shoe*", "dress shirt*", "to dress",
             "dress pants", "dress trousers", "dress slacks", "dress socks", "dress watch*", "dress belt*",
             "dress boot*", "skirt", "skirts", "maxi skirt*", "midi skirt*", "mini skirt*"],
     "answer": "Lately the big dresses are slip dresses, flowy midi and maxi dresses, sundresses with "
               "smocking or tie straps, and polished shirt dresses, with lace trims, polka dots and drop "
               "waists having a moment too. A midi dress is the easiest to wear anywhere, with sneakers "
               "by day or heels at night."},
    {"id": "fashion.coats", "rank": 2,
     "colors": "Lately the big coat colors are camel, chocolate brown, black and gray, with cream, burgundy "
               "and olive as the standout shades and classic beige for trench coats. A camel or black wool "
               "coat goes over everything, from jeans to a suit.",
     "any": ["coat", "coats", "jacket", "jackets", "outerwear", "trench*", "puffer*", "parka*", "peacoat*",
             "jean jacket*", "denim jacket*", "leather jacket*", "bomber*", "raincoat*"],
     "not": ["coat of paint", "coats of paint", "life jacket*", "dinner jacket*", "dog coat*"],
     "answer": "Lately the big coats are long wool coats in camel, gray or chocolate brown, classic trench "
               "coats, barn jackets with cord collars, suede and leather jackets in brown, and cropped or "
               "oversized puffers for real cold. A camel or black long coat is the safest buy, since it "
               "dresses up jeans and suits alike."},
    {"id": "fashion.blazers", "rank": 2, "any": ["blazer*", "suit jacket*", "sport coat*"],
     "colors": "Lately the big blazer colors are black, navy, gray and chocolate brown, with camel, cream, "
               "pinstripes and tweed for something softer. A navy or black blazer goes with jeans, trousers "
               "and dresses, so it's the safest first pick.",
     "answer": "Lately the big blazers are oversized and slightly boyfriend-fit, in black, navy, gray "
               "pinstripe, camel and chocolate brown, often worn with jeans and a tee or as part of a "
               "matching suit with wide-leg trousers. An oversized black blazer is the most versatile "
               "pick."},
    # Neckties; tie games, tie-dye and tying things stay out.
    {"id": "fashion.ties", "rank": 2,
     "any": ["tie", "ties", "necktie*", "bow tie*", "bowtie*", "knit tie*", "silk tie*"],
     "not": ["tie game*", "tie breaker*", "tiebreaker*", "tie dye*", "tie dyed", "tie the knot", "tie my",
             "tie your", "tie a", "tie an", "tie it", "tie them", "tie up", "tie in", "tie into", "tie back*",
             "tie front*", "tie waist*", "tie strap*", "tied", "tying", "family ties", "ties with", "zip tie*",
             "twist tie*", "railroad tie*", "hair tie*", "cable tie*", "knot", "knots", "tie knot*"],
     "colors": "Lately the big tie colors are burgundy, navy, forest green and chocolate brown, with soft "
               "pastels like sage, light blue and pink for spring and summer weddings, mostly in solids or "
               "small patterns. A navy or burgundy tie goes with almost any suit and shirt.",
     "answer": "Lately ties are a little wider again, about 7 to 8 cm (3 inches), in textured silk, knit "
               "and wool, with solid colors, small repeating patterns, stripes and paisley all popular. A "
               "solid navy or burgundy silk tie is the most versatile pick, and a knit tie dresses down "
               "a blazer nicely."},
    # "suit" as a verb ("what suits me") and the other suits (bathing, track, law) stay out.
    {"id": "fashion.suits", "rank": 2,
     "any": ["suit", "suits", "pantsuit*", "suiting", "double breasted*", "two piece suit*",
             "three piece suit*"],
     "not": ["suit jacket*", "bathing suit*", "swim suit*", "jump suit*", "track suit*", "wet suit*",
             "snow suit*", "ski suit*", "sweat suit*", "space suit*", "diving suit*", "birthday suit*",
             "law suit*", "follow suit", "suit up", "suit yourself", "suit me", "suits me", "suit my", "suits my",
             "suit you", "suits you", "suit your", "suits your", "suit her", "suits her", "suit him", "suits him",
             "suit them", "suits them", "suit everyone", "suits everyone", "suit most", "suits most", "suit all",
             "suits all", "suit a", "suits a", "suit an", "suits an", "suit the", "suits the", "suit people",
             "suits people", "suit pale", "suit dark", "suit fair", "suit warm", "suit cool", "suit round",
             "suit oval", "suit square", "suit short", "suits short", "suit tall", "suits tall", "suit older",
             "suits older", "suit different", "suits different", "tuxedo*", "tux",
             # the TV show
             "show suits", "suits show", "suits on netflix", "watch suits", "watching suits", "watched suits",
             "suits tv", "suits series", "suits season*", "suits episode*"],
     "colors": "Lately the big suit colors are navy and charcoal as the classics, with chocolate brown, "
               "olive, taupe and tan as the fashionable picks, plus light gray, sage or cream linen for "
               "summer weddings. If you're buying one suit, navy works for interviews, weddings and the "
               "office.",
     "answer": "Lately suits have relaxed: softer, less padded shoulders, slightly longer jackets and roomier "
               "trousers with a pleat or a wide straight leg, with double-breasted jackets and pinstripes "
               "back. For women, an oversized blazer with matching wide-leg trousers is the big look. A navy "
               "or charcoal two-piece that fits well is still the safest buy."},
    {"id": "fashion.handbags", "rank": 2,
     "colors": "Lately the big bag colors are chocolate and dark brown, black, tan and cognac, with "
               "burgundy, cream and butter yellow as the standout shades, and brown suede is everywhere. A "
               "black or tan leather bag goes with almost every outfit.",
     "any": ["handbag*", "purse*", "bag", "bags", "tote*", "crossbody", "clutch*", "shoulder bag*",
             "backpack*", "it bag"],
     "not": ["sleeping bag*", "tea bag*", "bean bag*", "punching bag*", "trash bag*", "garbage bag*",
             "plastic bag*", "diaper bag*", "gym bag*", "golf bag*", "camera bag*", "bag of"],
     "answer": "Lately the big bags are slouchy hobo and shoulder bags, roomy totes, soft suede bags in "
               "brown, long east-west bags, and small crossbody bags, often decorated with bag charms. "
               "A neutral shoulder bag that fits your phone and wallet is the one you'll carry most."},
    {"id": "fashion.scarves", "rank": 2, "any": ["scarf", "scarves", "shawl*", "pashmina*", "bandana*"],
     "colors": _SCARVES,
     "answer": _SCARVES},
    {"id": "fashion.hats", "rank": 2,
     "colors": "Lately the big hat colors are black, cream, camel and chocolate brown for felt hats and "
               "beanies, with washed and faded caps in navy, olive and khaki, and burgundy or butter yellow "
               "as a pop. A black or camel hat and a faded neutral cap are the most versatile.",
     "any": ["hat", "hats", "cap", "caps", "beanie*", "bucket hat*", "headwear", "fedora*", "beret*"],
     "not": ["ice cap*", "cap and gown", "hard hat*", "salary cap", "knee cap*", "kneecap*"],
     "answer": "Lately the big hats are washed baseball caps, plain or with a vintage logo, slouchy "
               "beanies, bucket hats, wide-brim straw hats for summer, and wool berets for a polished "
               "look. A faded baseball cap is the easiest everyday pick."},
    {"id": "fashion.jewelry", "rank": 2,
     "colors": "Lately gold is the big jewelry metal, chunky or fine, with silver and mixed metals back too,"
               " pearls worn every day, and colorful enamel or gemstones like emerald and sapphire for a "
               "pop. Mixing gold and silver is fine now, so wear the metal that suits your skin tone.",
     "any": ["jewelry", "jewellery", "necklace*", "earring*", "bracelet*", "rings", "ring", "hoops",
             "pearl*", "pendant*", "anklet*", "charm*", "chain necklace*", "piercing*"],
     "not": ["boxing ring*", "phone ring*", "ring light*", "doorbell*", "onion ring*", "ring tone*",
             "ringtone*", "bag charm*", "engagement ring*", "wedding ring*", "wedding band*"],
     "answer": "Lately the big jewelry looks are chunky gold hoops, layered necklaces, stacked rings and "
               "bracelets, pearls worn casually, and personalized pieces like initial necklaces, and "
               "mixing gold with silver is totally in now. A pair of gold hoops is the easiest everyday "
               "piece.",
     "still": [
         {"any": ["silver", "gold or silver", "silver or gold", "mixing metals", "mix metals",
                  "mixed metals", "white gold"],
          "answer": "Silver has made a big comeback lately, and mixing silver and gold is completely in, so "
                    "you don't have to match your metals anymore."},
         {"any": ["pearl*"],
          "answer": "Yes, pearls are very much in style lately, worn casually with tees and denim, as "
                    "single pearl pendants, or as mismatched pearl earrings."},
         {"any": ["statement necklace*", "chunky necklace*", "choker*"],
          "answer": "Big statement necklaces are less popular than delicate layered chains lately, but "
                    "chunky gold chains and pearl chokers are still in style."},
     ]},
    {"id": "fashion.engagement_rings", "rank": 3,
     "any": ["engagement ring*", "wedding ring*", "wedding band*", "diamond ring*", "promise ring*"],
     "answer": "Lately the most popular engagement rings are oval, elongated cushion and emerald cuts, "
               "east-west settings, hidden halos and thin pave bands, and lab-grown diamonds have become "
               "a big share of sales because they cost much less. Yellow gold settings are especially "
               "popular right now."},
    # "watch" alone is TV (media.tv); these say it is the thing on your wrist.
    {"id": "fashion.watches", "rank": 2,
     "any": ["watches", "wristwatch*", "watch brand*", "timepiece*", "a watch", "new watch", "my watch",
             "nice watch", "good watch", "luxury watch*", "dress watch*", "dive watch*", "gold watch*",
             "silver watch*", "steel watch*", "men's watch*", "mens watch*", "women's watch*", "womens watch*",
             "ladies watch*", "watch style*", "watch strap*", "watch band*", "watch face*", "watch dial*",
             "watch for men", "watch for women", "watch for my husband", "watch for my wife",
             "watch for my boyfriend", "watch for my girlfriend", "watch for my dad", "watch for my mom"],
     "not": ["watch party", "watch parties", "a watch list", "smart watch*", "smartwatch*", "apple watch*",
             "fitness watch*", "gps watch*", "running watch*"],
     "colors": "Lately the big watch colors are green dials, along with blue, salmon and cream ones, on "
               "steel or gold cases, and two-tone steel and gold is back too. A steel watch with a black, "
               "white or blue dial still goes with everything.",
     "answer": "Lately smaller and vintage-style watches are back: slim gold dress watches, rectangular "
               "Cartier Tank-style cases, retro Casio digitals, and colorful dials from brands like Seiko "
               "and Tissot, while the Apple Watch stays the everyday smart pick. A small gold or steel "
               "dress watch goes with everything."},
    {"id": "fashion.glasses", "rank": 2,
     "colors": "Lately the big frame colors are tortoiseshell and classic black, clear and translucent "
               "frames in champagne, gray or pink, and thin gold or silver metal. Tortoiseshell suits most "
               "skin tones and looks softer than black.",
     "any": ["glasses", "eyeglass*", "frames", "spectacles", "eyewear"],
     "not": ["sunglasses", "wine glass*", "drinking glass*", "magnifying", "picture frame*", "bed frame*",
             "photo frame*", "glasses of"],
     "answer": "Lately the big frames are thin metal and wire frames, oversized round or squarish acetate "
               "frames, slim rectangular 90s styles, and clear, tortoiseshell or tinted frames. Pick a "
               "shape that contrasts with your face: round frames soften angular features, and angular "
               "frames suit a round face."},
    {"id": "fashion.sunglasses", "rank": 2, "any": ["sunglasses", "sunnies"],
     "colors": "Lately the big sunglasses colors are classic black and tortoiseshell frames, with brown or "
               "tinted lenses in amber, rose or green, and slim metal frames in gold or silver. Black or "
               "tortoiseshell with dark lenses goes with everything.",
     "answer": "Lately the big sunglasses are slim wraparound sporty styles, narrow oval and cat-eye "
               "frames, and oversized square shades, while aviators and Wayfarer-style frames never "
               "really go out of style. Tortoiseshell or black frames are the easiest to wear with "
               "everything."},
    {"id": "fashion.swimwear", "rank": 2,
     "colors": "Lately the big swimsuit colors are red, chocolate brown, burgundy and cobalt blue, with "
               "black, butter yellow and bright prints like florals, stripes and gingham. Black or a rich "
               "red is the classic choice that flatters most skin tones.",
     "any": ["swimsuit*", "swimwear", "bikini*", "swim trunks", "bathing suit*", "one piece*", "swimming costume*"],
     "answer": "Lately the big swimwear looks are classic one-pieces with high-cut legs or cutouts, ribbed "
               "and crinkle textures, mix-and-match bikini sets, and bold solids like red, cobalt and "
               "chocolate brown, with retro short swim trunks for men. A one-piece with a sarong works as "
               "a beach-to-lunch outfit."},
    {"id": "fashion.activewear", "rank": 2,
     "colors": "Lately the big activewear colors are black, charcoal, cream and taupe, with soft sage, dusty"
               " blue and mocha, often as matching sets in one color. Black leggings with a top in a soft "
               "neutral are the easiest base to build on.",
     "any": ["athleisure", "activewear", "workout clothes", "gym clothes", "gym wear", "athletic wear",
             "workout outfit*", "gym outfit*", "sportswear", "yoga clothes", "running clothes"],
     "answer": "Lately the big activewear looks are matching sets, flared leggings, wide-leg yoga pants, "
               "sporty half-zips, tennis skirts, and oversized tees with bike shorts, with Lululemon, "
               "Alo, Vuori and Gymshark among the most popular brands. A matching set is an easy way to "
               "look put together at the gym."},
    {"id": "fashion.wedding_dresses", "rank": 3,
     "any": ["wedding dress*", "wedding gown*", "bridal gown*", "bridal dress*", "bridal fashion"],
     "answer": "Lately the big wedding dress styles are clean satin or crepe gowns with minimal detail, "
               "corset bodices, off-the-shoulder and square necklines, and detachable sleeves, bows or "
               "overskirts, with many brides changing into a short dress for the party. Try on a few "
               "shapes before deciding, since photos rarely show how a dress moves."},
]
