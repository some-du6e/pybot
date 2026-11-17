"""Popularity of foods, drinks, travel and everyday trends (format in pybot/modules/popular.py)."""

POPULAR = [
    {"id": "sushi", "names": [r"sushi"],
     "text": "Yes, sushi is popular around the world: there are thousands of sushi restaurants in the US alone, and "
             "you'll find it in supermarkets from London to São Paulo."},
    {"id": "italian_food", "names": [r"italian (?:food|cuisine|cooking|dishes|restaurants?)"],
     "text": "Yes, Italian is one of the most popular cuisines in the world, often ranked number one in global surveys, "
             "and pizza and pasta are favorites almost everywhere."},
    {"id": "mexican_food", "names": [r"mexican (?:food|cuisine|cooking|dishes|restaurants?)", r"tacos?", r"burritos?"],
     "text": "Yes, Mexican food is one of the most popular cuisines in the US and far beyond: tacos, burritos and "
             "guacamole are everyday favorites, and traditional Mexican cuisine is on UNESCO's cultural heritage list."},
    {"id": "japanese_food", "names": [r"japanese (?:food|cuisine|cooking|dishes|restaurants?)", r"ramen"],
     "text": "Yes, Japanese food is popular worldwide: sushi, ramen and tempura are easy to find in most big cities, and "
             "traditional Japanese cuisine, washoku, is on UNESCO's cultural heritage list."},
    {"id": "chinese_food", "names": [r"chinese (?:food|cuisine|cooking|dishes|restaurants?)", r"dim sum", r"dumplings?"],
     "text": "Yes, Chinese food is one of the most popular cuisines in the world, with Chinese restaurants in almost "
             "every country; in the US there are more of them than McDonald's locations."},
    {"id": "indian_food", "names": [r"indian (?:food|cuisine|cooking|dishes|restaurants?)", r"curry", r"curries"],
     "text": "Yes, Indian food is popular worldwide: curry houses are a fixture in the UK, where chicken tikka masala "
             "is often called a national favorite, and Indian restaurants are common across the US, Canada and Australia."},
    {"id": "thai_food", "names": [r"thai (?:food|cuisine|cooking|dishes|restaurants?)", r"pad thai"],
     "text": "Yes, Thai food is popular around the world: pad thai, green curry and tom yum are favorites, and Thailand "
             "has promoted its cuisine abroad so well that Thai restaurants are in most big cities."},
    {"id": "korean_food", "names": [r"korean (?:food|cuisine|cooking|dishes|restaurants?|bbq|barbecue)", r"kimchi",
                                    r"bibimbap"],
     "text": "Yes, Korean food has boomed worldwide along with K-pop and K-dramas: Korean barbecue, fried chicken, kimchi "
             "and bibimbap are now easy to find in most big cities."},
    {"id": "tea", "names": [r"tea", r"teas", r"green tea", r"matcha"],
     "not": [r"bubble tea", r"boba"],
     "text": "Yes, tea is the most popular drink in the world after water, with billions of cups drunk every day; "
             "China, India, Turkey and the UK are among the biggest tea-drinking countries."},
    {"id": "bubble_tea", "names": [r"bubble tea", r"boba"],
     "text": "Yes, bubble tea is hugely popular: it spread from Taiwan in the 1980s to shops all over the world, and "
             "it's a favorite with teens and students."},
    {"id": "vegan", "names": [r"vegan\w*", r"plant based (?:diet|eating|food)", r"vegetarian\w*"],
     "text": "It's growing fast: only a few percent of people in the US and UK are vegan or vegetarian, but many more "
             "are cutting back on meat, which is why plant-based options are now on most menus and supermarket "
             "shelves."},
    {"id": "cruises", "names": [r"cruises?", r"cruising"],
     "text": "Yes, cruises are more popular than ever: about 35 million people took a cruise in 2024, a record, with the "
             "Caribbean the top destination."},
    {"id": "solo_travel", "names": [r"solo travel\w*", r"traveling alone", r"travelling alone", r"solo trips?"],
     "text": "Yes, solo travel is booming: more people than ever travel alone, especially women and people over 50, "
             "and hostels, tours and apps make it easy to meet others along the way."},
    {"id": "national_parks", "names": [r"national parks?"],
     "text": "Yes, US national parks are very popular: they get over 300 million visits a year, led by Great Smoky "
             "Mountains, the Grand Canyon and Zion."},
    {"id": "ebikes", "names": [r"e ?bikes?", r"electric bikes?", r"electric bicycles?"],
     "text": "Yes, e-bikes are booming: they're now the best-selling kind of bike in several European countries, and US "
             "sales have grown fast as people use them for commuting and errands."},
    {"id": "smartwatches", "names": [r"smart ?watch\w*", r"apple watch\w*", r"fitness trackers?", r"fitbits?"],
     "text": "Yes, smartwatches and fitness trackers are very popular: hundreds of millions are in use worldwide, and "
             "the Apple Watch is the best-selling watch of any kind."},
    {"id": "vintage", "names": [r"vintage(?! furniture| cars?| wine| decor| toys?)", r"thrift\w*", r"second ?hand clothes", r"second ?hand clothing"],
     "text": "Yes, vintage and secondhand clothing are more popular than ever, especially with younger shoppers: thrift "
             "stores, Depop, Vinted and vintage markets are booming, and resale keeps growing faster than regular "
             "retail."},
    {"id": "remote_work", "names": [r"remote work\w*", r"working from home", r"work from home", r"hybrid work\w*"],
     "text": "Yes, remote and hybrid work are common now: about a quarter of US workdays are worked from home, and most "
             "office workers who can work remotely have at least some hybrid days."},
    {"id": "homeschooling", "names": [r"home ?school\w*"],
     "text": "It has grown a lot: about 3 million US children are homeschooled, roughly 6% of students, up sharply "
             "since 2020."},
]
