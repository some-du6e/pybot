"""Fashion as knowledge: fashion weeks and capitals, the Met Gala, the history of jeans, what
people wore in each decade, where classic pieces come from (little black dress, tie, bikini,
T-shirt, sneakers, high heels, zipper), what fast fashion is and national styles (Korean,
Japanese, French, Italian, Scandinavian).

Lists of famous designers, brands and magazines are examples rows (lists/fashion.py); short
definitions (haute couture, streetwear) are glossary terms.
"""

STYLE_WORDS = ["fashion", "fashions", "clothes", "clothing", "wear", "wore", "worn", "wearing", "dressed",
               "dress", "style", "styles", "outfit*", "look", "looks", "trend*"]

_DECADES = [
    (["1920*", "20s", "roaring twenties", "flapper*", "twenties"],
     "The 1920s brought flapper style: loose, drop-waist dresses with knee-length hems, beading and fringe, cloche "
     "hats, bobbed hair, T-strap heels and long pearls. Men wore three-piece suits, wide 'Oxford bags' trousers and "
     "fedoras or boaters, and Coco Chanel made relaxed jersey and the little black dress chic."),
    (["1930*", "30s", "thirties"],
     "1930s fashion grew longer and more elegant after the 1929 crash: bias-cut, floor-length evening gowns inspired "
     "by Hollywood, mid-calf day dresses with defined waists and puffed sleeves, and broad-shouldered men's suits "
     "with wide trousers and fedoras."),
    (["1940*", "40s", "forties"],
     "Wartime rationing shaped the 1940s: knee-length skirts, boxy padded shoulders, simple utility suits, turbans and "
     "headscarves, and seams drawn on bare legs when nylons were scarce. In 1947 Dior's New Look brought back full "
     "skirts and cinched waists."),
    (["1950*", "50s", "fifties"],
     "The 1950s were about fitted waists and full skirts: Dior's New Look, circle and poodle skirts, twinsets, pencil "
     "skirts, saddle shoes and cat-eye glasses. Young men took up jeans, white T-shirts and leather jackets in the "
     "greaser style of James Dean and Marlon Brando."),
    (["1960*", "60s", "sixties"],
     "The 1960s swung from Jackie Kennedy's pillbox hats and shift dresses to London's mod scene: Mary Quant's "
     "miniskirts, bold geometric prints, go-go boots and Twiggy's look. By the end of the decade hippie style took "
     "over, with bell-bottoms, tie-dye, fringe and flower crowns."),
    (["1970*", "70s", "seventies", "disco era"],
     "1970s fashion meant flared bell-bottoms, platform shoes, wide collars and polyester leisure suits, with disco "
     "glitter, jumpsuits and halter necks at night. Boho peasant blouses, maxi dresses, suede fringe and earthy colors "
     "were huge, and punk's ripped clothes and safety pins arrived late in the decade."),
    (["1980*", "80s", "eighties"],
     "The 1980s were bold: power suits with big shoulder pads, neon colors, leg warmers and leotards from the aerobics "
     "craze, acid-wash denim, oversized blazers, big hair and chunky jewelry, plus preppy polos and hip-hop "
     "tracksuits and sneakers."),
    (["1990*", "90s", "nineties"],
     "1990s fashion mixed grunge (flannel shirts, ripped jeans, Doc Martens), minimalism (slip dresses and neutral "
     "basics), hip-hop style (baggy jeans, oversized jerseys and Timberlands) and preppy plaid skirts. Chokers, crop "
     "tops, overalls and platform sneakers were everywhere."),
    (["2000s", "y2k", "early 2000s", "noughties"],
     "Y2K fashion in the 2000s meant low-rise flared jeans, velour tracksuits, crop tops and baby tees, mini skirts, "
     "cargo pants, butterfly clips, trucker hats and tinted sunglasses, with logo-heavy designer bags and Ugg boots."),
    (["victorian", "victorian era", "1800s", "19th century"],
     "Victorian fashion (1837 to 1901) featured corsets, full skirts over crinolines and later bustles, high necklines "
     "and long sleeves for day, and top hats, frock coats and waistcoats for men. Mourning black became common after "
     "Queen Victoria lost Prince Albert in 1861."),
]


def _decade(turn, ctx):
    for words, text in _DECADES:
        for w in words:
            if w.endswith("*"):
                stem = w[:-1]
                if any(x.startswith(stem) for x in turn.words):
                    return text
            elif (" " + w + " ") in turn.padded:
                return text
    return _DECADES[7][1]


_STYLES = [
    (["korean", "k fashion", "seoul"],
     "Korean street fashion mixes clean, oversized layers with soft neutrals and pastels: boxy blazers and coats, "
     "wide-leg trousers, cardigans, pleated skirts, chunky sneakers or loafers and minimal accessories, often in "
     "gender-neutral cuts. K-pop stars and brands like Ader Error and Gentle Monster drive the trends."),
    (["japanese", "harajuku", "tokyo"],
     "Japanese fashion ranges from Harajuku subcultures like Lolita, decora and gyaru to the minimalism of Uniqlo and "
     "Muji and avant-garde designers like Rei Kawakubo (Comme des Garcons), Yohji Yamamoto and Issey Miyake. Workwear, "
     "quality denim and careful layering are big too."),
    (["french", "parisian", "paris"],
     "French style is about effortless basics: a Breton striped top, dark straight jeans, a trench coat, a navy or "
     "black blazer, ballet flats or loafers, a silk scarf and red lipstick with minimal makeup. Fewer, better pieces "
     "in neutral colors that fit well are the heart of it."),
    (["italian", "milan"],
     "Italian style is polished and tailored: slim suits in navy and gray, crisp shirts, soft knits, quality leather "
     "loafers and bags and good sunglasses, with a sharp eye for fit, fabric and accessories. Houses like Gucci, "
     "Prada, Armani, Versace and Valentino set the tone from Milan."),
    (["scandinavian", "scandi", "swedish", "danish", "copenhagen", "nordic"],
     "Scandinavian style is minimalist and practical: clean lines, neutral and muted colors, quality basics, oversized "
     "knits and coats, wide trousers, white sneakers and smart outerwear for the cold. COS, Acne Studios, Ganni and "
     "Arket are good examples."),
]


def _national(turn, ctx):
    for words, text in _STYLES:
        for w in words:
            if (" " + w + " ") in turn.padded:
                return text
    return _STYLES[2][1]


NOT_FOOD = ["food", "foods", "cuisine", "cook*", "recipe*", "dish", "dishes", "restaurant*", "eat", "eating",
            "decor", "interior*", "home", "house", "architecture", "garden*", "car", "cars", "language", "music",
            "movie*", "film*", "art", "painting", "furniture", "wine", "bread", "toast", "press", "fries", "omelet*",
            "pizza", "pasta", "sauce*", "salad*", "italian dressing", "french dressing", "braid*", "manicure*",
            "nail*", "door*", "window*", "kiss*", "bulldog*", "drain*", "horn", "revolution", "renaissance"]

ENTRIES = [
    {"id": "fashion.culture.fashion_week",
     "any": ["fashion week*", "fashion show*", "runway show*", "runway season"],
     "not": ["what to wear", "outfit*", "near me", "tickets", "how much"],
     "answers": ["The big four fashion weeks are New York, London, Milan and Paris, held twice a year: in February and "
                 "March for fall and winter collections, and in September and October for spring and summer. Paris is "
                 "the most prestigious, and while most shows are invite-only, many are livestreamed and posted on "
                 "Vogue Runway."]},

    {"id": "fashion.culture.capitals",
     "any": ["fashion capital*", "capital of fashion", "fashion cities", "fashion city", "fashion center*",
             "fashion centre*"],
     "answers": ["The big four fashion capitals are Paris, Milan, New York and London, which host the main fashion "
                 "weeks, with Tokyo, Seoul and Copenhagen rising for street style. Paris is the home of haute couture "
                 "and houses like Chanel and Dior, and Milan of Prada, Armani and Versace."]},

    {"id": "fashion.culture.met_gala",
     "any": ["met gala", "met ball", "costume institute gala"],
     "not": ["what to wear", "wear to", "tickets"],
     "answers": ["The Met Gala is a fundraising gala for the Costume Institute of the Metropolitan Museum of Art in New "
                 "York, held on the first Monday in May, where celebrities dress to the theme of that year's exhibition. "
                 "Vogue's Anna Wintour has chaired it since 1995, and it's often called fashion's biggest night."]},

    {"id": "fashion.culture.jeans_history",
     "any": ["invented jeans", "invent jeans", "invented blue jeans", "invented denim", "history of jeans",
             "history of denim", "history of blue jeans", "first jeans", "jeans invented", "jeans were invented",
             "levi strauss", "origin of jeans", "origins of jeans", "jeans come from", "jeans originate*",
             "jeans first made", "where did jeans", "when were jeans", "who made the first jeans", "first pair of jeans"],
     "answers": ["Jeans were patented in 1873 by Levi Strauss and tailor Jacob Davis, who added copper rivets to "
                 "strengthen denim work trousers for miners and laborers in the American West. Stars like James Dean "
                 "and Marlon Brando made them a symbol of youth in the 1950s, and by the 1970s they were everyday "
                 "fashion worldwide."]},

    {"id": "fashion.culture.decades",
     "any": ["1920*", "1930*", "1940*", "1950*", "1960*", "1970*", "1980*", "1990*", "2000s", "20s", "30s", "40s",
             "50s", "60s", "70s", "80s", "90s", "y2k", "roaring twenties", "flapper*", "twenties", "fifties",
             "sixties", "seventies", "eighties", "nineties", "victorian", "1800s", "19th century", "disco era"],
     "also": [STYLE_WORDS],
     "not": ["music", "song*", "band*", "movie*", "film*", "car", "cars", "house*", "decor*", "furniture", "in my",
             "in her", "in his", "in their", "years old", "age", "aged", "temperature*", "degrees", "budget",
             "mph", "percent", "hair", "makeup", "dance*", "playlist*", "architecture"],
     "answers": [_decade]},

    {"id": "fashion.culture.little_black_dress",
     "any": ["little black dress", "the lbd"],
     "also": [["invent*", "history", "origin*", "who made", "who created", "created", "came from", "come from",
               "start*", "first", "popular*", "famous"]],
     "answers": ["Coco Chanel popularized the little black dress in 1926, when Vogue published her simple black design "
                 "and called it a dress for every woman. Audrey Hepburn's Givenchy dress in Breakfast at Tiffany's "
                 "(1961) made it iconic, and it's been a wardrobe staple ever since."]},

    {"id": "fashion.culture.tie_history",
     "any": ["necktie*", "ties", "tie", "cravat*"],
     "also": [["invent*", "history", "origin*", "who made the first", "who created", "came from", "come from",
               "why do men wear", "why do people wear", "first ties", "first tie"]],
     "not": ["bow tie pasta", "tie dye", "zip tie*", "game", "score", "family ties", "ties to"],
     "answers": ["Modern ties grew out of the cravat, a knotted neckcloth Croatian soldiers wore in the 1600s that the "
                 "French court adopted; the word cravat comes from 'Croat'. The long necktie we know took shape in the "
                 "1920s, when New York tailor Jesse Langsdorf cut ties on the bias so they kept their shape."]},

    {"id": "fashion.culture.origins",
     "any": ["bikini*", "t shirt*", "tshirt*", "sneakers", "trainers", "high heels", "heels", "zipper*",
             "hoodie*", "miniskirt*", "mini skirt*", "sunglasses"],
     "also": [["invent*", "history of", "origin*", "who made the first", "who created", "came from", "come from",
               "first made", "first worn", "first wore", "where did", "when were", "when was", "when did"]],
     "not": ["levi*", "denim", "clean*", "wash*", "buy*", "brand*"],
     "answers": [lambda turn, ctx: next((text for words, text in (
         (["bikini"], "French engineer Louis Reard introduced the bikini in Paris in 1946, naming it after Bikini "
                      "Atoll, where atomic bombs had just been tested, because he expected it to cause a sensation. It "
                      "only became mainstream in the 1960s."),
         (["t shirt", "t shirts", "tshirt", "tshirts"],
          "The T-shirt began as an undershirt: the U.S. Navy issued crew-neck cotton ones around 1913, and they became "
          "everyday wear after World War II, helped by Marlon Brando and James Dean in the 1950s."),
         (["sneakers", "trainers"],
          "Rubber-soled canvas plimsolls appeared in the 1800s, and Keds (1916) and Converse All Stars (1917) made "
          "sneakers popular in the U.S.; the name came from how quietly you could sneak around in them. Nike, Adidas "
          "and Air Jordans (1985) later turned them into fashion."),
         (["high heels", "heels"],
          "Heels began with Persian horse riders around the 10th century, who used them to keep their feet in the "
          "stirrups. European aristocrats, including men like Louis XIV, wore them as a status symbol in the 1600s, and "
          "they became mainly women's shoes in the 1700s."),
         (["zipper", "zippers"],
          "Whitcomb Judson patented an early version in 1893 and Gideon Sundback perfected the modern zipper in 1913; "
          "B.F. Goodrich named it the zipper in 1923, and it replaced buttons on trousers in the 1930s."),
         (["hoodie", "hoodies"],
          "Champion made the first hooded sweatshirts in the 1930s for workers in freezing New York warehouses and for "
          "athletes; hip-hop, skate culture and the Rocky films made the hoodie everyday streetwear from the 1970s on."),
         (["miniskirt", "miniskirts", "mini skirt", "mini skirts"],
          "British designer Mary Quant made the miniskirt famous in 1960s London, naming it after her favorite car, the "
          "Mini, while André Courrèges showed short skirts in Paris at the same time."),
         (["sunglasses"],
          "People in China wore smoky quartz lenses centuries ago, but modern sunglasses took off in the 1920s and "
          "1930s: Sam Foster sold cheap pairs on Atlantic City beaches, and Ray-Ban made aviators for U.S. pilots "
          "in 1937."),
     ) if any((" " + w + " ") in turn.padded for w in words)), "")]},

    {"id": "fashion.culture.fast_fashion",
     "any": ["fast fashion"],
     "also": [["what is", "why", "bad", "problem*", "harm*", "impact*", "environment*", "mean", "means",
               "information", "learn", "tell me", "about", "wrong", "effects"]],
     "not": ["avoid", "alternative*", "tips", "how can i", "how do i", "stop buying", "brands", "instead", "quit"],
     "weight": 0.2,
     "answers": ["Fast fashion is cheap, trend-driven clothing made and sold very quickly by brands like Shein, Zara and "
                 "H&M. It's criticized because the fashion industry produces roughly 8 to 10% of global carbon "
                 "emissions and huge amounts of textile waste, uses lots of water and synthetic fibers, and often relies "
                 "on low-paid garment workers. Buying less, better and second-hand helps."]},

    {"id": "fashion.culture.national_style",
     "any": ["korean fashion", "korean style", "korean street style", "k fashion", "japanese fashion",
             "japanese street style", "japanese style clothing", "harajuku", "tokyo street style", "french style",
             "french fashion", "parisian style", "french girl style", "dress like a french", "dress like the french",
             "italian fashion", "italian style", "dress like an italian", "scandinavian style", "scandi style",
             "scandinavian fashion", "swedish style", "danish style", "copenhagen style", "nordic style"],
     "not": NOT_FOOD,
     "answers": [_national]},

    # "Who are some famous X?" is not a list ask for the examples module, so these answer it here.
    {"id": "fashion.culture.designers",
     "any": ["fashion designer*", "designers", "couturier*"],
     "also": [["influential", "famous", "best known", "greatest", "iconic", "legendary", "important", "top",
               "notable", "well known", "who are", "who is", "who was", "who were"]],
     "not": ["interior*", "graphic*", "web*", "game*", "landscape*", "kitchen*", "ux", "ui", "bag*", "handbag*",
             "become", "career", "salary", "school*", "degree*", "college*", "do all day"],
     "answers": ["The most influential fashion designers include Coco Chanel (the little black dress and the tweed "
                 "suit), Christian Dior (the 1947 New Look), Yves Saint Laurent (the women's tuxedo), Giorgio Armani "
                 "(soft tailoring), Ralph Lauren, Karl Lagerfeld, Alexander McQueen, Vivienne Westwood and Miuccia "
                 "Prada, with Virgil Abloh shaping today's mix of streetwear and luxury."]},

    {"id": "fashion.culture.icons",
     "any": ["fashion icon*", "style icon*", "best dressed", "fashion legend*", "most stylish people",
             "stylish celebrit*", "fashionable celebrit*", "celebrity style icon*", "most fashionable people",
             "best dressed celebrit*", "most stylish celebrit*"],
     "answers": ["Famous style icons include Audrey Hepburn, Grace Kelly, Jackie Kennedy, Marilyn Monroe and Princess "
                 "Diana, James Dean and Steve McQueen for classic menswear, David Bowie and Prince for daring looks, "
                 "and today Rihanna, Zendaya, Harry Styles and Timothee Chalamet. Audrey Hepburn's little black dress "
                 "in Breakfast at Tiffany's is one of the most copied looks ever."]},

    {"id": "fashion.culture.most_expensive",
     "any": ["most expensive", "priciest", "most exclusive", "most luxurious"],
     "also": [["brand", "brands", "designer", "designers", "fashion", "label", "labels", "clothing", "handbag*",
               "bag", "bags", "fashion house*", "purse*"]],
     "not": ["car*", "watch*", "phone*", "house*", "city", "cities", "food", "wine", "coffee", "hotel*", "school*",
             "college*", "university", "perfume*", "shoes for running", "sneakers", "diamond*"],
     "answers": ["Hermes is usually called the most expensive fashion brand: its handmade Birkin and Kelly bags start "
                 "around $10,000, have waiting lists and often resell for far more. Chanel, Brioni and Loro Piana are "
                 "close behind on prices, and Louis Vuitton and Hermes are the most valuable luxury brands overall."]},

    {"id": "fashion.culture.brides_white",
     "any": ["why"],
     "also": [["bride", "brides", "wedding dress*", "wedding gown*", "bridal"], ["white"]],
     "answers": ["Queen Victoria made the white wedding dress fashionable when she married in 1840; before that, brides "
                 "simply wore their best dress in any color. White came to stand for purity and also showed wealth, "
                 "since a white dress was hard to keep clean. In China and India, red is the traditional bridal "
                 "color."]},

    {"id": "fashion.culture.black_funerals",
     "any": ["why"],
     "also": [["black", "dark colors", "dark clothes"], ["funeral*", "mourning", "wake", "memorial*"]],
     "weight": 0.2,
     "answers": ["Black has been the Western color of mourning since Roman times, when mourners wore dark togas, and "
                 "Queen Victoria made it a strict custom after Prince Albert died in 1861. Dark, muted clothes show "
                 "respect and keep attention off the mourner. In many East Asian and Hindu traditions, white is the "
                 "color of mourning."]},

    {"id": "fashion.culture.women_trousers",
     "any": ["pants", "trousers", "slacks", "pantsuit*"],
     "also": [["women", "woman", "ladies", "female", "girls"],
              ["when did", "when were", "when was", "history", "first", "start*", "began", "begin*", "allowed",
               "why did", "how long have", "who was the first", "invented", "invent"]],
     "not": ["buy", "size*", "fit", "fits", "style*", "popular", "which pants", "what pants", "should", "wear to",
             "best", "brand*", "hem*", "stain*", "wash*"],
     "answers": ["Women wore trousers for work and sport from the late 1800s, like bloomers for cycling, but they spread "
                 "in the 1930s and 40s, when stars like Marlene Dietrich and Katharine Hepburn wore them and women in "
                 "World War II took factory jobs. By the 1970s they were everyday wear, and pantsuits became office "
                 "staples."]},

    {"id": "fashion.culture.designer_prices",
     "any": ["designer clothes", "designer clothing", "designer brands", "luxury brands", "luxury clothes",
             "designer bags", "designer handbags", "designer items", "luxury fashion", "designer labels",
             "high end clothes", "designer shoes"],
     "also": [["expensive", "so much", "cost so", "pricey", "price*", "worth it", "worth the money", "markup"]],
     "not": ["cheap", "where to buy", "discount*", "sale", "dupes"],
     "answers": ["You pay for fine fabrics and skilled work in small batches, often in Italy or France, plus design, "
                 "runway shows, flagship stores, marketing and celebrity deals, but above all for the brand name and "
                 "its exclusivity: prices are often many times the cost of making the piece. Quality varies, so check "
                 "fabric and seams rather than the logo."]},

    {"id": "fashion.culture.designer_job",
     "any": ["fashion designer*", "fashion designing", "clothing designer*"],
     "also": [["what does", "what do", "what is the job", "job of", "role of", "responsibilit*", "day to day",
               "do all day", "what exactly", "duties", "what is a fashion designer"]],
     "not": ["become", "becoming", "school*", "degree*", "college*", "study", "salary", "earn*", "make money",
             "famous", "influential", "best", "top"],
     "answers": ["A fashion designer creates clothing, shoes or accessories: researching trends, sketching ideas by "
                 "hand or in software, choosing fabrics and colors, making patterns and sample garments, and fitting "
                 "them on models before production. Most work on seasonal collections for a brand, while others run "
                 "their own label or design costumes for film and theater."]},
]
