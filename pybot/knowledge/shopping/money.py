"""Money amounts people ask about while budgeting: how big an emergency fund should be, how much of
your income should go on rent or a mortgage, how much to save each month for a goal (worked out from
the user's own amount and deadline when they give them), a house down payment, budgeting apps and
the categories a budget needs.

The general budgeting, debt, credit and investing advice is in the fallback topics
(pybot/topics/money.py) and definitions ("what is the 50/30/20 rule?") are in the glossary.
"""

import re

_NUMBER_WORDS = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
                 "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "eighteen": 18, "twenty four": 24}

# "$3,000", "3000 dollars", "$2.5k"
_AMOUNT = re.compile(r"\$\s?(\d[\d,]*(?:\.\d+)?)\s?(k\b)?|\b(\d[\d,]*(?:\.\d+)?)\s?(k\b)?\s?(?:dollars|bucks|usd)\b",
                     re.I)
# "in 6 months", "in a year", "within two years", "for 10 months", "over 18 months"
_SPAN = re.compile(r"\b(?:in|within|over|for|next|the next)\s+(\d+|a|an|one|two|three|four|five|six|seven|eight|"
                   r"nine|ten|eleven|twelve|eighteen|twenty four)\s+(months?|years?|weeks?)\b")


def _amount(raw):
    m = _AMOUNT.search(raw)
    if not m:
        return None
    digits, k = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
    try:
        value = float(digits.replace(",", ""))
    except ValueError:
        return None
    if k:
        value *= 1000
    return value if 50 <= value <= 10000000 else None


def _months(text):
    m = _SPAN.search(text)
    if not m:
        return None
    n = m.group(1)
    count = int(n) if n.isdigit() else _NUMBER_WORDS.get(n)
    if not count:
        return None
    unit = m.group(2)
    if unit.startswith("year"):
        return count * 12.0
    if unit.startswith("week"):
        return count / 4.33
    return float(count)


def _money(x):
    return "${:,.0f}".format(round(x))


def _save_goal(turn, ctx):
    down = turn.has_any(("down payment", "deposit", "put down", "how much down"))
    if down and turn.has_any(("car", "cars", "vehicle", "truck", "suv")):
        return ("A good rule for a car is 20/4/10: put about 20% down, keep the loan to four years or less, and keep "
                "all car costs under 10% of your gross income. Putting down less is fine for a used car, but 20% "
                "keeps you from owing more than the car is worth.")
    if (down and turn.has_any(("house", "home", "condo", "apartment", "property"))) or turn.has_any((
            "down payment", "deposit on a house", "house deposit", "buy a house", "buying a house", "buy a home",
            "buying a home", "first home")):
        return ("Aim for 20% of the price if you can, which skips private mortgage insurance: $60,000 on a $300,000 "
                "home. Many first-time buyers put down 3 to 10% with FHA or conventional loans, though. Save another 2 "
                "to 5% for closing costs, and keep your emergency fund separate.")
    total, months = _amount(turn.raw), _months(turn.text)
    if total and months and months >= 1:
        per_month = total / months
        return ("That works out to about %s a month (%s a week) to reach %s in %s. Put it in a separate high-yield "
                "savings account and automate the transfer on payday, so it happens before you can spend it."
                % (_money(per_month), _money(per_month / 4.33), _money(total),
                   "%d months" % round(months) if months != 12 else "a year"))
    return ("Work backward from the goal: divide what it costs by the months you have, so a $2,400 trip a year away "
            "means $200 a month. Open a separate savings account for it, automate the transfer on payday, and trim "
            "one or two regular costs, like takeout or unused subscriptions, to fund it.")


def _housing(turn, ctx):
    if turn.has_any(("mortgage", "mortgages", "house payment", "home loan")):
        return ("Lenders like total housing costs (mortgage, property tax and insurance) under about 28% of your gross "
                "monthly income and all debt payments under 36%, so about $1,400 a month for housing on a $60,000 "
                "salary. Leave room for repairs too, which run about 1% of the home's value a year.")
    return ("A common guideline is to keep rent at or below about 30% of your gross monthly income, so around $1,500 "
            "a month on a $60,000 salary. Many landlords look for income of about three times the rent; in pricey "
            "cities 35 to 40% is common, but then trim other costs so you can still save.")



def _savings_account(turn, ctx):
    if turn.qtype == "definition":
        return ("A high-yield savings account is a savings account, usually at an online bank, that pays several "
                "times the interest of a regular bank account while staying FDIC-insured up to $250,000 and easy to "
                "withdraw from. It's the usual home for an emergency fund or money for a goal.")
    return ("Look for a high-yield savings account, usually at an online bank like Ally, Marcus, SoFi or Capital One "
            "360, which pays several times what big branch banks do, with no monthly fees or minimum balance, FDIC "
            "insurance up to $250,000 and free, quick transfers to your checking account. Compare the APY, the "
            "yearly rate, before you open one.")

_WHERE_KEEP = ("where should i keep", "where to keep", "where do i keep", "where should i put", "where to put",
               "where do i put", "keep it in", "keep it", "sitting in", "checking account", "savings account",
               "high yield", "money market", "invest it", "invest my", "in stocks", "under my mattress", "in cash",
               "which account", "what account", "what kind of account", "type of account")


def _emergency(turn, ctx):
    if turn.has_any(_WHERE_KEEP):
        return ("Put it in a high-yield savings account: it's FDIC insured, you can reach it in a day or two, and "
                "online banks like Ally, Marcus, SoFi or Capital One 360 pay far more interest than checking. Keep "
                "it separate from your everyday account so it doesn't get spent, and don't put it in stocks, which "
                "can drop just when you need it.")
    return ("Aim for three to six months of essential expenses (rent, bills, groceries, insurance, minimum debt "
            "payments), or closer to six if your income is irregular or you're the only earner. Start with a "
            "first goal of $1,000 or one month's costs, keep it in a high-yield savings account, and automate a "
            "transfer every payday.")


def _budget_apps(turn, ctx):
    if turn.has_any(("safe", "safely", "secure", "security", "risky", "risk", "nervous", "worried", "scared",
                     "hack", "hacked", "privacy", "trust", "link my bank", "linking my bank", "connect my bank",
                     "connecting my bank", "linking", "my login", "password")):
        return ("Generally, yes. Big-name apps like YNAB, Monarch and Rocket Money link through secure services "
                "such as Plaid, which let the app view your transactions but never move money, and your bank login "
                "stays encrypted. Turn on two-step sign-in, and if you'd rather not link at all, Goodbudget or a "
                "spreadsheet lets you enter spending by hand.")
    return ("Popular budgeting apps are YNAB (You Need a Budget), Monarch Money, EveryDollar and Goodbudget for "
            "digital envelopes, and many banks' own apps now sort your spending for free. A simple spreadsheet "
            "with one row per expense works too if you'd rather not link your accounts.")


ENTRIES = [
    {"id": "shopping.money.emergency_fund",
     "any": ["emergency fund", "emergency funds", "emergency savings", "rainy day fund", "rainy day savings",
             "for emergencies", "for an emergency", "emergency money", "emergency cash", "safety net",
             "financial cushion", "financial safety net"],
     "also": [["save", "saving", "savings", "saved", "set aside", "put aside", "put away", "how much", "budget",
               "budgeting", "money", "fund", "funds", "build", "how many months", "stashed", "checking", "account",
               "bank", "where should i keep", "where to keep", "where do i keep", "where should i put"]],
     "not": ["kit", "kits", "supplies", "water", "food", "car", "first aid", "vet", "pet", "pets", "evacuate",
             "evacuation", "hurricane", "earthquake", "flood", "contact", "contacts", "go bag", "phone number",
             "what is an emergency fund", "what is a rainy day fund"],
     "answers": [_emergency],
     "ask": "How steady is your income?"},

    {"id": "shopping.money.housing_share",
     "any": ["rent", "on rent", "for rent", "my rent", "housing", "on housing", "mortgage", "house payment"],
     "also": [["how much", "what percent", "what percentage", "percent", "percentage", "afford", "too much",
               "rule of thumb", "income", "salary", "paycheck", "of what i make", "of what i earn"]],
     "not": ["rent a", "renting a", "rent out", "renting out", "rent my", "car rental", "rental car", "landlord",
             "tenant", "tenants", "evict", "eviction", "lease", "deposit", "late", "raise my rent", "rent increase",
             "split the rent", "split rent", "roommate", "roommates", "market", "crisis", "prices", "interest rate",
             "interest rates", "refinance", "insurance", "tax", "taxes", "save for", "saving for", "down payment",
             "how much is rent", "how much is the rent", "how much does rent", "average rent", "rent in", "rents in",
             "rent is in", "cost of living", "expensive city"],
     "answers": [_housing]},

    {"id": "shopping.money.save_goal",
     "any": ["how much should i save", "how much do i need to save", "how much to save", "how much should i put aside",
             "how much should i set aside", "how much should i put away", "how much a month", "how much each month",
             "how much per month", "how much every month", "how much a week", "how much should i put down",
             "how much to put down", "how much down", "save up for", "saving up for",
             "save for a", "saving for a", "save for my", "saving for my", "save money for", "saving money for",
             "down payment"],
     "also": [["vacation", "trip", "holiday", "car", "house", "home", "down payment", "wedding", "honeymoon", "laptop",
               "phone", "christmas", "gifts", "goal", "goals", "college", "tuition", "move", "moving", "apartment",
               "baby", "big purchase", "concert", "ring", "engagement ring", "dollars", "bucks"]],
     "not": ["retirement", "retire", "401k", "ira", "pension", "emergency", "emergencies", "rainy day", "invest",
             "investing", "calories", "time", "energy", "battery", "water", "gas mileage", "fuel"],
     "answers": [_save_goal],
     "ask": "What are you saving for?"},

    {"id": "shopping.money.budget_apps",
     "any": ["budgeting app", "budgeting apps", "budget app", "budget apps", "money app", "money apps", "finance app",
             "finance apps", "expense tracker", "expense trackers", "spending tracker", "spending app",
             "app to track my spending", "apps to track my spending", "app for budgeting", "apps for budgeting",
             "budgeting tool", "budgeting tools", "budgeting software", "track my spending", "track spending",
             "track my expenses", "tracking my spending", "keep track of my spending", "keep track of my expenses"],
     "not": ["calorie", "calories", "food diary", "fitness", "workout", "steps", "sleep", "screen time", "kids",
             "allowance", "business", "company", "taxes"],
     "answers": [_budget_apps],
     "ask": "Would you rather it be automatic or hands-on?"},
    {"id": "shopping.money.budget_apps_context",
     "any": ["app", "apps", "application", "applications", "tool", "tools", "software", "program", "programs"],
     "also": [["budget", "budgets", "budgeting", "my spending", "my expenses", "my finances", "manage my money",
               "managing my money", "manage money", "personal finance", "money better"]],
     "focus": [["app", "apps", "application", "applications", "tool", "tools", "software", "program", "programs"]],
     "not": ["calorie", "calories", "food diary", "fitness", "workout", "steps", "sleep", "screen time", "kids",
             "allowance", "business", "company", "taxes", "flight", "flights", "travel", "trip", "hotel",
             "coupon", "coupons", "cashback", "cash back", "grocery", "groceries", "recipe", "recipes", "meal",
             "meals", "gas", "build", "make an app", "develop", "subscription", "subscriptions"],
     "answers": [_budget_apps],
     "ask": "Would you rather it be automatic or hands-on?"},

    {"id": "shopping.money.budget_categories",
     "any": ["categories", "category", "what to include", "what should i include", "what should be in",
             "what goes in", "what goes into", "what should go in", "what should go into", "line items",
             "expenses to include", "what to put in", "what should i put in", "include in a budget",
             "include in my budget", "expenses should i include", "should i include", "should be included",
             "what to include in"],
     "also": [["budget", "budgets", "budgeting", "monthly expenses", "spending plan"]],
     "not": ["travel", "trip", "vacation", "wedding", "party", "event", "business", "project", "grocery",
             "groceries", "meal", "food budget", "school", "company", "department"],
     "answers": ["Start with fixed needs (rent or mortgage, utilities, insurance, phone, transport, minimum debt "
                 "payments), then variable needs like groceries and gas, then wants (eating out, entertainment, "
                 "subscriptions, clothes) and savings (emergency fund, retirement, goals). Give irregular costs like "
                 "car repairs, gifts and annual fees their own monthly line."],
     "ask": "Is this your first budget?"},

    # Saving for retirement, paying with cash or a card, and where savings live.
    {"id": "shopping.money.retirement",
     "any": ["retirement", "retire", "401k", "401 k", "roth ira", "ira", "iras"],
     "also": [["how much", "what percentage", "what percent", "enough", "start saving", "save for", "saving for",
               "should i save", "should i be saving", "how do i save", "how to save", "when should i start",
               "too late", "late to start", "start investing", "how do i start"]],
     "not": ["party", "parties", "gift", "gifts", "present", "card", "speech", "toast", "celebrat*", "home",
             "community", "parents' retirement", "emergency fund"],
     "answers": ["A common target is 15% of your pre-tax income, counting any employer match, and at the very least put "
                 "in enough to get the full match, since that's free money. Start as early as you can, because "
                 "compound growth does most of the work over decades; if your job has no plan, an IRA (a Roth IRA if "
                 "your tax rate is low now) gives you the same tax breaks."],
     "ask": ""},
    {"id": "shopping.money.cash_or_card",
     "any": ["cash or credit", "cash or a credit card", "cash or card", "cash or a card", "credit card or cash",
             "card or cash", "cash vs credit", "cash versus credit", "cash instead of a credit card",
             "cash instead of credit", "credit card instead of cash", "cash or debit", "debit or cash"],
     "not": ["tip", "tipping", "abroad", "overseas", "travel", "trip", "vacation", "currency", "exchange"],
     "answers": ["A credit card is better if you pay the full balance every month: you get fraud protection, 1 to 2% or "
                 "more back in rewards and a stronger credit score. Cash or a debit card is safer if you tend to "
                 "overspend, since handing over real money hurts more, so many people use cash for groceries, eating "
                 "out and fun money and put fixed bills on a card they pay off in full."],
     "ask": ""},
    {"id": "shopping.money.savings_account",
     "any": ["savings account", "savings accounts", "high yield savings", "high yield savings account",
             "high yield savings accounts", "hysa", "where should i keep my savings", "where to keep my savings"],
     "not": ["kids", "child", "children's", "529", "college fund", "health savings", "hsa", "business"],
     "answers": [_savings_account],
     "ask": ""},
    {"id": "shopping.money.savings_apps",
     "any": ["savings app", "savings apps", "saving app", "saving apps", "app to save", "apps to save",
             "app for saving", "apps for saving", "app to help me save", "apps to help me save",
             "app that helps me save", "apps that help me save", "apps that help you save", "round up app",
             "round up apps"],
     "not": ["calorie", "calories", "battery", "data", "storage", "photos", "time"],
     "answers": ["Acorns rounds up your card purchases and invests the spare change, Qapital moves money to savings "
                 "with rules you set, and online banks like Ally and SoFi let you split savings into goal 'buckets' "
                 "with automatic transfers. Your own bank's app can usually schedule a transfer every payday for "
                 "free, which is the simplest habit of all."],
     "ask": ""},
]
