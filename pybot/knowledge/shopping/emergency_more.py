"""Emergency fund asks beyond how much and where (shopping.money.emergency_fund): refilling it after
using it, and what counts as an emergency. Pay-off-debt-or-save is shopping.money.debt_or_save."""

_FUND = ["emergency fund", "emergency funds", "emergency savings", "rainy day fund", "rainy day savings",
         "safety net", "emergency money", "emergency cash"]

ENTRIES = [
    {"id": "shopping.money.emergency_rebuild",
     "any": _FUND,
     "also": [["used", "use", "using", "dipped into", "dip into", "dipping into", "drained", "spent", "took out",
               "taken out", "pulled from", "pulled out", "had to use", "wiped out", "emptied", "tapped", "tapped into",
               "is gone", "is empty", "almost empty"],
              ["rebuild", "rebuilding", "build it back", "build back", "build it up again", "replenish", "refill",
               "refilling", "top up", "top it up", "put it back", "put the money back", "pay it back",
               "pay myself back", "start over", "start again", "from scratch", "how fast", "how quickly",
               "how long", "what now", "what do i do now", "get back on track", "back to"]],
     "answers": ["Make refilling it your first savings goal: set an automatic transfer every payday and send "
                 "windfalls like a tax refund or bonus straight there. Six to twelve months is a common target "
                 "for rebuilding; until then, keep paying at least the minimums on any debts and hold off on big "
                 "optional purchases. Using it for a real emergency is exactly what it's for."],
     "weight": 0.1,
     "ask": ""},

    {"id": "shopping.money.emergency_counts",
     "any": _FUND,
     "also": [["counts as", "count as", "qualifies", "qualify as", "considered an emergency", "real emergency",
               "true emergency", "what is an emergency", "what kind of emergencies", "what kinds of emergencies",
               "what emergencies", "when should i use", "when to use", "when do i use", "when can i use",
               "should i use", "ok to use", "okay to use", "use it for", "is it for", "meant for", "supposed to be for",
               "for a vacation", "for a trip", "for christmas", "for gifts", "for a new phone", "for a sale"]],
     "not": ["debt", "debts", "credit card", "credit cards", "loan", "loans", "pay off", "pay down", "invest",
             "investing", "stocks", "how much", "how many months", "where should i keep", "where to keep"],
     "answers": ["Use it for costs that are necessary, urgent and unexpected: losing your job, a medical or dental "
                 "bill, an essential car or home repair, or a last-minute trip to family. A vacation, holiday "
                 "gifts, a sale or a bill you knew was coming isn't one, so save for those in a separate fund and "
                 "let the emergency money sit."],
     # Must beat the how-much row (shopping.money.emergency_fund), which every emergency-fund ask matches.
     "weight": 0.15,
     "ask": ""},
]
