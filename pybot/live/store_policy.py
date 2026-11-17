"""Store-policy asks, put to us as if we were the store: "Do you offer gift wrapping / price matching /
student discounts / financing / installation?", "What payment methods do you accept?". Each says what
big stores typically do, so the answer is useful even though we are not the store; asks that name no
policy below keep shop.offer's pointer (pybot/live/shopping.py).

The policy is the `any` (matched on the ask clause first, so "I'm a student. Do you offer financing?"
gets financing) and the store-directed ask is an `also` group, which also lets these entries outrank
shop.offer, which has none.
"""

# The ask, worded to the store.
ASK = [[r"do you (?:offer|sell|carry|stock|accept|provide|price match|take|do|have)",
        r"does (?:the store|the shop|it|your store) (?:offer|accept|take|do|have)",
        r"do (?:stores|most stores|shops|they) (?:offer|accept|take|do)",
        r"what \w+(?: \w+)? do you (?:have|offer|sell|carry|provide|accept|take)",
        r"can i (?:pay|use|get)", r"is there (?:a|an|any)"]]

# Places whose tickets, fares or memberships are not a shop's policy.
NOT_SHOP = [r"museums?", r"zoos?", r"aquariums?", r"movies?", r"cinemas?", r"theaters?", r"theatres?", r"tickets?",
            r"concerts?", r"bus", r"buses", r"trains?", r"subway", r"metro", r"transit", r"fares?", r"taxi", r"uber",
            r"lyft", r"tolls?", r"parking", r"flights?", r"airlines?", r"hotels?", r"gyms?", r"admission",
            r"theme parks?", r"amusement parks?", r"ski", r"restaurants?", r"abroad", r"overseas"]

NEEDS = [
    {"id": "shop.offer_gift_wrap",
     "any": [r"gift ?wrap\w*", r"wrap (?:it|gifts?|presents?|them)", r"wrapping"],
     "also": ASK,
     "not": NOT_SHOP,
     "answers": [
         "Many stores do: Nordstrom, Macy's and Apple wrap gifts at the register or service desk, often free or for "
         "a few dollars, and Amazon, Target and most online shops add a gift-wrap option at checkout. Many malls "
         "also run a holiday wrapping station, sometimes for charity.",
     ]},
    {"id": "shop.offer_price_match",
     "any": [r"price match\w*", r"match (?:a |the )?(?:lower |competitor'?s? |better )?prices?",
             r"beat (?:a |the )?prices?", r"price adjustments?", r"price protection"],
     "also": ASK,
     "not": NOT_SHOP,
     "answers": [
         "Many big retailers do: Best Buy and Target match identical items from major competitors like Amazon, and "
         "Target also refunds the difference if its own price drops within 14 days. Bring the competitor's live "
         "listing on your phone, and check the store's price-match page, since marketplace sellers and doorbuster "
         "deals are usually excluded.",
     ]},
    {"id": "shop.offer_student",
     "any": [r"students?", r"student discounts?", r"education (?:pricing|discounts?)", r"teachers?",
             r"teacher discounts?", r"college discounts?"],
     "also": ASK,
     "not": NOT_SHOP + [r"loans?", r"housing", r"tutoring", r"lessons?", r"class(?:es)?"],
     "answers": [
         "Many do, especially for tech: Apple, Dell, HP, Lenovo, Microsoft and Samsung have education pricing for "
         "college students and teachers, and Amazon Prime Student is half price. UNiDAYS and Student Beans list "
         "verified student discounts at stores like ASOS, Nike and Adidas, and plenty of local shops take 10% off "
         "if you show a student ID.",
     ]},
    {"id": "shop.offer_discounts",
     "any": [r"military discounts?", r"veterans? discounts?", r"senior discounts?", r"seniors? days?", r"aarp",
             r"first responders? discounts?", r"nurses? discounts?", r"military", r"veterans?"],
     "also": ASK,
     "not": NOT_SHOP,
     "answers": [
         "Many stores do: Home Depot, Lowe's, Under Armour and Apple give military and veteran discounts, often "
         "10%, and many pharmacies and stores like Kohl's and Ross have senior days with 10 to 20% off, usually from "
         "age 55 or 60. It always pays to ask at checkout, since a lot of discounts aren't advertised.",
     ]},
    {"id": "shop.offer_financing",
     "any": [r"financing", r"finance (?:options?|plans?|it)", r"payment plans?", r"installments?", r"instalments?",
             r"monthly payments?", r"pay (?:it )?(?:off )?over time", r"layaway", r"0 percent", r"zero percent",
             r"no interest"],
     "also": ASK,
     "not": NOT_SHOP + [r"class(?:es)?", r"courses?", r"degree", r"mortgage", r"student loans?"],
     "answers": [
         "Many big stores do: store cards from Best Buy, Home Depot, Lowe's and furniture chains often give 6 to 24 "
         "months at 0% on large purchases, and Affirm, Klarna and Afterpay split payments at checkout online. Watch "
         "for deferred interest: if the balance isn't paid in full when the promo ends, all the back interest is "
         "added at once.",
     ]},
    {"id": "shop.offer_install",
     "any": [r"install(?:ation|ations|ing|ed|s)?", r"set ?up", r"setup", r"assembl(?:y|e|ing|ed)", r"haul ?away",
             r"mount(?:ing|ed)?", r"remove (?:my |the )?old", r"take (?:away )?(?:my |the )?old"],
     "also": ASK,
     "not": NOT_SHOP + [r"apps?", r"software", r"email", r"account", r"wifi", r"printer driver"],
     "answers": [
         "Most big appliance and TV sellers do: Best Buy (Geek Squad), Home Depot and Lowe's offer delivery, "
         "installation, TV mounting and haul-away of your old appliance, usually for a fee that's sometimes waived "
         "over a minimum spend, and IKEA arranges furniture assembly through TaskRabbit. Book it when you buy, since "
         "slots fill up.",
     ]},
    {"id": "shop.offer_payment",
     "any": [r"payment (?:methods?|options?|types?)", r"forms? of payment", r"ways to pay", r"paypal", r"apple pay",
             r"google pay", r"credit cards?", r"debit cards?", r"cash", r"checks?", r"klarna", r"afterpay", r"venmo",
             r"amex", r"american express", r"discover", r"visa", r"mastercard", r"contactless"],
     "also": ASK,
     "not": NOT_SHOP + [r"cash back", r"cashback", r"gift cards?", r"credit card rewards", r"visa application",
                        r"travel visa", r"student visa", r"work visa"],
     "answers": [
         "Most stores take Visa, Mastercard, American Express and Discover, debit cards and contactless Apple Pay or "
         "Google Pay, and most online shops add PayPal and pay-later options like Klarna or Afterpay. The payment "
         "logos at checkout or at the bottom of a store's website show exactly what it accepts.",
     ]},
    {"id": "shop.offer_loyalty",
     "any": [r"loyalty (?:programs?|cards?|rewards|clubs?|points)", r"rewards? (?:programs?|cards?|points|clubs?)",
             r"reward points", r"points (?:programs?|cards?|system)", r"members? (?:programs?|clubs?|cards?|rewards)",
             r"vip (?:programs?|clubs?)", r"loyalty"],
     "also": ASK,
     "not": NOT_SHOP + [r"credit card rewards", r"miles"],
     "answers": [
         "Most big chains have a free one: Target Circle, Sephora Beauty Insider, Starbucks Rewards and Nordstrom's "
         "Nordy Club give points, birthday perks and member-only sales, and some add a paid tier or a store card with "
         "extra discounts. Sign up at checkout or in the store's app; it's worth it anywhere you shop often.",
     ]},
    {"id": "shop.offer_gift_cards",
     "any": [r"gift cards?", r"gift certificates?", r"e ?gift cards?", r"egift cards?"],
     "also": ASK,
     "not": NOT_SHOP + [r"balance", r"expire\w*", r"lost"],
     "answers": [
         "Almost every store sells gift cards, at the register and online as e-gift cards you can email or text, and "
         "supermarkets and pharmacies stock cards for hundreds of other stores and restaurants. Visa and Mastercard "
         "prepaid gift cards work almost anywhere but carry a purchase fee of about $4 to $7.",
     ]},
    {"id": "shop.offer_alterations",
     "any": [r"alterations?", r"altering", r"tailoring", r"hem(?:s|med|ming)?"],
     "also": ASK,
     "not": NOT_SHOP,
     "answers": [
         "Many department and suit stores do: Nordstrom offers basic alterations on clothes it sells, often free on "
         "full-price items, and Men's Wearhouse and Jos. A. Bank hem and tailor suits they sell. Otherwise a local "
         "tailor or dry cleaner hems trousers for about $15 to $30.",
     ]},
    {"id": "shop.offer_warranty",
     "any": [r"warrant(?:y|ies)", r"extended warrant(?:y|ies)", r"protection plans?", r"guarantees?"],
     "also": ASK,
     "not": NOT_SHOP + [r"price match\w*", r"money back guarantee", r"satisfaction guarantee"],
     "answers": [
         "Most electronics and appliances come with the maker's warranty, usually one year, and stores like Best Buy, "
         "Amazon and Target sell extended protection plans on top. Those plans rarely pay off except for phones and "
         "laptops you carry around, and many credit cards add an extra year of warranty for free.",
     ]},
    {"id": "shop.offer_free_returns",
     "any": [r"free returns?", r"free return shipping", r"free exchanges?", r"returns? for free",
             r"return (?:it|them) for free", r"pay for return shipping", r"return shipping"],
     "also": ASK,
     "not": NOT_SHOP + [r"tax returns?", r"exchange rates?", r"return trip", r"return flight"],
     "answers": [
         "Many big online stores do, at least for clothes: Zappos, Nordstrom and Amazon (on most items) take returns "
         "free by mail or at a drop-off point, while others deduct a few dollars for the label or give free returns "
         "only in store. The returns page on the website shows the window, usually 30 days, and how to start one.",
     ]},
]
