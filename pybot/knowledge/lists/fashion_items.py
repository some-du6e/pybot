"""Fashion items without a row in fashion.py: "I'm looking for a new blouse / pair of chinos /
belt bag. What are some popular styles?" Their words are also in fashion.ITEM_ROWS, so the
general trend rows step aside when one is named."""

LISTS = [
    {"id": "fashion.shirts",
     "any": ["shirt", "shirts", "blouse*", "button down*", "button up*", "dress shirt*", "oxford shirt*",
             "flannel shirt*", "linen shirt*", "shirt style*"],
     "not": ["t shirt*", "tshirt*", "tee", "tees", "polo*", "sweatshirt*", "nightshirt*", "shirt dress*",
             "jersey*", "print*", "design*", "custom*", "stain*", "iron*", "wrinkl*", "fold*", "tuck*"],
     "answers": ["Popular shirt styles are the crisp white or light blue oxford button-down, smooth poplin dress "
                 "shirts for suits, chambray and denim shirts, flannels for fall, linen and camp-collar shirts for "
                 "summer, and for women silk or satin blouses, tie-neck and wrap blouses and oversized boyfriend "
                 "shirts. A white button-down goes with almost everything."]},
    {"id": "fashion.chinos",
     "any": ["chinos", "chino", "chino pants", "khakis", "khaki pants", "khaki trousers"],
     "not": ["chino shorts", "khaki shorts", "khaki color*", "khaki colour*"],
     "answers": ["Popular chinos are slim and straight fits in khaki, navy, olive and stone, relaxed and pleated "
                 "styles for a more current look, and stretch chinos for comfort, from makers like Dockers, J.Crew, "
                 "Bonobos, Uniqlo and Banana Republic. A navy or khaki straight pair works with sneakers, loafers or "
                 "a blazer."]},
    {"id": "fashion.tank_tops",
     "any": ["tank top*", "tanks", "camisole*", "cami", "camis", "crop top*", "halter top*", "tube top*",
             "muscle tee*", "racerback*"],
     "not": ["fish tank*", "gas tank*", "water tank*", "septic tank*", "army tank*", "think tank*", "tanks of",
             "aquarium*", "propane"],
     "answers": ["Popular tank tops are ribbed cotton tanks in white, black and gray, fitted crop tops, silky "
                 "camisoles to layer under a blazer or cardigan, racerback tanks for workouts, and halter and "
                 "square-neck tops for summer. A white ribbed tank is the most versatile, under a shirt or with "
                 "jeans."]},
    {"id": "fashion.mules_clogs",
     "any": ["mules", "mule shoe*", "mule sandal*", "clogs", "clog", "clog shoe*"],
     "not": ["mule deer", "donkey*", "horse*", "drain*", "clogged", "pipe*", "toilet*", "sink*"],
     "answers": ["Popular mules and clogs are leather or suede slip-on mules with a low block heel, Birkenstock's "
                 "Boston clog in suede, classic Swedish wooden clogs, Dansko clogs for long days on your feet, and "
                 "Crocs' casual foam clogs. A tan or black suede clog is the easiest to wear with jeans or "
                 "dresses."]},
    {"id": "fashion.cufflinks",
     "any": ["cufflink*", "cuff link*", "tie clip*", "tie bar*", "tie pin*", "collar stay*"],
     "answers": ["Popular cufflinks are simple silver or gold knots and ovals, silk knot cufflinks for a relaxed "
                 "look, onyx or mother-of-pearl for black tie, and fun novelty designs for weddings. They need a "
                 "French-cuff shirt, and a slim tie bar in the same metal, worn between the third and fourth "
                 "shirt buttons, finishes the look."]},
    {"id": "fashion.belt_bags",
     "any": ["belt bag*", "fanny pack*", "bum bag*", "waist bag*", "waist pack*", "hip pack*", "sling bag*"],
     "answers": ["Popular belt bags are the Lululemon Everywhere Belt Bag, Patagonia's Ultralight Black Hole Mini "
                 "Hip Pack, sporty ones from The North Face and Fjallraven, and leather styles from Coach and "
                 "Gucci, and most people wear them across the chest now. A black nylon one fits a phone, keys and "
                 "a wallet for travel or festivals."]},
    {"id": "fashion.tracksuits",
     "any": ["tracksuit*", "track suit*", "track jacket*", "track pants", "sweatsuit*", "sweat suit*",
             "windbreaker suit*"],
     "not": ["track and field", "running track*", "race track*", "train track*"],
     "answers": ["Popular tracksuits are classic three-stripe Adidas sets, Nike Tech Fleece, retro nylon "
                 "windbreaker suits from brands like Ellesse and Fila, and matching sweatsuits from Champion or "
                 "Abercrombie. Wear the jacket with jeans, or the pants with a plain tee, for an easy casual look."]},
    {"id": "fashion.sports_bras",
     "any": ["sports bra*", "sport bra*", "running bra*", "workout bra*", "gym bra*"],
     "answers": ["Popular sports bras come from Nike, Lululemon (the Energy and Enlite), Under Armour, Brooks, "
                 "Shock Absorber and Athleta. Choose high support for running and HIIT, medium for the gym and low "
                 "for yoga or walking, with a band that's snug without digging in."]},
    {"id": "fashion.robes",
     "any": ["robe", "robes", "bathrobe*", "bath robe*", "dressing gown*", "housecoat*", "kimono robe*"],
     "not": ["graduation*", "judge*", "judicial", "choir", "monk*", "wizard*", "costume*", "robe of"],
     "answers": ["Popular robes are plush fleece and waffle-knit robes, absorbent cotton terry bathrobes like hotel "
                 "and spa robes, light cotton or linen kimono robes for summer, and silky satin robes; Parachute, "
                 "Brooklinen, UGG and Barefoot Dreams make favorites. Waffle cotton dries fastest, and fleece is "
                 "coziest in winter."]},
    {"id": "fashion.underwear",
     "any": ["underwear", "boxers", "boxer brief*", "boxer short*", "briefs", "trunks underwear", "bralette*",
             "undershirt*"],
     "not": ["boxer dog*", "boxing", "fight*", "famous boxers", "best boxers", "boxers like", "legal brief*",
             "legal", "lawyer*", "court", "swim trunks", "car trunk*", "tree trunk*", "elephant*"],
     "answers": ["Popular men's styles are boxer briefs, the best seller for support without riding up, plus loose "
                 "cotton boxers and short trunks, from Calvin Klein, Hanes, Tommy John, Saxx and Uniqlo; for women, "
                 "cotton briefs and bikinis, seamless styles and bralettes from Uniqlo, Aerie and Skims. Breathable "
                 "cotton or modal is best for every day."]},
    {"id": "fashion.work_bags",
     "any": ["briefcase*", "work bag*", "laptop bag*", "messenger bag*", "laptop tote*", "office bag*",
             "computer bag*"],
     "answers": ["Popular work bags are leather briefcases and slim laptop bags, messenger bags, structured laptop "
                 "totes like Cuyana's and Dagne Dover's, and sleek backpacks from Bellroy and Peak Design. Pick one "
                 "with a padded sleeve that fits your laptop, in black, brown or tan leather or tough nylon."]},
    {"id": "fashion.hair_accessories",
     "any": ["hair accessor*", "hair clip*", "claw clip*", "headband*", "scrunchie*", "hair bow*", "barrette*",
             "hair pin*", "bobby pin*", "hair scarf", "hair scarves"],
     "not": ["sweatband*", "head injur*", "concussion*"],
     "answers": ["Popular hair accessories lately are claw clips, big bows and ribbons, silk scrunchies, padded and "
                 "knotted headbands, pearl barrettes and pins, and silk scarves tied in the hair. A tortoiseshell "
                 "claw clip is the easiest everyday pick, and silk scrunchies are gentlest on your hair."]},
    {"id": "fashion.bow_ties",
     "any": ["bow tie*", "bowtie*"],
     "not": ["how to tie", "how do i tie", "tie a bow", "tying"],
     "answers": ["Popular bow ties are classic black silk self-tie bow ties for black tie, pre-tied ones for ease, "
                 "velvet bow ties for winter events, and patterned or knit styles in navy, burgundy or polka dots "
                 "for weddings and parties. A self-tie silk bow tie looks the most polished."]},
    {"id": "fashion.engagement_rings",
     "any": ["engagement ring*", "wedding ring*", "wedding band*", "promise ring*", "eternity ring*", "eternity band*"],
     "not": ["music", "song*", "musician*", "live band*", "dj", "hire", "hiring", "book", "booking", "reception",
             "play", "playing", "perform*", "entertainment"],
     "answers": ["Popular engagement rings are the classic round solitaire, oval and pear cuts, emerald cuts, halo "
                 "and hidden-halo settings and three-stone rings, often on a thin band, with lab-grown diamonds "
                 "costing far less. For wedding bands, plain gold or platinum, eternity bands and curved bands that "
                 "nest with the engagement ring are favorites."]},
    {"id": "fashion.hosiery",
     "any": ["tights", "pantyhose", "stockings", "hosiery", "leg warmer*", "thigh highs", "knee highs", "fishnet*"],
     "not": ["christmas stocking*", "stocking stuffer*", "stocking up", "fish", "fishing"],
     "answers": ["Popular tights are sheer nude and black tights for work and evenings, opaque black ones in 40 to 80 "
                 "denier for fall and winter, fleece-lined tights for real cold, and patterned or fishnet tights for "
                 "a bolder look; Wolford, Falke, Commando and run-resistant Sheertex are well-known brands."]},
    {"id": "fashion.umbrellas",
     "any": ["umbrella*", "brolly"],
     "not": ["umbrella insurance", "umbrella policy", "umbrella term*", "umbrella company", "umbrella organi*",
             "cocktail umbrella*", "beach umbrella*", "patio umbrella*", "umbrella stroller*"],
     "answers": ["Popular umbrellas are compact travel ones from Totes, Repel and Samsonite, windproof umbrellas like "
                 "Blunt and Senz that won't flip inside out, classic wooden-handled stick umbrellas from London "
                 "Undercover or Fulton, and clear bubble umbrellas. An auto-open compact with a vented canopy fits "
                 "a bag and handles wind best."]},
    {"id": "fashion.boat_shoes",
     "any": ["boat shoe*", "deck shoe*", "top siders", "topsiders", "sperrys", "sperry"],
     "answers": ["Popular boat shoes are the classic Sperry Authentic Original in brown leather, Sebago Docksides, "
                 "and versions from Timberland, Quoddy and Polo Ralph Lauren in tan, navy or brown suede. Wear them "
                 "sockless or with no-show socks, with chinos, shorts or jeans."]},
    {"id": "fashion.swim_coverups",
     "any": ["swim cover*", "beach cover*", "cover up dress*", "pool cover up*", "sarong*", "kaftan*", "caftan*",
             "rash guard*", "rashguard*", "beach dress*"],
     "answers": ["Popular swim cover-ups are linen or cotton shirts worn open, crochet and mesh dresses, flowy "
                 "kaftans, sarongs you can tie as a skirt or dress, and terry shorts sets, while rash guards are "
                 "the pick for sun protection in the water. A light, quick-drying cover-up packs easily for the "
                 "beach."]},
    {"id": "fashion.bras",
     "any": ["bra", "bras", "nursing bra*", "maternity bra*", "push up bra*", "strapless bra*", "wireless bra*",
             "t shirt bra*", "plunge bra*", "minimizer bra*"],
     "not": ["sports bra*", "sport bra*", "running bra*", "bra size*", "measure*", "car bra*"],
     "answers": ["Popular bras are smooth T-shirt bras, wireless and soft-cup bras for comfort, bralettes, push-up "
                 "and plunge styles, strapless and convertible bras for special outfits, and nursing bras with "
                 "clip-down cups; ThirdLove, Wacoal, Natori, Aerie and Skims are well-known brands. A proper fitting "
                 "makes the biggest difference."]},
    {"id": "fashion.shapewear",
     "any": ["shapewear", "shape wear", "spanx", "body shaper*", "waist trainer*", "control top*"],
     "answers": ["Popular shapewear comes from Spanx, Skims, Honeylove and Shapermint: smoothing shorts and slips for "
                 "under dresses, bodysuits, high-waisted briefs and control-top tights. Pick light or medium control "
                 "for all-day comfort and your usual size, since going smaller just digs in."]},
    {"id": "fashion.scrubs",
     "any": ["scrubs", "scrub top*", "scrub pants", "medical scrub*", "nursing scrub*"],
     "not": ["body scrub*", "face scrub*", "facial scrub*", "sugar scrub*", "salt scrub*", "exfoliat*", "scrub brush*",
             "scrubbing", "scrub the", "scrub my", "lip scrub*"],
     "answers": ["Popular scrubs come from FIGS, Jaanuu, Cherokee, Healing Hands, Carhartt and Grey's Anatomy by Barco, "
                 "with jogger-style pants, four-way stretch fabric and plenty of pockets now the norm. Pick "
                 "wrinkle-resistant, quick-drying fabric that still breathes on long shifts."]},
    {"id": "fashion.travel_bags",
     "any": ["duffel*", "duffle*", "weekender*", "overnight bag*", "travel bag*"],
     "not": ["sleeping bag*", "duffel coat*", "duffle coat*"],
     "answers": ["Popular weekender and duffel bags are the Patagonia Black Hole Duffel, Herschel Novel, Beis "
                 "Weekender, Calpak and Dagne Dover's Landon carryall, plus leather styles from Cuyana and Filson. "
                 "Look for a shoe compartment, a trolley sleeve and about 35 to 45 liters for a weekend away."]},
    {"id": "beauty.lip_products",
     "any": ["lipstick*", "lip gloss*", "lip balm*", "lip liner*", "lip oil*", "lip tint*", "lip stain*"],
     "answers": ["Popular lip products are Fenty Beauty's Gloss Bomb, Charlotte Tilbury's Pillow Talk lipstick, MAC's "
                 "Ruby Woo red, Maybelline SuperStay Matte Ink, NYX Butter Gloss, Laneige's Lip Sleeping Mask and "
                 "Glossier Balm Dotcom, with Dior's Lip Glow Oil a favorite tint. A rosy nude or sheer berry suits "
                 "almost everyone."]},
    {"id": "beauty.nail_polish",
     "any": ["nail polish*", "nail varnish*", "gel polish*", "press on nails", "press ons"],
     "not": ["remove*", "remover*", "take off", "stain*", "spill*", "carpet", "couch"],
     "answers": ["Popular nail polishes are OPI, Essie, Sally Hansen Miracle Gel, Zoya, Olive & June and Orly, with "
                 "OPI's Big Apple Red and Essie's Ballet Slippers as classic shades. For longer wear, use a base and "
                 "top coat, or a gel-like formula that sets without a lamp."]},
    {"id": "beauty.makeup_brands",
     "any": ["makeup", "make up", "cosmetics", "makeup brand*", "beauty brand*", "cosmetics brand*"],
     "not": ["make up for", "make up my mind", "make up with", "make up a", "make up an", "make up the",
             "makeup exam*", "makeup test*", "makeup class*", "artist*", "remove*", "remover*", "stain*"],
     "answers": ["Popular makeup brands are Fenty Beauty, Rare Beauty, Charlotte Tilbury, MAC, NARS and Dior at the "
                 "higher end, Maybelline, L'Oreal, e.l.f., NYX and Milani at drugstore prices, and Glossier and Ilia "
                 "for a natural look."]},
    {"id": "fashion.kids_brands",
     "any": ["kids clothes", "kids clothing", "kids' clothes", "children's clothes", "childrens clothes",
             "children's clothing", "clothes for kids", "clothes for my kids", "clothes for children",
             "toddler clothes", "baby clothes", "brands for kids", "kids brands", "kids' brands", "clothing for kids",
             "clothes for my toddler", "outfit for my toddler", "outfits for my toddler", "toddler outfit*"],
     "also": [["brand", "brands", "store", "stores", "popular", "recommend*", "suggest*", "where", "good", "best",
               "favorite*"]],
     "answers": ["Popular kids' clothing brands are Carter's and OshKosh for babies and toddlers, Old Navy, Gap Kids, "
                 "H&M and Primark for affordable everyday clothes, Target's Cat & Jack, which comes with a one-year "
                 "guarantee, Hanna Andersson for long-lasting pajamas and basics, and Zara Kids, Mini Boden and "
                 "Janie and Jack for dressier pieces."]},
    {"id": "fashion.teen_clothes",
     "any": ["teens", "teen", "teenager*", "teenage", "tweens", "tween", "high schoolers", "my teenage",
             "teen girls", "teen boys"],
     "also": [["clothes", "clothing", "wear", "wearing", "outfit*", "fashion", "brands", "style", "styles",
               "popular"]],
     "not": ["acne", "skin", "skincare", "makeup", "phone*", "app*", "game*", "book*", "movie*", "show*", "music",
             "song*", "sport*", "job*", "allowance", "curfew", "party", "parties", "driving", "car", "school supplies",
             "dress code", "uniform*", "interview*", "costume*", "gift*"],
     "answers": ["Popular with teens lately are baggy and wide-leg jeans, oversized hoodies and graphic tees, cargo "
                 "pants and matching sweatsuits, with Nike Dunks, Air Force 1s, New Balance and Adidas Sambas on "
                 "their feet; favorite brands include Brandy Melville, Aritzia, Urban Outfitters, Abercrombie, "
                 "Hollister, Garage, Lululemon and Nike."]},
    {"id": "fashion.flower_girl",
     "any": ["flower girl dress*", "flower girl outfit*", "flower girl", "flower girls"],
     "answers": ["Popular flower girl dresses are white or ivory tulle dresses, often with a satin sash in the wedding "
                 "colors, lace-topped dresses, simple chiffon dresses in a pastel that matches the bridesmaids, and "
                 "boho floral styles for outdoor weddings, worn with a flower crown and comfortable flats. Pick a "
                 "soft, scratch-free fabric so she's happy all day."]},
]
