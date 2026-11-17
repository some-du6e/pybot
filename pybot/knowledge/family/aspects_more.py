"""More aspects of everyday family topics: a family gift exchange, a potluck dish when you can't
cook, blending two families' holiday traditions, a toast at an anniversary party, a lunch that comes
home uneaten, sharing photos with grandparents who aren't online, splitting the cost of a reunion and
gifts for a grandparent in a care home.
"""

from .words import GRAND, KIDS, SIB

_POTLUCK = ["potluck", "potlucks", "pot luck"]
_LUNCH = ["lunch", "lunches", "lunchbox", "lunchboxes", "lunch box", "lunch bag", "packed lunch", "school lunch"]
# Ways a family cuts the pile of presents down to one gift each.
_EXCHANGE = ["secret santa", "white elephant", "yankee swap", "gift exchange", "gift swap", "draw names",
             "drawing names", "name draw", "pollyanna", "kris kringle", "too many gifts", "too many presents",
             "buy for everyone", "buying for everyone", "gifts for everyone", "presents for everyone"]
_WORK = ["office", "work", "coworker", "coworkers", "colleague", "colleagues", "team", "company", "employees",
         "staff", "classroom", "students"]

ENTRIES = [
    {"id": "family.holidays.gift_exchange",
     "any": _EXCHANGE + ["spending limit", "price limit", "spend limit", "dollar limit", "limit", "budget",
                         "how much", "rules", "how does it work", "how do we"],
     "also": [_EXCHANGE,
              ["family", "families", "relatives", "cousins", "siblings", "in laws", "extended family", "christmas",
               "holiday", "holidays"]],
     "not": _WORK + ["gift idea", "gift ideas", "what to get", "what should i get", "what to buy",
                     "what should i buy", "good gift", "a gift for", "gift for", "present for"],
     "answers": ["Draw names so each person buys one good gift instead of many small ones; a free site or app like "
                 "Elfster or DrawNames handles the draw and wish lists, and a $25 to $50 limit suits most families, "
                 "with kids either in their own draw or getting gifts from everyone. A white elephant swap with a "
                 "$20 to $30 cap adds a game, since people can steal gifts as they're opened."],
     "ask": ""},
    {"id": "family.potluck.no_cook",
     "any": ["can not cook", "cannot cook", "do not cook", "no time to cook", "not a cook", "bad cook",
             "terrible cook", "no cooking", "no cook", "store bought", "buy something", "pick up something",
             "without cooking", "do not have time", "last minute"],
     "also": [_POTLUCK],
     "answers": ["Bring something that needs no cooking but still looks generous: a big fruit salad or platter, a "
                 "cheese, cracker and grape board, a veggie tray with hummus, a bakery pie or cookies, or a couple "
                 "of rotisserie chickens. Drinks, ice, rolls or paper plates are always welcome too, since hosts "
                 "run short on them."],
     "ask": ""},
    {"id": "family.traditions.blend",
     "any": ["blend", "blending", "combine", "combining", "merge", "merging", "mix of", "both families",
             "both sides", "two families", "different traditions", "interfaith", "different religions",
             "his traditions", "her traditions", "their traditions", "my traditions", "our traditions"],
     "also": [["tradition", "traditions", "holiday", "holidays", "christmas", "hanukkah", "diwali", "eid",
               "thanksgiving", "customs", "culture", "cultures"],
              ["partner", "husband", "wife", "boyfriend", "girlfriend", "spouse", "fiance", "fiancee", "in laws",
               "stepkids", "stepchildren", "blended", "married", "marriage", "both families", "two families",
               "both sides", "interfaith"]],
     "not": ["split the holidays", "split holidays", "which family", "whose family", "alternate"],
     "answers": ["Each of you picks the one or two traditions that mattered most growing up, and you keep those "
                 "for sure, then add one new thing that belongs to your family alone. The rest can take turns year "
                 "by year, and with two faiths or cultures, celebrating both, like a menorah next to the tree, is "
                 "common and gives kids twice the stories."],
     "ask": ""},
    {"id": "family.anniversary.toast",
     "any": ["speech", "toast", "say a few words", "what to say", "what should i say", "give a speech",
             "raise a glass"],
     "also": [["anniversary", "anniversaries", "vow renewal"]],
     "not": ["card", "cards", "text", "message"],
     "answers": ["Keep it to two or three minutes: welcome everyone, then tell one or two short stories that show "
                 "who they are together, like how they met or a moment that sums them up. Say what their marriage "
                 "has taught you or the family, and finish by asking everyone to raise a glass to them by name. "
                 "Practise it out loud a few times and keep notes on a card."],
     "ask": ""},
    {"id": "family.lunch.uneaten",
     "any": ["does not eat", "never eats", "will not eat", "barely eats", "brings it back", "comes back",
             "comes home", "untouched", "uneaten", "half eaten", "leaves it", "throws it away", "throws it out",
             "skips lunch", "not eating"],
     "also": [_LUNCH, KIDS],
     "not": ["soggy", "mushy", "cold", "warm", "hot"],
     "answers": ["Lunch breaks are short and noisy, so make it fast to eat: small finger foods like cut fruit, "
                 "cheese cubes, crackers, a mini sandwich or wrap, in a box your child can open alone. Let them "
                 "help choose and pack it, include one favorite every day, and keep portions small. Plenty of kids "
                 "eat little at school and make up for it at an after-school snack, which is fine."],
     "ask": ""},
    {"id": "family.grandparents.photos_offline",
     "any": ["photos", "photo", "pictures", "picture", "pics"],
     "also": [GRAND,
              ["no internet", "not online", "without internet", "no smartphone", "no computer", "no email",
               "not on facebook", "does not have", "do not have", "does not use", "do not use", "can not use",
               "not good with", "not tech", "technology", "print", "printed", "mail", "send", "share", "show"]],
     "not": ["take photos", "take pictures", "photographer", "camera", "frame my", "edit", "old photos",
             "old pictures", "scan", "scanning", "digitize", "restore"],
     "answers": ["Print them: services like Shutterfly, FreePrints or a pharmacy photo counter can mail prints "
                 "straight to their door, and a small monthly album or a photo calendar gives them something to "
                 "show friends. A digital frame with its own connection, like Aura or Nixplay, lets you add "
                 "pictures from your phone while they just watch them appear, with nothing to set up on their "
                 "side."],
     "ask": ""},
    {"id": "family.reunion.costs",
     "any": ["cost", "costs", "pay for", "paying for", "split the cost", "budget", "expenses", "fees", "fee",
             "fund", "afford", "money", "on a budget"],
     "also": [["reunion", "reunions"]],
     "answers": ["Set a simple per-family or per-adult fee from a rough budget, with kids free or half price, and "
                 "collect it ahead through Venmo, PayPal or a sign-up page. Keep costs down with a park pavilion or "
                 "someone's backyard and a potluck or catered barbecue, and let relatives who want to give more "
                 "sponsor something specific, like the T-shirts or the dessert table."],
     "ask": ""},
    {"id": "family.gifts.care_home",
     "any": ["nursing home", "care home", "assisted living", "dementia", "alzheimer", "alzheimers",
             "alzheimer's", "memory care", "retirement home", "bedridden", "in the hospital", "senior living"],
     "also": [["gift", "gifts", "present", "presents", "bring", "give", "get her", "get him", "christmas",
               "birthday"]],
     "answers": ["Comfort and connection win: a soft fleece blanket or robe, non-slip socks, a digital photo frame "
                 "you fill from afar, large-print puzzle books, a favorite snack or a small easy plant. With memory "
                 "loss, keep it simple and familiar: a photo album with names written under each face, music from "
                 "their teens and twenties, or a fidget blanket for restless hands."],
     "ask": ""},
    {"id": "family.celebrate.low_key_birthday",
     "any": ["low key", "nothing fancy", "anything fancy", "no fuss", "any fuss", "a fuss", "without a party",
             "without a big party", "no party", "a big party", "big fuss", "quiet", "small celebration",
             "simple celebration", "something simple", "keep it simple", "keep it small", "hates parties",
             "does not like parties", "not a party person", "does not want a party"],
     "also": [["birthday", "birthdays", "60th", "65th", "70th", "75th", "80th", "85th", "90th", "95th", "100th",
               "milestone", "turning"]],
     "not": KIDS + ["1st", "first birthday", "sweet 16", "21st", "18th", "16th"],
     "answers": ["Bring the celebration to them: their favorite meal at home or at the place they always love, "
                 "with just the closest family. Ask relatives and old friends to send a card or a short video with "
                 "a favorite memory, set out photos from each decade to look through together, and let the guest "
                 "of honor choose the plan; a small cake and good company often mean more than a crowd."],
     "ask": ""},
    {"id": "family.chosen_family",
     "any": ["chosen family", "found family", "family by choice", "like family", "feel like family",
             "feels like family", "more like family", "like a sister to me", "like a brother to me",
             "like my sister", "like my brother", "like a second mom", "like a second family", "second family"],
     "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "puppy", "kitten", "work", "coworkers", "team"],
     "answers": ["Absolutely: many people have a chosen family of close friends, mentors or neighbors who give "
                 "them the support, history and belonging family is meant to. Family is about who shows up for you, "
                 "not only shared blood, so it's fine to spend holidays with them, list them as emergency contacts "
                 "and treat them as kin, alongside or instead of relatives."],
     "ask": ""},
    {"id": "family.grandparents.thank_childcare",
     "any": ["thank", "thanks", "thank you", "show appreciation", "appreciation", "appreciate", "repay",
             "make it up to"],
     "also": [GRAND + ["my mom", "my mum", "my mother", "my dad", "my parents", "mother in law", "in laws",
                       "my sister", "my aunt", "my neighbor"],
              ["babysit", "babysits", "babysitting", "childcare", "child care", "watch my", "watches my",
               "watching my", "watch our", "watches our", "watching our", "watch the kids", "watches the kids",
               "look after", "looks after", "looking after", "takes care of", "pick up the kids", "school pickup"]],
     "answers": ["Small, regular thanks go furthest: a card or drawing from the kids, dinner or a treat on you, a "
                 "framed photo of them with the grandkids, or a free day where you handle everything. Ask what "
                 "would actually help them, like a lift, help around the house or a night out, and stick to the "
                 "agreed schedule, which is a thank-you in itself."],
     "ask": ""},
    {"id": "family.siblings.hurt_feelings",
     "any": ["hurt my feelings", "hurt me", "hurts me", "upset me", "upsets me", "bothered me", "bothers me",
             "offended me", "what she said", "what he said", "embarrassed me", "made me feel", "makes me feel"],
     "also": [SIB + ["cousin", "cousins"],
              ["tell", "talk", "say", "bring it up", "bring up", "confront", "raise it", "how do i", "how can i",
               "should i"]],
     "not": ["girlfriend", "boyfriend", "wife", "husband", "partner", "boss", "coworker", "teacher"],
     "answers": ["Pick a calm, private moment and talk about one specific thing, using 'I' rather than 'you': "
                 "'When you joked about my job at dinner, I felt embarrassed,' not 'You always put me down.' Assume "
                 "they didn't mean to hurt you, ask how they saw it, and then say what you'd like next time. Texting "
                 "first to ask for a chat can make it easier to start."],
     "ask": ""},
]
