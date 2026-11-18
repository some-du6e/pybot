"""Buying choices that got a generic or wrong-topic reply in the #203 sweep: when dealers and phone makers
cut prices, store pickup, local shops, unwanted gift cards, mattress trials, paying strangers safely,
gift-card payment scams, late-night and emotional shopping, sale vs clearance, wedding dress shopping,
pricier shoes, what each holiday sale is good for, and cash-back cards.
"""

_EVENTS = (
    (("prime day", "prime big deal days", "prime early access"),
     "Prime Day, usually in July, is best for Amazon's own devices, like Echo speakers, Fire TV sticks, Kindles "
     "and Ring cameras, which often hit their lowest prices, plus headphones, small kitchen appliances and "
     "household basics. Check each deal's price history on CamelCamelCamel or Keepa first, since many 'deals' "
     "match earlier prices, and Target and Best Buy run rival sales the same week."),
    (("memorial day",),
     "Memorial Day sales are best for mattresses, big appliances like washers and fridges, grills, patio "
     "furniture and early summer clothes, often 20 to 40% off. TVs and laptops are usually cheaper around Black "
     "Friday, so wait on those if you can."),
    (("labor day",),
     "Labor Day sales are best for mattresses, big appliances, grills and patio furniture as summer ends, plus "
     "summer clothes on clearance and outgoing car models as dealers make room for next year's. It's also a good "
     "time for back-to-school laptops before prices climb again."),
    (("presidents day", "president s day", "presidents' day"),
     "Presidents Day sales are known for mattresses, furniture and big appliances, and winter coats and boots "
     "are deeply marked down as stores clear for spring. Car dealers often run good deals that weekend too."),
    (("fourth of july", "4th of july", "july 4th", "july fourth", "independence day"),
     "Fourth of July sales are good for mattresses, grills, patio furniture, appliances and summer clothes, "
     "and they overlap with Amazon's Prime Day, so electronics and small kitchen gadgets dip that month too."),
    (("singles day", "singles' day", "11 11"),
     "Singles Day on November 11 is the world's biggest online sale, mostly on Chinese sites like AliExpress "
     "and Tmall, with deep discounts on electronics, gadgets and clothes; many Western stores now run early "
     "Black Friday deals the same week."),
)
_EVENT_WORDS = [w for names, _ in _EVENTS for w in names]

_GOWN = ["wedding dress", "wedding dresses", "bridal gown", "bridal gowns", "wedding gown", "wedding gowns",
         "bridal dress", "bridal shop", "bridal salon", "bridal shops", "bridal salons"]


def _event(turn, ctx):
    for names, text in _EVENTS:
        if turn.has_any(names):
            return text
    return _EVENTS[0][1]


def _phone_wait(turn, ctx):
    if turn.has_any(("samsung", "galaxy")):
        return ("Samsung's Galaxy S phones come out in late January or February and the foldables in July, and "
                "older models drop in price right after, so if your phone still works, waiting until then gets you "
                "either the new model or last year's for less.")
    if turn.has_any(("pixel", "google phone")):
        return ("Google now launches new Pixel phones in August, and the previous models drop in price around "
                "then, so if your phone still works, waiting until late summer gets you the new one or last "
                "year's for less.")
    return ("If your phone still works, wait for September: Apple announces new iPhones in early to mid "
            "September, and the older models usually drop about $100 or get carrier deals then. If yours is "
            "broken or failing now, buy now; last year's model is often the best value.")


def _payment_safety(turn, ctx):
    if turn.has_any(("paypal",)):
        return ("Yes, if you pay with PayPal Goods and Services: the seller pays a small fee, and you get buyer "
                "protection, so you can get your money back if the item never arrives or isn't as described. Never "
                "use Friends and Family with strangers, since it has no protection, and be wary of any seller who "
                "insists on it.")
    return ("Treat Zelle, Venmo and Cash App like handing over cash: once sent, the money is very hard to get "
            "back, which is why scammers ask for them. Use them only with people you know; with strangers, pay "
            "in person after you've checked the item, or use PayPal Goods and Services or a credit card, which "
            "come with buyer protection.")


ENTRIES = [
    {"id": "shopping.choices.holiday_sale",
     "any": ["sale", "sales", "deal", "deals", "discount", "discounts", "on sale", "goes on sale", "go on sale",
             "good buy", "good buys", "good to buy", "worth buying", "what to buy", "what should i buy",
             "best things to buy", "best buys", "best deals", "bargains", "marked down"]
            + [w + " sale" for w in _EVENT_WORDS] + [w + " sales" for w in _EVENT_WORDS]
            + [w + " deals" for w in _EVENT_WORDS],
     "also": [_EVENT_WORDS],
     "not": ["bbq", "barbecue", "cookout", "party", "menu", "recipe", "recipes", "food", "parade", "history",
             "origin", "why do we", "fireworks", "work", "job", "shift", "closed", "open on", "hours",
             "prime video", "prime membership", "is amazon prime worth", "black friday", "cyber monday",
             "prepare", "get ready", "getting ready", "strategy", "how do i find", "real deals", "real deal"],
     "answers": [_event],
     "ask": ""},

    {"id": "shopping.choices.car_end_of_month",
     "any": ["end of the month", "end of month", "end of the year", "end of year", "end of the quarter",
             "last day of the month", "last week of the month", "month end", "year end", "model year",
             "new models come out", "next year s models", "quota", "quotas", "sales target", "sales targets"],
     "also": [["car", "cars", "new car", "used car", "vehicle", "truck", "suv", "minivan", "dealership",
               "dealerships", "car dealer", "car dealers"],
              ["buy", "buying", "purchase", "deal", "deals", "price", "cheapest", "dealer", "dealership", "dealers"]],
     "not": ["insurance", "rent", "rental", "sell my car", "selling my car", "trade in my", "car seat", "wash",
             "oil change", "tires", "battery"],
     "answers": ["It can help: dealers chase monthly, quarterly and yearly sales targets, so the last days of the "
                 "month, especially in March, June, September and December, are when salespeople bend most. Late "
                 "in the year, when next year's models arrive, is the best time of all for outgoing models. Get "
                 "price quotes from several dealers by email first, and negotiate the total price, not the "
                 "monthly payment."],
     "ask": ""},

    {"id": "shopping.choices.phone_wait",
     "any": ["wait for the new", "wait for the next", "should i wait", "worth waiting", "or wait", "wait until",
             "new model", "next model", "new one comes out", "new one to come out", "comes out", "come out",
             "release date", "launch", "launches", "launched", "hold off", "until the new", "new one launches"],
     "also": [["iphone", "iphones", "galaxy", "samsung phone", "pixel", "new phone", "phone", "phones"],
              ["wait", "waiting", "buy now", "should i buy", "upgrade", "when", "hold off", "buying"]],
     "not": ["case", "charger", "screen protector", "contract", "plan", "carrier", "game", "movie", "update",
             "ios update", "android update", "battery", "repair", "fix"],
     "answers": [_phone_wait],
     "ask": ""},

    {"id": "shopping.choices.store_pickup",
     "any": ["buy online pick up in store", "buy online and pick up", "pick up in store", "pickup in store",
             "in store pickup", "store pickup", "curbside pickup", "click and collect", "bopis", "order pickup",
             "drive up pickup", "order online and pick up"],
     "not": ["groceries delivered", "delivery driver"],
     "answers": ["You order and pay on the store's website or app, and staff set it aside, often within a few "
                 "hours, so you just grab it at a pickup counter, locker or curbside spot. It's free at most big "
                 "chains like Target, Walmart and Best Buy, skips shipping fees and waits, and confirms the item "
                 "is in stock before you drive over."],
     "ask": ""},

    {"id": "shopping.choices.local_shops",
     "any": ["local store", "local stores", "local shop", "local shops", "small business", "small businesses",
             "independent store", "independent stores", "independent shop", "independent shops", "mom and pop",
             "shop local", "shopping local", "buy local", "buying local", "small shops", "small stores",
             "local boutique", "local boutiques", "local bookstore", "local businesses"],
     "also": [["expensive", "more expensive", "cost more", "pricier", "prices", "price", "worth it", "why",
               "benefits", "support", "better", "cheaper", "matter", "difference"]],
     "not": ["start", "starting", "open a", "opening a", "my shop", "my store", "my business", "run a",
             "marketing", "loan", "hire", "hiring", "job", "work at", "sell my", "selling my"],
     "answers": ["Not always: on everyday items they're often within a few dollars, and they win on advice, "
                 "repairs, local produce and things big chains don't stock. They do charge more on mass-market "
                 "goods, since they buy in smaller amounts. More of your money also stays nearby: studies find "
                 "local shops recirculate about three times as much of each dollar in the community as chains."],
     "ask": ""},

    {"id": "shopping.choices.gift_card_sell",
     "any": ["gift card", "gift cards", "giftcard", "giftcards"],
     "also": [["sell", "selling", "trade", "trade in", "swap", "exchange", "cash", "cash out", "unwanted",
               "never use", "will not use", "do not want", "do not need", "get rid of", "turn into cash",
               "money for"]],
     "not": ["pay with", "wants me to pay", "asked me to pay", "scam", "steal", "stolen", "hacked", "balance check",
             "expire", "expired", "give as a gift", "gift for", "idea", "ideas"],
     "answers": ["Yes: sites like CardCash and Raise buy unwanted gift cards for about 70 to 90% of their value, "
                 "depending on the store, and some supermarket kiosks take them too. You can also swap it with a "
                 "friend, regift it, or use it on something you'd buy anyway. In a few states, like California, "
                 "you can cash out a small leftover balance (under $10) at the register."],
     "ask": ""},

    {"id": "shopping.choices.gift_card_scam",
     "any": ["gift card", "gift cards", "itunes card", "itunes cards", "steam card", "steam cards",
             "google play card", "google play cards", "apple card", "giftcard", "giftcards"],
     "also": [["wants me to pay", "asked me to pay", "asking me to pay", "wants me to send", "asked me to send",
               "asking me to send", "told me to pay", "told me to buy", "only accepts", "only accept",
               "only takes", "only take", "insists", "insisted", "pay with gift", "pay in gift", "pay by gift",
               "paying with gift", "payment in gift", "send them", "read the numbers", "the codes"]],
     "answers": ["No, that's a classic scam: real sellers, companies and government agencies never ask to be paid "
                 "in gift cards, because once you share the codes the money is gone and can't be traced or "
                 "refunded. Stop replying and don't send anything. If you already shared codes, call the card's "
                 "company right away and report it at ReportFraud.ftc.gov."],
     "ask": ""},

    {"id": "shopping.choices.mattress_trial",
     "any": ["mattress", "mattresses"],
     "also": [["return", "returns", "returning", "send back", "send it back", "trial", "sleep trial",
               "money back", "do not like", "hate", "too firm", "too soft", "regret", "after sleeping"]],
     "not": ["recycle", "dispose", "get rid of", "dump", "donate", "topper"],
     "answers": ["Usually, yes: most online brands give you a sleep trial, like Casper's and Purple's 100 nights "
                 "or Nectar's full year, and many stores offer similar windows. Many ask you to sleep on it for "
                 "about 30 nights first, since your body needs time to adjust, and some charge a return or pickup "
                 "fee, so check the trial terms and keep a mattress protector on to keep the warranty valid."],
     "ask": ""},

    {"id": "shopping.choices.payment_safety",
     "any": ["paypal", "venmo", "zelle", "cash app", "cashapp"],
     "also": [["safe", "safely", "safest", "secure", "scam", "scammed", "protect", "protection", "stranger",
               "strangers", "marketplace", "craigslist", "seller", "buying from", "trust", "risky"]],
     "not": ["send money abroad", "fees for", "business account", "taxes", "hacked my account", "password"],
     "answers": [_payment_safety],
     "ask": ""},

    {"id": "shopping.choices.night_shopping",
     "any": ["late at night", "at night", "middle of the night", "when i can not sleep", "in bed", "midnight",
             "after midnight", "when i am bored", "when i am sad", "when i am stressed", "when i am lonely",
             "when stressed", "when bored", "when sad", "when i am tired", "when i am anxious"],
     "also": [["buying things", "buy things", "online shopping", "shopping online", "shop online",
               "ordering things", "order things", "buying stuff", "buy stuff", "add to cart", "adding to cart",
               "impulse", "spending money", "spend money", "spending too much", "overspending", "overspend",
               "shopping apps", "online orders"],
              ["keep", "always", "habit", "stop", "break", "can not stop", "too much", "every night", "end up",
               "find myself", "addicted", "problem"]],
     "not": ["groceries delivered", "food delivery", "doordash", "uber eats", "snack", "snacks", "eating"],
     "answers": ["Add friction: delete your saved cards and log out of shopping apps so buying takes effort, move "
                 "them off your home screen and turn off sale notifications. Leave anything you want in the cart "
                 "until the next afternoon, since most late-night or low-mood wants fade by then, and put the "
                 "phone away an hour before bed to cut the scrolling that starts it."],
     "ask": ""},

    {"id": "shopping.choices.retail_therapy",
     "any": ["retail therapy", "shopping to feel better", "shop to feel better", "emotional spending",
             "emotional shopping", "stress shopping", "stress spending", "boredom shopping", "shopping addiction",
             "addicted to shopping", "compulsive shopping", "compulsive buying", "compulsive spending",
             "shopaholic"],
     "answers": ["A little isn't harmful: small treats can lift your mood and give a sense of control. It becomes "
                 "a problem when you shop to escape feelings often, spend more than you planned, hide purchases "
                 "or feel guilty afterward. Try a 24-hour wait before buying, a set monthly fun budget, and other "
                 "quick lifts like a walk or a call with a friend; if it feels out of control, a therapist can "
                 "help."],
     "ask": ""},

    {"id": "shopping.choices.sale_vs_clearance",
     "any": ["clearance", "clearance sale", "clearance rack", "clearance section", "clearance items"],
     "also": [["sale", "sales", "difference", "vs", "versus", "mean", "means", "meaning", "what is"]],
     "not": ["airport", "security clearance", "height", "ground clearance", "tax", "customs"],
     "answers": ["A sale is a temporary price cut on regular stock, which usually goes back up afterward. "
                 "Clearance is a final markdown on things the store is discontinuing or replacing, so the price "
                 "keeps dropping until it's gone, often 50 to 75% off, but sizes and colors are hit and miss and "
                 "many stores won't take clearance items back."],
     "ask": ""},

    {"id": "shopping.choices.wedding_dress",
     "any": _GOWN + ["how far ahead", "how far in advance", "how early", "how long before", "how many months",
                     "start looking", "start shopping", "when should i start", "months before", "months ahead"],
     "also": [_GOWN,
              ["shop", "shopping", "buy", "buying", "find", "choose", "choosing", "pick", "look for", "looking for",
               "start", "when should i", "how far", "how early", "how long before", "tips", "first appointment"]],
     "not": ["guest", "attend", "attending", "wear to a wedding", "going to a wedding", "invited",
             "mother of the bride", "bridesmaid", "bridesmaids", "clean", "cleaning", "preserve", "sell my",
             "selling my", "donate", "alter my", "history"],
     "answers": ["Start 9 to 12 months before the wedding, since made-to-order gowns take 4 to 6 months plus 2 to "
                 "3 months of alterations. Set a budget that includes alterations and the veil, book two or "
                 "three bridal shop appointments, bring one or two people whose taste you trust, and try a few "
                 "silhouettes, like A-line, ball gown and sheath, even ones you think you won't like."],
     "ask": "Do you have a style in mind yet?"},

    {"id": "shopping.choices.shoes_worth_price",
     "any": ["more expensive", "expensive", "pricier", "cheap", "cheaper", "spend more", "pay more", "invest in",
             "quality", "designer", "high end", "budget"],
     "also": [["shoes", "shoe", "boots", "dress shoes", "leather shoes", "work boots"],
              ["worth", "worth it", "difference", "better", "last longer", "really", "justify"]],
     "not": ["running shoes", "running shoe", "sneakers", "trainers", "kids", "toddler", "baby", "clean",
             "cleaning", "polish", "stretch", "smell", "size", "sizes", "return"],
     "answers": ["Often, yes, for shoes you wear a lot: better pairs use leather that molds to your feet, sturdier "
                 "soles and stitched construction that a cobbler can resole, so a $200 pair worn for years costs "
                 "less per wear than $40 pairs replaced every season. For trendy styles, cheap is fine. Fit "
                 "matters more than price, so try them on late in the day."],
     "ask": ""},

    {"id": "shopping.choices.cashback_card",
     "any": ["credit card", "credit cards", "rewards card", "rewards cards", "cash back card", "cashback card"],
     "also": [["cash back", "cashback", "rewards", "points", "miles"],
              ["grocery", "groceries", "supermarket", "supermarkets", "food", "gas", "shopping", "everyday",
               "best", "which", "what"]],
     "not": ["pay off", "debt", "interest", "minimum payment", "credit score", "fraud", "stolen", "lost my",
             "travel insurance"],
     "answers": ["For groceries, look for a card that pays 3 to 6% at supermarkets: the Blue Cash Preferred from "
                 "American Express gives 6% on up to $6,000 a year at US supermarkets for a $95 annual fee, and the "
                 "Amex Gold earns 4x points. If you'd rather keep one simple card, a flat 2% card like the Citi Double Cash works "
                 "everywhere. Only pay off the full balance each month, or the interest wipes out the rewards."],
     "ask": ""},

    {"id": "shopping.choices.costco_vs_sams",
     "any": ["costco", "sam s club", "sam's club", "sams club", "bj s", "bj's", "bjs"],
     "also": [["difference", "vs", "versus", "compare", "comparison", "better", "or", "which", "cheaper"]],
     "answers": ["Costco's basic membership is $65 a year and Sam's Club's $50, and both sell bulk groceries, gas, "
                 "tires and household goods. Costco is known for its Kirkland Signature brand, better meat and "
                 "produce and a very generous return policy, while Sam's Club is cheaper to join, has more stores "
                 "in smaller towns and lets you skip the line with Scan & Go in its app. Pick the one closer to "
                 "you, since either pays off only if you go often."],
     "ask": ""},

    {"id": "shopping.choices.overspend_friends",
     "any": ["overspend", "overspending", "spend too much", "spending too much", "spend more than i",
             "blow my budget", "go over budget", "over budget", "end up buying", "buy too much", "spend a lot"],
     "also": [["with friends", "with my friends", "friends", "friend", "peer pressure", "group", "girls trip"],
              ["shopping", "shop", "mall", "stores", "go out", "going out"]],
     "answers": ["Set a limit before you go and bring only that much on a debit card or in cash, leaving credit "
                 "cards at home. Tell your friends you're saving, since most will back you, and suggest lunch or "
                 "window shopping instead of a full haul. For anything over a set amount, use a 24-hour rule: if "
                 "you still want it tomorrow, you can go back for it."],
     "ask": ""},

    {"id": "shopping.choices.toddler_store",
     "any": ["toddler", "toddlers", "two year old", "2 year old", "three year old", "3 year old", "little one",
             "preschooler", "my son", "my daughter", "my kids", "my kid", "the kids"],
     "also": [["grocery", "groceries", "grocery store", "supermarket", "store", "shopping", "target", "walmart",
               "errands", "costco"],
              ["meltdown", "meltdowns", "melting down", "melt down", "tantrum", "tantrums", "behave", "behaved",
               "keep him", "keep her", "keep them", "crying", "screaming", "run off", "runs off", "entertained",
               "occupied", "calm", "bored"]],
     "not": ["begs", "beg", "begging", "toys", "candy", "lost", "wanders off", "wandered off", "missing"],
     "answers": ["Go when they're fed and rested, right after a nap or snack, and keep the trip short with a "
                 "list. Give them a job, like holding the list, finding the bananas or putting things in the "
                 "cart, bring a snack and a small toy, and praise good behavior as you go. If a meltdown starts, "
                 "stay calm, step somewhere quiet for a minute, then carry on or leave the cart and try again "
                 "another day."],
     "ask": ""},
]
