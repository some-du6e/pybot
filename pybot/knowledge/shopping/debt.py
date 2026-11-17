"""Debt and budget asks, answered by what is asked. Debt: consolidation, balance transfers, paying a card
off fast, the credit score, calling the lender, debt management plans, stopping card use, which debt
first, minimum payments, feeling overwhelmed, student loans. Budget: where to start, how much to save a month, sticking to it, paying off
debt or saving first.

The general debt and budget tips are the fallback topics money.debt and money.budget
(pybot/topics/money.py), snowball vs avalanche is the compare pair money.snowball_avalanche and
definitions are in the glossary, so an ask no cell covers steps aside ("" answer).
"""

DEBT = ["debt", "debts", "credit card", "credit cards", "loan", "loans", "student loan", "student loans",
        "credit card balance", "owe money", "minimum payment", "minimum payments", "interest rate"]

BUDGET = ["budget", "budgets", "budgeting", "my finances", "my money", "personal finance", "spending plan"]

_DEBT_CELLS = [
    (["debt consolidation", "consolidate", "consolidating", "consolidation loan"],
     "Debt consolidation rolls several debts into one new loan or card, ideally at a lower interest rate, so you have "
     "one payment. It helps only if the new rate is lower and you stop adding debt: compare a personal loan from a "
     "bank or credit union with a 0% balance transfer card, and watch the fees."),
    (["balance transfer"],
     "It can be a smart move if you can clear the balance during the 0% intro period, usually 12 to 21 months. "
     "Expect a 3 to 5% transfer fee, so check that the interest you'd save is bigger, and don't run the old card back "
     "up once it's empty."),
    (["help my credit", "hurt my credit", "affect my credit", "help my score", "hurt my score", "affect my score",
      "raise my credit", "boost my credit", "improve my credit score"],
     "Yes: paying down credit cards lowers your credit utilization, one of the biggest parts of your score, and scores "
     "often rise within a month or two once balances drop below about 30% of your limits. Keep paid-off cards open, "
     "since closing them can lower your score."),
    (["talk to my lender", "call my lender", "call the bank", "call my bank", "call my credit card",
      "call the credit card", "talk to the bank", "contact my lender", "negotiate", "hardship", "lower my interest",
      "lower interest rate", "lower rate"],
     "Yes, it often helps: lenders and card companies have hardship programs that can lower your rate, waive late "
     "fees or pause payments for a while, especially if you call before you miss a payment. Ask exactly what they can "
     "offer and get the new terms in writing."),
    (["debt management plan", "credit counseling", "credit counselling", "credit counselor", "debt relief",
      "debt settlement"],
     "A debt management plan is set up by a nonprofit credit counseling agency: they negotiate lower interest rates "
     "with your card companies, and you make one monthly payment to them for about three to five years. Look for an "
     "NFCC member agency and avoid debt settlement companies that charge big upfront fees."),
    (["stop using", "stop spending", "cut up", "temptation", "tempted", "keep using"],
     "Take the card out of your wallet and remove it from shopping sites and your phone's wallet, then pay for "
     "everyday things with a debit card or cash and a weekly spending limit. Keep the account open for your credit "
     "score, but lock it in the card's app if you're tempted."),
    (["only pay the minimum", "only paying the minimum", "just the minimum", "minimum payment", "minimum payments",
      "pay the minimum"],
     "Paying only the minimum keeps you in debt for years: a $5,000 card balance at around 22% interest can take more "
     "than 15 years to clear that way and cost thousands in interest. Paying even $50 to $100 more each month cuts "
     "that dramatically, so pay above the minimum whenever you can."),
    (["which debt", "which one first", "pay first", "pay off first", "which card", "what order", "prioritize",
      "prioritise"],
     "Pay the minimum on everything, then put every extra dollar on the debt with the highest interest rate (the "
     "avalanche method), which saves the most money. If you need quick wins to stay motivated, clear the smallest "
     "balance first instead (the snowball method)."),
    (["overwhelmed", "overwhelming", "stressed about", "stressing about", "anxious about", "anxiety about",
      "drowning in", "so much debt", "too much debt", "buried in debt", "can not keep up", "cannot keep up",
      "behind on payments", "falling behind", "fall behind", "do not know what to do", "hopeless", "panicking"],
     "You're not alone, and a plan makes it feel smaller: list every debt with its balance, rate and minimum, keep "
     "paying every minimum on time, and pick one to attack first. Call your lenders about hardship plans or lower "
     "rates, and a nonprofit credit counselor through NFCC.org can set up a debt management plan with lower interest "
     "for free or a small fee."),
    (["pay off my student loans", "pay off student loans", "paying off my student loans", "paying off student loans",
      "student loan payments", "student loan payment", "student loan repayment", "repay my student loans",
      "repaying my student loans", "pay my student loans", "manage my student loans"],
     "Pay at least the minimum on time, then put extra toward the highest-rate loan and ask your servicer to apply it "
     "to principal. For US federal loans, an income-driven repayment plan can lower the monthly payment, and Public "
     "Service Loan Forgiveness clears the rest after 10 years of payments while working for a government or "
     "nonprofit employer; refinancing privately can cut a high rate but gives up those protections."),
    (["pay off", "paying off", "get rid of", "get out of debt", "fast", "faster", "quickly", "sooner"],
     "Pay more than the minimum, put any extra money on the card or loan with the highest interest rate, and stop "
     "adding new charges. A 0% balance transfer or a lower-rate consolidation loan can speed things up, and calling "
     "your card company to ask for a lower rate often works."),
]

_BUDGET_CELLS = [
    (["debt or save", "save or pay", "pay off debt or save", "saving or paying", "save first", "pay debt first",
      "invest or pay", "savings or debt", "debt or savings"],
     "Do a bit of both: first save a small cushion of about $1,000 so a surprise doesn't go on a card, take any "
     "employer 401(k) match, then put extra money on high-interest debt like credit cards. Once that's paid off, grow "
     "your emergency fund to three to six months of expenses."),
    (["stick to", "sticking to", "stay on", "keep to", "follow it", "stay motivated", "keep going", "keep failing",
      "always overspend", "keep overspending"],
     "Automate what you can (savings and bills on payday), check your spending once a week, and use a separate account "
     "or cash envelopes for the categories you overspend on, like eating out. Build in some fun money so it doesn't "
     "feel like a diet, and adjust the plan after the first month."),
    (["how much should i save each month", "how much should i save every month", "how much should i save per month",
      "how much should i be saving", "how much of my income should i save", "what percentage should i save",
      "how much should i save a month", "how much to save each month"],
     "A common target is 20% of take-home pay for savings and extra debt payments (the 50/30/20 rule), but any amount "
     "you can automate helps: even 5 to 10% adds up. Build an emergency fund first, then save for retirement and "
     "your goals."),
    (["where do i start", "where should i start", "how do i start", "how do i begin", "how to start", "first step",
      "first steps", "how do i make", "how do i create", "how do i set up", "how should i start", "how to make one",
      "never made one", "never had a budget", "beginner"],
     "Start by adding up your monthly take-home pay, then list fixed bills (rent, utilities, phone, insurance, debt "
     "payments) and track a month of everyday spending from your bank statements or an app. Then give every dollar a "
     "job with a simple split like 50/30/20, and check in weekly for the first month."),
]


def _cells(cells):
    def answer(turn, ctx):
        for words, text in cells:
            if turn.has_any(words):
                return text
        return ""
    return answer


def _asks(cells):
    """Every cell's phrases, as the entry's `any`: the knowledge module proposes only its best entry, so an entry
    must not match a message that no cell answers, or its empty answer would hide the next-best entry."""
    out = []
    for words, _ in cells:
        out += [w for w in words if w not in out]
    return out


ENTRIES = [
    {"id": "shopping.money.debt_ask",
     "any": _asks(_DEBT_CELLS),
     "also": [DEBT + ["minimum", "interest"]],
     "not": ["what is a credit card", "national debt", "government debt", "country", "mortgage",
             "car loan", "auto loan", "payday loan", "student loan forgiveness", "forgiveness", "fraud", "stolen",
             "scam", "hacked", "declined", "travel", "abroad", "rewards", "points", "miles", "cash back", "cashback",
             "first credit card", "best credit card", "which credit card should i get", "apply for"],
     "answers": [_cells(_DEBT_CELLS)],
     "ask": ""},
    {"id": "shopping.money.budget_ask",
     "any": _asks(_BUDGET_CELLS),
     "also": [BUDGET + ["finances", "money", "spending", "savings"]],
     "not": ["travel", "trip", "vacation", "wedding", "party", "event", "business", "project", "grocery",
             "groceries", "meal", "meals", "food budget", "school", "company", "department", "movie", "film",
             "on a budget", "budget friendly", "budget laptop", "budget phone", "budget hotel", "budget airline"],
     "answers": [_cells(_BUDGET_CELLS)],
     "ask": ""},
]
