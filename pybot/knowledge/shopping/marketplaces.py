"""Is it safe to buy from a marketplace: the cheap-goods apps (Temu, Shein, AliExpress, Wish, DHgate)
and third-party sellers on Amazon or Walmart. Sizing on those sites is shopping.habits.brand_runs_small
and a seller found on a comparison site is shopping.deal.seller_trust."""

_SAFE = ["safe", "safely", "legit", "legitimate", "scam", "scams", "scammy", "trust", "trustworthy", "reliable",
         "real company", "risky", "risk", "good idea", "worth it", "worth buying", "any good", "quality", "fake",
         "counterfeit", "okay to", "ok to", "dangerous", "sketchy", "shady", "reputable"]

_APPS = ("temu", "shein", "aliexpress", "dhgate", "wish com", "alibaba")


def _cheap_app(turn, ctx):
    names = {"temu": "Temu", "shein": "Shein", "aliexpress": "AliExpress", "dhgate": "DHgate",
             "wish com": "Wish", "alibaba": "Alibaba"}
    named = [names[a] for a in _APPS if turn.has_any((a,))]
    who = named[0] if len(named) == 1 else "Temu, Shein and AliExpress"
    are = "is a real company" if len(named) == 1 else "are real companies"
    return ("Mostly, yes: %s %s, and orders paid by credit card or PayPal are protected if nothing arrives. The "
            "risk is the goods: quality varies a lot, delivery often takes one to three weeks, and cheap chargers, "
            "toys, cosmetics and jewelry have failed safety tests, so skip anything that plugs in, goes on your "
            "skin or is for small kids, and read reviews with photos first." % (who, are))


ENTRIES = [
    {"id": "shopping.online.cheap_app_safety",
     "any": list(_APPS),
     "also": [_SAFE + ["order from", "buy from", "buying from", "ordering from", "shop on", "shopping on"]],
     "not": ["runs small", "run small", "size", "sizes", "sizing", "fit", "fits", "what size", "return",
             "returns", "refund", "sell on", "selling on", "dropship*", "stock", "stocks", "shares", "job",
             "work for", "working at"],
     "answers": [_cheap_app],
     "ask": ""},

    {"id": "shopping.online.third_party_seller",
     "any": ["third party seller", "third party sellers", "third party", "marketplace seller", "marketplace sellers",
             "other sellers", "sold by a third party", "sold by another seller", "not sold by amazon",
             "random seller", "random sellers", "unknown seller", "unknown sellers"],
     "also": [["amazon", "walmart", "target", "best buy", "ebay", "newegg", "marketplace", "online", "website",
               "site"],
              _SAFE],
     "not": ["sell on", "selling on", "become a seller", "my store", "my shop", "insurance", "warranty company"],
     "answers": ["Usually, yes. Check who ships it: 'Ships from Amazon' means Amazon handles delivery and returns, "
                 "and Amazon's A-to-z Guarantee and Walmart's marketplace protection cover third-party orders "
                 "too. Click the seller's name for a long history and 95% or better positive ratings, and buy "
                 "chargers, electronics and anything suspiciously cheap from the brand or the store itself to "
                 "avoid fakes."],
     "ask": ""},
]
