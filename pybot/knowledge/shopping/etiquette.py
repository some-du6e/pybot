"""In-store manners: is it rude to browse, try things on and leave without buying?

Window shopping without spending is shopping.trip / mall rows; returns are returns.py.
"""

_BROWSE = ["try on", "trying on", "try things on", "try stuff on", "try clothes on", "trying things on",
           "trying stuff on", "trying clothes on", "tried on", "tried things on", "browse", "browsing", "just looking",
           "just look", "just to look", "window shop", "window shopping", "leave without buying", "without buying",
           "not buying anything", "not going to buy", "not planning to buy", "buy nothing", "walk out", "and leave",
           "leave empty handed", "empty handed"]

def _browse(turn, ctx):
    # "Is it rude?" wants "not at all"; "Is it okay?" wants "of course".
    opener = "Not at all" if turn.has_any(("rude", "bad", "impolite", "frowned", "annoy", "annoyed", "annoying",
                                             "weird", "embarrassing", "awkward", "guilty", "judge", "judged")) \
        else "Of course"
    return (opener + ": trying things on and browsing is part of shopping, and staff expect plenty of people to "
            "leave empty-handed. Just hang things back up or hand them to the fitting-room attendant, stay within "
            "the item limit, and a friendly 'just looking, thanks' is all you need if someone offers help.")


ENTRIES = [
    {"id": "shopping.etiquette.browse_try_on",
     "any": _BROWSE,
     "also": [["rude", "okay", "ok", "fine", "alright", "allowed", "bad", "awkward", "etiquette", "mind", "annoy",
               "annoyed", "annoying", "polite", "impolite", "weird", "embarrassing", "guilty", "judge", "judged",
               "acceptable", "frowned"],
              ["store", "stores", "shop", "shops", "shopping", "mall", "boutique", "boutiques", "fitting room",
               "dressing room", "changing room", "clothes", "outfit", "outfits", "staff", "salesperson",
               "sales assistant", "employee", "employees", "downtown"]],
     "not": ["online", "website", "car", "cars", "test drive", "dealership", "house", "houses", "open house",
             "realtor", "makeup", "lipstick", "tester", "testers", "perfume", "samples", "sample", "food", "restaurant",
             "museum", "library", "bookstore", "book store", "shoplift", "shoplifting", "steal"],
     "answers": [_browse],
     "ask": ""},
]
