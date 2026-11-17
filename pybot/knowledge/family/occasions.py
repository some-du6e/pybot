"""Ways to celebrate family occasions that celebrations.py and the list rows left to the fallback (task #148).

"My cousin is getting baptized. What are some common ways to celebrate this occasion?" got the fallback's
plan-a-party tip for a baby on the way, baptisms, communions, confirmations, sweet 16s, 18ths and 21sts, bar and
bat mitzvahs, quinceaneras, vow renewals, a first home, a recovery, a military homecoming, citizenship, a
driver's license, a college acceptance, Diwali, Hanukkah, a gender reveal, an adoption, the run-up to a wedding,
the last day of school, a lost tooth and a going-away party. Each entry needs its occasion and a celebrating
word; asks about one part of the day (what to wear, gifts where a gift entry exists) are left to those entries.
"""

from .words import FAMILY, KIDS, PARTNER

CELEBRATE = ["celebrat*", "party", "parties", "ways to mark", "mark the", "mark this", "mark it", "mark her",
             "mark his", "mark their", "occasion", "honor", "festivit*", "tradition*", "custom*", "special",
             "fun ways", "how do people", "what do people do", "how do families", "what do families do"]
# A narrower group for occasions whose words also appear in everyday asks ("make my new home feel special").
PARTY = ["celebrat*", "party", "parties", "ways to mark", "mark the", "mark this", "mark it", "occasion",
         "congratulat*"]
GIFT_ASKS = ["gift*", "present*", "bring", "what to get", "what should i get", "what can i get"]
WEAR = ["wear", "wearing", "outfit*", "dress", "dresses", "attire", "suit"]
PARTS = WEAR + ["gift*", "present*", "card", "cards", "speech*", "toast*", "invitation*", "budget", "cost*",
                "how much"]

ENTRIES = [
    {"id": "family.occasion.baby_coming",
     "any": ["having a baby", "expecting a baby", "baby on the way", "is pregnant", "are pregnant", "pregnancy",
             "is expecting", "are expecting", "parents to be", "mom to be", "mother to be"],
     "also": [CELEBRATE],
     "not": PARTS + ["baby shower*", "gender reveal*", "announce*", "name*", "nursery", "maternity", "symptom*",
                     "sick", "nausea", "doctor"],
     "answers": ["The classic way is a baby shower about 4 to 8 weeks before the due date, with light food, a few "
                 "games and gifts from the registry, and many couples now do a co-ed shower or a backyard "
                 "barbecue instead. Other lovely touches are a maternity photo shoot, a special dinner for the "
                 "parents-to-be, and a meal train for the first weeks after the birth."]},
    {"id": "family.occasion.baptism",
     "any": ["baptism*", "baptized", "baptised", "baptize", "christening*", "christened", "baby dedication"],
     "also": [CELEBRATE + GIFT_ASKS],
     "not": WEAR + ["adult baptism", "what is a baptism", "what is baptism", "meaning"],
     "answers": ["A baptism or christening is usually celebrated with the church service, where the godparents "
                 "stand with the child, followed by a family lunch or brunch at home or a restaurant, often with a "
                 "white cake. Traditional gifts are a children's Bible, a silver cross or keepsake box, a framed "
                 "photo of the day, or a card with money toward their future."]},
    {"id": "family.occasion.communion",
     "any": ["first communion", "first holy communion", "communion"],
     "also": [CELEBRATE + GIFT_ASKS],
     "not": WEAR + ["wine", "receive communion", "take communion", "taking communion"],
     "answers": ["First Communion is usually celebrated with the Mass itself, where many children wear white, "
                 "followed by a family lunch or a party at home with a cake decorated with a cross, chalice or "
                 "dove. Popular gifts are a rosary, a cross necklace, a children's Bible, a keepsake box or a card "
                 "with money."]},
    {"id": "family.occasion.confirmation",
     "any": ["confirmation", "being confirmed", "getting confirmed", "gets confirmed"],
     "also": [CELEBRATE + GIFT_ASKS],
     "not": WEAR + ["email*", "number", "order*", "booking*", "reservation*", "flight*", "hotel*", "appointment*",
                    "code", "payment*", "ticket*", "bias", "venue"],
     "answers": ["Confirmation is usually marked by the church service, with the sponsor standing beside them, then "
                 "a family meal or a small party with cake. Popular gifts are a cross or a medal of their "
                 "confirmation saint, a Bible, a journal, or a card with money, and a letter from the sponsor or "
                 "parents makes a lovely keepsake."]},
    {"id": "family.occasion.sweet_16",
     "any": ["sweet 16", "sweet sixteen", "16th birthday", "sixteenth birthday", "turning 16", "turns 16",
             "turning sixteen"],
     "also": [CELEBRATE + ["birthday*", "ideas"]],
     "not": WEAR + ["gift*", "present*", "license", "licence", "driving", "drive", "car"],
     "answers": ["Sweet 16s are usually a party with friends, anything from a sleepover or spa night to a themed "
                 "party with a DJ, a photo booth and a big cake, plus a family dinner on the day itself. Many "
                 "families add a meaningful keepsake, like a piece of jewelry or a watch, or a letter from the "
                 "parents to open at the party."]},
    {"id": "family.occasion.eighteenth",
     "any": ["18th birthday", "eighteenth birthday", "turning 18", "turns 18", "turning eighteen"],
     "also": [CELEBRATE + ["birthday*", "ideas"]],
     "not": WEAR + ["gift*", "present*"],
     "answers": ["Turning 18 is often marked with a party with friends and family, a special dinner out or a trip "
                 "somewhere they've always wanted to go. A keepsake makes it last, like a watch, jewelry or a "
                 "memory book with letters from relatives, and some families add a coming-of-age touch, like "
                 "registering to vote together."]},
    {"id": "family.occasion.twenty_first",
     "any": ["21st birthday", "twenty first birthday", "turning 21", "turns 21", "turning twenty one"],
     "also": [CELEBRATE + ["birthday*", "ideas"]],
     "not": WEAR + ["gift*", "present*"],
     "answers": ["A 21st is often a night out or a party with friends plus a family dinner, and in the UK, Australia "
                 "and New Zealand a big party with speeches is a tradition, sometimes with a key as a symbol of "
                 "adulthood. A keepsake like a watch, jewelry or a memory book of letters from family makes it "
                 "last."]},
    {"id": "family.occasion.mitzvah",
     "any": ["bar mitzvah*", "bat mitzvah*", "bas mitzvah*", "b'nai mitzvah", "mitzvah*", "bar mitzva",
             "bat mitzva"],
     "also": [CELEBRATE + GIFT_ASKS + ["how much", "money"]],
     "not": WEAR,
     "answers": ["A bar or bat mitzvah marks a Jewish child coming of age at 13 (often 12 for girls), with a "
                 "synagogue service where they read from the Torah, then a kiddush lunch or an evening party with "
                 "dancing, including the hora, when the teen is lifted on a chair. Gifts are often money in "
                 "multiples of 18, a number that stands for 'chai', life, or a meaningful keepsake."]},
    {"id": "family.occasion.quinceanera",
     "any": ["quinceanera*", "quinceañera*", "quince", "quinces", "quince anos", "quince años", "xv anos"],
     "also": [CELEBRATE + GIFT_ASKS + ["ideas"]],
     "not": WEAR + ["jam", "jelly", "fruit*", "paste", "tree*", "recipe*", "membrillo"],
     "answers": ["A quinceañera celebrates a girl's 15th birthday, usually starting with a Mass of thanksgiving, then "
                 "a big party where she wears a ball gown, dances a waltz with her father and her court of damas "
                 "and chambelanes, and swaps flat shoes for her first heels. Relatives often sponsor parts of the "
                 "day, like the cake, the tiara or the last doll."]},
    {"id": "family.occasion.vow_renewal",
     "any": ["renew their vows", "renewing their vows", "renew our vows", "renewing our vows", "vow renewal*",
             "renewal of vows", "renewal of their vows", "renew vows", "renewing vows"],
     "also": [CELEBRATE + ["ideas", "plan*", "how do", "what do", "should we"]],
     "not": WEAR + ["gift*", "present*"],
     "answers": ["A vow renewal is usually a small ceremony at home, in a garden or at the place they married, where "
                 "the couple reads new vows, often led by a friend, a grandchild or their original officiant, then "
                 "a dinner or party. Lovely touches are a slideshow of photos through the years, the original "
                 "wedding photos on display, and the kids or grandkids walking them down the aisle."]},
    {"id": "family.occasion.new_home",
     "any": ["first house", "first home", "bought a house", "bought a home", "bought their first",
             "bought her first", "bought his first", "closed on a house", "closed on their house", "new house",
             "new home"],
     "also": [PARTY],
     "not": PARTS + ["moving", "move", "pack*", "mortgage*", "afford*", "insurance", "clean*", "decorat*",
                     "furnish*", "warming party", "housewarming", "pet", "pets", "dog", "cat", "puppy", "kitten",
                     "baby", "food", "serve", "menu", "snack*", "drink*", "games"],
     "answers": ["The classic way is a housewarming once they've settled in, often a relaxed open house so friends "
                 "and family can drop by and get the tour. Popular gifts are a plant, a nice doormat, a basic "
                 "toolkit, a personalized house sign or the old tradition of bread, salt and wine, and a gift card "
                 "for a home store always gets used."]},
    {"id": "family.occasion.recovery",
     "any": ["home from the hospital", "out of the hospital", "back from the hospital", "recovery", "recovered",
             "cancer free", "in remission", "finished chemo", "last chemo", "finished treatment", "beat cancer",
             "finished radiation"],
     "also": [CELEBRATE + ["welcome home", "welcome him home", "welcome her home", "welcome them home"],
              FAMILY + KIDS + PARTNER + ["he", "she", "him", "her", "they", "friend"]],
     "not": PARTS + ["data", "password", "account", "file*", "addiction", "rehab", "muscle*", "workout*", "run",
                     "running", "sleep", "injur*", "after a workout", "recovery day", "active recovery",
                     "economic", "food", "meal*", "drink*", "snack*"],
     "answers": ["Keep it gentle at first: a welcome-home sign, fresh flowers and their favorite home-cooked meal, "
                 "with short visits so they don't get worn out. Once they're stronger, a small family dinner, a "
                 "'last chemo' or 'all clear' party, a trip they've been looking forward to, or a book of messages "
                 "from friends is a lovely way to mark the milestone."]},
    {"id": "family.occasion.homecoming",
     "any": ["coming home from", "coming back from", "home from", "back from", "returning from", "homecoming",
             "welcome home", "comes home", "come home", "gets home", "gets back"],
     "also": [["military", "army", "navy", "marines", "marine corps", "air force", "coast guard", "national guard",
               "deploy*", "basic training", "boot camp", "tour of duty"],
              CELEBRATE + ["welcome*", "ideas"]],
     "not": PARTS + ["dance", "football", "court", "king", "queen", "parade", "high school", "game"],
     "answers": ["Military families often greet them at the airport or base with signs, flags and balloons, then "
                 "hold a relaxed welcome-home party with the food they've missed most. Give them time to rest and "
                 "readjust before a big crowd; small touches like a yellow ribbon or a flag on the porch, a banner "
                 "and a home-cooked meal go a long way."]},
    {"id": "family.occasion.citizenship",
     "any": ["citizen", "citizenship", "naturalized", "naturalised", "naturalization", "naturalisation",
             "oath ceremony"],
     "also": [CELEBRATE + ["congratulat*"]],
     "not": WEAR + ["dual", "apply*", "application", "study for", "prepare for", "practice test", "test questions",
                    "how to pass", "pass the", "requirements", "how long", "how do i become",
                    "how to become", "senior citizen*", "global citizen", "digital citizen*", "good citizen",
                    "citizen science", "citizen scientist"],
     "answers": ["Many families go to the citizenship ceremony with flags and flowers, then hold a party or barbecue "
                 "in the new country's colors, with a flag cake and dishes from the old country too. Thoughtful "
                 "gifts are a frame for the certificate, a photo from the ceremony, or a book about their new "
                 "country's history and places to visit."]},
    {"id": "family.occasion.license",
     "any": ["driver's license", "drivers license", "driving license", "driver license", "driving test",
             "road test", "license", "licence", "learner's permit", "learners permit"],
     "also": [CELEBRATE + ["congratulat*"], ["got", "gets", "passed", "passes", "earned", "getting"]],
     "not": WEAR + ["renew*", "expired", "lost", "replace*", "international", "how do i get", "how to get",
                    "requirements", "documents", "dmv", "fishing", "marriage", "business", "liquor", "software",
                    "music", "real estate", "teaching", "nursing", "pilot*"],
     "answers": ["Fun ways to mark it are a first solo drive to pick up ice cream or their favorite takeout, a cake "
                 "shaped like a car or road sign, and a small gift for the car like a keychain, a phone mount, an "
                 "emergency kit or a gas card. Many families also agree on a few driving rules, like no phones "
                 "and a passenger limit, as part of handing over the keys."]},
    {"id": "family.occasion.college_acceptance",
     "any": ["got into", "got in to", "accepted to", "accepted into", "got accepted", "acceptance letter",
             "college acceptance", "admitted to", "admitted into"],
     "also": [["college", "colleges", "university", "universities", "uni", "law school", "med school",
               "medical school", "grad school", "graduate school", "nursing school", "dream school",
               "first choice"],
              CELEBRATE + ["congratulat*"]],
     "not": WEAR + ["fight*", "trouble", "accident", "argument*", "graduat*", "play", "team", "band", "club",
                    "musical", "hospital"],
     "answers": ["Lots of families celebrate with a dinner at a favorite restaurant, a cake in the school's colors "
                 "and a sweatshirt or hat from the college to wear proudly. Some add a small party with friends, a "
                 "dorm starter basket, or a framed copy of the acceptance letter."]},
    {"id": "family.occasion.diwali",
     "any": ["diwali", "deepavali", "divali"],
     "also": [CELEBRATE + ["what do", "how do", "ideas"]],
     "not": WEAR + ["gift*", "present*", "recipe*", "sweets recipe", "when is"],
     "answers": ["Diwali, the five-day festival of lights, is celebrated by lighting clay oil lamps called diyas and "
                 "candles around the home, drawing colorful rangoli at the entrance, wearing new clothes and "
                 "praying to Lakshmi, the goddess of prosperity. Families visit relatives, swap boxes of sweets "
                 "like ladoos and barfi, share a big meal, and often end the night with sparklers or fireworks."]},
    {"id": "family.occasion.hanukkah",
     "any": ["hanukkah", "chanukah", "hanukah", "chanukkah"],
     "also": [CELEBRATE + ["what do", "how do", "ideas"]],
     "not": WEAR + ["gift*", "present*", "recipe*", "cook*", "food*", "menu", "when is"],
     "answers": ["Hanukkah lasts eight nights: each evening the family lights one more candle on the menorah, says "
                 "the blessings and sets it in a window. Traditions include fried foods like latkes and jelly "
                 "doughnuts (sufganiyot) for the miracle of the oil, playing dreidel for chocolate coins (gelt), "
                 "and small gifts or family time each night."]},
    {"id": "family.occasion.gender_reveal",
     "any": ["gender reveal*", "sex reveal*", "baby reveal"],
     "also": [CELEBRATE + ["ideas", "how do", "what are some", "fun"]],
     "not": WEAR + ["gift*", "present*"],
     "answers": ["Popular reveals are cutting a cake with pink or blue inside, popping a big balloon full of "
                 "confetti, opening a box of balloons, or a colored powder cannon outdoors (skip fireworks and "
                 "anything that can spark in dry weather). Guests can vote 'team boy' or 'team girl' with "
                 "stickers, and many couples fold the reveal into a baby shower or a backyard barbecue."]},
    {"id": "family.occasion.adoption",
     "any": ["adopted", "adoption", "adopting", "adopt"],
     "also": [CELEBRATE + ["welcome*"], KIDS + ["family"]],
     "not": WEAR + ["dog", "dogs", "cat", "cats", "puppy", "puppies", "kitten*", "pet", "pets", "shelter",
                    "rescue", "animal*", "highway", "policy", "bill", "law", "how do i adopt", "how to adopt",
                    "cost*", "how much", "agency", "foster care"],
     "answers": ["Many families celebrate twice: a welcome gathering when the child comes home, and a party on the "
                 "day the adoption is finalized in court, which some keep as a yearly 'family day'. A photo at the "
                 "courthouse, a keepsake book of the child's story and a special family dinner are lovely ways to "
                 "mark it."]},
    {"id": "family.occasion.before_wedding",
     "any": ["getting married", "gets married", "upcoming wedding", "before the wedding", "wedding is coming up",
             "is marrying"],
     "also": [["celebrat*", "party", "parties", "ways to mark", "mark the", "mark this", "occasion",
               "fun ways"]],
     "not": PARTS + ["plan a wedding", "planning the wedding", "planning a wedding", "planning my wedding",
                     "venue*", "we are getting married", "i am getting married", "my fiance and i",
                     "my fiancee and i", "our wedding", "tradition*", "custom*"],
     "answers": ["Before the wedding, the usual celebrations are an engagement party, a bridal or couples shower, "
                 "and bachelor or bachelorette parties, from a night out to a weekend away, then the rehearsal "
                 "dinner the night before. As family you can also host a small dinner to welcome the new in-laws "
                 "or offer to help with one wedding job."]},
    {"id": "family.occasion.last_day_of_school",
     "any": ["last day of school", "end of school", "end of the school year", "school year is over",
             "summer break starts", "start of summer"],
     "also": [CELEBRATE + ["fun", "ideas"]],
     "not": WEAR + ["teacher gift*", "gift*", "present*", "graduat*"],
     "answers": ["Kick off summer with a last-day tradition: a special breakfast, a photo in the same spot as the "
                 "first-day picture, an ice cream or pizza outing after school, and a water balloon fight or a "
                 "backyard campout. Making a summer bucket list together that evening gives everyone something to "
                 "look forward to."]},
    {"id": "family.occasion.lost_tooth",
     "any": ["lost her first tooth", "lost his first tooth", "lost their first tooth", "lost a tooth",
             "lost her tooth", "lost his tooth", "loose tooth", "wiggly tooth", "tooth fairy"],
     "also": [CELEBRATE + ["fun", "ideas", "what do", "how much"]],
     "not": ["dentist", "brush*", "teething", "cavit*", "pain", "hurt*", "bleed*", "infection", "adult tooth",
             "knocked out", "chipped", "broke"],
     "answers": ["The classic is a visit from the tooth fairy: the tooth goes under the pillow or in a little tooth "
                 "pillow, and overnight it's swapped for a coin or a few dollars, sometimes with a tiny note or a "
                 "sprinkle of glitter 'fairy dust'. A photo of the gap-toothed grin and a keepsake box or tooth "
                 "chart make it extra special."]},
    {"id": "family.occasion.going_away",
     "any": ["moving away", "going away party", "going away", "moving abroad", "moving across the country",
             "farewell*", "say goodbye", "saying goodbye", "send off", "leaving for"],
     "also": [CELEBRATE + ["goodbye", "ways", "ideas"]],
     "not": WEAR + ["funeral", "died", "passed", "pet", "dog", "cat", "work", "coworker*", "colleague*", "boss",
                    "retire*", "college", "university", "military", "army", "deploy*", "toxic", "breakup",
                    "ex", "boyfriend", "girlfriend", "vacation", "trip"],
     "answers": ["A going-away party or one last dinner at a favorite spot is the classic send-off, and a memory "
                 "book or video with messages from friends makes a keepsake they can take along. Small gifts that "
                 "travel well, like a framed photo or a care package for the move, plus a date for the first video "
                 "call, keep the goodbye from feeling final."]},
]
