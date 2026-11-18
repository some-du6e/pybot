"""Money choices around shopping: pay off debt or save first, how much to keep in checking,
whether a store credit card or a paid budgeting app is worth it, and stopping impulse buys online.

Debt tips are shopping.money.debt_ask, where to keep an emergency fund is shopping.money.emergency_fund
(money.py) and impulse buys at the grocery store are food.grocery.impulse.
"""

ENTRIES = [
    {"id": "shopping.money.debt_or_save",
     "any": ["pay off debt or save", "save or pay off", "pay down debt or save", "debt or save", "save first",
             "pay off debt first", "debt first", "debt or savings", "savings or debt", "pay off debt or invest",
             "invest or pay off", "save or pay down", "saving or paying off", "paying off debt or saving",
             # Any wording that names a saving goal, a debt and a choice between them: "Should I pay off my
             # credit card first or build my emergency fund?"
             "emergency fund", "emergency savings", "rainy day fund", "save", "saving", "savings", "save up"],
     "also": [["debt", "debts", "loan", "loans", "credit card", "credit cards", "pay off", "pay down", "paying off",
               "card balance", "credit card balance"],
              ["or", "first", "before", "priority", "prioritize", "instead", "which comes first", "focus on"]],
     "not": ["mortgage", "car payment", "how can i save", "how do i save", "ways to save",
             # Saving a card at checkout is technology.security_checks.save_card.
             "save my card", "save my credit card", "save my debit card", "save card", "saved card", "card info",
             "card details", "card number", "card information", "payment info", "on file", "autofill"],
     # The which-first ask must beat the general debt tips (shopping.money.debt_ask).
     "weight": 0.15,
     "answers": ["Do a bit of both, in order: save a starter emergency fund of about $1,000 or a month of expenses, so "
                 "a surprise bill doesn't land on a card, and take any employer 401(k) match. Then put every spare "
                 "dollar on debt charging more than about 7% interest, highest rate first, and once it's gone, build "
                 "savings up to three to six months of expenses."],
     "ask": ""},

    {"id": "shopping.money.checking_balance",
     "any": ["checking account", "in checking", "in my checking", "current account", "in my current account"],
     "also": [["how much", "how much money", "keep", "leave", "too much", "enough", "minimum"]],
     "not": ["emergenc*", "where should i keep", "where to keep", "where do i keep", "where should i put", "saved up",
             "savings", "open", "opening", "close", "closing", "fee", "fees", "overdraft fee*", "joint", "kid",
             "kids", "teen", "child", "children", "switch", "best bank"],
     "answers": ["Keep enough in checking to cover a month or two of bills and everyday spending, plus a cushion of a "
                 "few hundred dollars so you never overdraw. Anything beyond that, like your emergency fund or "
                 "savings for a goal, belongs in a high-yield savings account, where it earns real interest."],
     "ask": ""},

    {"id": "shopping.money.store_card",
     "any": ["store credit card", "store credit cards", "store card", "store cards", "retail credit card",
             "retail card", "store's credit card", "redcard", "target card", "kohl's card", "kohls card",
             "macy's card", "macys card", "amazon credit card", "amazon card", "old navy card", "gap card"],
     # The ask's own words, so it outranks technology.security_checks.save_card ('credit card' + 'store' +
     # 'should i', 0.77) on "Should I get a store credit card for the discount?".
     "also": [["worth", "worth it", "should i", "good idea", "bad idea", "open", "opening", "apply", "applying",
               "sign up", "signing up", "get", "getting", "discount", "credit score", "hurt", "interest", "pros",
               "cons", "what is", "benefits", "rewards", "offer", "offered", "asked me", "keep asking", "push",
               "pushing", "at checkout", "at the register", "cashier"]],
     "weight": 0.17,
     "not": ["gift card", "gift cards", "lost", "stolen", "declined"],
     "answers": ["Only if you shop there often and pay the full balance every month. The sign-up discount, often 10 "
                 "to 20% off one purchase, is small next to store-card interest rates near 30%, and applying means a "
                 "hard credit check. A no-fee card with steady rewards, or a debit version like Target's, gives the "
                 "perks without the risk."],
     "ask": ""},

    {"id": "shopping.online.impulse",
     "any": ["impulse buy*", "impulse purchas*", "impulse shop*", "impulsive*", "stop buying", "buying things i do not need",
             "buying stuff i do not need", "shopping addiction", "spend too much", "spending too much", "overspend*",
             "late night shopping", "retail therapy", "stop shopping", "buy less", "shop less", "add to cart"],
     "also": [["online", "amazon", "app", "apps", "website", "websites", "internet", "cart", "temu", "shein",
               "tiktok shop", "instagram", "one click", "one-click"]],
     "not": ["grocery", "groceries", "supermarket", "food", "kids", "kid", "teen", "teenager", "son", "daughter",
             "husband", "wife", "partner"],
     "answers": ["Make buying harder: delete saved cards and shopping apps, unsubscribe from store emails, and leave "
                 "anything you want in the cart for 48 hours, or a week for bigger buys, since most urges pass by "
                 "then. A set monthly amount for fun spending and a wish list you review once a month keep the "
                 "treats without the regret."],
     "ask": ""},

    {"id": "shopping.money.paid_budget_app",
     "any": ["ynab", "you need a budget", "monarch", "monarch money", "copilot", "rocket money", "everydollar",
             "paid budgeting app", "paid budget app", "pay for a budgeting app", "pay for a budget app",
             "subscription budgeting app"],
     "also": [["worth", "worth it", "worth paying", "worth the money", "cost", "costs", "price", "pay for",
               "paying for", "free", "subscription", "better than", "any good", "good"]],
     "not": ["safe", "safely", "link", "linking", "bank login", "password", "hack*"],
     "answers": ["It can be, if you'll use it every week: YNAB costs about $15 a month or around $109 a year, has a "
                 "free trial of a month or so, and its every-dollar-gets-a-job method helps many people stop living "
                 "paycheck to paycheck. If you only want to track spending, free options like EveryDollar's basic "
                 "plan, Goodbudget or a simple spreadsheet do the job."],
     "ask": ""},
]
