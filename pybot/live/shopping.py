"""Live shopping and business asks: sales now, opening hours, stock and sizes, return and
shipping policies, ticket availability, admission prices, what a business offers, and
prices that move daily (exchange rates, stocks, crypto) plus today's news."""

NEEDS = [
    {"id": "shop.sales",
     "any": [r"sales?", r"on sale", r"deals?", r"discounts?", r"promo\w*", r"black friday", r"prime day",
             r"coupons? (?:today|right now|this week)"],
     "not": [r"sales (?:job|jobs|pitch|pitches|team|career|rep|manager|call|calls|skills)", r"yard sales?",
             r"garage sales?", r"bake sales?"],
     "answers": [
         "I can't see live prices, but the store's deals page and price trackers like CamelCamelCamel or Honey show "
         "current discounts and whether a price is really low. For electronics, the biggest sales usually come around "
         "Black Friday, Amazon Prime Day in July and back-to-school season.",
     ]},
    {"id": "shop.hours",
     "any": [r"open", r"opening hours", r"closing time", r"business hours", r"store hours", r"hours of operation",
             r"what time does (?:the )?\w+(?: \w+){0,5} (?:open|close)", r"when does (?:the )?\w+(?: \w+){0,5} (?:open|close)",
             r"still open", r"open late", r"open yet", r"closed", r"visiting hours",
             r"open (?:on )?(?:mondays?|tuesdays?|wednesdays?|thursdays?|fridays?|saturdays?|sundays?|holidays?|weekends)"],
     "not": [r"open (?:a|an|my|the) (?:account|business|jar|bottle|file|door|window|app|bank account)",
             r"open to", r"open minded", r"open up", r"open floor", r"open relationship", r"opening a",
             r"open source", r"(?:job|jobs|position|positions|vacancy|vacancies|job posting|job opening|job openings)"],
     "answers": [
         "Hours vary by location and change on holidays, so the place's own website or its Google Maps listing shows "
         "today's opening hours. If it matters, a quick call confirms it, since online hours aren't always updated "
         "for holidays.",
     ]},
    {"id": "shop.stock",
     "any": [r"in stock", r"out of stock", r"back in stock", r"(?:have|got|carry|stock) (?:this|these|that|it|them|one|any)(?: \w+){0,2} in (?:a |an |my )?(?:size|small|medium|large|xl|xs|extra|petite)",
             r"in my size", r"sold out"],
     "not": [r"tickets?", r"concerts?", r"shows?", r"games?"],
     "answers": [
         "I can't check a store's stock, but the product page usually shows which sizes and colors are available, and "
         "many stores let you check a nearby shop's stock or reserve an item for pickup. If yours is gone, sign up for "
         "a back-in-stock alert.",
     ]},
    {"id": "shop.returns",
     "any": [r"return policy", r"returns policy", r"refund policy", r"exchange policy", r"return (?:it|this|them|a|an|my|the)",
             r"returns?", r"refunds?", r"exchange (?:it|this|them|a|an|my|the)"],
     "not": [r"exchange rates?", r"tax returns?", r"return trip", r"return flight", r"return to work"],
     "answers": [
         "Return policies vary by store, so check the returns page on their website or your order confirmation email, "
         "though many give 30 days for unworn items with the tags on. For online orders, start the return from your "
         "account, since many stores give a free label or let you drop it off at a shop.",
     ]},
    {"id": "shop.shipping",
     "any": [r"shipping", r"ship", r"delivery (?:options|times?|fees?|costs?|charges?)", r"deliver", r"free shipping",
             r"how long (?:does|will) (?:it|delivery|shipping) take"],
     # "What shipping options are there?" is a list ask: the examples module names them.
     "not": [r"options", r"grocery", r"groceries", r"food delivery", r"meal", r"meals", r"restaurants?", r"pizza",
             r"ships", r"cruise"],
     "answers": [
         "Most online stores offer standard shipping (about 3 to 7 business days, often free over a minimum spend), "
         "express shipping (1 to 2 days) and sometimes in-store pickup. The store's shipping page or the checkout "
         "shows the exact options and costs for your order.",
     ]},
    {"id": "shop.tickets",
     "any": [r"tickets?", r"sold out", r"(?:get|buy|book) (?:seats?|tickets?)", r"presale"],
     "not": [r"bus", r"train", r"subway", r"metro", r"tram", r"ferry", r"plane", r"flights?", r"airline\w*", r"speeding",
             r"parking tickets?", r"museum", r"admission", r"amusement", r"theme park", r"zoo", r"aquarium",
             r"how much", r"price", r"prices", r"cost"],
     "answers": [
         "I can't check or sell tickets, but the artist's or venue's official site links to the real seller, usually "
         "Ticketmaster or AXS, and shows what's left. If it's sold out, use the official resale exchange rather than "
         "strangers online, since fake tickets are common.",
     ]},
    {"id": "shop.tickets_left",
     # "Are there any available?" is about tickets only when the message is about an event.
     "any": [r"any (?:available|left)"],
     "also": [[r"concerts?", r"shows?", r"games?", r"seats?", r"tickets?", r"events?", r"festivals?", r"gigs?", r"match(?:es)?",
               r"performances?", r"plays?", r"musicals?", r"tours?"]],
     "not": [r"bus", r"train", r"subway", r"metro", r"tram", r"ferry", r"plane", r"flights?", r"airline\w*", r"speeding",
             r"parking tickets?", r"museum", r"admission", r"amusement", r"theme park", r"zoo", r"aquarium",
             r"how much", r"price", r"prices", r"cost"],
     "answers": [
         "I can't check or sell tickets, but the artist's or venue's official site links to the real seller, usually "
         "Ticketmaster or AXS, and shows what's left. If it's sold out, use the official resale exchange rather than "
         "strangers online, since fake tickets are common.",
     ]},
    {"id": "shop.admission",
     "any": [r"admission", r"admission price", r"entry (?:fee|price|cost)", r"entrance fee", r"tickets? (?:cost|prices?)",
             r"price of (?:the )?tickets?", r"how much (?:are|is|do|does) (?:the )?(?:tickets?|admission|entry|it cost to get in)",
             r"how much does it cost to (?:get in|go|visit|enter)", r"(?:cost|costs|price) to get (?:in|into)",
             r"how much (?:is|does) it cost to get (?:in|into)", r"free (?:to (?:attend|get in|enter|go|watch|visit))",
             r"(?:is|are) (?:the |it |this )?(?:\w+ ){0,2}free (?:this|today|tonight|tomorrow|on|to)"],
     "not": [r"bus", r"train", r"subway", r"metro", r"tram", r"ferry", r"plane", r"flights?", r"airline\w*",
             # college admission is not a ticket: "rolling admission", "applying for admission"
             r"rolling", r"colleges?", r"universit\w*", r"apply\w*", r"applicat\w*", r"admitted",
             r"(?:law|med|medical|grad|graduate|business|nursing) school",
             # a standing floor, not a price: "general admission or reserved seats?" (modules/venues.py)
             r"general admission",
             # parks, concerts and festivals have typical prices in the venues cost cells (modules/venues.py)
             r"(?:amusement|theme|water) ?parks?", r"waterparks?", r"disney\w*", r"universal studios", r"six flags",
             r"concerts?", r"music festivals?"],
     "answers": [
         "Prices change by date and age group, so the official website has the current price, and booking online ahead "
         "is often cheaper than paying at the gate. Ask about student, senior, family or membership deals, and look "
         "for free-entry days.",
     ]},
    {"id": "shop.offer",
     "any": [r"do you (?:offer|sell|carry|stock|accept|provide|price match)", r"what \w+(?: \w+)? do you (?:have|offer|sell|carry|provide)"],
     "not": [r"class", r"classes", r"shipping", r"ship", r"deliver\w*"],
     "answers": [
         "I'm not a store, so I can't say what a particular shop offers, but its FAQ or help page, usually linked at the "
         "bottom of its website, or its customer service chat will have the answer. Calling is quickest if you need to "
         "know before you go.",
     ]},
    {"id": "shop.order",
     # "Track my steps / runs / progress" is a fitness ask, not an order: tracking needs a parcel word.
     "any": [r"where is my (?:order|package|parcel|delivery|refund)",
             r"track (?:my|an|the|a) (?:order|orders|package|packages|parcel|parcels|delivery|deliveries|refund|shipment"
             r"|shipments|purchase|purchases|return)", r"tracking (?:number|numbers|info|information|link|code|details"
             r"|page|status)", r"(?:order|package|parcel|shipment|delivery) tracking", r"status of my",
             r"when will my (?:order|package|parcel|delivery|refund)", r"my (?:order|package|parcel|delivery|refund)"],
     "answers": [
         "I can't see your order, but the confirmation email or your account on the store's website has a tracking "
         "link with the latest status. If it shows delivered but isn't there, check around your door and with "
         "neighbors, then contact the seller, since they handle replacements and refunds.",
     ]},
    {"id": "book.hotel",
     "any": [r"book", r"reserve", r"reservation", r"booking"],
     "also": [[r"hotels?", r"rooms?", r"airbnb", r"stay", r"motel", r"hostel"]],
     # "Should we book a hotel or an Airbnb?" asks which to pick, not for a booking.
     "not": [r"(?:hotels?|airbnbs?|hostels?|motels?|apartments?|rentals?|resorts?) or (?:an? |the )?(?:hotels?|airbnbs?"
             r"|hostels?|motels?|apartments?|vacation rentals?|holiday rentals?|rentals?|resorts?|vrbo)"],
     "answers": [
         "I can't make bookings, but Booking.com, Expedia or the hotel's own website let you compare rooms and book "
         "in a few minutes. Booking direct with the hotel sometimes gets you a better rate or free cancellation.",
     ]},
    {"id": "book.restaurant",
     "any": [r"book", r"reserve", r"reservation", r"booking"],
     "also": [[r"tables?", r"restaurants?", r"dinner", r"lunch", r"brunch",
               r"for (?:two|three|four|five|six|eight|ten|\d+)(?: people)?"]],
     "answers": [
         "I can't make reservations, but OpenTable, Resy or the restaurant's own website let you book a table, and "
         "calling directly often turns up a spot the apps don't show, especially for large groups.",
     ]},
    {"id": "book.flight",
     "any": [r"book", r"reserve", r"booking", r"buy"],
     "also": [[r"flights?", r"plane tickets?", r"airline", r"fly"]],
     "answers": [
         "I can't book flights, but Google Flights or Skyscanner compare fares across airlines for your dates. "
         "Booking on the airline's own site makes changes and refunds easier if your plans shift.",
     ]},
    {"id": "book.appointment",
     "any": [r"book", r"make (?:a |me a )?appointment", r"schedule (?:a|an|me a|my)", r"booking"],
     "also": [[r"appointments?", r"doctor", r"dentist", r"haircut", r"vet", r"checkup", r"check up", r"salon"]],
     "answers": [
         "I can't book appointments, but most clinics and salons take bookings on their website, through an app like "
         "Zocdoc, or by phone. Early-morning and midweek slots are usually the easiest to get.",
     ]},
    {"id": "book.general",
     "any": [r"(?:can|could|would|will) you (?:please )?(?:help me )?(?:book|reserve|order|buy)",
             r"make (?:a |me a )?(?:reservation|booking)"],
     "answers": [
         "I can't make bookings or place orders myself, but the business's own website or app, or a quick phone "
         "call, is the fastest way to do it, and they can confirm prices and availability on the spot.",
     ]},
    {"id": "money.exchange",
     "any": [r"exchange rates?", r"conversion rate", r"(?:dollars?|euros?|pounds?|yen|pesos?) (?:to|into|in) (?:dollars?|euros?|pounds?|yen|pesos?)"],
     "answers": [
         "Rates move all day, so Google, XE.com or your bank's app shows today's rate. When you change money or pay by "
         "card abroad, compare what you're offered with that mid-market rate, and skip airport exchange desks, which "
         "usually charge the most.",
     ]},
    {"id": "money.stocks",
     "any": [r"stock price", r"share price", r"stock market", r"stocks?", r"shares", r"dow", r"s and p 500", r"nasdaq"],
     "not": [r"in stock", r"out of stock", r"back in stock", r"stock up"],
     "answers": [
         "Prices move all day, so Google Finance, Yahoo Finance or your brokerage app shows the live quote and today's "
         "change. If you're investing for the long term, a single day's move matters far less than the company's "
         "results over years.",
     ]},
    {"id": "money.crypto",
     "any": [r"bitcoin", r"crypto\w*", r"ethereum", r"dogecoin"],
     "answers": [
         "Crypto prices move around the clock, so CoinMarketCap, CoinGecko or your exchange's app shows the live price. "
         "Prices can swing 10% or more in a day, so only put in money you can afford to lose.",
     ]},
    {"id": "news.general",
     "any": [r"news", r"headlines", r"current events", r"what happened today"],
     "answers": [
         "I can't see today's news, but AP News, Reuters and the BBC give quick, reliable summaries, and your local "
         "paper's website covers what's happening near you. Most news apps let you turn on alerts for just the topics "
         "you care about.",
     ]},
]
