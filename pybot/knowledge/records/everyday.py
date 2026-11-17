"""Records of everyday life: health, shopping, holidays, names, travel and the biggest accounts,
channels, videos and songs online.

Format: pybot/knowledge/records/__init__.py. Left to other files: the most popular foods, cuisines,
sports, board and video games, phones and programming languages (food, sports, entertainment and
technology knowledge), the busiest airport and the best-selling car (transport). Online records
are kept only where one name has led for years (Ronaldo, MrBeast, Baby Shark)."""

NOUNS = {
    "cause of death": ("causes of death", "killer", "killers", "cause of death in the world",
                       "killer in the world", "health problem that kills people"),
    "disease": ("diseases", "illness", "illnesses", "sickness", "health condition", "health problem",
                "medical condition"),
    "allergy": ("allergies", "allergen", "allergens", "food allergy", "food allergies"),
    "museum": ("museums", "art museum", "art museums", "gallery", "art gallery"),
    "tourist city": ("city for tourists", "city to visit", "tourist destination", "tourist destinations",
                     "travel destination", "travel destinations", "destination"),
    "holiday": ("holidays", "celebration", "holiday in the world"),
    "car color": ("car colors", "car colour", "car colours", "color for cars", "colour for cars",
                  "color for a car", "colour for a car", "car paint color", "color of car", "colour of car",
                  "color of cars", "colour of cars"),
    "wedding month": ("wedding months", "month for weddings", "month for a wedding", "month to get married",
                      "month for getting married"),
    "surname": ("surnames", "last name", "last names", "family name", "family names"),
    "online retailer": ("online retailers", "online store", "online stores", "online shop", "online shops",
                        "online shopping site", "e commerce company", "ecommerce company", "e commerce site",
                        "online marketplace", "shopping website", "shopping site"),
    "retailer": ("retailers", "store chain", "retail company", "retail chain", "supermarket chain",
                 "retail store"),
    "instagram account": ("instagram accounts", "person on instagram", "account on instagram", "instagram star",
                          "instagram user", "celebrity on instagram"),
    "youtube channel": ("youtube channels", "channel on youtube", "youtuber", "youtubers", "youtube creator",
                        "youtube star"),
    "video": ("videos", "youtube video", "youtube videos", "video on youtube", "music video", "music videos"),
}

RECORDS = [
    # ---- health ----
    {"id": "health.cause_of_death", "dims": ("common", "big", "deadly"), "noun": "cause of death",
     "holder": ("heart disease",),
     "text": "Heart disease is the most common cause of death worldwide, behind about 1 in 6 deaths, followed "
             "by stroke and lung diseases like COPD. Not smoking, staying active and keeping blood pressure "
             "down lower the risk the most."},
    {"id": "health.common_disease", "dims": ("common",), "noun": "disease",
     "holder": ("tooth decay", "cavities", "common cold"),
     "text": "Tooth decay is the most common disease in the world, with about 2 billion people having "
             "untreated cavities in their adult teeth. The most frequent illness is the common cold: adults "
             "catch two or three a year."},
    {"id": "health.common_allergy", "dims": ("common",), "noun": "allergy", "holder": ("pollen", "hay fever"),
     "text": "Pollen allergy, or hay fever, is the most common allergy, affecting about a quarter of US "
             "adults. Among food allergies, milk is the most common in young children and shellfish in "
             "adults."},

    # ---- travel, holidays and everyday choices ----
    {"id": "travel.museum", "dims": ("visited", "big", "popular", "famous"), "noun": "museum",
     "holder": ("louvre",),
     "text": "The Louvre in Paris is the most visited museum in the world, with about 9 million visitors a "
             "year, and also the largest art museum, home to the Mona Lisa and the Venus de Milo."},
    {"id": "travel.city", "dims": ("visited", "popular"), "noun": ("tourist city", "city"),
     "holder": ("bangkok", "istanbul", "london"),
     "text": "Bangkok, Istanbul and London trade places at the top of most-visited-city rankings, each with "
             "about 20 million international visitors a year, with Paris and Dubai close behind."},
    {"id": "life.holiday", "dims": ("popular", "common", "big", "famous"), "noun": "holiday",
     "holder": ("christmas",),
     "text": "Christmas is the world's most widely celebrated holiday, marked by more than 2 billion people, "
             "including many who aren't Christian, and New Year's Day is a holiday almost everywhere."},
    {"id": "life.car_color", "dims": ("popular", "common"), "noun": "car color", "holder": ("white",),
     "text": "White is the most popular car color worldwide, on roughly a third of new cars, followed by "
             "black, gray and silver; together these neutral shades make up about four in five cars sold."},
    {"id": "life.wedding_month", "dims": ("popular", "common", "busy"), "noun": "wedding month",
     "holder": ("october", "september"),
     "text": "October and September are now the most popular months for weddings in the US, overtaking "
             "June, thanks to milder weather and autumn colors. Saturdays are by far the most popular day."},
    {"id": "life.surname", "dims": ("common", "popular"), "noun": "surname", "holder": ("wang", "li", "zhang"),
     "text": "Wang, Li and Zhang are the most common surnames in the world, each shared by around 100 million "
             "people in China. In the US the most common is Smith, and in Spanish-speaking countries it's "
             "García."},
    {"id": "life.surname_us", "dims": ("common", "popular"), "noun": "surname", "where": ("us", "uk", "england"),
     "holder": ("smith",),
     "text": "Smith is the most common last name in the United States, shared by about 2.4 million people, "
             "followed by Johnson, Williams, Brown and Jones; in the UK it's also Smith, then Jones."},

    # ---- shopping ----
    {"id": "shop.online_retailer", "dims": ("big", "popular"), "noun": "online retailer",
     "holder": ("amazon",),
     "text": "Amazon is the world's largest online retailer by revenue, while China's Alibaba, through Taobao "
             "and Tmall, handles the most total sales on its marketplaces."},
    {"id": "shop.retailer", "dims": ("big",), "noun": "retailer", "holder": ("walmart",),
     "text": "Walmart is the world's biggest retailer by sales, with about 10,500 stores in 19 countries and "
             "more than 2 million employees; Amazon is second and the biggest online."},

    # ---- online ----
    {"id": "online.instagram", "dims": ("followed", "popular", "famous"), "noun": "instagram account",
     "holder": ("cristiano ronaldo", "ronaldo"),
     "text": "Cristiano Ronaldo is the most followed person on Instagram, with well over 600 million "
             "followers, ahead of Lionel Messi and Selena Gomez."},
    {"id": "online.youtube_channel", "dims": ("followed", "popular", "big", "famous"), "noun": "youtube channel",
     "holder": ("mrbeast", "mr beast"),
     "text": "MrBeast is the most subscribed YouTube channel, with more than 400 million subscribers, after "
             "passing the Indian music label T-Series in 2024. His videos are known for huge stunts and "
             "giveaways."},
    {"id": "online.video", "dims": ("watched", "popular"), "noun": "video", "holder": ("baby shark",),
     "text": "Baby Shark Dance, a children's song by Pinkfong, is the most watched video on YouTube, with more "
             "than 15 billion views, ahead of Despacito by Luis Fonsi."},
    {"id": "online.song_streamed", "dims": ("streamed",), "noun": "song", "holder": ("blinding lights",),
     "text": "Blinding Lights by The Weeknd is the most streamed song on Spotify, with more than 5 billion "
             "streams, ahead of Ed Sheeran's Shape of You."},
]
