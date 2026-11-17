"""The mall and shopping districts, answered by what is asked: food courts, staying safe, sales this
weekend, tips and what to bring for a shopping street, the world's famous shopping districts, and
how stores sell (window displays, store layouts, what a visual merchandiser does).

Parking, crowds and the best time to go, which stores to visit, what to bring to a mall, lost
children and what else there is to do are in trips.py; opening hours and "near me" are live asks.
"""

from ._shared import DISTRICT, MALL, NOT_GENERAL_TRIP, PREP, TIPS

_LIVE = ["near me", "nearby", "in my area", "in my city", "in my town", "open today", "opening hours", "hours",
         "right now", "today", "tonight"]

# The building itself: "a shopping trip to Paris" is not a food court.
_MALL_ONLY = ["mall", "malls", "shopping center", "shopping centers", "shopping centre", "shopping centres",
              "shopping plaza", "galleria", "food court"]

_KIDS = ["kids", "kid", "children", "child", "toddler", "toddlers", "son", "daughter", "baby", "stroller"]

def _windows(turn, ctx):
    # A shopper copying a look comes before a shop owner designing a window ("how can I...").
    if turn.has_any(("recreate", "re create", "copy", "copying", "get the look", "get that look", "replicate",
                     "dupe", "dupes", "cheaply", "cheaper", "on a budget", "for less", "without spending",
                     "afford", "knock off", "lookalike", "look alike")) and \
            not turn.has_any(("my store", "my shop", "my boutique", "my window")):
        return ("Snap a photo of the look and note the key pieces, colors and fit, then hunt for similar items at "
                "thrift stores or budget shops like Uniqlo, H&M, Zara or Old Navy; Google Lens or Pinterest's visual "
                "search finds look-alikes from a photo. Start with the one statement piece and fill in with basics "
                "you already own.")
    if turn.has_any(("mannequin", "mannequins")) and turn.has_any((
            "why", "head to toe", "full outfit", "full outfits", "complete outfit", "complete outfits",
            "whole outfit", "whole outfits", "entire outfit", "entire outfits", "outfits", "dressed", "style them",
            "styled")):
        return ("Complete outfits help you picture how the pieces work together, and they sell more: if you love the "
                "look, you're likely to buy the jacket, top and shoes rather than one item. Head-to-toe styling also "
                "shows off accessories you might miss and tells you the store's style at a glance.")
    if turn.has_any(("how do i", "how can i", "how to", "how should i", "tips", "ideas", "my store", "my shop",
                     "my boutique", "my window", "design a", "create a", "make a", "set up")):
        return ("Pick one theme or story, build it around a few hero products at eye level, and group things in odd "
                "numbers and a loose triangle so the eye moves across the display. Use bold color and good lighting, "
                "keep it uncluttered, and refresh it every few weeks or with each season and holiday.")
    return ("Stores change their windows every few weeks and for each season and holiday to show off new arrivals and "
            "give regular passersby a reason to look again, since a fresh, eye-catching window is one of the cheapest "
            "ways to pull people inside. Famous holiday windows, like Saks and Macy's in New York, draw crowds of "
            "their own.")


ENTRIES = [
    {"id": "shopping.mall.food_court",
     "any": ["food court", "food courts", "where to eat", "where should i eat", "where should we eat", "where can i eat",
             "where can we eat", "what to eat", "what should i eat", "what should we eat", "place to eat",
             "places to eat", "good place to eat", "good places to eat", "somewhere to eat", "grab lunch",
             "grab a bite", "get lunch", "get food", "eat at the mall", "restaurants at the mall",
             "restaurants in the mall", "food at the mall", "lunch at the mall"],
     "also": [_MALL_ONLY],
     "not": _LIVE + ["healthy", "diet", "calories", "allergy", "allergies", "gluten", "vegan", "vegetarian", "job",
                     "work at", "working at"],
     "weight": 0.1,
     "answers": ["Most mall food courts have the big chains: Chick-fil-A, Panda Express, Sbarro pizza, Subway, Auntie "
                 "Anne's pretzels, a burrito or teriyaki counter and Cinnabon, plus a Starbucks or smoothie bar. "
                 "Bigger malls often have sit-down restaurants like The Cheesecake Factory or P.F. Chang's near the "
                 "entrances, and eating before noon or after 1:30 skips the lunch rush."],
     "ask": "Are you shopping for anything in particular?"},

    {"id": "shopping.mall.safety",
     "any": ["stay safe", "keep safe", "be safe", "feel safe", "safety tips", "safety advice", "safe at the mall",
             "safe while shopping", "safe when shopping", "safe in the parking lot", "safe in crowds", "how safe",
             "pickpocket", "pickpockets",
             "pickpocketing", "theft", "thieves", "stolen", "keep my things safe", "keep my bag safe",
             "keep my stuff safe", "protect my wallet", "protect my purse", "carjacking", "break in", "break ins"],
     "also": [MALL + DISTRICT + ["shopping", "black friday"]],
     "not": _KIDS + ["lost", "online", "website", "websites", "card details", "covid", "flu", "food safety",
                     "allergy", "fire", "earthquake", "pregnant", "pregnancy"],
     "answers": ["Park in a well-lit spot near an entrance, keep bags out of sight in the car and put purchases in the "
                 "trunk before you drive to another spot. Carry your phone and wallet in a front pocket or a zipped "
                 "cross-body bag, stay alert in crowds and at ATMs, and after dark walk out with others or ask mall "
                 "security to walk you to your car."],
     "ask": ""},

    {"id": "shopping.mall.sales_now",
     "any": ["any sales", "sales going on", "sales this weekend", "any good sales", "any deals", "any good deals",
             "deals going on", "deals this weekend", "any discounts", "special offers", "any promotions",
             "promotions going on", "on sale this weekend", "anything on sale", "what is on sale"],
     "also": [_MALL_ONLY],
     "not": ["sales job", "sales associate", "work at", "working at", "black friday", "cyber monday", "christmas",
             "boxing day"],
     "answers": ["I can't see this weekend's offers, but the mall's website or app usually has a deals or 'sales and "
                 "events' page listing current store promotions, and store apps like Macy's, Old Navy or Bath & Body "
                 "Works post weekly coupons. Holiday weekends like Memorial Day and Labor Day and end-of-season "
                 "clearance bring the biggest mall sales."],
     "ask": ""},

    {"id": "shopping.district.tips",
     "any": TIPS + PREP,
     "also": [DISTRICT],
     "not": NOT_GENERAL_TRIP + _LIVE + ["outlet", "outlets", "outlet mall", "outlet malls"],
     "answers": ["Go early, on a weekday or a Saturday morning, before the crowds, wear comfortable shoes, and take "
                 "transit or park once in a garage, since street parking fills fast. Walk the whole strip before you "
                 "buy, duck into the side streets for independent boutiques, and plan a coffee or lunch stop; a tote "
                 "bag and a charged phone for maps help too."],
     "ask": "Are you shopping for anything in particular?"},

    {"id": "shopping.district.bring",
     "any": ["what should i bring", "what to bring", "what do i need to bring", "what should i take", "what to take",
             "what should i pack", "what to pack", "bring with me", "take with me"],
     "also": [DISTRICT],
     "not": _KIDS + ["outlet", "outlets", "outlet mall", "outlet malls"],
     "answers": ["Bring comfortable shoes, a card plus a little cash for street vendors and small shops, a reusable "
                 "tote, a water bottle and a charged phone or power bank for maps and store apps. On an outdoor "
                 "shopping street a light layer and sunglasses help, and a small cross-body bag keeps your hands "
                 "free."],
     "ask": ""},

    {"id": "shopping.district.famous",
     "any": ["popular shopping districts", "famous shopping districts", "best shopping districts",
             "popular shopping district", "famous shopping district", "best shopping district",
             "famous shopping streets", "best shopping streets", "popular shopping streets", "famous shopping street",
             "best shopping street", "famous shopping areas", "popular shopping areas", "best shopping areas",
             "best shopping destinations", "famous shopping destinations", "best cities for shopping",
             "best city for shopping", "shopping capitals", "shopping capital of the world"],
     "not": _LIVE + ["online", "groceries", "grocery"],
     # A named city is travel_destinations' shopping aspect ("Where should I go shopping in Tokyo?").
     "answers": ["Famous shopping districts include Fifth Avenue and SoHo in New York, Rodeo Drive in Beverly Hills, "
                 "Chicago's Magnificent Mile, Oxford Street and Regent Street in London, the Champs-Elysees in Paris, "
                 "Milan's Via Montenapoleone, Tokyo's Ginza and Shibuya, and Orchard Road in Singapore."],
     "ask": ""},
    {"id": "shopping.mall.window_shopping",
     "any": ["benefits of window shopping", "why do people window shop", "why window shop", "is window shopping",
             "what is window shopping", "point of window shopping", "window shopping good", "enjoy window shopping",
             "make the most of window shopping", "window shopping tips", "tips for window shopping",
             "fun of window shopping", "people love window shopping", "people like window shopping",
             "why window shopping", "why go window shopping"],
     "not": ["without spending", "without buying", "not spend", "not buy", "avoid buying", "resist", "tempted",
             "temptation", "impulse"],
     "answers": ["Window shopping lets you enjoy the displays, spot new trends and compare prices with no pressure to "
                 "buy, and a couple of hours browsing is an easy few miles of walking. It's also smart planning: try "
                 "things on, note what you love, and buy later only if you still want it, often once it's on sale."],
     "ask": ""},
    {"id": "shopping.mall.window_no_spend",
     "any": ["without spending", "without buying", "not spend", "not buy", "avoid buying", "stop myself from buying",
             "resist", "resisting", "tempted", "temptation", "impulse"],
     "also": [["window shop", "window shopping", "browse", "browsing", "just looking", "just look"]],
     "answers": ["Leave your cards at home and bring only a little cash, set a 'look, don't buy' rule for the trip, and "
                 "snap photos of things you love instead of carrying them to the till. Wait 48 hours before buying "
                 "anything you saw; most of the urge passes, and what's left is a purchase you'll actually be happy "
                 "with."],
     "ask": ""},

    {"id": "shopping.retail.window_displays",
     "any": ["window display", "window displays", "store display", "store displays", "shop display", "shop displays",
             "window dressing", "store windows", "shop windows", "store window", "shop window", "holiday windows",
             "christmas windows", "change their windows", "change their displays", "change the displays",
             "change displays", "mannequin", "mannequins"],
     "not": ["computer", "laptop", "monitor", "screen", "phone", "tv", "car window", "house", "home", "bedroom"],
     "answers": [_windows],
     "ask": ""},

    {"id": "shopping.retail.merchandiser",
     "any": ["visual merchandiser", "visual merchandisers", "visual merchandising job", "visual merchandising jobs",
             "visual merchandising career", "career in visual merchandising", "job in visual merchandising",
             "work in visual merchandising", "become a visual merchandiser", "merchandiser do"],
     "answers": ["A visual merchandiser designs how a store looks: they dress the windows and mannequins, arrange "
                 "products on tables and racks, plan lighting, signs and layout, and change the displays for each "
                 "season or promotion to draw shoppers in and lift sales. Many start as sales associates and build a "
                 "portfolio, and courses in visual merchandising, design or fashion marketing help."],
     "ask": ""},

    {"id": "shopping.retail.layout",
     "any": ["store layout", "store layouts", "shop layout", "make you spend more", "make you buy more",
             "make people spend more", "make people buy more", "make us spend more", "make us buy more",
             "get you to spend", "get you to buy", "tricks stores use", "tricks retailers use", "tricks supermarkets use",
             "psychology of shopping", "shopping psychology", "retail psychology", "milk at the back",
             "eggs at the back", "candy at the checkout", "candy at checkout", "impulse buys at the checkout",
             "marketing tricks", "sales tricks"],
     "also": [["store", "stores", "shop", "shops", "shopping", "supermarket", "supermarkets", "mall", "malls",
               "retailer", "retailers", "grocery", "groceries", "checkout", "you", "people", "us"]],
     "not": ["my store", "my shop", "my business", "online store", "website", "kitchen", "pantry", "closet",
             "garage"],
     "answers": ["Stores put everyday staples like milk and eggs at the back so you walk past everything else, place the "
                 "priciest brands at eye level, and fill checkout lanes with candy and small impulse buys. Big carts, "
                 "pleasant music and scents, free samples and 'limited time' signs all nudge you to linger and spend "
                 "more, so a list and a budget are your best defense."],
     "ask": ""},
]
