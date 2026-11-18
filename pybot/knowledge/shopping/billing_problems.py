"""Billing problems: still charged after cancelling (gym, app, phone or internet provider, an order),
charged twice, overcharged, a charge you don't recognize, getting a late or overdraft fee waived,
finding every subscription you pay for, and stopping a company's recurring charges. Cancelling an
app subscription itself stays with technology.app_store.cancel_subscription, buy-now-pay-later late
fees with shopping.habits.bnpl_missed, and scam texts or calls with technology.security_checks."""

import re

CANCELLED = ["cancel", "cancels", "cancelled", "canceled", "cancelling", "canceling", "cancellation",
             "unsubscribe", "unsubscribed", "ended my", "ended the", "quit", "quitting", "closed my account",
             "closed the account", "closed my", "terminated", "stopped my", "stopped the", "stopped using",
             "no longer use", "do not use it anymore", "left the gym", "moved out", "switched provider*"]
CHARGED = ["still charg*", "still being charged", "still getting charged", "still get charged", "still bill*",
           "still being billed", "still getting billed", "still taking money", "still taking payment*",
           "still paying", "keep charging", "keeps charging", "kept charging", "keep billing", "keeps billing",
           "kept billing", "charging me", "billing me", "charged me", "billed me", "been charged", "been billed",
           "got charged", "got billed", "was charged", "was billed", "were charged", "get charged",
           "getting charged", "being charged", "charged again", "billed again", "charged anyway",
           "billed anyway", "another charge", "new charge", "taking money", "took money", "taken money",
           "debited", "charge on my", "charges on my", "still on my", "still showing", "still shows", "still pending",
           "charge is still", "charges are still", "money is still", "not been refunded", "not refunded",
           "never got a refund", "never got my refund", "no refund", "not got my refund", "refund has not",
           "money back"]
# Phone charging, cancellation fees and travel refunds are other questions.
NOT_BILLING = ["battery", "batteries", "charger", "chargers", "charging cable", "charging port", "plugged",
               "plug in", "outlet", "wireless charg*", "fast charg*", "electric car", "ev", "cancellation fee*",
               "cancel fee*", "early termination", "termination fee*", "flight", "flights", "airline*",
               "hotel", "hotels", "booking", "concert", "event", "ticketmaster", "train", "landlord", "lease",
               "charging slow*", "slowly", "charge my phone", "charge my laptop", "charging my phone",
               "charging my laptop", "phone is charging", "phone is still charging", "laptop is still charging",
               "update", "updates", "software"]
CHARGE_WORDS = ["charge", "charges", "charged", "transaction", "transactions", "statement", "statements", "billed",
                "debited", "withdrawal*", "my card", "my credit card", "my debit card", "on my bill", "on my account",
                "bank account", "payment", "payments"]
APP_WORDS = ["app", "apps", "app store", "apple", "iphone", "ipad", "itunes", "google play", "play store",
             "android", "in app"]
BNPL = ["affirm", "klarna", "afterpay", "sezzle", "pay later", "pay in 4", "pay in four", "bnpl"]

_W = re.compile


def _has(text, pattern):
    return pattern.search(" " + text + " ") is not None


_GYM = _W(r" (?:gym|gyms|membership|memberships|fitness|planet fitness|la fitness|crossfit|yoga studio|club"
          r"|health club|leisure centre|pool) ")
_APP = _W(r" (?:app|apps|app store|apple|iphone|ipad|itunes|google play|play store|android|in app) ")
_PROVIDER = _W(r" (?:provider|providers|phone company|phone plan|cell plan|mobile plan|carrier|cable|internet|isp"
               r"|broadband|wifi|verizon|comcast|xfinity|spectrum|t mobile|cox|sprint|vodafone|ee|o2|bt|sky|virgin"
               r"|satellite|dish|directv|tv package) ")
_ORDER = _W(r" (?:order|orders|ordered|my purchase|online purchase|item|items|amazon|delivery|shipped) ")

_AFTER_CANCEL = {
    "gym": ("Put it in writing: email the gym, or send the letter its contract asks for, with the date you "
            "cancelled and any confirmation, and ask it to stop billing you and refund every charge since. Many "
            "gyms only accept written or in-person notice, so check that clause. If they refuse, dispute the "
            "charges with your card issuer and ask your bank to stop future payments to the gym."),
    "app": ("First check that it really ended: on an iPhone, Settings > your name > Subscriptions, and on Android, "
            "Play Store > Payments & subscriptions, which show when a cancelled plan runs out. Charges taken after "
            "you cancelled can be refunded through reportaproblem.apple.com or Google Play's order history; if you "
            "signed up on the company's website, cancel and ask for the refund there."),
    "provider": ("Call or chat with them, give the date you cancelled and your confirmation or ticket number, and ask "
                 "them to reverse every charge since then and confirm it in writing. If they won't, dispute the "
                 "charges with your card issuer; in the US, a complaint at fcc.gov about a phone or internet company "
                 "usually gets a quick reply."),
    "order": ("If you cancelled before it shipped, the charge is often only a pending hold that disappears within 3 "
              "to 5 business days, and a refund can take 5 to 10 business days to show. If it's still there after "
              "that, send the seller your cancellation confirmation, and if that fails, dispute it with your card "
              "issuer."),
    "other": ("Contact the company with proof that you cancelled, like the confirmation email or number, and ask it "
              "to refund every charge since that date. If it drags its feet, dispute the charges with your bank or "
              "card issuer, which usually reverses them when you can show you cancelled, and ask the bank to stop "
              "future payments to that company."),
}


def _after_cancel(turn, ctx):
    text = turn.text
    if _has(text, _GYM):
        return _AFTER_CANCEL["gym"]
    if _has(text, _APP):
        return _AFTER_CANCEL["app"]
    if _has(text, _PROVIDER):
        return _AFTER_CANCEL["provider"]
    if _has(text, _ORDER):
        return _AFTER_CANCEL["order"]
    return _AFTER_CANCEL["other"]


_FEE = ("call the bank, card issuer or company, mention how long you've been a customer and that you usually pay "
        "on time, and politely ask them to waive it as a one-time courtesy. Pay what's due first or during the "
        "call, and set up autopay for at least the minimum so it doesn't happen again.")


def _late_fee(turn, ctx):
    if turn.qtype == "yesno":
        return "Often, yes, especially the first time: " + _FEE
    return "Ask nicely and it often works, especially the first time: " + _FEE


_DIRECT_DEBIT = _W(r" direct debits? ")


def _stop_recurring(turn, ctx):
    if _has(turn.text, _DIRECT_DEBIT):
        return ("You can cancel a direct debit yourself in your banking app or by calling the bank, and it stops "
                "straight away; tell the company too, so it doesn't chase you for money you still owe. If it took a "
                "payment it shouldn't have, the Direct Debit Guarantee gets you a full and immediate refund from "
                "your bank.")
    return ("Cancel with the company first and keep the confirmation, since that is what makes any later charge "
            "disputable. Then ask your bank or card issuer to block payments to that merchant: banks can stop "
            "recurring debits from a checking account, and a replacement card number cuts off most card charges. "
            "Anything taken after you cancelled can be disputed.")


ENTRIES = [
    {"id": "shopping.billing.charged_after_cancel",
     "any": CHARGED,
     "also": [CANCELLED],
     "not": NOT_BILLING,
     "answers": [_after_cancel],
     "ask": "",
     "weight": 0.1},
    {"id": "shopping.billing.charged_twice",
     "any": ["charged twice", "charged me twice", "billed twice", "billed me twice", "double charg*",
             "double billed", "double billing", "duplicate charge*", "duplicate payment*", "duplicate transaction*",
             "charged two times", "charged 2 times", "two charges", "2 charges", "same charge twice",
             "charged for it twice", "charged me for it twice", "paid twice", "charge twice", "charged double",
             "taken twice", "came out twice", "went through twice", "charge went through twice",
             "two identical charges", "two of the same charge"],
     "not": ["twice as much", "twice as expensive", "twice the price", "twice the amount", "twice a",
             "twice per", "twice in a row"] + NOT_BILLING[:12],
     "answers": ["Check first whether one of them is only a pending authorization, which usually drops off by "
                 "itself within 3 to 5 business days. If both charges post, contact the seller with your order "
                 "number and ask them to refund the duplicate; most fix it quickly. If they don't, dispute the "
                 "second charge with your card issuer, usually in its app, within 60 days of the statement."],
     "ask": "",
     "weight": 0.15},
    {"id": "shopping.billing.overcharged",
     "any": ["overcharg*", "over charg*", "charged me more than", "charged more than", "charged me the wrong",
             "charged the wrong", "wrong price", "wrong amount", "charged too much", "charged me too much",
             "charged me extra", "rang up wrong", "rang up at", "rang up higher", "rung up wrong", "scanned wrong",
             "scanned at a higher", "scanned higher", "shelf price", "price on the shelf", "price on the tag",
             "different price at the register", "different price at checkout", "higher at the register",
             "higher at checkout", "more at the register", "more at checkout", "wrong total", "padded the bill",
             "bill was wrong", "bill is wrong"],
     "not": ["how much should i charge", "how much to charge", "what should i charge", "what to charge",
             "should i charge", "babysit*", "my customers", "my clients", "freelanc*", "price my", "pricing my"]
            + NOT_BILLING[:12],
     "answers": ["Point it out politely with your receipt, the order confirmation or the shelf tag: most stores and "
                 "restaurants refund the difference on the spot, and some shops even give you the item free when it "
                 "scans above the shelf price. If they won't fix it, dispute the difference with your card issuer, "
                 "usually within 60 days of the statement."],
     "ask": "",
     "weight": 0.1},
    {"id": "shopping.billing.overcharged_register",
     "any": ["rang up", "rung up", "ring up", "rings up", "scanned", "scans", "scan", "register", "checkout",
             "check out", "till", "cashier", "receipt"],
     "also": [["higher", "more than", "wrong", "different", "extra", "overcharg*", "too much", "full price",
               "not the sale price", "instead of"],
              ["price", "prices", "priced", "tag", "shelf", "sticker", "advertised", "label", "sign", "sale price"]],
     "not": ["self checkout", "self check out", "how much should i charge", "my customers", "my clients",
             "receipt printer", "scanner app", "barcode app", "qr code"] + NOT_BILLING[:12],
     "answers": ["Point it out politely with your receipt, the order confirmation or the shelf tag: most stores and "
                 "restaurants refund the difference on the spot, and some shops even give you the item free when it "
                 "scans above the shelf price. If they won't fix it, dispute the difference with your card issuer, "
                 "usually within 60 days of the statement."],
     "ask": "",
     "weight": 0.1},
    {"id": "shopping.billing.unknown_charge",
     "any": ["do not recognize", "do not recognise", "unrecognized", "unrecognised", "did not make", "never made", "did not authorize", "did not authorise",
             "never authorized", "never authorised", "unauthorized", "unauthorised", "unknown charge*",
             "unfamiliar charge*", "strange charge*", "weird charge*", "odd charge*", "mystery charge*",
             "random charge*", "suspicious charge*", "unknown transaction*", "strange transaction*",
             "weird transaction*", "odd transaction*", "suspicious transaction*", "unfamiliar transaction*",
             "fraudulent charge*", "fraud charge*", "someone used my card", "somebody used my card",
             "someone is using my card", "someone has used my card", "never bought", "did not buy",
             "what is this charge", "what this charge", "who charged me"],
     "also": [CHARGE_WORDS],
     "not": ["package*", "parcel*", "delivered", "email*", "e mail*", "text", "texts", "message*", "login*",
             "log in", "sign in", "number", "caller", "device", "devices", "wifi", "network", "bluetooth",
             "credit report", "credit score", "face", "voice", "word", "words", "song", "app store",
             "google play", "in app", "sd card", "sim card", "memory card", "graphics card", "card reader",
             "reader", "usb", "printer", "laptop", "computer", "pc"] + BNPL,
     "answers": ["Look up the name on the statement first, since many companies bill under a parent company or a "
                 "shortened name, and check for a forgotten subscription, a free trial that rolled over or a "
                 "family member's purchase. If it's still a mystery, call your bank or card issuer right away: "
                 "they'll dispute it, cancel the card and send a new one, and you won't owe for fraud you report "
                 "quickly."],
     "ask": "",
     "weight": 0.1},
    {"id": "shopping.billing.late_fee",
     "any": ["late fee", "late fees", "late charge", "late charges", "late payment fee*", "overdraft fee*",
             "overdraft charge*", "nsf fee*", "returned payment fee*", "penalty fee*", "penalty apr"],
     "also": [["waive*", "remove", "removed", "reverse", "reversed", "refund*", "get rid of", "take off",
               "taken off", "forgive*", "back", "dispute*", "ask them", "ask for", "get out of", "drop",
               "dropped", "erase*", "wipe*", "cancel*", "negotiate*", "talk them", "courtesy", "avoid paying",
               "not pay", "get it removed", "get the fee"]],
     "not": BNPL + ["landlord", "rent", "library", "book", "books", "parking", "ticket*", "tax", "taxes", "irs",
                    "hmrc", "school", "tuition", "daycare", "should i charge", "can i charge", "my tenant*"],
     "answers": [_late_fee],
     "ask": "",
     "weight": 0.1},
    {"id": "shopping.billing.find_subscriptions",
     "any": ["all my subscriptions", "my subscriptions", "what subscriptions", "which subscriptions",
             "subscriptions i am paying", "subscriptions i pay", "subscriptions i have", "subscriptions i am",
             "subscription i am paying", "subscription i pay", "every subscription", "each subscription",
             "everything i am subscribed", "everything i pay for every month", "everything i pay for monthly",
             "everything i am paying for",
             "forgotten subscription*", "subscriptions i forgot", "subscription i forgot", "unused subscription*",
             "subscriptions i do not use", "subscriptions i never use", "track of subscriptions",
             "track of my subscriptions", "track my subscriptions", "too many subscriptions",
             "lost track of", "lose track of", "recurring charges", "recurring payments", "recurring charge",
             "subscription creep", "audit my subscriptions", "subscription audit", "paying for subscriptions",
             "paying for things i do not use", "what i am subscribed to", "what am i subscribed to",
             "subscribed to"],
     "also": [["find", "see", "list", "track", "check", "forgot", "forgotten", "what", "which", "all", "how many",
               "figure out", "paying for", "audit", "review", "too many", "lose", "lost", "unused", "find out",
               "look up", "where", "show", "keep"],
              ["subscription", "subscriptions", "recurring", "paying for", "subscribed", "charges", "payments"]],
     "not": ["youtube channel", "newsletter*", "magazine*", "my channel", "subscribers", "best streaming",
             "worth it", "cheapest", "family plan", "share"],
     "answers": ["Scan your last two or three bank and card statements for repeating charges, then check the lists "
                 "on your phone: Settings > your name > Subscriptions on an iPhone, and Payments & subscriptions in "
                 "the Google Play Store. Many banking apps flag recurring payments too, and tools like Rocket Money "
                 "list them all and can cancel the ones you no longer use."],
     "ask": "",
     "weight": 0.05},
    {"id": "shopping.billing.stop_recurring",
     "any": ["stop a recurring", "stop recurring", "stop the recurring", "block a recurring", "block recurring",
             "cancel a recurring", "cancel recurring", "cancel the recurring", "stop a payment", "stop payment",
             "stop payments", "stop the payments", "block payment*", "block a merchant", "block the merchant",
             "block a company", "block the company", "stop a company", "stop the company", "stop them from charging",
             "stop them charging", "stop it from charging", "stop charging me", "stop billing me",
             "stop taking money", "stop taking payments", "stop auto pay*", "stop autopay", "stop automatic payment*",
             "cancel automatic payment*", "cancel auto pay*", "cancel autopay", "stop direct debit*",
             "cancel a direct debit", "cancel direct debit*", "cancel my direct debit*", "cancel the direct debit",
             "stop a direct debit", "stop the direct debit", "stop a standing order", "cancel a standing order"],
     "not": APP_WORDS + NOT_BILLING[:12] + ["check", "checks", "cheque", "cheques"],
     "answers": [_stop_recurring],
     "ask": "",
     "weight": 0.1},
]
