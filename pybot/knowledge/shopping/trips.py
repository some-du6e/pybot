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

    {"id": "shopping.trip.outlet",
     "any": TIPS + ["worth it", "worth going", "really cheaper", "cheaper", "good deals", "best deals", "look out for",
                    "watch out for", "what to know", "is it worth", "save money", "saving money", "real deal",
                    "real deals", "lower quality", "same quality", "quality"],
     "also": [["outlet mall", "outlet malls", "outlet store", "outlet stores", "outlet center", "outlet centers",
               "outlet centre", "outlet shopping", "outlet shop", "outlet shops", "outlets", "factory outlet",
               "factory outlets", "premium outlets", "outlet village"]],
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
     "not": ["host", "hosting", "having a", "have a", "throw a", "throwing a", "my garage sale", "my yard sale",
             "our garage sale", "our yard sale", "my estate sale", "selling", "sell", "sell my", "price my",
             "price things", "price items", "pricing", "advertise", "signs"] + _LIVE,
     "answers": [_market],
     "ask": "What are you hoping to find?"},
]
