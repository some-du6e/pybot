"""Entertainment trends narrower than pybot/trends/media.py's rows (task #142): a genre of TV asked
about as "popular right now" should get picks from that genre, not the general TV list."""

TRENDS = [
    {"id": "media.reality_tv", "timely": True, "rank": 3,
     "any": ["reality tv", "reality show*", "reality television", "reality series", "reality program*",
             "reality competition*", "dating show*"],
     "not": ["virtual reality", "augmented reality"],
     "answer": "Reality shows that have been big lately include The Traitors, Love Island, Love Is Blind, "
               "Survivor, Beast Games, The Great British Bake Off and RuPaul's Drag Race. The Traitors is the one "
               "everyone's talking about, while Survivor and Bake Off are long-running favorites."},
]
