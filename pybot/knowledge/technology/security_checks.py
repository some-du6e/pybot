"""Is this message a scam, and two everyday security calls (reusing one password, saving a card).

The scam check answers by who the message claims to be from (tech support, the tax office, a
grandchild in trouble, a prize, a job, a parcel or toll fee, a bank, an account service, the
government's pension office, an investment), and a bank call gets "hang up and call the number on
your card". After the click ("I already clicked", "I gave them my card") belongs to
security_aspects.clicked_link and security.hacked_account; news, photos, reviews, shops and
websites have their own entries. Near misses to keep out: real estate, real life, "is it real
love", a friend's news."""

import re

CHANNEL = ["email", "emails", "e mail", "text", "texts", "texted", "text message*", "message", "messages", "messaged",
           "messaging me", "sms",
           "dm", "dms", "whatsapp", "messenger", "link", "links", "a call", "the call", "phone call*", "called me",
           "calling me", "call from", "calls from", "caller", "voicemail*", "voice mail*", "rang me", "phoned me",
           "pop up", "pop ups", "popup*", "notification*"]
CHECK = ["tell if", "tell whether", "tell that", "tell the difference", "know if", "know whether", "check if",
         "check whether", "verify", "how can i tell", "how do i tell", "how do i know", "how can i know",
         "how can i check", "how do i check", "is this", "is it", "is that", "was it", "was this", "was that",
         "should i trust", "can i trust", "trust it", "trust this", "safe to", "should i click", "should i open",
         "should i call", "should i reply", "should i respond", "should i answer", "should i pay",
         "should i believe", "should i worry", "should i be worried", "should i be concerned", "worried",
         "suspicious", "sketchy", "seems off", "looks off", "too good to be true", "real or", "or real", "or fake",
         "or a scam", "or not", "really from", "actually from", "really them", "really him", "really her"]
AFTER = ["clicked", "tapped on", "i tapped", "gave them", "gave him", "gave her", "i gave", "entered my", "typed my",
         "already paid", "already sent", "i sent them", "i sent him", "i sent her", "sent money", "i paid",
         "got scammed", "been scammed", "was scammed", "scammed me", "scammed out", "fell for", "hacked",
         "lost money", "they took", "replied", "i responded", "i answered", "how do i report", "where do i report", "how to report", "report it",
         "stop getting", "stop receiving", "block them", "block these"]
OFF_TOPIC = ["news", "article", "articles", "headline*", "photo", "photos", "picture", "pictures", "image",
             "images", "review", "reviews", "website", "websites", "site", "store", "shop", "shops", "friends",
             "love", "loves", "boyfriend", "girlfriend", "crush", "real estate", "real time", "real life",
             "real world", "for real", "real name", "newsletter*", "marketing", "customers", "subscribers", "spam musubi", "fake tan", "fake nails", "fake plant*"]

_W = re.compile


def _has(text, pattern):
    return pattern.search(" " + text + " ") is not None


_CALL = _W(r" (?:a|the|phone) calls? | called me | calling me | calls? from | caller | voice ?mails? | rang me "
           r"| phoned me | on the phone | (?:someone|somebody|they|he|she|a man|a woman|a guy|a lady) (?:called|rang)"
           r" | called (?:saying|and|to|about|claiming|pretending|from) ")
_WRITTEN = _W(r" (?:e ?mails?|texts?|texted|text messages?|messages?|sms|dms?|whatsapp|messenger|links?) ")
_SENDERS = [
    ("tech", _W(r" (?:tech|technical|computer) support | microsoft | windows | apple support | geek squad "
                r"| (?:computer|laptop|pc|mac) (?:has|is infected|got)| pop ?ups? | popups? | remote access ")),
    ("pension", _W(r" social security | ssa | ssn | medicare | pension ")),
    ("tax", _W(r" irs | hmrc | cra | ato | tax | taxes | tax refund | tax office ")),
    ("family", _W(r" grand(?:son|daughter|child|children|kid|kids)s? | bail | jail | arrested | in trouble "
                  r"| hi (?:mum|mom|dad) | new number | lost (?:his|her|my|their) phone ")),
    ("prize", _W(r" won | win | winner | prize | prizes | lottery | sweepstakes | giveaway | raffle | free iphone ")),
    ("job", _W(r" jobs? | job offer | recruiters? | hiring | hired | work from home | remote work | interview ")),
    ("toll", _W(r" tolls? | e ?zpass | sunpass | fastrak | toll road ")),
    ("parcel", _W(r" packages? | parcels? | deliver(?:y|ies) | redeliver(?:y)? | usps | ups | fedex | dhl "
                  r"| royal mail | evri | customs fee | shipping fee | post office ")),
    ("crypto", _W(r" crypto | bitcoin | invest(?:ment|ing|ments)? | trading | guaranteed returns ")),
    ("payapp", _W(r" venmo | zelle | cash app | sent me money ")),
    ("contact", _W(r" (?:friend|friend s|boss|manager|coworker|colleague|cousin|aunt|uncle|sister|brother|son|daughter)"
                   r" .*(?:money|gift cards?|cash|loan|wire|codes?|verification code)")),
    ("bank", _W(r" banks? | banking | fraud (?:department|team) | chase | wells fargo | barclays | hsbc | citi "
                r"| card (?:is|was|has been) (?:blocked|locked|frozen) ")),
    ("account", _W(r" amazon | netflix | paypal | apple id | icloud | microsoft account | google account "
                   r"| facebook | instagram | (?:account|subscription) (?:is |was |has been )?(?:locked|suspended"
                   r"|on hold|closed|cancelled|canceled|expired) | payment (?:failed|declined) | verify ")),
    ("bank", _W(r" credit card | debit card ")),
]

_ANSWERS = {
    "tech": "That's a scam: Microsoft, Apple and other tech companies never call, text or flash a pop-up asking "
            "you to ring them about a virus. Hang up or close the browser tab, and never let a caller install "
            "remote-access software or take payment by gift card. If you already let them in, uninstall what they "
            "added, run a scan and change your passwords.",
    "pension": "It's a scam: the Social Security Administration doesn't call to threaten arrest, suspend your "
               "number or demand payment by gift card, wire or crypto. Hang up without pressing anything, and if "
               "you're worried, call the SSA yourself at 1-800-772-1213 or check your account at ssa.gov.",
    "tax": "Treat it as a scam: the IRS (and HMRC in the UK) writes to you by post first, never threatens arrest "
           "and never asks for payment by gift card, wire or crypto or for your details by text or email. Don't "
           "reply or click; log in to your tax account on the official website or call the number listed there.",
    "family": "That's the classic grandparent scam: someone poses as a grandchild or child in trouble, begs you to "
              "keep it secret and wants bail, hospital or phone money fast. Hang up or stop replying and call them "
              "on the number you already have, or ask a relative; police and courts never take bail by gift card, "
              "wire transfer or a courier collecting cash.",
    "prize": "It's a scam: real contests never make you click a link, pay a fee or hand over card details to claim "
             "a prize, least of all one you never entered. Don't tap the link or reply; delete it, block the "
             "sender, and forward scam texts to 7726 so your carrier can stop them.",
    "job": "Be careful, because fake job offers are common: watch for messages out of the blue, high pay for easy "
           "work, interviews by chat only, and any request to pay for equipment or training or to deposit a check "
           "for them. Look the company up yourself and apply through its own careers page; a real employer never "
           "asks you to pay to start.",
    "toll": "That's a widespread scam: toll agencies like E-ZPass, SunPass and FasTrak don't text links demanding "
            "unpaid tolls. Don't click; log in to your toll account through the official website or app, or call "
            "the number on your statement, and forward the text to 7726.",
    "parcel": "Almost certainly a scam: USPS, UPS, FedEx, DHL and Royal Mail don't text links asking for a small "
              "redelivery or customs fee. Don't click; paste the tracking number into the carrier's own website or "
              "app to check, then delete the message and forward it to 7726.",
    "crypto": "Treat it as a scam: guaranteed or very fast returns, pressure to act now and requests to pay in "
              "crypto or gift cards are the giveaways. Never send money to someone you've only met online, and "
              "check any firm on your regulator's register (the SEC's or FINRA's in the US, the FCA's in the UK).",
    "payapp": "It's very often a scam: the 'accidental' payment usually comes from a stolen card, so when it's "
              "reversed you lose whatever you sent back. Don't return it yourself; ask Venmo, Zelle or Cash App "
              "support to reverse the payment, and never move money for a stranger.",
    "contact": "Check with them another way before you send anything: scammers who break into an account, or "
               "copy a name, message that person's friends and coworkers asking for money, gift cards or a code. "
               "Call or text them on the number you already have, and never pass on a verification code someone "
               "texts you.",
    "bank_call": "Hang up and call the number on the back of your card yourself. Banks never ask for your PIN, full "
                 "password or a one-time code over the phone, and scammers can fake caller ID so the call looks "
                 "like it's really from your bank.",
    "bank": "Treat it as phishing: warnings about a locked account, a link to click and a sender address that "
            "doesn't match the bank's website are the classic signs. Don't click; open your bank's app or type "
            "its web address yourself, or call the number on the back of your card, then report the message to "
            "the bank and delete it.",
    "account": "Probably not real: messages saying your account is locked or a payment failed are among the most "
               "common phishing tricks. Don't click the link; open the app or type the site's address yourself and "
               "check your account there. If nothing's wrong, report the message as phishing and delete it.",
    "call": "Be suspicious of any caller who pushes you to act fast, asks for codes, passwords or card details, or "
            "wants payment by gift card, wire or crypto. Hang up and call the company back on a number you look "
            "up yourself, since caller ID is easy to fake.",
    "message": "Look for the classic signs: pressure to act fast, a sender address or number that doesn't match "
               "the company, small spelling slips, and a link or attachment you weren't expecting. Don't click or "
               "reply; contact the company through its own app or a number you look up yourself, and report the "
               "message as phishing.",
}


def _scam_message(turn, ctx):
    text = turn.text
    for name, pattern in _SENDERS:
        if _has(text, pattern):
            if name == "bank" and _has(text, _CALL):
                return _ANSWERS["bank_call"]
            return _ANSWERS[name]
    if _has(text, _CALL) and not _has(text, _WRITTEN):
        return _ANSWERS["call"]
    return _ANSWERS["message"]


PASSWORD = ["password", "passwords", "passcode", "passcodes", "passphrase*", "login", "logins", "pin", "pins"]
_OK_ASK = _W(r" (?:ok|okay|fine|safe|alright|all right|acceptable|get away with|good enough) ")
_REUSE = ("if one site gets breached, attackers try that email and password on banks, email and shopping sites, so "
          "one leak can open every account. Let a password manager such as Bitwarden, 1Password or the one built "
          "into your phone create and remember a different password for each site, starting with your email and "
          "bank.")


_RISK_ASK = _W(r" (?:bad|risky|dangerous|unsafe|insecure|a problem|a big deal|a risk|a mistake|stupid|dumb) ")


def _password_reuse(turn, ctx):
    if turn.qtype != "yesno":
        return "It's a real risk: " + _REUSE
    if _has(turn.focus, _RISK_ASK):
        return "Yes, it really is: " + _REUSE
    if _has(turn.focus, _OK_ASK):
        return "No, it isn't safe: " + _REUSE
    # "Should I / can I use the same password for everything?"
    return "Better not, even with a strong one: " + _REUSE


BROWSER = ["chrome", "safari", "firefox", "edge", "browser", "browsers", "autofill", "auto fill"]
_BROWSER = _W(r" (?:chrome|safari|firefox|edge|browsers?|autofill|auto fill) ")


def _save_card(turn, ctx):
    if _has(turn.text, _BROWSER):
        return ("It's reasonably safe: Chrome, Safari and Edge keep saved cards encrypted, and they can ask for your "
                "fingerprint, face or computer password before filling one in, so turn that check on in the autofill "
                "settings. Lock your computer with a password, and don't save cards in a browser on a shared "
                "computer.")
    return ("It's usually fine with big, trusted apps and stores, which keep your card encrypted, and a credit card "
            "limits what you'd lose in a breach. Protect the account with a strong password and two-factor login, "
            "and where you can, pay with Apple Pay, Google Pay or PayPal so the shop never stores your real card "
            "number.")


ENTRIES = [
    {"id": "technology.security_checks.scam_message",
     "any": ["scam", "scams", "scammer", "scammers", "scammy", "fake", "legit", "legitimate", "real", "genuine",
             "phishing", "phish", "spam", "fraud", "fraudulent", "hoax", "really from", "actually from", "really him",
             "really her", "really them", "really my", "really you", "actually him", "actually her",
             "actually them"],
     "also": [CHANNEL, CHECK],
     "not": AFTER + OFF_TOPIC,
     "answers": [_scam_message],
     "ask": "",
     "weight": 0.05},
    {"id": "technology.security_checks.password_reuse",
     "any": ["same password*", "same login*", "same pin", "one password for", "one password on", "reuse*",
             "re use", "re using", "reusing", "recycle my password*", "recycling password*"],
     "also": [PASSWORD],
     "not": ["password manager*", "manager", "managers", "forgot", "forgotten", "reset", "wifi password",
             "wi fi password", "locked out"],
     "answers": [_password_reuse],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.security_checks.save_card",
     "any": ["card details", "card info", "card information", "card number", "card numbers", "my card", "my cards",
             "credit card", "credit cards", "debit card", "debit cards", "payment info", "payment information",
             "payment details", "payment method*", "card on file"],
     "also": [["save", "saved", "saving", "saves", "remember", "remembers", "remembering", "store", "stored",
               "storing", "stores", "on file", "keep my", "keeps my", "autofill", "auto fill"],
              ["safe", "safely", "safer", "risky", "risk", "should i", "secure", "ok", "okay", "good idea",
               "bad idea", "dangerous", "worth it", "a problem", "trust"]],
     "not": ["password", "passwords", "gift card*", "sim card*", "sd card*", "memory card*", "graphics card*",
             "business card*", "report card*", "card game*", "lost my card", "stolen", "cancel my card", "debt",
             "credit score", "interest", "kids", "child", "children", "son", "daughter"],
     "answers": [_save_card],
     "ask": "",
     "weight": 0.08},
]
