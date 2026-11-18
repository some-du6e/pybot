"""App stores beyond picking an app: refunds for a purchase, cancelling a subscription or free trial,
stopping kids' in-app purchases, what it costs to publish an app, which language apps are written in,
and building one without code. Store names and app picks live in apps.py and lists/tech_types.py."""

import re

# Where an app purchase or subscription happens.
STORE = ["app store", "apple", "iphone", "ipad", "itunes", "google play", "play store", "android", "app", "apps",
         "in app", "game", "games", "subscription", "subscriptions"]
KIDS = ["kid", "kids", "child", "children", "son", "daughter", "toddler", "teen", "teenager", "grandkid*", "nephew",
        "niece", "grandson", "granddaughter"]
APP = ["iphone app", "ios app", "android app", "mobile app", "an app", "my app", "my own app", "apps", "app development",
       "make an app", "build an app", "create an app", "phone app", "iphone apps", "android apps", "mobile apps",
       "develop an app", "making apps", "building apps"]

_APPLE = re.compile(r" (?:iphone|iphones|ipad|ipads|ios|apple|app store|itunes|mac|macbook|apple tv|apple watch) ")
_GOOGLE = re.compile(r" (?:android|google play|play store|google|samsung|galaxy|pixel|chromebook) ")
_APPLE_REFUND = ("go to reportaproblem.apple.com, sign in with your Apple ID, pick the purchase and choose Request a "
                 "refund with a short reason. Apple usually replies within a day or two, and requests made soon "
                 "after buying go best.")
_GOOGLE_REFUND = ("open play.google.com > Account > Order history, find the purchase and choose Request a refund: "
                  "within 48 hours of buying it's usually approved, and after that you ask the app's developer.")


def _refund(turn, ctx):
    text = " " + turn.text + " "
    apple, google = _APPLE.search(text), _GOOGLE.search(text)
    if apple and not google:
        return "Usually, yes: " + _APPLE_REFUND
    if google and not apple:
        return "Usually, yes: " + _GOOGLE_REFUND
    return ("Usually, yes. For Apple, " + _APPLE_REFUND + " On Google Play, " + _GOOGLE_REFUND)


ENTRIES = [
    {"id": "technology.app_store.refund",
     "any": ["refund", "refunds", "refunded", "money back", "charged by mistake", "accidentally bought",
             "accidentally purchased", "bought by accident", "purchased by accident", "accidental purchase",
             "bought by mistake", "purchased by mistake"],
     "also": [STORE],
     "not": ["flight", "airline", "hotel", "amazon order", "store credit", "restaurant", "ticket", "tickets", "uber",
             "doordash", "package", "parcel", "receipt", "shop", "clothes", "shoes", "kid", "kids", "child",
             "son", "daughter"],
     "answers": [_refund],
     "ask": ""},
    {"id": "technology.app_store.cancel_subscription",
     "any": ["cancel", "cancelling", "canceling", "unsubscribe", "stop paying",
             "stop the charges", "stop charging me", "keeps charging", "still charging", "charging me", "charged me",
             "auto renew", "auto renewal", "auto renews", "turn off renewal", "renewing", "from renewing", "stop renewing",
             "stop it renewing", "renews", "renew"],
     "also": [["subscription", "subscriptions", "subscribed", "free trial", "trial", "app", "apps", "app store",
               "google play", "play store", "premium", "netflix", "spotify", "disney", "hulu", "youtube premium",
               "apple music", "icloud", "duolingo", "audible"]],
     "not": ["gym", "membership", "phone plan", "phone contract", "cable", "insurance", "flight", "hotel",
             "reservation", "order", "wedding", "meeting", "appointment", "class", "amazon prime", "newspaper",
             "magazine", "battery", "charger", "charging cable", "charging port", "wireless charging"],
     "answers": ["On an iPhone, go to Settings > your name > Subscriptions, tap the subscription and choose Cancel; "
                 "on Android, open the Play Store, tap your profile icon > Payments & subscriptions > "
                 "Subscriptions. If you signed up on the company's website, cancel in your account settings there "
                 "instead. Cancel at least a day before a trial ends, and you keep access until the paid period "
                 "runs out."],
     "ask": ""},
    {"id": "technology.app_store.kids_purchases",
     "any": ["in app purchase", "in app purchases", "in app purchasing", "bought stuff", "buying stuff",
             "buying things", "bought things", "spent money", "spending money", "racked up", "ask to buy", "purchases",
             "robux", "v bucks", "unexpected charges", "surprise charges", "charges on my card", "charged my card",
             "used my card", "used my credit card", "buying gems", "bought gems", "buying coins", "bought coins",
             "made purchases", "making purchases", "spent hundreds", "spent a fortune"],
     "also": [KIDS,
              ["ipad", "iphone", "tablet", "phone", "app", "apps", "game", "games", "roblox", "fortnite", "minecraft",
               "app store", "play store", "google play", "in app", "my account", "my card"]],
     "not": ["allowance", "pocket money", "chores", "budget for", "teach", "lesson", "save money", "piggy bank"],
     "answers": ["Turn on Ask to Buy in Family Sharing on Apple devices, so every purchase needs your approval, or "
                 "block in-app purchases under Settings > Screen Time > Content & Privacy Restrictions > iTunes & "
                 "App Store Purchases. On Android, set the Play Store to require your password for all purchases "
                 "(Settings > Authentication) or use Family Link. Then ask Apple or Google to refund the "
                 "accidental charges; first requests are often granted."],
     "ask": ""},
    {"id": "technology.app_store.publish_cost",
     "any": ["publish", "publishing", "put an app", "put my app", "release my app", "launch my app", "list my app",
             "get my app on", "upload my app", "submit my app", "developer account", "developer program",
             "put it on the app store", "get it on the app store", "sell my app", "selling my app", "sell an app"],
     "also": [["cost", "costs", "fee", "fees", "how much", "price", "pay", "expensive", "charge", "charges"],
              APP + ["app", "app store", "play store", "google play", "developer account", "developer program"]],
     "not": ["refund", "subscription", "in app", "buy", "bought", "purchase", "purchases", "download",
             "downloading", "book", "books", "music", "song", "songs", "podcast", "article", "paper"],
     "answers": ["Apple charges $99 a year for its Developer Program, which you need to publish on the App Store, "
                 "while Google Play has a one-time $25 registration fee. After that, both take 15% of sales and "
                 "subscriptions for most small developers (30% above $1 million a year), and free apps cost "
                 "nothing more than the account fee."],
     "ask": ""},
    {"id": "technology.app_store.which_language",
     "any": ["swift", "kotlin", "programming language", "programming languages", "coding language",
             "coding languages", "language should i learn", "languages should i learn", "what language",
             "which language", "what languages", "which languages", "learn to code", "need to code",
             "know how to code", "have to code", "learn coding"],
     "also": [APP],
     "not": ["website", "websites", "web developer", "game", "games", "data science", "ai", "machine learning",
             "spanish", "french", "german", "duolingo", "language app", "language apps", "language learning",
             "learn a language", "sign language"] + KIDS,
     "answers": ["iPhone apps are written in Swift with Apple's free Xcode, which needs a Mac, and Android apps in "
                 "Kotlin with Android Studio. To build for both from one codebase, Flutter (Dart) and React Native "
                 "(JavaScript) are the popular choices. Apple's Swift Playgrounds and Google's Android Basics with "
                 "Compose course are free, friendly places to start."],
     "ask": ""},
    {"id": "technology.app_store.no_code_website",
     "any": ["no code", "without coding", "without code", "without programming", "without knowing how to code",
             "zero coding", "no coding", "no programming", "can not code", "do not know how to code",
             "do not code", "not a coder", "not a programmer", "no experience coding", "no coding experience",
             "no coding skills", "zero coding skills", "drag and drop"],
     "also": [["website", "websites", "site", "online store", "online shop", "blog", "portfolio"]],
     "not": ["app", "apps", "game", "games", "email", "newsletter"],
     "answers": ["Yes: Wix and Squarespace let you build a good-looking site from templates by dragging and "
                 "dropping, Shopify is the easy choice for selling products, and WordPress.com suits blogs. Pick a "
                 "template close to what you want, swap in your own photos and text, and connect your own domain "
                 "name for about $10 to $20 a year."],
     "ask": ""},
    {"id": "technology.app_store.no_code",
     "any": ["no code", "without coding", "without code", "without programming", "without knowing how to code",
             "zero coding", "no coding", "no programming", "can not code", "do not know how to code",
             "do not code", "not a coder", "not a programmer", "no experience coding", "no coding experience",
             "no coding skills", "zero coding skills", "drag and drop"],
     "also": [["app", "apps", "website", "websites", "site", "tool", "tools", "platform", "platforms", "builder",
               "builders", "online store", "online shop"]],
     "not": ["game", "games", "email", "newsletter", "website", "websites", "site", "online store", "online shop",
             "blog", "portfolio"],
     "answers": ["Yes. No-code builders like Glide, Adalo and Bubble let you make an app from drag-and-drop screens "
                 "and a built-in database, and Glide can turn a Google Sheet into a working app in an afternoon. "
                 "For a website, Wix, Squarespace and Webflow work the same way. Start on a free plan and sketch "
                 "your main screens on paper first."],
     "ask": ""},
]
