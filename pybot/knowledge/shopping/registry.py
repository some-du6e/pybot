"""Gift registries and wish lists: finding someone's registry, what to put on a baby or wedding
registry, and whether you can buy something that isn't on it.

Gift ideas by person are the examples lists (pybot/knowledge/lists/tech_work.py) and how much to
give at a wedding is family.celebrate.wedding_gift, so these entries need a registry word.
"""

REGISTRY = ["registry", "registries", "wish list", "wishlist", "wish lists", "wishlists", "gift list"]

def _off_registry(turn, ctx):
    if turn.has_any(("cash instead", "money instead", "cash", "a check", "gift card", "gift cards")):
        return ("Cash, a check or a gift card to the registry store are all welcome, and many couples would gladly take "
                "them over another item. Put it in a card with a warm note, or use the registry's cash fund if it "
                "has one.")
    return ("It isn't rude, and plenty of guests do it: a registry is a list of suggestions, not a rule. Choose "
            "something that suits their home or hobbies, or get a gift card from the registry's store so they can "
            "buy what's left. A heartfelt card and a gift receipt cover the rest.")


_HER = ("she", "her", "sister", "mom", "mother", "mum", "wife", "girlfriend", "daughter", "aunt", "niece",
        "grandma", "grandmother", "cousin", "bride")
_HIM = ("he", "him", "brother", "dad", "father", "husband", "boyfriend", "son", "uncle", "nephew", "grandpa",
        "grandfather", "groom")
_THEM = ("couple", "they", "them", "their", "friends", "wedding", "parents")


def _find(turn, ctx):
    words = {w[:-2] if w.endswith("'s") else w for w in turn.words}  # "dad's" names dad
    if words & set(_THEM):
        who, whose = "the couple" if turn.has_any(("wedding", "couple", "bride", "groom")) else "them", "their"
    elif words & set(_HER):
        who, whose = "her", "her"
    elif words & set(_HIM):
        who, whose = "him", "his"
    else:
        who, whose = "them", "their"
    return ("Ask %s or a close family member for the link, or search %s name on the registry site itself: Amazon, "
            "Target, Zola, The Knot and Babylist all have a 'find a registry' search by name, and some by city or "
            "event date. Invitations and wedding or shower websites often link to it too." % (who, whose))


ENTRIES = [
    {"id": "shopping.gift.find_registry",
     "any": ["find", "finding", "look up", "locate", "search for", "access", "get to", "where is", "where can i find",
             "how do i find", "how can i find", "how to find", "link", "see what", "what is on", "track down"],
     "also": [REGISTRY],
     "not": ["create", "creating", "set up", "setting up", "make a", "making a", "start a", "starting a",
             "what should i add", "what to add", "what to put", "what should i put", "register for",
             "should we register", "what should we", "my registry", "our registry", "my wish list", "our wish list",
             "voter", "voting", "national registry", "organ", "donor", "bone marrow", "windows", "computer",
             "edit", "editing"],
     "answers": [_find],
     "ask": ""},

    {"id": "shopping.gift.baby_registry",
     "any": ["what should i add", "what to add", "what should i put", "what to put", "what should be on",
             "what goes on", "what to include", "what should i include", "must haves", "must have", "essentials",
             "essential", "what do i need", "what do we need", "ideas", "suggestions", "tips", "what should we add",
             "what should we put", "creating", "making", "setting up", "set up", "start"],
     "also": [["registry", "registries"],
              ["baby", "babies", "newborn", "pregnant", "expecting", "due date", "baby shower", "first child"]],
     "not": ["find", "where is", "look up", "buy from", "buy off", "gift for", "off the registry", "off registry",
             "bridal", "wedding"],
     "answers": ["Start with the big safety items: a car seat, a stroller (or a travel system), a crib or bassinet "
                 "with a firm mattress and fitted sheets, and a baby carrier. Then add diapers and wipes in a few "
                 "sizes, bottles and burp cloths, swaddles or sleep sacks, a changing pad, a baby monitor and a white "
                 "noise machine. Babylist lets you combine items from any store."],
     "ask": "When is the baby due?"},

    {"id": "shopping.gift.wedding_registry",
     "any": ["what should we register for", "what to register for", "register for", "what should we add",
             "what should we put", "what should i add", "what to add", "what to put", "what should be on",
             "what goes on", "what to include", "must haves", "must have", "essentials", "ideas", "suggestions",
             "tips", "creating", "making", "setting up", "set up", "start"],
     "also": [["registry", "registries", "register for", "registering"],
              ["wedding", "weddings", "bridal", "engaged", "engagement", "fiance", "fiancee", "getting married",
               "get married", "marrying"]],
     "not": ["find", "where is", "look up", "buy from", "buy off", "off the registry", "off registry", "baby",
             "how much", "gift for", "voter", "organ", "donor"],
     "answers": ["Most couples register for kitchen basics (a good knife set, a Dutch oven, a stand mixer or coffee "
                 "maker), quality bedding and towels, and dinnerware and glasses for six to eight, plus a honeymoon "
                 "or home fund. Add items across a range of prices, from about $20 to big group gifts, and use one or "
                 "two stores or a site like Zola that combines them."],
     "ask": "Have you picked a date yet?"},

    {"id": "shopping.gift.off_registry",
     "any": ["off the registry", "off registry", "not on the registry", "not on their registry",
             "not on her registry", "not on his registry", "outside the registry", "something not on",
             "instead of the registry", "skip the registry", "have to buy from", "have to use the registry",
             "have to get something from", "only buy from", "rude to buy", "rude if i buy", "rude if i get",
             "rude to get", "rude to give", "rude not to",
             "okay to buy", "ok to buy", "fine to buy", "alright to buy", "okay to get", "ok to get",
             "not on the list", "not on their list", "not on the wedding registry", "not on the baby registry",
             "not listed", "off list", "off the list", "off their list", "buy something else",
             "get something else", "give something else", "cash instead", "money instead"],
     "also": [REGISTRY],
     "not": ["find", "where is", "look up", "create", "set up", "voter", "organ", "donor"],
     "answers": [_off_registry],
     "ask": ""},
]
