"""Shopping trips: getting ready for a clothes-shopping trip, mall tips, what else there is to do at
a mall or shopping district, outlets, Black Friday, holiday shopping, farmers markets, and buying
(haggling) at flea markets, garage sales and estate sales.

Hosting a garage sale is home.choose.garage_sale (pybot/knowledge/home/choices.py), thrift stores
are fashion.shop.thrift, and opening hours, "near me" and "on sale right now" are live asks
(pybot/live/), so the entries here leave those to them.
"""

from ._shared import CLOTHES, DISTRICT, MALL, NOT_GENERAL_TRIP, PREP, SHOPPING, TIPS

_LIVE = ["near me", "nearby", "in my area", "open today", "opening hours", "what time does", "what time do",
         "when does it open", "when do they open", "hours", "right now", "today", "tonight"]


def _yes_no(turn):
    return turn.qtype == "yesno"


def _outlet(turn, ctx):
    body = ("outlets can save 25 to 65%, but many brands also stock cheaper made-for-outlet lines, so check labels "
            "and stitching and compare prices with the regular store's website. Go on a weekday morning, look for "
            "a coupon book or VIP club at guest services or online, and check the return policy, since outlet "
            "sales are often final or outlet-only.")
    if _yes_no(turn) or turn.has_any(("cheaper", "really cheaper", "worth it", "worth going")):
        return "Often, but not always: " + body
    return body[0].upper() + body[1:]


def _black_friday(turn, ctx):
    if turn.has_any(("prime day", "prime big deal days")) and not turn.has_any(("black friday", "cyber monday")):
        return ("Make a list ahead with a target price for each item, and check every deal's price history on "
                "CamelCamelCamel or Keepa, since many Prime Day 'deals' only match earlier prices. Amazon's own "
                "devices, like Echo, Kindle, Fire TV and Ring, usually hit their lowest prices, and Target and Best "
                "Buy run rival sales the same week. You need Prime, but a free trial works.")
    body = ("make a list with a target price for each item and check stores' Black Friday ads a week or two ahead. "
            "Watch prices for a few weeks with CamelCamelCamel, Honey or Google Shopping so you can tell a real deal, "
            "and shop online early, since many deals start the week before. For in-store doorbusters, go at opening "
            "with a plan for which store comes first.")
    if _yes_no(turn) or turn.has_any(("worth it", "worth waiting", "should i wait")):
        return ("It can be, for TVs, laptops, game consoles and toys especially, if you plan ahead: " + body)
    return body[0].upper() + body[1:]


def _market(turn, ctx):
    if turn.has_any(("bring", "take with me", "carry", "what do i need")):
        return ("Bring small bills and coins (some sellers take card or Venmo, many don't), a tote or backpack, and "
                "a phone to check prices or measure. Go early for the best finds or in the last hour for the best "
                "prices, and bundle a few things for one price, which sellers rarely turn down.")
    return ("Go early for the best finds or in the last hour for the best prices, and bring small bills. Be friendly, "
            "ask 'Is that your best price?' or offer about 20 to 30% less, and bundle a few things for one price, "
            "which sellers rarely turn down. Check items for damage before you pay, and be ready to walk away "
            "politely.")


def _farmers(turn, ctx):
    if turn.has_any(("what should i buy", "what to buy", "what should i get", "what is in season", "in season",
                     "what to look for", "what should i look for", "worth buying", "worth getting", "good to buy",
                     "best things to buy", "what is good", "what is worth")):
        return ("Buy what's in season, since it's the freshest and cheapest: greens, peas and strawberries in spring, "
                "tomatoes, corn, peaches and berries in summer, and apples, squash and pumpkins in fall. Eggs, "
                "honey, bread and local cheese are great buys too, and growers are happy to tell you what's best "
                "that week.")
    return ("Bring cash in small bills (many stalls take cards too) and a few sturdy bags, and go early for the best "
            "pick or near closing for deals. Walk the whole market once before you buy, ask growers what's freshest "
            "and how they'd cook it, and plan meals around what's in season, like berries in early summer and "
            "apples and squash in fall.")


def _mall_parking(turn, ctx):
    if turn.has_any(("safe", "safety", "safely", "night", "dark", "late", "alone", "break in", "broken into",
                     "break into", "stolen", "steal", "theft", "thief", "thieves", "secure")):
        return ("Park under a light close to an entrance, put bags and gifts in the trunk before you arrive rather "
                "than in the lot, and lock up even for a quick stop. Walk back with your keys in hand and your phone "
                "away, and if you're alone late, ask mall security to walk you out; most malls are happy to.")
    return ("Arrive within the first hour of opening or on a weekday, skip the main entrance and park by a "
            "department store or on the upper levels of the garage, where spaces turn over fastest. Many malls "
            "show open spaces on their app or with green lights over each bay, and a photo of your row helps you "
            "find the car later.")


ENTRIES = [
    {"id": "shopping.trip.clothes_prep",
     "any": PREP,
     "also": [CLOTHES, SHOPPING],
     "not": NOT_GENERAL_TRIP,
     "answers": ["Start with your closet: go through what you have, note the real gaps (say, work trousers or a "
                 "warm coat) and what each piece needs to go with, then set a budget and write a short list. Wear "
                 "comfortable shoes and clothes that are easy to slip on and off in fitting rooms, and check the "
                 "return policy before you pay."],
     "ask": "Is it for everyday wear or a special occasion?"},

    {"id": "shopping.trip.clothes_tips",
     "any": TIPS + ["how to shop", "how do i shop", "how should i shop", "smart shopping", "shop smart",
                    "best way to shop"],
     "also": [CLOTHES, SHOPPING],
     "not": NOT_GENERAL_TRIP,
     "answers": ["Go on a weekday morning, when stores are quiet and fitting rooms are free, and bring a short list "
                 "of what you actually need. Try everything on and move in it (sit, reach, walk), check the fabric "
                 "and seams, and only buy pieces that go with at least three things you already own. If you're "
                 "unsure, check the return window before you pay."],
     "ask": "What are you hoping to find?"},

    {"id": "shopping.trip.mall_tips",
     "any": TIPS + PREP,
     "also": [MALL],
     "not": NOT_GENERAL_TRIP + CLOTHES + _LIVE,
     "answers": ["Go on a weekday morning or right at opening, when stores are calm and parking is easy, and check "
                 "the mall's website or app for a store map and current sales. Bring a short list and a budget, "
                 "wear comfortable shoes, and plan a coffee or food-court break so you don't flag halfway."],
     "ask": "Are you shopping for anything in particular?"},

    {"id": "shopping.trip.things_to_do",
     "any": ["what can i do there", "what can we do there", "what is there to do", "things to do", "what to do there",
             "what to do at", "what can i do at", "what can we do at", "fun things", "fun stuff", "activities",
             "fun ideas", "spend the day", "what else can i do", "what else is there", "besides shopping",
             "other than shopping", "apart from shopping", "aside from shopping", "what can i see", "what is there"],
     "also": [MALL + DISTRICT],
     "not": ["parking", "job", "work at", "working at", "lost", "stolen", "hurt", "sick", "emergency", "security",
             "safe", "safety"] + _LIVE,
     "answers": ["Besides browsing the shops, most malls and shopping districts have cafes and a food court, often a "
                 "movie theater, arcade or bowling alley, and seasonal events, pop-ups or markets. In a shopping "
                 "district, wander the side streets for independent boutiques, try the street food, and enjoy some "
                 "window shopping and people-watching."],
     "ask": "Who are you going with?"},

    {"id": "shopping.trip.mall_best_time",
     "any": ["best time to go", "best time to visit", "best day to go", "best day to visit", "when should i go",
             "when is it quiet", "when is it quietest", "least busy", "less busy", "not busy", "avoid crowds",
             "avoid the crowds", "beat the crowds", "too crowded", "crowded", "crowds", "busiest", "busy",
             "quietest time", "quiet time", "peak hours", "peak times", "rush hour"],
     "also": [MALL + DISTRICT],
     # "What time does it open?" is a live ask, but "What time does it usually get busy?" is this one.
     "not": ["parking", "kids", "children", "toddler", "job", "work at", "working at", "hours", "open",
             "close", "closing"],
     "answers": ["Weekday mornings, right after opening, are the quietest time at most malls, and weekday evenings "
                 "are calm too. Saturday afternoons, paydays and the weeks from Black Friday to Christmas are the "
                 "busiest, so if you must go on a weekend, arrive at opening and head to the far stores first."],
     "ask": "Are you shopping for anything in particular?"},

    {"id": "shopping.trip.mall_stores",
     "any": ["what stores should i visit", "what stores should i go to", "which stores should i visit",
             "which stores should i go to", "what stores are there", "what stores are in", "what stores do",
             "what shops are there", "what shops should i visit", "popular stores", "best stores", "good stores",
             "stores to visit", "shops to visit", "must visit stores", "what stores", "which stores", "what shops",
             "which shops"],
     "also": [MALL],
     "not": ["near me", "open", "hours", "close", "closing", "job", "hiring", "work at", "working at", "kids",
             "children", "outlet", "outlets"],
     "answers": ["Most big malls have department stores like Macy's, Nordstrom or JCPenney, clothing chains such as "
                 "H&M, Zara, Gap, Uniqlo and American Eagle, Sephora and Bath & Body Works for beauty, Apple and Foot "
                 "Locker, plus a food court. The mall's website or app lists its exact stores and a map, so you can "
                 "plan a route."],
     "ask": "What are you hoping to buy?"},

    {"id": "shopping.trip.mall_bring",
     "any": ["what should i bring", "what to bring", "what do i need to bring", "what should i take",
             "what to take", "what should i pack", "what to pack", "bring with me", "take with me"],
     "also": [MALL],
     "not": ["kids", "children", "toddler", "baby", "stroller"],
     "answers": ["Bring your phone (for the mall map, store apps and digital coupons) and a portable charger, a card "
                 "plus a little cash, a reusable tote, water and a snack, and comfortable shoes. A light layer helps "
                 "too, since malls are often chilly inside."],
     "ask": "Are you shopping for anything in particular?"},

    {"id": "shopping.trip.mall_find_store",
     "any": ["find a specific store", "find a store", "find the store", "find a shop", "find the shop", "find stores",
             "find my way", "get around", "find what i need", "store directory", "mall directory", "mall map",
             "map of the mall", "where a store is", "where the store is", "where stores are", "navigate"],
     "also": [MALL],
     "not": ["near me", "job", "hiring", "lost my", "lose my", "lost child", "lost kid"],
     "answers": ["Use the mall directory: the touchscreen or map boards near entrances and escalators, or the store "
                 "list and map on the mall's website or app, which often shows the nearest entrance and parking. "
                 "Guest services or any store employee can point you the right way, too."],
     "ask": ""},

    {"id": "shopping.trip.lost_child",
     "any": ["lose my kid", "lose my child", "lose my son", "lose my daughter", "lose my kids", "lost my kid",
             "lost my child", "lost my son", "lost my daughter", "lost child", "lost kid", "get lost", "gets lost",
             "got lost", "get separated", "gets separated", "got separated", "wander off", "wanders off",
             "wandered off", "goes missing", "went missing"],
     "also": [MALL + ["store", "stores", "shopping", "supermarket", "grocery store", "crowd", "crowds"]],
     "not": ["dog", "cat", "pet", "car", "keys", "wallet", "phone"],
     "answers": ["Before you go, take a photo of your child that day, agree on a meeting spot, and teach them to ask "
                 "a cashier or a mom with kids for help and to stay put. If they go missing, tell the nearest store "
                 "staff or mall security right away: most stores have a lost-child alert (Code Adam) that watches "
                 "the exits within minutes."],
     "ask": ""},

    {"id": "shopping.trip.mall_parking",
     "any": ["parking", "park", "parking spot", "parking space", "find a spot", "find a space", "find parking",
             "parking garage", "parking lot"],
     "also": [MALL + ["outlet mall", "outlets", "black friday", "christmas shopping", "holiday shopping"]],
     "not": ["cost", "costs", "how much", "price", "fee", "fees", "ticket", "free parking", "validate",
             "validation", "theme park", "national park", "water park", "amusement park", "skate park",
             "near me", "right now"],
     "answers": [_mall_parking],
     "ask": ""},

    {"id": "shopping.trip.lost_item",
     "any": ["lost my wallet", "lost my phone", "lost my keys", "lost my bag", "lost my purse", "lost my card",
             "lost my credit card", "lost my jacket", "lost my sunglasses", "lost something", "left my",
             "dropped my", "lost an item", "misplaced my"],
     "also": [MALL + ["store", "shop", "supermarket", "grocery store"]],
     "not": ["kid", "child", "son", "daughter", "kids", "children", "dog", "cat", "car"],
     "answers": ["Retrace your steps and ask at each store you visited, then check with guest services or mall "
                 "security, who run the lost and found, and leave your number. For a wallet, lock or freeze your "
                 "cards in your bank's app right away; for a phone, Find My or Find My Device can show where it is."],
     "ask": ""},

    {"id": "shopping.trip.mall_save",
     "any": ["save money", "saving money", "save some money", "spend less", "spending less", "get deals",
             "get discounts", "find deals", "find discounts", "best deals", "good deals", "coupons", "coupon",
             "cheaper", "on a budget", "budget"],
     "also": [MALL],
     "not": ["parking", "near me", "right now", "today", "this week", "currently", "happening now", "kids",
             "children"],
     "answers": ["Check the mall's website and store apps for coupons and sales before you go, sign up for loyalty "
                 "programs, which often give 10 to 20% off a first purchase, and head for the clearance racks at the "
                 "back of each store. Compare prices on your phone before you buy, and set a budget so impulse buys "
                 "don't add up."],
     "ask": "Are you shopping for anything in particular?"},

    {"id": "shopping.trip.outlet",
     "any": TIPS + ["worth it", "worth going", "really cheaper", "cheaper", "good deals", "best deals", "look out for",
                    "regular store", "regular stores", "normal store", "normal stores", "full price store",
                    "full price stores", "main store", "retail store", "retail stores", "or the outlet",
                    "outlet or",
                    "watch out for", "what to know", "is it worth", "save money", "saving money", "real deal",
                    "real deals", "lower quality", "same quality", "quality"],
     "also": [["outlet mall", "outlet malls", "outlet store", "outlet stores", "outlet center", "outlet centers",
               "outlet centre", "outlet shopping", "outlet shop", "outlet shops", "outlets", "factory outlet",
               "factory outlets", "premium outlets", "outlet village", "the outlet", "an outlet"]],
     "not": ["electric", "electrical", "power", "plug", "plugs", "socket", "sockets", "wiring", "usb", "gfci", "spark",
             "sparks", "charger", "media outlet", "news outlet", "creative outlet", "outlet for"] + _LIVE,
     "answers": [_outlet],
     "ask": "Which brands are you hoping to find?"},

    {"id": "shopping.trip.black_friday",
     "any": TIPS + PREP + ["prepare", "strategy", "strategies", "how do i", "how can i", "how should i", "best way",
                           "survive", "get the best deals", "best deals", "good deals", "worth it", "worth waiting",
                           "should i wait", "real deal", "real deals"],
     "also": [["black friday", "cyber monday", "boxing day", "prime day", "doorbuster", "doorbusters"]],
     "not": ["history", "origin", "origins", "why is it called", "why do they call", "why is black friday",
             "how did", "when did", "started", "what is black friday", "what is cyber monday", "mean", "means",
             "meaning", "ad leak", "work", "working", "shift", "employee", "employees"] + _LIVE,
     "answers": [_black_friday],
     "ask": "What's at the top of your list?"},

    {"id": "shopping.trip.holiday",
     "any": TIPS + PREP + ["early", "plan", "planning", "organized", "organised", "stay on budget", "on a budget",
                           "budget", "stress", "stressful", "stressed", "overwhelmed", "overwhelming", "save money",
                           "get it done", "get organized", "head start", "how do i", "how can i", "how should i"],
     "also": [["christmas shopping", "holiday shopping", "gift shopping", "xmas shopping", "present shopping",
               "shopping for christmas", "shopping for the holidays", "shopping for gifts", "christmas list",
               "holiday list"]],
     "not": ["ideas", "idea", "what to get", "what should i get", "what should i buy", "what to buy", "gift for",
             "gifts for", "present for", "presents for", "recommend", "suggest", "with kids", "with my kids",
             "with toddler"] + _LIVE,
     "answers": ["List everyone you're buying for with a budget per person, then start in October or November to "
                 "spread the cost and beat sold-out gifts and shipping cutoffs. Save big-ticket items for Black "
                 "Friday and Cyber Monday, order online by early December, and keep gift receipts together in one "
                 "folder."],
     "ask": "How many people are on your list?"},

    {"id": "shopping.trip.farmers_market",
     "any": TIPS + ["what should i bring", "what to bring", "what do i need", "bring", "first time", "what should i buy",
                    "what to buy", "what should i get", "what to look for", "what should i look for", "how do i shop",
                    "how to shop", "etiquette", "what to expect", "what should i expect", "in season", "worth buying",
                    "worth getting", "good to buy", "best things to buy", "what is good", "what is worth",
                    "get the best", "good deals", "best deals"],
     "also": [["farmers market", "farmers markets", "farmer market", "farmer markets", "farmer's market",
               "farmer's markets", "farmers' market", "farmers' markets", "greenmarket", "produce market",
               "farm stand", "farm stands", "farm market"]],
     "not": ["sell at", "selling at", "sell my", "vendor", "vendors at", "booth", "stall at", "start a"] + _LIVE,
     "answers": [_farmers],
     "ask": "Are you shopping for the week or for something special?"},

    {"id": "shopping.trip.flea_market",
     "any": TIPS + ["haggle", "haggling", "negotiate", "negotiating", "bargain", "bargaining", "barter",
                    "bartering", "lower price", "better price", "best price", "good deals", "best deals",
                    "get a deal", "great deals", "get a good deal", "first time", "what should i bring",
                    "what to bring", "what do i need", "how do i", "how can i"],
     "also": [["flea market", "flea markets", "swap meet", "swap meets", "garage sale", "garage sales", "yard sale",
               "yard sales", "estate sale", "estate sales", "tag sale", "tag sales", "rummage sale",
               "rummage sales", "car boot sale", "car boot sales", "antique market", "antiques market",
               "antique fair", "antique show", "vintage market", "junk shop", "junk shops"]],
     "not": ["host", "hosting", "having a", "have a", "throw a", "throwing a", "planning a", "plan a", "holding a",
             "hold a", "running a", "run a", "organizing a", "organize a", "our garage sale", "our yard sale",
             "sell at", "selling at", "my garage sale", "my yard sale",
             "our garage sale", "our yard sale", "my estate sale", "selling", "sell", "sell my", "price my",
             "price things", "price items", "pricing", "advertise", "signs"] + _LIVE,
     "answers": [_market],
     "ask": "What are you hoping to find?"},
]
