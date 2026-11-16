"""Fashion: clothes, shoes, bags, colors, brands and styles."""

LISTS = [
    {"id": "fashion.handbags",
     "any": ["handbag*", "purse*", "tote*", "clutch*", "crossbody*", "shoulder bag*", "designer bag*"],
     "answers": ["Popular handbag styles are the tote (roomy, great for work), crossbody (hands-free and "
                 "secure), shoulder bag, satchel, clutch for evenings, hobo bag, bucket bag and mini backpack. "
                 "A neutral crossbody or tote in black, tan or cream goes with almost everything."]},
    {"id": "fashion.jeans",
     "any": ["jean", "jeans", "denim"],
     "answers": ["Popular jean styles are straight-leg, skinny, slim, bootcut, wide-leg, flared, mom jeans, "
                 "boyfriend jeans and relaxed or baggy fits. Straight-leg and wide-leg are the most versatile, "
                 "and a dark wash looks smartest for going out or the office."]},
    {"id": "fashion.loafers",
     "any": ["loafer*", "moccasin*"],
     "answers": ["Popular loafer styles are penny loafers (the classic strap with a slot), tassel loafers, "
                 "horsebit loafers (with a metal bar, made famous by Gucci), chunky lug-sole loafers and soft "
                 "driving moccasins. Brown or black leather penny loafers are the most versatile."]},
    {"id": "fashion.shoes",
     "any": ["shoe", "shoes", "footwear", "shoe style*", "types of shoe*"],
     "not": ["athletic", "running", "gym", "sport*", "dress shoe*", "formal", "hiking", "basketball",
             "tennis shoe*", "work shoe*", "horse*", "brand*"],
     "answers": ["Popular shoe styles include white sneakers, loafers, ankle boots, Chelsea boots, ballet "
                 "flats, sandals, mules and classic pumps. A pair of white leather sneakers and some ankle "
                 "boots cover most casual outfits."]},
    {"id": "fashion.athletic_shoes",
     "any": ["athletic shoe*", "running shoe*", "sneaker*", "trainers", "tennis shoe*", "sports shoe*",
             "gym shoe*", "workout shoe*", "athletic footwear", "shoe brand*", "running sneaker*"],
     "answers": ["Popular athletic shoe brands are Nike, Adidas, New Balance, Asics, Brooks, Hoka and "
                 "Saucony. For running, Brooks, Asics and Hoka are known for comfort and support, while Nike "
                 "and Adidas lead for everyday sneakers. A running store can check your gait and fit."],
     "pick": "The best pair is the one that fits your foot: try a few on at a running store, ideally late in the day."},
    {"id": "fashion.dress_shoes",
     "any": ["dress shoe*", "formal shoe*", "oxford*", "brogue*"],
     "answers": ["Classic dress shoes are Oxfords (the most formal, with closed lacing), Derbys, brogues, monk "
                 "straps and leather loafers. A pair of black or dark brown leather Oxfords works for "
                 "weddings, interviews and the office."]},
    {"id": "fashion.boots",
     "any": ["boot", "boots", "bootie*"],
     "not": ["car boot*", "boot camp*", "computer", "hiking"],
     "answers": ["Popular boot styles are Chelsea boots, ankle boots, combat boots, knee-high boots, "
                 "lace-up work boots like Timberlands, cowboy boots and shearling boots like Uggs. Chelsea and "
                 "ankle boots are the easiest to wear with jeans or dresses."]},
    {"id": "fashion.seasonal_colors_fall",
     "any": ["color*", "colour*", "shade*", "palette*"],
     "also": [["fall", "autumn"]],
     "not": ["leaves", "leaf", "tree*"],
     "answers": ["Classic fall colors are burgundy and deep wine, rust and burnt orange, olive and forest "
                 "green, mustard yellow, camel and chocolate brown, with navy and charcoal as neutrals. A camel "
                 "coat or a burgundy sweater is an easy way to wear them."]},
    {"id": "fashion.seasonal_colors_spring",
     "any": ["color*", "colour*", "shade*", "palette*"],
     "also": [["spring", "summer"]],
     "answers": ["Spring and summer favorites are soft pastels like lavender, mint and baby blue, crisp white, "
                 "butter yellow, coral, sage green and bright cobalt. Pair one bright shade with white or "
                 "beige for an easy fresh look."]},
    {"id": "fashion.seasonal_colors_winter",
     "any": ["color*", "colour*", "shade*", "palette*"],
     "also": [["winter", "holiday season", "christmas"]],
     "answers": ["Winter wardrobes lean on black, charcoal, navy and camel, with jewel tones like emerald, "
                 "sapphire and deep burgundy, and icy white or cream for contrast. A jewel-tone sweater or "
                 "scarf brightens a dark coat."]},
    {"id": "fashion.scarves",
     "any": ["scarf", "scarves", "shawl*", "pashmina*"],
     "answers": ["The most popular scarf colors are camel, cream, gray, black, burgundy and classic plaid, which go "
                 "with almost any coat, plus a bright red or mustard for a pop of color. Chunky knit and blanket "
                 "scarves are the cozy winter picks, while silk squares and light cotton wraps suit spring."]},
    {"id": "fashion.trends",
     "any": ["fashion trend*", "style trend*", "clothing trend*", "clothes trend*", "outfit trend*", "in style",
             "in fashion", "fashionable", "runway*", "fashion look*",
             "what people are wearing", "stylish"],
     "not": ["music", "tech*", "food", "diet*", "fitness", "workout*", "hair*", "nail*", "makeup", "decor*",
             "interior*", "home", "stock*", "market*", "social media", "video*", "song*"],
     "answers": ["Styles that keep coming back are wide-leg trousers, oversized blazers, straight-leg jeans, "
                 "white sneakers, trench coats, slip skirts and quiet-luxury basics in neutral tones, with pops "
                 "of color like burgundy or cobalt. Adding one trendy piece to classic basics is the easiest "
                 "way to look current."],
     "now": "For each season's runway looks, Vogue Runway and the 'new in' pages of big stores show what's current."},
    {"id": "fashion.summer_trends",
     "any": ["trend*", "in style", "in fashion", "fashionable", "popular look*", "styles", "looks", "outfit*",
             "what to wear", "what people are wearing"],
     "also": [["summer", "spring", "warm weather", "hot weather", "beach"]],
     "not": ["hair*", "nail*", "makeup", "decor*", "home", "food", "drink*", "color*", "colour*"],
     "answers": ["Summer looks that come back every year are breezy linen shirts and trousers, flowy midi dresses "
                 "and skirts, crochet and knit tops, white and soft pastel colors, relaxed shorts, strappy sandals "
                 "or espadrilles, and straw bags and hats. A linen set or a simple slip dress is an easy way to "
                 "look current."]},
    {"id": "fashion.fall_trends",
     "any": ["trend*", "in style", "in fashion", "fashionable", "popular look*", "styles", "looks", "outfit*",
             "what to wear", "what people are wearing"],
     "also": [["fall", "autumn", "winter", "cold weather"]],
     "not": ["hair*", "nail*", "makeup", "decor*", "home", "food", "drink*", "color*", "colour*"],
     "answers": ["Fall and winter looks that come back every year are long wool coats, chunky knit sweaters, "
                 "leather or suede jackets, knee-high and Chelsea boots, turtlenecks, plaid and houndstooth, and "
                 "rich colors like burgundy, olive, camel and chocolate brown. Layering a sweater over a collared "
                 "shirt is an easy classic."]},
    {"id": "fashion.loungewear",
     "any": ["loungewear", "lounge wear", "comfortable clothes", "comfy clothes", "clothes to wear at home",
             "clothes for home", "pajama*", "sweatpants", "joggers", "lounge set*", "comfortable outfit*"],
     "not": ["exercis*", "workout*", "work out", "working out", "gym", "running", "yoga", "hik*", "sport*"],
     "answers": ["Popular loungewear includes joggers or sweatpants, hoodies and sweatshirts, soft cotton "
                 "T-shirts, leggings, matching knit lounge sets, pajama sets and cozy cardigans. Look for soft, "
                 "breathable fabrics like cotton, modal or fleece."]},
    {"id": "fashion.sweatshirts",
     "any": ["sweatshirt*", "hoodie*", "crewneck*", "jumper*", "sweater*", "pullover*", "cardigan*"],
     "answers": ["Popular styles are classic crewneck sweatshirts, pullover and zip-up hoodies, oversized or "
                 "boxy fits, quarter-zips, chunky cable-knit sweaters and cardigans. Champion, Carhartt, Nike "
                 "and Uniqlo make great everyday basics in gray, navy, black and cream."]},
    {"id": "fashion.celebrity_lines",
     "any": ["celebrity fashion*", "celebrity brand*", "celebrity clothing*", "celebrity line*", "fashion line*",
             "celebrity label*", "clothing line*"],
     "answers": ["Well-known celebrity fashion lines include Skims (Kim Kardashian's shapewear and "
                 "loungewear), Savage X Fenty (Rihanna's lingerie), The Row (Mary-Kate and Ashley Olsen's "
                 "luxury label), Victoria Beckham's label, and earlier hits like Yeezy and Beyonce's Ivy Park. "
                 "The Row and Victoria Beckham are respected high-fashion houses in their own right."]},
    {"id": "fashion.accessories",
     "any": ["accessor*"],
     "not": ["phone*", "computer*", "laptop*", "car", "camera*", "kitchen*", "gaming"],
     "answers": ["Popular accessories include a classic watch, layered necklaces, statement earrings, a leather "
                 "belt, sunglasses, a silk scarf, hats like baseball caps or wide-brim fedoras, and a "
                 "structured handbag. One statement piece, like bold earrings or a bright bag, can lift a "
                 "simple outfit."]},
    {"id": "fashion.dresses",
     "any": ["dress", "dresses", "dress style*"],
     "not": ["dress shoe*", "dress code*", "how to dress", "wedding dress*", "dress up"],
     "answers": ["Popular dress styles include the wrap dress, A-line, shift, slip dress, maxi, midi, sheath, "
                 "fit-and-flare and the little black dress. A wrap or A-line dress flatters most body shapes "
                 "and works for both day and evening."]},
    {"id": "fashion.wedding_dresses",
     "any": ["wedding dress*", "bridal gown*", "wedding gown*", "bridal dress*"],
     "answers": ["Popular wedding dress silhouettes are the A-line (flattering on almost everyone), ball gown, "
                 "mermaid, trumpet, sheath, tea-length and boho styles with lace. Strapless, V-neck and "
                 "off-the-shoulder necklines are the most requested."]},
    {"id": "fashion.jackets",
     "any": ["jacket*", "coat", "coats", "outerwear", "blazer*", "parka*"],
     "not": ["life jacket*", "paint", "coat of paint", "sugar coat*"],
     "answers": ["Popular jackets and coats include the denim jacket, leather jacket, trench coat, puffer, "
                 "wool overcoat, bomber, blazer and parka. A trench or wool coat dresses up an outfit, while "
                 "a denim or leather jacket goes with almost anything casual."]},
    {"id": "fashion.hats",
     "any": ["hat", "hats", "cap", "caps", "beanie*"],
     "not": ["hard hat*", "ice cap*", "bottle cap*", "salary cap*", "knee cap*"],
     "answers": ["Popular hat styles are baseball caps, beanies, bucket hats, fedoras, wide-brim sun hats, "
                 "berets, Panama hats and cowboy hats. A neutral beanie for winter and a wide-brim or bucket "
                 "hat for summer cover most needs."]},
    {"id": "fashion.watches",
     "any": ["watch brand*", "watches", "wristwatch*", "watch for men", "watch for women"],
     "not": ["movie*", "show*", "tv", "film*"],
     "answers": ["Popular watch brands range from Casio, Timex and Seiko (affordable and reliable) to Tissot "
                 "and Citizen (mid-range) and Rolex, Omega, TAG Heuer and Cartier for luxury. For smartwatches, "
                 "the Apple Watch, Samsung Galaxy Watch and Garmin lead the pack."]},
    {"id": "fashion.sunglasses",
     "any": ["sunglass*", "shades", "eyewear"],
     "answers": ["Popular sunglasses styles are aviators, wayfarers, round frames, cat-eye, oversized and "
                 "sporty wraparounds. Ray-Ban, Oakley, Persol and Warby Parker are well-known brands; whatever "
                 "you pick, look for 100% UV protection (UV400)."]},
    {"id": "fashion.jewelry",
     "any": ["jewelry", "jewellery", "jewel*", "necklace*", "earring*", "bracelet*"],
     "not": ["tone*", "heist"],
     "answers": ["Popular jewelry pieces are dainty gold necklaces for layering, small hoop and stud earrings, "
                 "tennis bracelets, signet and stacking rings, pearl earrings and charm bracelets. Gold-tone "
                 "pieces are very popular, and simple studs plus one necklace work every day."]},
    {"id": "fashion.fabrics",
     "any": ["fabric*", "textile*", "material*"],
     "also": [["cloth*", "fashion", "wear", "outfit*", "dress*", "shirt*", "sew*", "garment*", "fabric*",
               "textile*"]],
     "not": ["furniture", "outdoor", "toy*", "build*", "construct*", "roof*", "house", "home"],
     "answers": ["Common clothing fabrics are cotton (soft and breathable), linen (cool for summer), wool "
                 "(warm), silk (smooth and elegant), denim, polyester (durable and wrinkle-resistant), rayon "
                 "or viscose, and spandex for stretch. Choose cotton or linen for hot weather and wool or "
                 "fleece for winter."]},
    {"id": "fashion.brands",
     "any": ["fashion brand*", "clothing brand*", "clothes brand*", "designer brand*", "brands of clothes",
             "brands of clothing", "fashion label*", "clothing store*", "clothes store*", "fashion house*",
             "luxury brand*", "places to buy clothes", "stores to buy clothes"],
     "answers": ["Brands worth checking out are Uniqlo and Everlane for quality basics, Zara and H&M for affordable "
                 "trends, Reformation and Ganni for fresh, playful pieces, COS, Aritzia and & Other Stories for "
                 "modern minimalist style, Levi's and Madewell for denim, and Patagonia for outdoor-inspired wear."]},
    {"id": "fashion.styles",
     "any": ["fashion style*", "clothing style*", "styles of fashion", "style of fashion", "aesthetic*",
             "personal style*", "types of style*", "fashion aesthetic*", "styles of clothing"],
     "answers": ["Popular fashion styles include classic (tailored, timeless basics), casual, streetwear, "
                 "bohemian (flowy fabrics and earthy prints), minimalist, preppy, athleisure, vintage and "
                 "grunge. Most people mix two, like minimalist basics with a few streetwear pieces."]},
    {"id": "fashion.swimwear",
     "any": ["swimsuit*", "swimwear", "bathing suit*", "bikini*", "swim trunk*"],
     "answers": ["Popular swimwear styles include one-pieces (often with cut-outs or a scoop back), bikinis "
                 "like the triangle, bandeau and high-waisted styles, tankinis, rash guards for sun "
                 "protection, and board shorts or swim trunks. High-waisted bottoms and one-pieces are "
                 "flattering and comfortable."]},
    {"id": "fashion.wardrobe_basics",
     "any": ["wardrobe essential*", "wardrobe staple*", "wardrobe basic*", "capsule wardrobe*",
             "closet staple*", "closet essential*", "basic pieces", "essential pieces", "basics"],
     "also": [["wardrobe", "closet", "clothes", "clothing", "outfit*", "fashion", "wear"]],
     "answers": ["Wardrobe staples worth owning are a white button-down shirt, plain T-shirts, well-fitting "
                 "dark jeans, tailored trousers, a navy or black blazer, a knit sweater, a little black "
                 "dress, a trench coat, white sneakers and ankle boots. Neutral colors make everything mix "
                 "and match."]},
    {"id": "fashion.designers",
     "any": ["fashion designer*", "designer", "designers", "clothing designer*"],
     "not": ["interior*", "graphic*", "web*", "game*", "landscape*", "kitchen*", "brand*", "bag*", "handbag*"],
     "answers": ["Famous fashion designers include Coco Chanel, Christian Dior, Yves Saint Laurent, Giorgio "
                 "Armani, Ralph Lauren, Calvin Klein, Vera Wang, Donatella Versace and Alexander McQueen. "
                 "Chanel's little black dress and Dior's 'New Look' changed how women dressed in the 20th "
                 "century."]},
    {"id": "fashion.hairstyles",
     "any": ["hairstyle*", "haircut*", "hair style*", "hair cut*", "hairdo*", "hair idea*"],
     "answers": ["Popular hairstyles include the bob and the longer lob, layered cuts with curtain bangs, the "
                 "pixie cut, beach waves, sleek ponytails and braids, and for men the fade, crew cut, textured "
                 "crop and buzz cut. A stylist can suggest the version that suits your face shape and hair "
                 "texture."]},
    {"id": "fashion.tattoos",
     "any": ["tattoo*"],
     "answers": ["Popular tattoo designs are fine-line flowers and botanicals, small symbols like hearts, stars "
                 "and moons, script with a name or date, animals, mandalas and geometric patterns, butterflies, "
                 "and traditional designs like roses, anchors and swallows. Start small, in a spot that's easy to "
                 "cover if you're unsure."]},
    {"id": "fashion.sustainable_brands",
     "any": ["brand*", "company", "companies", "label*", "stores", "fashion", "clothing", "clothes"],
     "also": [["sustainable", "ethical", "eco friendly", "eco", "slow fashion", "organic", "fair trade",
               "environmentally friendly"]],
     "answers": ["Popular sustainable fashion brands are Patagonia (repairs and resells its gear), Everlane, "
                 "Reformation, Eileen Fisher, Pact (organic cotton basics), Veja sneakers, People Tree and "
                 "Thought. Buying secondhand on Vinted, ThredUp or Depop is the most sustainable option of all."]},
    {"id": "fashion.work_outfits",
     "any": ["outfit*", "clothes", "pieces", "essentials", "staples", "wardrobe"],
     "also": [["work", "office", "business casual", "professional", "workplace", "job interview*"]],
     "not": ["workout*", "work out", "working out"],
     "answers": ["Business casual staples are tailored trousers or chinos, button-down shirts and blouses, a "
                 "blazer, knit sweaters and cardigans, a simple sheath or wrap dress, dark jeans for casual Fridays, "
                 "and loafers, flats or low heels. Neutral colors like navy, gray, black and camel mix easily."]},
    {"id": "fashion.mens_staples",
     "any": ["wardrobe essential*", "essentials", "staples", "basics", "pieces", "clothes", "clothing"],
     "also": [["men", "man", "mens", "guy*", "male", "boyfriend", "husband"]],
     "not": ["gift*", "present*", "shoe*"],
     "answers": ["Men's wardrobe staples are well-fitting dark jeans, chinos, white and navy T-shirts, an oxford "
                 "button-down shirt, a merino or cotton sweater, a navy blazer, a casual jacket like a bomber or "
                 "denim jacket, white leather sneakers, brown boots or loafers, and a simple watch."]},
    {"id": "fashion.womens_shoes",
     "any": ["shoe*", "footwear", "heels", "flats"],
     "also": [["women", "woman", "womens", "ladies", "her", "my wife", "my girlfriend"]],
     "not": ["athletic", "running", "gym", "sport*", "gift*"],
     "answers": ["Popular women's shoe styles are white sneakers, ballet flats, block heels, ankle boots, loafers, "
                 "mules, strappy sandals, knee-high boots and classic pumps. Block heels and loafers are the "
                 "comfiest dressy options."]},
]
