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
]
