"""The first pieces to buy when a new office job meets a casual closet.

Building a whole work wardrobe for a new job is fashion.goal.new_job_wardrobe (goals.py), whose
triggers need "work clothes" or "work wardrobe"; this row catches the "which basics first" asks
that only name the job and the closet.
"""

ENTRIES = [
    {"id": "fashion.new_job.basics_first",
     "any": ["basics", "essentials", "staples", "must haves", "must have", "what should i buy", "what to buy",
             "buy first", "get first", "start with", "first pieces", "key pieces", "which pieces", "invest in"],
     "also": [["office job", "new job", "office", "corporate job", "first job", "business casual", "internship",
               "workplace", "professional job", "first real job", "desk job"],
              ["closet", "wardrobe", "clothes", "jeans", "hoodies", "hoodie", "t shirts", "sweatpants", "outfits",
               "wear", "dress"]],
     "not": ["interview*", "uniform*", "scrubs", "steel toe*", "construction", "warehouse", "kitchen", "chef*",
             "nurse*", "hospital", "restaurant", "gift*", "supplies", "desk decor", "decor*", "lunch*", "bag"],
     "answers": ["Start with a few mix-and-match basics that make a casual closet office-ready: two pairs of tailored "
                 "trousers or chinos in navy, gray or black, three or four button-down shirts or simple blouses, a "
                 "fine-knit sweater, an unstructured blazer and one pair of comfortable leather shoes or loafers. "
                 "Watch what colleagues wear the first week before buying more."],
     "ask": ""},
]
