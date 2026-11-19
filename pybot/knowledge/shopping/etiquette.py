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
    return (opener + ": shop staff see far more browsers than buyers, and trying things on is how people "
            "decide. Put clothes back on their hangers or leave them with the fitting-room attendant, take in only as "
            "many items as the room allows, and if a salesperson comes over, 'just looking, thanks' is all you need "
            "to say.")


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
             "museum", "library", "bookstore", "book store", "shoplift", "shoplifting", "steal",
             # "I love window shopping as a hobby. Is that weird?": the pastime (shopping.habits.window_shopping).
             "hobby", "hobbies", "pastime", "for fun"],
     "answers": [_browse],
     "ask": ""},
]
