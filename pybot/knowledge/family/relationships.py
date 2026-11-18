"""Family relationships: siblings, parents, grandparents, in-laws, step-family, relatives and loss."""

import re

from .words import FAMILY, GRAND, GRANDKIDS, INLAW, KIDS, PARENTS, PARTNER, RELATIVES, SIB, STEP

# "my kids fight" is a parent asking; "my brother and I fight" is a sibling asking.
_PARENT_SIDE = re.compile(r"\b(?:my|our|the) (?:kids|children|sons|daughters|boys|girls|twins|toddlers|little ones"
                          r"|teens|teenagers|tweens|son and|daughter and|oldest|youngest)\b"
                          r"|\bmy (?:two|three|four|\d+) year olds?\b"
                          r"|\b(?:my|our) (?:two|three|four|five) (?:kids|children|boys|girls|sons|daughters|teens"
                          r"|teenagers)\b")
_JEALOUS = re.compile(r"\b(?:jealous\w*|envy|envious)\b")


_NORMAL = re.compile(r"\b(?:normal|common|natural|okay|ok|usual|typical)\b")
_CAUSES = re.compile(r"\b(?:issues|causes?|reasons?|why do|why does|why are)\b")


def _sibling_fights(turn, ctx):
    if _PARENT_SIDE.search(turn.text):
        return ("Some fighting and jealousy between siblings is normal, especially when they're close in age. Stay "
                "calm, don't take sides or compare them, and coach them to name their feelings and work out a fix "
                "together, stepping in when it gets physical or cruel. A little one-on-one time with each child "
                "every day eases the competition for your attention.")
    if _CAUSES.search(turn.text):
        return ("The usual causes of sibling rivalry are competing for parents' attention, feeling that one child is "
                "favored, fights over toys, space and screen time, jealousy when a new baby arrives, and being "
                "compared at school or in sports. Differences in age and personality add to it, and most of it "
                "eases as siblings grow up.")
    if _JEALOUS.search(turn.text):
        return ("Feeling jealous of a sibling is really common, especially when one seems to get more attention or "
                "praise. Try to pin down what exactly you envy, then talk calmly with your parents or your sibling "
                "about how you feel. Putting energy into your own strengths and interests helps the feeling fade.")
    if _NORMAL.search(turn.text):
        return ("Yes, that's completely normal: most siblings argue, especially when they're close in age, share "
                "space or compete for attention. It helps to cool off before talking, pick your battles, and find a "
                "few things you enjoy doing together. Lots of siblings who fought constantly as kids end up really "
                "close as adults.")
    return ("A few things really help siblings get along: cool off before talking a fight through, pick your "
            "battles, respect each other's space and stuff, and find a few things you enjoy doing together, like a "
            "game, a show or a sport. Lots of siblings who clash as kids end up really close as adults.")


GRANDPARENT_GIFTS = ("Thoughtful gifts for grandparents are a framed family photo or photo book, a digital photo "
                     "frame you can fill from your phone, a calendar of grandkids' pictures, a cozy blanket or "
                     "slippers, a favorite treat, or a day out together. Handmade cards and letters from the grandkids "
                     "are often the gifts they treasure most.")
GRANDPARENTS_INVOLVED = ("Grandparents stay involved with a regular weekly call or video chat, school pickups or a "
                         "standing sleepover night, showing up for games and recitals, letters and small care "
                         "packages, and bedtime stories over video. Sharing a hobby like baking, fishing or gardening, "
                         "or teaching a skill from their own childhood, builds a special bond.")
_NEWS = re.compile(r"\b(?:going to be|gonna be|just became|about to become|soon to be|first time|new|will be)\b")


def _aunt_uncle(turn, ctx):
    text = ("Being a great aunt or uncle means being a fun, trusted grown-up who isn't a parent: remember "
            "birthdays, show up for games and recitals, plan one-on-one outings, and be someone they can talk to "
            "while still backing their parents' rules. A yearly tradition of your own, like a baking day or a "
            "camping trip, makes it special.")
    if _NEWS.search(turn.text):
        return "Congratulations, that's exciting news! " + text
    return text


# Grandparents who avoid phones and the internet get calls, post and one simple gadget; the rest get video calls.
_NO_TECH = re.compile(r"\b(?:smartphones?|the internet|internet|technology|tech|tech savvy|computers?|online|"
                      r"email|social media|apps?|gadgets?|not good with|do not use|does not use|can not use)\b")


def _grandparents_in_touch(turn, ctx):
    if _NO_TECH.search(turn.text):
        return ("A regular phone call at a set time, like Sunday afternoons, plus letters, cards and printed photos "
                "in between keeps grandparents close; they treasure kids' drawings and school news. If they'd try one "
                "gadget, a digital photo frame you fill remotely or a simple video device like an Echo Show needs no "
                "smartphone skills, and planning the next visit gives everyone something to look forward to.")
    return ("Regular video calls are the next best thing to a visit: pick a set time, like Sunday afternoons, on "
            "FaceTime, WhatsApp or Zoom. In between, share photos and news in a family group chat, and mail cards, "
            "letters or kids' drawings, which grandparents treasure. Planning the next visit gives everyone something "
            "to look forward to.")


ENTRIES = [
    # ---- siblings
    {"id": "family.siblings.fighting",
     "any": ["fight", "fights", "fighting", "fought", "argue", "argues", "arguing", "argument", "arguments",
             "bicker*", "squabbl*", "do not get along", "never get along", "not get along", "get along better",
             "get along with each other", "getting along with each other", "help them get along", "to get along",
             "rivalry", "jealous*", "envious", "mean to me", "mean to each other", "hit each other", "picks on me",
             "pick on me", "teases me", "compete with", "can not stand each other", "hate each other",
             "do not like each other", "at each other's throats", "not speaking to each other",
             "not talking to each other"],
     "also": [SIB + ["my teens", "my teenagers", "our teens", "our teenagers", "my tweens", "my two teens",
                     "my two teenagers", "our two teens", "our two teenagers",
                     "my kids", "my children", "our kids", "our children", "the kids", "my sons", "my daughters",
                     "my boys", "my girls", "son and daughter", "daughter and son", "my son and", "my daughter and",
                     "the boys", "the girls", "two boys", "two girls", "two kids", "three kids", "two children",
                     "three children", "two sons", "two daughters"]],
     "not": STEP + PARTNER + INLAW + ["friend", "friends", "classmate*", "bully*", "teacher", "coach", "school",
                                     "roommate*", "boss", "coworker*", "dog", "dogs", "cat", "cats", "puppy",
                                     "kitten",
                                     # the idiom: "get my kids to bed without a fight" is not siblings fighting
                                     "without a fight", "without a fight every"],
     "answers": [_sibling_fights]},
    {"id": "family.siblings.copying",
     "any": ["copies", "copy me", "copying", "copycat", "imitat*", "mimic*", "follows me around",
             "wants to do everything i do", "looks up to me", "tags along", "tag along"],
     "also": [SIB],
     "answers": ["Yes, that's very normal: younger siblings look up to older ones and copy them to learn and to "
                 "feel close to you, so it's really a compliment. If it bugs you, give them a bit of your time doing "
                 "something together, like teaching them a game or a skill, and kindly ask for space when you need "
                 "it."]},
    {"id": "family.siblings.big_sibling",
     "any": ["better big brother", "better big sister", "good big brother", "good big sister", "great big brother",
             "great big sister", "best big brother", "best big sister", "better older brother",
             "better older sister", "good older brother", "good older sister", "better older sibling",
             "good older sibling", "better big sibling", "good big sibling", "better sibling", "good sibling",
             "role model for my siblings", "role model for my brother", "role model for my sister",
             "role model for my younger", "role model for my little"],
     "answers": ["The best big siblings are mostly just there: spend a bit of one-on-one time with them, teach them "
                 "things you're good at, stick up for them, and be patient when they tag along. They copy what you "
                 "do, so being kind and keeping your word sets the example, and asking about their day and really "
                 "listening means more than you'd think."]},
    {"id": "family.siblings.bond",
     "any": ["closer", "bond", "bonding", "connect with", "spend more time", "spend time with", "quality time",
             "things to do with", "fun things to do", "activities with", "do together", "hang out"],
     "also": [SIB],
     "not": KIDS + ["my kids", "my children"],
     "answers": ["Pick a small regular ritual you both enjoy, like a monthly lunch, a weekly call or a show you "
                 "watch together. Fun things to do together are cooking a family recipe, a hike, a concert, a game "
                 "night or a weekend trip, and trying something new, like a class, builds fresh memories. Texts "
                 "and photos in between keep you close."]},
    {"id": "family.siblings.only_child",
     "any": ["only child", "only children", "only one child", "just one child", "one and done", "no siblings",
             "do not have any siblings", "do not have siblings", "no brothers or sisters"],
     "also": [["unusual", "normal", "weird", "bad", "lonely", "pros", "cons", "advantage*", "disadvantage*",
               "benefit*", "is it", "common", "spoiled", "selfish", "like being", "effects", "affect*", "okay",
               "ok", "fine", "should we", "worried", "worry"]],
     "answers": ["Not at all: about one in five families with kids in the US has just one child, and the share "
                 "keeps growing. Research finds only children are just as social and well-adjusted as kids with "
                 "siblings, and they often do well in school thanks to the extra attention. Close friends and "
                 "cousins often fill the sibling role."]},

    # ---- reconnecting and conflict with relatives
    {"id": "family.reconnect",
     "any": ["reconnect*", "drifted apart", "drift apart", "drifting apart", "grown apart", "grew apart",
             "do not talk anymore", "do not speak anymore", "do not talk to each other", "stopped talking",
             "stopped speaking", "not talking to", "not speaking to", "have not spoken", "have not talked",
             "estranged", "lost touch", "fell out", "falling out", "make up with", "patch things up",
             "mend things", "repair our relationship", "repair my relationship", "rebuild our relationship",
             "rebuild my relationship"],
     "also": [FAMILY],
     "not": ["friend", "friends", "boyfriend", "girlfriend", "my ex"],
     "answers": ["Start small and low-pressure: a short, friendly message, maybe about a shared memory or something "
                 "you know they're into, without rehashing old arguments. If there was a falling-out, a simple 'I "
                 "miss you, and I'm sorry for my part' goes a long way. Then suggest an easy catch-up, like coffee "
                 "or a call, and give it time."]},
    {"id": "family.boundaries",
     "any": ["boundar*"],
     "also": [FAMILY],
     "answers": ["Pick the one or two limits that matter most and state them calmly and kindly, like 'We love "
                 "seeing you, but please call before you drop by.' You don't need to over-explain or apologize. "
                 "Expect some pushback at first, stay consistent and follow through, and keep showing affection so "
                 "they know it's about the behavior, not about them."]},
    {"id": "family.compared_to_sibling",
     "any": ["compare me", "compares me", "comparing me", "compared me", "compared to my"],
     "also": [SIB + PARENTS + RELATIVES],
     "answers": ["That really hurts, and it's more common than you'd think, but it says nothing about your worth. "
                 "Pick a calm moment and tell them how it feels with an 'I' statement, like 'When you compare me to "
                 "my brother, I feel like I'm never good enough.' Most parents don't realize the impact, and "
                 "focusing on your own goals helps too."]},
    {"id": "family.holiday_conflict",
     "any": ["drama", "politics", "political", "argue", "argues", "arguing", "argument*", "fight", "fights",
             "fighting", "tension", "conflict*", "awkward", "toxic", "difficult relatives", "stressful"],
     "also": [["holiday", "holidays", "christmas", "thanksgiving", "family dinner", "family dinners",
               "family gathering*", "family event*", "family party", "dinner table", "at dinner", "reunion*",
               "get together", "get togethers"]],
     "not": ["my kids", "my children", "our kids"],
     "answers": ["Plan ahead: agree with your partner or a sibling on a signal to step away, set an arrival and "
                 "leaving time, and have a few safe topics ready. When politics or old grudges come up, a calm "
                 "'Let's not get into that today. How's the new job?' redirects it, and short breaks, like a walk "
                 "or helping in the kitchen, keep tempers down."]},
    {"id": "family.money_lending",
     "any": ["borrow*", "lend", "lending", "lent", "loan", "loans", "owes me", "owe me", "pay me back",
             "asking for money", "asks for money", "asks me for money", "asking me for money", "ask me for money",
             "ask for money", "money from me"],
     "also": [FAMILY],
     "not": ["bank", "mortgage", "student loan*", "car loan*", "book", "books", "car", "clothes"],
     "answers": ["Decide on a clear rule for yourself, like only lending what you could afford never to see again, "
                 "and say it kindly: 'I can't lend money anymore, but I'm happy to help you make a budget.' If you "
                 "do lend, put the amount and repayment date in writing. Saying no to money isn't saying no to "
                 "them."]},

    # ---- parents
    {"id": "family.parents.closer",
     "any": ["closer to my", "closer with my", "get closer", "bond with my", "bond better", "improve my relationship",
             "improve our relationship", "better relationship", "strengthen my relationship",
             "strengthen our relationship", "connect with my", "relationship with my", "spend more time with my",
             "things to do with my", "fun things to do with", "activities with my", "do with my",
             "quality time with my", "more quality time", "time with my parents", "time with my mom",
             "time with my mum", "time with my dad", "time with my mother", "time with my father"],
     "also": [PARENTS],
     "not": STEP + KIDS + GRAND + INLAW + ["my kids", "my children", "baby", "newborn"],
     "answers": ["Do something together that they enjoy, like a walk, a game, fishing, cooking their favorite meal "
                 "or watching their team, since talking side by side is easier than face to face. Ask about their "
                 "childhood or their first job; most parents love sharing their stories. A regular call or weekly "
                 "ritual, even a small one, builds closeness over time."]},
    {"id": "family.parents.appreciation",
     "any": ["appreciat*", "thank my", "thank them", "grateful", "gratitude", "show my", "show them i care",
             "show them i love", "something nice for my", "do something nice", "make my mom happy",
             "make my dad happy", "make my parents happy", "make my mum happy"],
     "also": [FAMILY],
     "not": ["gift*", "present*", "birthday", "mother's day", "mothers day", "father's day", "fathers day"],
     "answers": ["Tell them directly, in words or a handwritten letter about a specific thing they did that "
                 "mattered to you; parents treasure those. Small actions count too: call just to chat, cook them "
                 "dinner, help with a chore or a tech problem, or plan a day out doing something they love."]},
    {"id": "family.parents.aging",
     "any": ["getting older", "getting old", "aging", "ageing", "elderly", "older parent*", "aging parent*",
             "care for my", "take care of my", "taking care of my", "caring for my", "look after my",
             "looking after my", "caregiv*"],
     "also": [PARENTS + GRAND + INLAW],
     "not": KIDS + ["dog", "cat", "pet", "skin", "car", "house", "dementia", "alzheimer*"],
     "answers": ["Start with regular check-ins and an honest talk about what they need: help with errands, "
                 "appointments, medications, or home safety like grab bars, night lights and removing loose rugs. "
                 "Share the load with siblings, and look into local senior services, meal delivery or a home aide "
                 "if needed. Relaxed time together matters as much as the practical help."]},
    {"id": "family.parents.dementia",
     "any": ["dementia", "alzheimer*", "memory loss", "losing her memory", "losing his memory",
             "losing their memory"],
     "also": [PARENTS + GRAND + INLAW + RELATIVES + PARTNER + ["loved one"]],
     "answers": ["Keep visits calm and familiar: speak slowly and simply, go along with their reality instead of "
                 "correcting them, and bring old photos or favorite music, which often sparks memories and joy. "
                 "Stick to routines, and support the main caregiver too. The Alzheimer's Association helpline "
                 "(1-800-272-3900) gives free advice day and night."]},
    {"id": "family.support.illness",
     "any": ["cancer", "chemo*", "is sick", "is ill", "illness", "surgery", "stroke", "heart attack", "diagnosed",
             "in the hospital", "in hospital", "hospice", "terminal*"],
     "not": ["dementia", "alzheimer*", "memory loss"],
     "also": [["support", "help", "be there", "comfort", "cope", "care for", "take care", "what can i do",
               "how can i"],
              PARENTS + GRAND + SIB + RELATIVES + INLAW + PARTNER + ["friend", "loved one"]],
     "answers": ["Offer specific help rather than 'let me know if you need anything': rides to appointments, "
                 "meals, errands, or keeping them company during treatment or recovery. Listen more than you "
                 "advise, and follow their lead on whether they want to talk about it. Look after yourself too, "
                 "and share the load with other family and friends."]},
    {"id": "family.support.lonely",
     "any": ["lonely", "loneliness", "isolated"],
     "also": [GRAND + PARENTS + RELATIVES + INLAW],
     "answers": ["Regular contact makes the biggest difference: a set weekly call or visit, short texts or cards in "
                 "between, and inviting them to family meals and outings. Helping them find a group they'd enjoy, "
                 "like a senior center, a church or community group, a class or volunteering, gives them a routine "
                 "and friends of their own."]},
    {"id": "family.support.stress",
     "any": ["stress", "stressed", "stressed out", "overwhelmed", "burned out", "burnt out", "exhausted"],
     "also": [["help my", "support my", "cheer up my", "help her", "help him", "help them", "make my",
               "do for my"],
              PARENTS + GRAND + SIB + RELATIVES + INLAW + PARTNER],
     "answers": ["Offer practical help first, like taking over a chore, cooking a meal or handling an errand, since "
                 "lightening the load often helps most. Then make time to listen without trying to fix everything, "
                 "and suggest something relaxing together, like a walk, a movie night or a coffee out."]},
    {"id": "family.parents.living_with",
     "any": ["moving back in", "move back in", "moved back in", "moving back home", "move back home",
             "moved back home", "living with my parents", "live with my parents", "still live with",
             "back with my parents", "living at home"],
     "also": [PARENTS + ["family"]],
     "answers": ["Agree on the ground rules early: what you'll chip in for rent, groceries or chores, guests and "
                 "quiet hours, and roughly how long you plan to stay. Help out without being asked, keep your space "
                 "tidy, and keep your own routine and social life. Regular check-ins stop small annoyances from "
                 "building up."]},
    {"id": "family.missing_family",
     "any": ["miss my family", "miss my parents", "miss my mom", "miss my mum", "miss my dad", "miss home",
             "miss them", "missing my family", "missing home", "homesick*", "moved away from my family",
             "moving away from my family", "away from my family", "far from my family", "far away from my family",
             "living away from my family", "live away from my family"],
     "not": GRAND + ["friend", "friends", "boyfriend", "girlfriend", "dog", "cat", "pet"],
     "answers": ["Missing them is normal and usually eases after the first few months. Set up a regular video "
                 "call, like Sunday evenings, keep a family group chat going with photos of your day, and plan "
                 "your next visit so there's something to look forward to. Watching the same show or playing an "
                 "online game together helps you feel close too."]},
    {"id": "family.relatives.stay_close",
     "any": ["stay close", "stay connected", "keep in touch", "stay in touch", "keep connected", "keep close",
             "staying close", "staying connected", "keeping in touch", "staying in touch", "keeping close",
             "live far", "lives far", "live far away", "long distance", "far apart", "spread out"],
     "also": [FAMILY],
     "not": GRAND + ["friend", "friends", "boyfriend", "girlfriend", "relationship", "tradition*"],
     "answers": ["A family group chat for photos and news, a regular video call, and remembering birthdays with a "
                 "quick call or card keep relatives close. Planning one get-together a year, like a cousins' weekend "
                 "or a summer reunion, gives everyone something to look forward to, and a shared online photo album "
                 "helps when you live far apart."]},
    {"id": "family.conflict_resolution",
     "any": ["resolve conflict*", "resolving conflict*", "family conflict*", "conflict resolution", "solve conflict*",
             "handle conflict*", "deal with conflict*", "settle arguments", "resolve arguments", "stop arguing",
             "argue less", "fight less", "stop fighting", "resolve disagreements", "family disagreements",
             "family arguments", "family fights"],
     "not": KIDS + ["my kids", "my children", "work", "coworker*", "boss", "team"],
     "answers": ["Talk when everyone has calmed down, not mid-argument, let each person speak without interruption, "
                 "and use 'I feel' statements instead of blame. Stick to the one issue at hand, look for a compromise "
                 "everyone can live with, and agree on a family rule, like taking a 10-minute break when voices "
                 "rise."]},
    {"id": "family.tough_time",
     "any": ["tough time", "hard time", "difficult time", "rough time", "rough patch", "going through a lot",
             "crisis", "falling apart", "hard times", "tough times", "difficult times"],
     "also": [["my family", "our family", "family is", "we are"]],
     "not": ["money", "financial*", "job", "work", "school", "exam*"],
     "answers": ["I'm sorry you're going through that. In hard stretches it helps to keep a few normal routines, "
                 "like meals together, talk openly about what's happening at a level each person can handle, and "
                 "split up practical jobs so no one carries it all. Lean on friends, relatives or a counselor, and "
                 "be patient with each other's moods."]},
    {"id": "family.show_love",
     "any": ["show love", "show my love", "show them love", "show them i love", "express love", "express my love",
             "show affection", "love languages", "love language", "make them feel loved", "feel loved",
             "show i care", "show that i care", "tell them i love", "tell my parents i love", "tell my mom i love",
             "tell my dad i love", "tell my mum i love", "say i love you", "how much i love", "tell them how much"],
     "also": [FAMILY + KIDS],
     "not": ["partner", "boyfriend", "girlfriend", "husband", "wife", "dog", "cat", "pet"],
     "answers": ["Small, everyday things say it best: saying 'I love you' and 'thank you' often, hugs, giving your "
                 "full attention without a phone, helping with something they're stressed about, and remembering "
                 "what matters to them. A note in a lunchbox, a favorite meal or a surprise outing makes it feel "
                 "special."]},
    {"id": "family.blended.challenges",
     "any": ["challeng*", "problem*", "issues", "difficult", "difficulties", "hard", "struggl*", "tips", "advice",
             "make it work", "work well"],
     "also": [["blended famil*", "stepfamil*", "step famil*", "blending our families", "blending families",
               "merging families", "combining families"]],
     "answers": ["Common blended-family challenges are kids feeling torn between parents, rivalry between "
                 "stepsiblings, different rules in each home, and a stepparent unsure how much to discipline. Going "
                 "slowly, keeping one-on-one time with your own kids, letting each parent lead on discipline for "
                 "their own children, and regular family meetings help a lot."]},
    {"id": "family.new_baby_sibling",
     "any": ["new baby sister", "new baby brother", "baby sister", "baby brother", "a new sister", "a new brother",
             "a new sibling", "new little sister", "new little brother"],
     "also": [["help my parents", "help my mom", "help my mum", "help my dad", "help out", "what can i do",
               "how can i help", "help with the baby", "good big", "be a big", "jealous*", "feel left out",
               "left out", "attention"]],
     "not": ["my son", "my daughter", "my kids", "my toddler", "my child", "our son", "our daughter"],
     "answers": ["Congratulations on the new baby! Big siblings help a lot: fetch diapers or a burp cloth, sing or "
                 "read to the baby, play quietly during naps, and do your own jobs without being asked, which takes "
                 "a load off your parents. It's normal to miss their attention, so ask for a little one-on-one time "
                 "with them too."]},

    # ---- grandparents
    {"id": "family.grandparents.stay_in_touch",
     "any": ["stay in touch", "keep in touch", "stay connected", "keep connected", "communicat*", "contact",
             "staying in touch", "keeping in touch", "staying connected", "keeping connected", "staying close",
             "live far", "lives far", "far away", "long distance", "smartphone*", "the internet",
             "technology", "tech savvy", "video call*", "video chat*", "call them", "talk to them",
             "stay close", "keep close", "stay close to them", "in another state", "in a different state",
             "in another country", "in a different country", "across the country", "live overseas", "lives overseas",
             "living overseas", "live abroad", "lives abroad", "living abroad", "moved overseas", "moved abroad",
             "far from us", "far from me", "miles away"],
     "also": [GRAND],
     # spoiling and house rules are family.grandparents.boundaries ("How can I talk to them about it?")
     "not": ["dementia", "alzheimer*", "rights", "custody", "visitation", "gift*", "present*", "spoil*",
             "boundar*", "rules", "overstep*", "undermin*", "interfer*", "lives alone", "living alone"],
     "answers": [_grandparents_in_touch],
     "ask": "How often do you get to see them?"},  # the topic's "Do they live far away?" repeats the user
    {"id": "family.grandparents.childcare",
     "any": ["childcare", "child care", "babysit*", "watch my", "watch the kids", "look after my", "help with my",
             "help with the kids", "help out with", "care for my", "pick up", "school run*", "help with childcare",
             "help out more", "help more with", "ways they can help", "how they can help", "they can help"],
     "also": [GRAND, KIDS + GRANDKIDS],
     "not": ["spoil*", "boundar*", "rules", "overstep*", "undermin*", "interfer*"],
     "answers": ["Grandparents can take a regular day or two of care, do school or daycare pickups, cover sick days "
                 "and school holidays, or babysit for a date night. Agree upfront on naps, meals, screen time and "
                 "discipline, leave a simple notes sheet, and make sure it doesn't wear them out. Thanking them "
                 "often keeps everyone happy."]},
    {"id": "family.grandparents.together",
     "any": ["things to do", "activit*", "what can we do", "fun ideas", "do together", "bond", "bonding",
             "spend time", "spend more time", "quality time", "fun things", "closer to", "relationship with"],
     "also": [GRAND + GRANDKIDS],
     "not": ["rights", "custody", "visitation", "dementia", "alzheimer*", "gift*", "present*", "childcare",
             "babysit*"],
     "answers": ["Some favorites are baking a family recipe together, looking through old photo albums while they "
                 "tell the stories behind them, playing cards or board games, gardening, fishing or an easy walk, "
                 "and a craft or puzzle. Asking them to teach a skill from their childhood, like knitting, "
                 "woodworking or a card game, makes them feel valued."]},
    {"id": "family.grandparents.gift",
     "any": ["gift*", "present*", "get my grandma", "get my grandpa", "get my grandparents", "buy my"],
     "also": [GRAND],
     "not": ["anniversar*"],
     "answers": [GRANDPARENT_GIFTS]},

    {"id": "family.grandparents.involved",
     "any": ["stay involved", "be involved", "more involved", "involved in", "stay part of", "be part of",
             "be a good grandparent", "be a better grandparent", "good grandparent", "better grandparent",
             "good grandma", "good grandpa", "new grandparent", "new grandma", "new grandpa", "first grandchild",
             "first grandbaby"],
     "also": [GRAND + GRANDKIDS],
     "answers": [GRANDPARENTS_INVOLVED]},
    {"id": "family.grandparents.role",
     "any": ["role of a grandparent", "role of grandparents", "role of the grandparents", "grandparents role",
             "grandparent's role", "grandparents' role", "importance of grandparents", "grandparents important",
             "grandparents so important", "grandparents matter", "benefits of grandparents", "why grandparents",
             "what grandparents do", "grandparents usually do", "grandparents do with"],
     "answers": ["Grandparents are often the family's storytellers and a steady source of love: they pass down "
                 "traditions, recipes and family history, give parents a hand with childcare, and are another "
                 "trusted adult kids can talk to. Studies link close grandparent bonds to fewer emotional problems "
                 "in kids and less loneliness for the grandparents."]},

    # ---- in-laws and step-family
    {"id": "family.inlaws.conflict",
     "any": ["get along", "does not like me", "do not like me", "hates me", "hate me", "conflict", "tension",
             "difficult", "problem*", "criticiz*", "critical", "deal with", "cope with", "relationship with",
             "rude", "overbearing", "interfer*", "meddl*", "judg*", "disrespect*", "not close", "getting along",
             "get on with", "getting on with", "connect with", "connecting with", "bond with", "bonding with",
             "closer to", "closer with", "hard time with", "improve our relationship", "improve my relationship",
             "better relationship", "trouble with"],
     "also": [INLAW],
     "not": ["staying with", "visiting", "come to stay", "coming to stay"],
     "answers": ["Aim for polite and steady rather than close: stay friendly, find one or two safe topics or "
                 "activities you both enjoy, and don't take every comment personally. Let your partner handle "
                 "issues with their own parent, and agree together on boundaries like visit length or parenting "
                 "advice. Small gestures, like asking for a favorite recipe, often soften things."]},
    {"id": "family.step.child_side",
     "any": ["get along", "do not like", "does not like", "hate", "hates", "conflict", "tension", "argue*",
             "fight*", "relationship with", "bond with", "connect with", "deal with", "accept", "adjust",
             "used to", "closer", "getting along", "get on with", "getting on with", "connecting with",
             "bonding with", "hard time with", "trouble with"],
     "also": [["my stepdad", "my stepfather", "my stepmom", "my stepmother", "my step dad", "my step mom",
               "my step father", "my step mother", "my stepparent", "my step parent", "my stepbrother",
               "my stepsister", "my step brother", "my step sister", "my stepsiblings", "my step siblings",
               "my mom's boyfriend", "my dad's girlfriend", "my mom's new husband", "my dad's new wife",
               "my new stepdad", "my new stepfather", "my new stepmom", "my new stepmother", "my new step dad",
               "my new step mom", "my new stepbrother", "my new stepsister", "my new step brother",
               "my new step sister", "my new stepsiblings", "my new step siblings"]],
     "answers": ["That's really common in blended families, and it usually takes time, often a couple of years, to "
                 "feel comfortable. Try to find one shared interest, like a sport, a show or cooking, and stay "
                 "polite even when it's hard. If something specific bothers you, talk it through calmly with your "
                 "mom or dad, and a family counselor can really help."]},
    {"id": "family.step.parent_side",
     "any": ["bond*", "connect*", "get along", "relationship", "accept me", "like me", "closer", "new stepmom",
             "new stepdad", "new stepmother", "new stepfather", "new step mom", "new step dad", "blended family",
             "blending", "step parenting", "stepparenting", "good stepmom", "good stepdad", "good stepparent"],
     "also": [["stepkid*", "stepchild*", "step kids", "step children", "step child", "stepson*", "stepdaughter*",
               "step son", "step daughter", "partner's kids", "partner's children", "boyfriend's kids",
               "girlfriend's kids", "husband's kids", "wife's kids", "fiance's kids", "stepmom", "stepdad",
               "stepmother", "stepfather", "step mom", "step dad", "stepparent", "step parent", "blended family",
               "blending"]],
     "not": ["my stepdad", "my stepmom", "my stepfather", "my stepmother", "my step dad", "my step mom"],
     "answers": ["Go slowly and let the relationship build on its own timeline: be friendly and curious about them, "
                 "spend low-pressure one-on-one time doing things they like, and leave discipline to their parent "
                 "at first. Never criticize their other parent, keep your promises, and expect it to take a couple "
                 "of years to feel natural."]},

    # ---- divorce
    {"id": "family.divorce.child_side",
     "any": ["divorc*", "separat*", "splitting up", "split up", "breaking up"],
     "also": [["my parents", "my mom and dad", "my mum and dad", "my mother and father", "my dad and mom",
               "parents are", "parents divorce", "parents' divorce"]],
     "not": KIDS + ["my kids", "our kids", "tell the kids", "co parent*", "anxiety"],
     "answers": ["I'm sorry, that's a hard thing to go through. It's normal to feel sad, angry or even relieved, and "
                 "it's never your fault. Talk to someone you trust, like a friend, relative or school counselor, "
                 "keep up the routines and activities you enjoy, and tell each parent honestly how you feel. You "
                 "never have to pick sides."]},
    {"id": "family.divorce.tell_kids",
     "any": ["tell my kids", "tell our kids", "tell the kids", "tell my children", "tell our children",
             "tell my son", "tell my daughter", "explain to my", "talk to my kids", "talk to our kids",
             "help my kids", "help our kids", "help my children", "help my son", "help my daughter",
             "affect my kids", "affect the kids", "kids cope", "children cope", "explain divorce",
             "explain our divorce", "explain the divorce", "explain a divorce", "explaining divorce",
             "explain our separation", "explain the separation", "talk to my children", "talk to our children",
             "talk to the children", "talk with my kids", "talk with our kids", "talk with my children",
             "break the news", "break it to"],
     "also": [["divorc*", "separat*", "splitting up", "split up"], KIDS],
     "answers": ["Tell them together if you can, with a simple, honest reason that doesn't blame anyone, and "
                 "explain what will change and what will stay the same, like their school and friends. Reassure "
                 "them it's not their fault and that you both love them. Keep routines steady and never make them "
                 "carry messages between you."]},
    {"id": "family.divorce.coparenting",
     "any": ["co parent", "co parents", "co parenting", "coparent", "coparenting", "shared custody",
             "joint custody", "parenting plan", "custody schedule"],
     "answers": ["Keep it businesslike and focused on the kids: agree on a clear schedule and the big rules, like "
                 "bedtimes, screens and homework, so both homes feel consistent, and use a shared calendar or an "
                 "app like OurFamilyWizard for logistics. Never argue about or criticize the other parent in front "
                 "of the kids, and stay flexible when plans change."]},

    # ---- relatives and visits
    {"id": "family.aunt_uncle",
     "any": ["good aunt", "good uncle", "better aunt", "better uncle", "best aunt", "best uncle", "cool aunt",
             "cool uncle", "fun aunt", "fun uncle", "new aunt", "new uncle", "be an aunt", "be an uncle",
             "become an aunt", "become an uncle", "aunt for the first time", "uncle for the first time",
             "first time aunt", "first time uncle", "role of an aunt", "role of an uncle", "good godparent",
             "good godmother", "good godfather"],
     "answers": [_aunt_uncle]},
    {"id": "family.visit.welcome",
     "any": ["feel welcome", "feel at home", "feel comfortable", "staying with us", "stay with us",
             "staying with me", "come to stay", "coming to stay", "house guest*", "houseguest*", "guest room",
             "go smoothly", "goes smoothly", "staying for"],
     "also": [FAMILY + GRANDKIDS],
     "answers": ["Have the guest room ready with fresh sheets, towels, a phone charger and the Wi-Fi password, and "
                 "ask ahead about food likes and allergies. Plan a couple of outings or meals together but leave "
                 "downtime too, and share your house routines so they can relax. A small welcome touch, like their "
                 "favorite snack, makes it feel special."]},
    {"id": "family.visit.activities",
     "any": ["what can we do", "what should we do", "things to do", "what to do", "activit*", "fun things",
             "where should i take", "where can i take", "where to take", "show them around", "show her around",
             "show him around", "do together", "entertain"],
     "also": [["visiting", "visit", "visits", "coming to see", "in town", "coming over", "come over",
               "coming to stay", "staying with", "stay with"],
              FAMILY + GRANDKIDS],
     "answers": ["Mix one special outing with easy time at home: brunch or dinner at a favorite spot, a scenic walk "
                 "or drive, a local museum, market or show, and a relaxed evening cooking together, playing cards "
                 "or looking through old photos. Ask what they'd most enjoy, and leave some downtime so nobody "
                 "gets worn out."]},

    {"id": "family.holidays.split",
     "any": ["both sides of the family", "both families", "both sides", "split time", "split the holidays",
             "splitting the holidays", "split our time", "split christmas", "split thanksgiving", "split the day",
             "divide the holidays", "alternate holidays", "alternating holidays", "alternate years", "whose family",
             "which family", "two families", "his family and mine", "her family and mine", "his parents and mine",
             "her parents and mine", "between my parents and", "between our parents", "between our families",
             "between both families"],
     "also": [["holiday*", "christmas", "thanksgiving", "easter", "hanukkah", "new year*", "eid", "diwali"]],
     "answers": ["Many couples alternate, like Thanksgiving with one side and Christmas with the other, then swap the "
                 "next year, or split the day itself with lunch at one house and dinner at the other. Decide "
                 "together before anyone asks, tell both families early, and start a tradition of your own, like "
                 "Christmas morning at home."]},

    # ---- loss    # ---- loss
    {"id": "family.eulogy",
     "any": ["eulogy", "eulogies", "speech at the funeral", "speech at a funeral", "funeral speech",
             "speak at the funeral", "speak at a funeral", "memorial speech", "speak at the memorial"],
     "answers": ["Keep it to about 3 to 5 minutes: open with who they were to you, share two or three short stories "
                 "that show their character, mention what and whom they loved, and close with something you'll carry "
                 "forward from them. Write it out, read it aloud a few times, and it's okay to pause or get "
                 "emotional; everyone there is on your side."]},
    {"id": "family.grief",
     "any": ["passed away", "passed on", "died", "death", "funeral", "grieving", "grief", "mourning", "my late",
             "lost my mom", "lost my mum", "lost my dad", "lost my mother", "lost my father", "lost my grandma",
             "lost my grandpa", "lost my grandmother", "lost my grandfather", "lost my brother", "lost my sister",
             "lost my aunt", "lost my uncle", "lost my cousin", "lost my parents", "lost my grandparents"],
     "also": [FAMILY + GRANDKIDS],
     "not": KIDS + ["dog", "dogs", "cat", "cats", "pet", "pets", "puppy", "kitten", "hamster", "fish", "bird",
                    "nearly died", "almost died", "phone", "battery", "plant", "plants", "will", "inheritance",
                    "estate", "history", "cause of death", "eulogy", "eulogies", "speech", "obituary"],
     "answers": ["I'm so sorry for your loss. Grief comes in waves, especially in the first weeks, so be gentle "
                 "with yourself, rest, and lean on the people around you. Sharing stories and photos with family, "
                 "or writing down a favorite memory, can help keep them close, and a grief counselor or support "
                 "group helps if it feels too heavy."]},
]
