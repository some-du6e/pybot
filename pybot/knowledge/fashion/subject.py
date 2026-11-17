"""Fashion as a subject: learning about it, how it changed over time, the size of the industry, what
a designer needs to learn, getting into modeling, starting a clothing line, why trends come back
and why cashmere costs so much. Single decades, designers and icons are in culture.py; careers in
general are in the work files."""

DECADES = ["20s", "1920s", "30s", "1930s", "40s", "1940s", "50s", "1950s", "60s", "1960s", "70s", "1970s", "80s",
           "1980s", "90s", "1990s", "2000s", "y2k", "victorian", "edwardian", "regency", "medieval", "renaissance",
           "ancient", "roman*", "greek*", "egypt*"]

ENTRIES = [
    {"id": "fashion.subject.learn",
     "ask": "Is there a style or era you're drawn to?",
     "any": ["learn about fashion", "learn more about fashion", "get into fashion", "getting into fashion",
             "learn fashion", "learning about fashion", "know more about fashion", "know about fashion",
             "understand fashion", "educate myself about fashion", "more knowledgeable about fashion",
             "interested in fashion", "fashion knowledge"],
     "not": ["career*", "job", "jobs", "work in", "industry", "school*", "degree*", "college*", "design*",
             "history", "intern*"],
     "answers": ["Start by noticing what you like: follow a few stylists and magazines like Vogue, GQ or Who What Wear, "
                 "browse runway shows on Vogue Runway, and save looks you love. Learn the basics of fit, fabric and "
                 "color, watch a documentary like The September Issue, and visit costume exhibits such as the Met's "
                 "Costume Institute when you can."]},

    {"id": "fashion.subject.history",
     "any": ["history of fashion", "fashion history", "history of clothing", "clothing history", "history of clothes",
             "fashion changed", "fashion has changed", "fashion change", "clothes changed", "clothing changed",
             "fashion evolve*", "evolution of fashion", "fashion over the years", "fashion through the years",
             "fashion through the decades", "fashion over time", "fashion over the decades"],
     "not": DECADES + ["jeans", "denim", "tie", "ties", "bikini*", "sneaker*", "little black dress"],
     "answers": ["Fashion has moved from formal and restrictive to casual and comfortable. The 1800s meant corsets and "
                 "floor-length skirts; the 1920s brought loose flapper dresses, the 1950s full skirts, the 1960s "
                 "miniskirts, the 1970s flares and the 1980s power suits. Since the 1990s, jeans, sportswear and fast "
                 "fashion have made everyday clothes more casual and cheaper than ever."]},

    {"id": "fashion.subject.industry",
     "any": ["fashion industry", "clothing industry", "apparel industry", "garment industry"],
     "also": [["big", "large", "size", "worth", "money", "value", "valued", "revenue", "how many people", "biggest",
               "largest", "information", "learn about", "tell me about", "facts", "overview"]],
     "not": ["career*", "job", "jobs", "work in", "working in", "get into", "break into", "intern*", "pollut*",
             "environment*", "waste", "fast fashion", "carbon", "emission*"],
     "answers": ["The global fashion industry is worth roughly $1.7 trillion a year and employs tens of millions of "
                 "people, most of them garment workers in countries like China, Bangladesh, Vietnam and India. Its "
                 "biggest players include Inditex (Zara), H&M, Nike, Shein and the luxury group LVMH."]},

    {"id": "fashion.subject.design_career",
     "ask": "Do you already sew or sketch?",
     "any": ["fashion design", "fashion designer*", "fashion designing", "designing clothes", "design clothes",
             "clothing design*", "clothes designer*"],
     "also": [["skill*", "become", "becoming", "get into", "get started", "getting started", "start", "learn",
               "need to know", "career", "what does it take", "how do i", "how can i", "where do i begin",
               "where to begin", "where do i start"]],
     "not": ["famous", "influential", "best", "top", "greatest", "who is", "who are", "who was", "salary", "earn*",
             "what does a fashion designer do", "software", "app", "apps", "game*"],
     "answers": ["Fashion designers need drawing and sketching, sewing, pattern-making and draping, a good eye for color "
                 "and fabric, and software like Adobe Illustrator or CLO 3D. Many study fashion design at a school "
                 "like Parsons, FIT or Central Saint Martins, build a portfolio of their own pieces, and start out "
                 "with internships or assistant jobs at a label."]},

    {"id": "fashion.subject.modeling",
     "ask": "Are you more interested in runway or commercial work?",
     "any": ["modeling", "modelling", "become a model", "be a model", "model agency", "modeling agency",
             "modelling agency", "modeling career", "modelling career", "fashion model*", "work as a model"],
     "also": [["start*", "get into", "getting into", "begin", "become", "how do i", "how can i", "career", "agency",
               "agencies", "break into", "tips", "information", "learn", "where do i", "requirements", "tall"]],
     "not": ["3d", "3 d", "clay", "data", "statistic*", "financial", "math*", "kit", "kits", "train*", "model car*",
             "role model", "business model", "language model", "scale model*", "molecul*", "climate", "software",
             "cad", "blender", "architect*", "rocket*", "airplane*", "plane*", "volcano*", "solar system", "lesson*"],
     "answers": ["Start with simple, natural photos (no filters, little makeup, plain fitted clothes): a close-up, a "
                 "full-length shot and a profile. Submit them through reputable agencies' websites or open calls, and "
                 "never pay an agency up front. Runway work usually needs height (around 5'9\" and up for women, 6' "
                 "for men), but commercial, fitness and parts modeling are open to far more people."]},

    {"id": "fashion.subject.clothing_line",
     "ask": "What kind of clothes do you want to make?",
     "any": ["clothing line", "clothing brand", "fashion line", "fashion brand", "apparel brand", "clothing company",
             "clothing business", "fashion label", "clothing label", "streetwear brand", "t shirt business",
             "t shirt brand", "my own line", "own clothing", "own fashion"],
     "also": [["start*", "launch*", "create", "creating", "my own", "begin", "build", "building", "set up"]],
     "not": ["celebrity", "celebrities", "famous", "popular", "best", "favorite"],
     "answers": ["Start with a clear niche and customer, then design a small first collection of three to five pieces "
                 "instead of a full range. Make samples with a local maker or a manufacturer that takes small orders "
                 "(or use print-on-demand for tees), price at about two to three times your cost, and sell online "
                 "through your own shop, Etsy or Instagram, taking pre-orders to test demand before you stock up."]},

    {"id": "fashion.subject.trend_cycle",
     "any": ["trends come back", "trends keep coming back", "trends always come back", "styles come back",
             "styles keep coming back", "fashion comes back", "fashion repeat*", "trends repeat*", "trend cycle*",
             "fashion cycle*", "20 year rule", "twenty year rule", "comes back in style", "come back in style",
             "coming back in style", "come back into style", "trends return", "fashion recycle*", "recycle trends",
             "old trends", "trends from the past", "styles from the past"],
     "also": [["why", "what makes", "reason*", "explain", "how come", "is it true"]],
     "answers": ["Fashion runs in cycles of about 20 years: the styles of designers' and buyers' teenage years come back "
                 "as nostalgia once they're the ones deciding, and a look that felt dated starts to feel fresh to a "
                 "new generation. Designers also mine old archives for ideas, and social media now speeds the cycle "
                 "up, which is why 90s and Y2K styles came back so quickly."]},

    {"id": "fashion.subject.cashmere_price",
     "any": ["cashmere"],
     "also": [["expensive", "pricey", "cost so much", "costs so much", "price*", "worth it", "worth the money",
               "so much money", "costly", "why"]],
     "not": ["wash*", "clean*", "dry*", "store*", "moth*", "shrink*", "vs", "versus", "difference", "compared",
             "merino"],
     "answers": ["Cashmere comes from the soft undercoat of cashmere goats, mostly in Mongolia and northern China, and "
                 "each goat gives only about 150 grams of fine fiber a year, combed out by hand in spring. One sweater "
                 "takes the fiber of about four goats, so prices are high; very cheap cashmere usually uses shorter "
                 "fibers that pill and wear out faster."]},
]
