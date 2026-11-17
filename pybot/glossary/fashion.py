"""Fashion terms: dress codes, shoes, trousers and jeans, dress shapes and necklines, tops,
outerwear, fabrics and leathers, menswear details and style aesthetics. Older fashion terms
(capsule wardrobe, black tie, smart casual, blazer, loafers...) live in home_life.py."""

TERMS = [
    # Dress codes
    {"term": "white tie",
     "def": "White tie is the most formal dress code: a black tailcoat with matching trousers, a white wing-collar "
            "shirt, a white bow tie and waistcoat and patent shoes for men, and a floor-length ball gown for women. "
            "It's rare outside state dinners, royal events and a few balls."},
    {"term": "creative black tie", "aka": ["black tie creative"],
     "def": "Creative black tie is black tie with room for personality: a tuxedo or dark suit with a colored or "
            "velvet dinner jacket, a patterned bow tie or a dark shirt for men, and a gown, jumpsuit or dressy "
            "separates in a bold color or fabric for women. Keep it formal, but have fun with one piece."},
    {"term": "black tie optional", "aka": ["black tie preferred", "black tie invited"],
     "def": "Black tie optional means a tuxedo is welcome but not required: men can wear a tux or a dark, well-cut "
            "suit with a tie, and women a floor-length gown, an elegant cocktail dress or dressy separates. Lean "
            "toward the formal end."},
    {"term": "festive attire", "aka": ["festive dress code", "holiday attire", "festive cocktail"],
     "def": "Festive attire means dressy party wear with some fun, usually cocktail level with more color: "
            "cocktail dresses, sequins, velvet or bright jewel tones for women, and a suit or blazer with a colorful "
            "tie, a patterned jacket or a holiday pocket square for men."},
    {"term": "resort wear", "aka": ["resort attire", "resort casual", "cruise wear", "resortwear"],
     "def": "Resort wear is polished vacation clothing for warm getaways and cruises: linen shirts and trousers, "
            "flowy maxi dresses, kaftans, sundresses, light chinos, swim cover-ups and sandals or espadrilles. Resort "
            "casual is the dressier version, like a linen button-down instead of a tee."},
    {"term": "dressy casual", "aka": ["casual chic", "elevated casual"],
     "def": "Dressy casual sits between casual and business casual: nice jeans or chinos with a button-down, polo or "
            "fine knit for men, and a casual dress or good jeans with a dressy top for women, with clean shoes like "
            "loafers, boots or flats. No athletic wear or ripped jeans."},
    {"term": "beach formal", "aka": ["beach formal attire"],
     "def": "Beach formal means dressy but suited to sand and heat: a light linen or cotton suit, or linen trousers "
            "with a dress shirt and no tie, for men, and a flowy cocktail or maxi dress in a light fabric for women, "
            "with dressy flat sandals or wedges instead of heels that sink."},
    {"term": "casual attire", "aka": ["casual dress code", "casual dress"],
     "def": "Casual attire means clean, neat everyday clothes: jeans or shorts with a tee, polo or casual shirt, a "
            "sundress or skirt, and sneakers or sandals. For an event, still skip anything ripped, athletic or too "
            "revealing unless the invitation says otherwise."},
    {"term": "lounge suit", "aka": ["lounge suits"],
     "def": "Lounge suit is the British term for an ordinary business suit. On a UK invitation it means a suit and "
            "tie for men and a cocktail or smart day dress for women, a step below black tie."},
    {"term": "morning dress", "aka": ["morning suit", "morning coat"],
     "def": "Morning dress is the formal daytime dress code for men: a black or gray tailcoat, a waistcoat, striped "
            "gray trousers and a shirt and tie, worn at royal weddings, Royal Ascot and some British weddings. Women "
            "wear a formal day dress with a hat or fascinator."},

    # Menswear details and accessories
    {"term": "fascinator", "aka": ["fascinators"],
     "def": "A fascinator is a small decorative headpiece of feathers, flowers, netting or beads, clipped into the "
            "hair or fixed to a headband instead of a full hat. It's popular at British weddings and at races like "
            "Royal Ascot and the Kentucky Derby."},
    {"term": "pocket square", "aka": ["pocket squares"],
     "def": "A pocket square is a small square of silk, linen or cotton folded into a suit jacket's breast pocket to "
            "add color or polish. It should complement your tie or shirt rather than match it exactly."},
    {"term": "cufflinks", "aka": ["cuff links", "cufflink"],
     "def": "Cufflinks are decorative fasteners that close the cuffs of a French-cuff (double-cuff) shirt in place of "
            "buttons. They're worn with suits and tuxedos, often in silver, gold or mother-of-pearl."},
    {"term": "cummerbund", "aka": ["cummerbunds"],
     "def": "A cummerbund is a wide, pleated sash worn around the waist with a tuxedo to cover the shirt's waistband, "
            "pleats facing up. It's the traditional black tie alternative to a waistcoat."},
    {"term": "tie bar", "aka": ["tie clip", "tie clasp", "tie bars", "tie clips"],
     "def": "A tie bar, or tie clip, is a slim metal clip that holds your tie to your shirt so it doesn't swing. Wear "
            "it between the third and fourth shirt buttons, and keep it narrower than the tie."},
    {"term": "inseam", "aka": ["inside leg"],
     "def": "The inseam is the length of the inside leg seam of trousers, from the crotch to the hem. It's how "
            "trouser and jean lengths are sized; most adult inseams fall between 28 and 34 inches (71 to 86 cm)."},

    # Shoes
    {"term": "oxford shoes", "aka": ["oxford shoe", "oxfords"],
     "def": "Oxford shoes are formal lace-up dress shoes with closed lacing, where the eyelet tabs are sewn under the "
            "front of the shoe. Black cap-toe oxfords are the classic choice with a suit."},
    {"term": "derby shoes", "aka": ["derby shoe", "derbys"],
     "def": "Derby shoes are lace-up shoes with open lacing, where the eyelet flaps are stitched on top of the front, "
            "so they're roomier and a little less formal than oxfords. They suit business casual and smart casual."},
    {"term": "brogues", "aka": ["brogue shoes", "wingtips", "wingtip shoes"],
     "def": "Brogues are leather shoes decorated with small punched holes and serrated edges along the seams, "
            "originally Scottish and Irish country shoes. The more broguing, the more casual; full brogues are called "
            "wingtips."},
    {"term": "monk strap", "aka": ["monk straps", "monk strap shoes", "double monk", "double monks"],
     "def": "Monk straps are dress shoes that fasten with one or two buckled straps instead of laces. A double monk is "
            "a stylish middle ground between an oxford and a loafer."},
    {"term": "chukka boots", "aka": ["chukka boot", "desert boots", "desert boot"],
     "def": "Chukka boots are ankle-high boots with two or three pairs of eyelets, usually in suede or leather. Desert "
            "boots are a type of chukka with a crepe rubber sole, made famous by Clarks."},
    {"term": "espadrilles", "aka": ["espadrille"],
     "def": "Espadrilles are casual summer shoes or wedges with a canvas upper and a sole of braided jute rope, "
            "originally from Spain and the south of France."},
    {"term": "slingbacks", "aka": ["slingback", "slingback shoes", "slingback heels"],
     "def": "Slingbacks are shoes with a strap around the back of the heel instead of a closed back, in flat, "
            "kitten-heel or high-heel styles."},
    {"term": "kitten heels", "aka": ["kitten heel"],
     "def": "Kitten heels are short, slim heels, usually 3 to 5 cm (1.5 to 2 inches) high. They look dressy but are "
            "much easier to walk in than stilettos."},
    {"term": "mary janes", "aka": ["mary jane shoes"],
     "def": "Mary Janes are round-toe shoes with a strap across the top of the foot, in flat or heeled styles. Once a "
            "classic children's shoe, they're now a popular grown-up style in leather or mesh."},
    {"term": "ballet flats", "aka": ["ballet flat", "ballerina flats"],
     "def": "Ballet flats are slip-on shoes with a thin, flat sole and a rounded or pointed toe, inspired by ballet "
            "slippers. They're comfortable and go with jeans, dresses and work outfits."},

    # Trousers and jeans
    {"term": "culottes",
     "def": "Culottes are wide-leg trousers that stop between the knee and the ankle, so they look like a skirt when "
            "you stand still. They suit summer and the office, with flats, sandals or ankle boots."},
    {"term": "palazzo pants", "aka": ["palazzo trousers", "palazzos"],
     "def": "Palazzo pants are very wide, flowing trousers that fall straight from the waist to the floor, often in "
            "linen, crepe or silk. They're comfortable and elegant for summer and resort wear."},
    {"term": "capri pants", "aka": ["capris", "capri trousers"],
     "def": "Capri pants are slim, cropped trousers that end between the mid-calf and the ankle, popular in summer "
            "with flats, sandals or espadrilles."},
    {"term": "joggers", "aka": ["jogger pants"],
     "def": "Joggers are relaxed trousers with an elastic waist and cuffed ankles, in sweatshirt fabric or lighter "
            "cotton and nylon. They're comfortable for lounging, travel and casual outfits with sneakers."},
    {"term": "cargo pants", "aka": ["cargo trousers", "cargos"],
     "def": "Cargo pants are loose trousers with large patch pockets on the thighs, originally military workwear. "
            "They're back in fashion in relaxed and baggy fits, often in khaki, olive and black."},
    {"term": "bootcut jeans", "aka": ["bootcut", "boot cut jeans", "boot cut"],
     "def": "Bootcut jeans are fitted through the thigh and flare slightly from the knee down so they fit over boots. "
            "They balance wider hips and look good with heeled boots."},
    {"term": "mom jeans", "aka": ["mom jean"],
     "def": "Mom jeans are high-waisted jeans with a roomy seat and thigh that taper toward the ankle, a 1980s and "
            "90s style. They look great with a tucked-in top and sneakers or loafers."},
    {"term": "boyfriend jeans", "aka": ["boyfriend jean"],
     "def": "Boyfriend jeans are relaxed, slouchy women's jeans with a lower rise and a loose, straight leg, as if "
            "borrowed from a boyfriend. They're usually cuffed at the ankle and worn with sneakers or flats."},
    {"term": "raw denim", "aka": ["selvedge denim", "selvage denim", "dry denim", "selvedge jeans", "raw jeans"],
     "def": "Raw denim is jeans fabric that isn't washed after dyeing, so it starts stiff and dark and fades to your "
            "body as you wear it. Selvedge denim is woven on old shuttle looms, which leaves a neat self-finished "
            "edge, often with a colored stripe."},

    # Dresses, necklines and tops
    {"term": "shift dress", "aka": ["shift dresses"],
     "def": "A shift dress is a straight, loose dress that hangs from the shoulders with no defined waist, usually "
            "knee-length. It's a 1960s classic that's easy to wear to work."},
    {"term": "sheath dress", "aka": ["sheath dresses"],
     "def": "A sheath dress is a fitted, straight dress that follows the body's lines, usually knee-length and without "
            "a waist seam. It's a polished classic for work and cocktail events."},
    {"term": "a line dress", "aka": ["a line skirt", "a line dresses"],
     "def": "An A-line dress or skirt is fitted at the waist and flares gently toward the hem, like a capital A. It "
            "flatters almost every body shape."},
    {"term": "fit and flare dress", "aka": ["fit and flare"],
     "def": "A fit-and-flare dress is fitted through the bodice and waist, then flares into a fuller skirt, usually "
            "to the knee. It highlights the waist and suits most shapes."},
    {"term": "empire waist", "aka": ["empire waistline", "empire line", "empire dress"],
     "def": "An empire waist is a seam just under the bust, with the skirt flowing down from there. It lengthens the "
            "body and is comfortable for summer and maternity dresses."},
    {"term": "peplum", "aka": ["peplum top", "peplums"],
     "def": "A peplum is a short flared ruffle or panel attached at the waist of a top, jacket or dress. It defines "
            "the waist and adds shape at the hips."},
    {"term": "midi dress", "aka": ["midi skirt", "midi length", "midi dresses"],
     "def": "A midi dress or skirt falls between the knee and the ankle, usually mid-calf. It works for the office, "
            "weddings and weekends, with sneakers, boots, flats or heels."},
    {"term": "mini skirt", "aka": ["miniskirt", "mini dress", "mini skirts"],
     "def": "A mini skirt or mini dress ends well above the knee, usually mid-thigh. Designer Mary Quant made the "
            "miniskirt famous in 1960s London."},
    {"term": "slip dress", "aka": ["slip dresses"],
     "def": "A slip dress is a simple bias-cut dress with thin straps, usually in silk or satin, inspired by lingerie "
            "slips. A 1990s favorite, it layers easily with a tee, sweater or blazer."},
    {"term": "sweetheart neckline", "aka": ["sweetheart neck"],
     "def": "A sweetheart neckline is shaped like the top of a heart, with two curves over the bust meeting in a dip "
            "at the center. It's popular on formal and wedding dresses."},
    {"term": "boat neck", "aka": ["boat neckline", "bateau neckline", "bateau neck", "boatneck"],
     "def": "A boat neck, or bateau neckline, is a wide, shallow neckline that runs almost straight across the "
            "collarbones. It balances narrow shoulders and suits striped Breton tops."},
    {"term": "cowl neck", "aka": ["cowl neckline", "cowlneck"],
     "def": "A cowl neck is a neckline with soft folds of fabric draping down at the front, used on sweaters, blouses "
            "and evening dresses."},
    {"term": "henley shirt", "aka": ["henley shirts", "henley top"],
     "def": "A henley is a collarless pullover shirt with a short button placket at the neck, like a T-shirt with "
            "buttons. It's a casual layer in cotton or waffle knit."},
    {"term": "oxford shirt", "aka": ["oxford cloth button down", "ocbd", "oxford button down"],
     "def": "An oxford shirt is a casual shirt in oxford cloth, a slightly textured basketweave cotton, usually with a "
            "button-down collar. It works with jeans, chinos and a blazer."},
    {"term": "camisole", "aka": ["cami", "camis", "camisoles"],
     "def": "A camisole is a light sleeveless top with thin spaghetti straps, often in silk or cotton, worn alone in "
            "summer or under blouses and cardigans."},
    {"term": "bodysuit", "aka": ["bodysuits"],
     "def": "A bodysuit is a fitted one-piece top that fastens at the crotch, like a leotard, so it stays tucked in "
            "and smooth under high-waisted jeans and skirts."},
    {"term": "kilt", "aka": ["kilts"],
     "def": "A kilt is a knee-length wrapped skirt of pleated wool tartan, the traditional dress of Scottish men. It's "
            "worn with a sporran (a pouch), knee socks and brogues at weddings and Highland events."},
    {"term": "sari", "aka": ["saree", "saris", "sarees"],
     "def": "A sari is a traditional South Asian garment: a long piece of fabric, usually 5 to 9 yards, draped around "
            "the waist and over one shoulder on top of a fitted blouse and petticoat. It's worn across India, "
            "Bangladesh, Nepal and Sri Lanka, every day and at weddings."},
    {"term": "kimono", "aka": ["kimonos"],
     "def": "A kimono is the traditional Japanese robe, a T-shaped wrapped garment with wide sleeves tied with a wide "
            "sash called an obi. Today it's mostly worn for ceremonies and festivals, and 'kimono' also names loose, "
            "open cardigan-style jackets."},
    {"term": "poncho", "aka": ["ponchos"],
     "def": "A poncho is a single piece of fabric with a hole for the head, worn draped over the body, from woven wool "
            "ponchos in the Andes to plastic rain ponchos."},

    # Outerwear
    {"term": "shacket", "aka": ["shirt jacket", "overshirt", "shackets", "overshirts"],
     "def": "A shacket, or overshirt, is a heavy button-up shirt in wool, flannel or corduroy worn open as a light "
            "jacket over a tee or sweater. It's a popular fall layer."},
    {"term": "gilet", "aka": ["gilets"],
     "def": "A gilet is a sleeveless jacket, usually padded, quilted or fleece, that keeps your core warm without "
            "bulky sleeves. It's the British word for a vest."},
    {"term": "bomber jacket", "aka": ["bomber jackets", "flight jacket"],
     "def": "A bomber jacket is a short, waist-length zip-up jacket with ribbed cuffs and hem, first made for military "
            "pilots. Nylon versions like the MA-1 and leather ones are casual classics."},
    {"term": "parka", "aka": ["parkas"],
     "def": "A parka is a long, warm winter coat, usually hip to thigh length, with a hood (often trimmed in faux fur) "
            "and a down or synthetic insulated lining. It's built for real cold, wind and snow."},
    {"term": "puffer jacket", "aka": ["puffer coat", "puffer jackets", "down jacket", "down coat"],
     "def": "A puffer jacket is a quilted coat filled with down or synthetic insulation, which traps warm air in its "
            "puffy sections. It's very warm for its weight and packs small."},
    {"term": "anorak", "aka": ["anoraks", "windbreaker", "windbreakers"],
     "def": "An anorak is a hooded, waterproof or windproof pullover jacket, often with a half zip and a front pocket. "
            "A windbreaker is a thin, light jacket that blocks wind and light rain."},
    {"term": "duffle coat", "aka": ["duffel coat", "duffle coats"],
     "def": "A duffle coat is a heavy wool coat with a hood and toggle fastenings on rope or leather loops. The "
            "British Navy and Paddington Bear made it famous."},
    {"term": "shapewear",
     "def": "Shapewear is snug, stretchy underwear, like bodysuits, slips and high-waisted shorts, that smooths and "
            "shapes your figure under clothes. Spanx and Skims are well-known brands."},

    # Fabrics and leathers
    {"term": "chambray",
     "def": "Chambray is a lightweight plain-weave cotton with a colored warp and white weft, so it looks like soft "
            "denim. It's breathable and used for summer shirts and dresses."},
    {"term": "seersucker",
     "def": "Seersucker is a lightweight cotton fabric with puckered stripes that hold it away from your skin, so it "
            "stays cool in the heat. It's a classic for summer suits, shorts and shirts."},
    {"term": "tweed",
     "def": "Tweed is a rough, warm woolen fabric with a flecked texture, originally from Scotland and Ireland. It's "
            "classic for jackets, caps and skirts in fall and winter."},
    {"term": "corduroy", "aka": ["corduroys"],
     "def": "Corduroy is a durable cotton fabric with raised parallel ridges called wales. It's warm and casual, used "
            "for trousers, jackets and shirts in fall and winter."},
    {"term": "flannel", "aka": ["flannel fabric"],
     "def": "Flannel is a soft, slightly fuzzy woven fabric, traditionally wool or cotton, brushed for warmth. Plaid "
            "flannel shirts and flannel pajamas are cold-weather classics."},
    {"term": "fleece", "aka": ["polar fleece", "fleece fabric"],
     "def": "Fleece is a soft, warm synthetic fabric, usually polyester, with a brushed surface. It's light, dries "
            "fast and makes a great mid-layer for hiking and winter."},
    {"term": "modal fabric", "aka": ["modal cotton"],
     "def": "Modal is a soft, smooth fabric made from beech tree pulp, a type of rayon. It drapes well, resists "
            "shrinking and is popular for underwear, T-shirts and loungewear."},
    {"term": "lyocell", "aka": ["tencel"],
     "def": "Lyocell, best known by the brand name Tencel, is a soft, breathable fabric made from wood pulp in a "
            "closed-loop process that recycles almost all of its solvent. It's used for shirts, dresses and bedding."},
    {"term": "rayon", "aka": ["viscose"],
     "def": "Rayon, or viscose, is a soft fabric made from wood pulp that feels like silk or cotton and drapes well. "
            "It's cool for summer dresses but can shrink and wrinkle, so wash it cold and air-dry it."},
    {"term": "spandex", "aka": ["elastane", "lycra"],
     "def": "Spandex, also called elastane or Lycra, is a synthetic fiber that stretches several times its length and "
            "snaps back. A few percent in jeans, leggings and activewear gives them stretch and shape."},
    {"term": "nylon", "aka": ["nylon fabric"],
     "def": "Nylon is a strong, lightweight synthetic fabric that dries fast and resists wear, used for jackets, "
            "activewear, swimwear, tights and bags. It breathes less than natural fibers."},
    {"term": "twill", "aka": ["twill fabric"],
     "def": "Twill is a weave with diagonal ridges that makes fabric sturdy and good at hiding stains. Denim, chino "
            "and gabardine are all twills."},
    {"term": "jersey fabric", "aka": ["jersey knit", "cotton jersey"],
     "def": "Jersey is a soft, stretchy knit fabric, usually cotton, used for T-shirts, dresses and loungewear."},
    {"term": "chiffon",
     "def": "Chiffon is a sheer, lightweight fabric with a floaty drape, made from silk, polyester or nylon. It's used "
            "for evening gowns, bridesmaid dresses, blouses and scarves."},
    {"term": "tulle",
     "def": "Tulle is a fine, stiff netting of silk, nylon or polyester, used for wedding veils, ballet tutus and full "
            "skirts on gowns."},
    {"term": "velvet",
     "def": "Velvet is a soft, plush fabric with a short, dense pile that catches the light, made from silk, cotton "
            "or synthetics. It's a classic for holiday dresses, blazers and evening wear."},
    {"term": "suede",
     "def": "Suede is leather with a soft, napped finish, made from the underside of the hide. It's softer and less "
            "water-resistant than smooth leather, so protect it with a suede spray and clean it with a suede brush."},
    {"term": "nubuck",
     "def": "Nubuck is leather sanded on the outer side of the hide for a velvety finish like suede, but thicker and "
            "more durable. Care for it with a nubuck brush and a protector spray."},
    {"term": "patent leather",
     "def": "Patent leather is leather with a glossy, high-shine coating that looks almost like lacquer. It's used for "
            "formal shoes, like tuxedo shoes, and for bags; wipe it clean with a damp cloth."},
    {"term": "vegan leather", "aka": ["faux leather", "pleather", "fake leather", "pu leather"],
     "def": "Vegan or faux leather is a leather look-alike made from plastics like polyurethane or PVC, or from plants "
            "like cork, pineapple leaves, cactus or mushrooms. It's cheaper and animal-free, but usually less durable "
            "and breathable than real leather."},

    # Styles and the industry
    {"term": "normcore",
     "def": "Normcore is a style built on plain, unremarkable clothes on purpose, like simple jeans, a plain tee or "
            "fleece and dad sneakers. It was named in 2013 and puts comfort over standing out."},
    {"term": "gorpcore",
     "def": "Gorpcore is the trend of wearing outdoor gear, like fleeces, technical shells, cargo pants and trail "
            "shoes, as everyday street style. Arc'teryx, Patagonia and Salomon lead it."},
    {"term": "dark academia",
     "def": "Dark academia is an aesthetic inspired by old universities and classic literature: tweed blazers, "
            "cardigans, turtlenecks, plaid skirts, loafers and oxfords in browns, black and deep green."},
    {"term": "old money aesthetic", "aka": ["old money style", "old money fashion", "old money look",
                                             "old money outfits"],
     "def": "The old money aesthetic is understated, classic style that hints at inherited wealth: well-fitted polos, "
            "oxford shirts, cable knits, tailored trousers, loafers and navy blazers in neutral colors, with no "
            "logos. It overlaps with quiet luxury."},
    {"term": "minimalist style", "aka": ["minimalist fashion", "minimal style", "minimalist wardrobe"],
     "def": "Minimalist style is a pared-back wardrobe of clean lines, neutral colors and quality basics, like a white "
            "shirt, tailored trousers, a camel coat and simple leather shoes, with few prints or logos."},
    {"term": "grunge style", "aka": ["grunge fashion", "grunge look", "grunge aesthetic"],
     "def": "Grunge style came from the 1990s Seattle rock scene: flannel shirts, ripped jeans, band tees, slip "
            "dresses over tees, combat boots and layered, thrifted pieces. Kurt Cobain was its icon."},
    {"term": "ready to wear", "aka": ["pret a porter", "ready to wear clothing", "off the rack", "off the peg"],
     "def": "Ready-to-wear (pret-a-porter) is clothing made in standard sizes and sold finished, as opposed to "
            "custom-made haute couture. Most designer runway collections are ready-to-wear."},
    {"term": "lookbook", "aka": ["look book", "lookbooks"],
     "def": "A lookbook is a set of photos showing a brand's or designer's outfits for a season, styled together to "
            "show how the pieces are meant to be worn."},
    {"term": "capsule collection", "aka": ["capsule collections"],
     "def": "A capsule collection is a small, limited range of clothes from a brand, often a designer collaboration, "
            "like H&M's yearly partnerships with luxury houses."},
]
