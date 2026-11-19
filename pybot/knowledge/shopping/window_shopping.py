"""Window shopping as a pastime: "I love window shopping as a hobby. Is that weird?",
"Is browsing the shops for fun a waste of time?". Shop etiquette for browsers who leave
without buying is shopping.etiquette.browse_try_on."""

_PASTIME = ("window shopping is a popular free pastime: it gets you out walking, lets you spot trends and compare "
            "prices without spending anything, and plenty of people browse just to unwind. To keep it from turning "
            "into impulse buys, leave the cards at home or wait a day before buying anything you spot.")


def _window(turn, ctx):
    if turn.qtype == "yesno" or turn.has_any(("weird", "strange", "normal", "bad", "waste of time", "a waste")):
        return "Not at all, " + _PASTIME
    return _PASTIME[0].upper() + _PASTIME[1:]


ENTRIES = [
    {"id": "shopping.habits.window_shopping",
     "any": ["window shop", "window shopping", "window shopper", "window shoppers", "browsing the shops",
             "browse the shops", "browsing shops", "browsing stores", "browse stores", "wander the mall",
             "wandering the mall", "walk around the mall", "walking around the mall"],
     "also": [["hobby", "hobbies", "pastime", "for fun", "love", "enjoy", "enjoying", "relax", "relaxing", "unwind",
               "weird", "strange", "normal", "waste of time", "a waste", "bad habit"]],
     "not": ["online", "rude", "etiquette", "staff", "salesperson", "try on", "trying on", "budget", "debt"],
     "answers": [_window]},
]
