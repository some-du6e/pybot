"""Parenting: money and phones, chores, behavior, sleep, eating, school, big talks and teens."""

from .words import KIDS, PARTNER

_AGE = ["what age", "how old", "old enough", "ready for", "right age", "too young", "age should", "age to",
        "age for", "age can", "age do", "best age"]
SINGLE_PARENT = ("The usual single-parent challenges are juggling work and childcare alone, a tight budget, little time "
                 "to rest, making every decision solo, and kids missing their other parent. A support network of "
                 "family, friends and other single parents, simple routines, shared childcare swaps and small "
                 "regular breaks for yourself make a real difference.")
_BEDTIME = ["bedtime", "bed time", "go to bed", "going to bed", "stay in bed", "go to sleep", "fall asleep",
            "falling asleep", "sleep through the night", "sleeping through the night", "wakes up at night",
            "waking up at night", "keeps waking", "night waking", "sleep routine", "nighttime routine",
            "night time routine"]

ENTRIES = [
    # ---- money, phones, independence
    {"id": "family.parenting.allowance",
     "any": ["allowance", "allowances", "pocket money"],
     "also": [KIDS + ["chores"]],
     "not": ["baggage", "luggage", "carry on", "checked bag*", "flight", "airline", "calorie*", "tax", "benefit*"],
     "answers": ["A common rule of thumb is $1 a week for each year of age, so about $5 a week at age 5 and $10 at "
                 "age 10. Many families split it into spend, save and give jars, and pay extra for bigger jobs "
                 "beyond everyday chores. Starting around age 5 or 6, once kids can count coins, teaches budgeting "
                 "early."]},
    {"id": "family.parenting.money_lessons",
     "any": ["about money", "money skills", "manage money", "managing money", "value of money", "financial literacy",
             "to save money", "about saving", "about budgeting", "money smart"],
     "also": [["teach", "teaching", "learn", "explain"], KIDS],
     "answers": ["Start with cash and clear jars for spending, saving and giving, so kids can see money grow. Let "
                 "them make small choices with their own allowance, even mistakes, and talk out loud about "
                 "everyday decisions like comparing prices at the store. For older kids, a kids' debit card like "
                 "Greenlight or a savings account with a little interest shows how saving pays off."]},
    {"id": "family.parenting.first_phone",
     "any": ["own phone", "first phone", "a phone", "a smartphone", "a cell phone", "a cellphone", "own smartphone",
             "an iphone", "a mobile phone", "own iphone"],
     "also": [_AGE + ["should my", "should i get my", "should i give my", "get my", "give my", "buy my"], KIDS],
     "not": ["samsung", "pixel", "android", "which phone", "which smartphone", "best phone", "best smartphone",
             "vs", "versus", "case", "plan", "carrier"],
     # Beats the devices module's phone list (0.74) on "When should I get my kid a phone?": the entry needs
     # both an age cue and a child, so model and shopping asks never reach it.
     "weight": 0.08,
     "answers": ["Many experts suggest waiting until about 12 to 14 for a smartphone, and the 'Wait Until 8th' "
                 "pledge asks parents to hold off until 8th grade. A basic phone or a kids' smartwatch covers calls "
                 "and texts earlier if they walk to school alone. When they get one, start with parental controls "
                 "and a family agreement on screen-free times like meals and bedtime."]},
    {"id": "family.parenting.home_alone",
     "any": ["home alone", "stay home by", "stay at home by", "left alone", "leave my", "stay alone", "be alone"],
     "also": [_AGE + ["can my", "can i leave", "is it okay", "is it ok", "when can"], KIDS],
     "not": ["dog", "puppy", "cat", "pet"],
     "answers": ["Most experts say around 11 or 12 for short daytime stretches of an hour or two, depending on the "
                 "child's maturity, and a few US states set a legal minimum age. Before the first time, make sure "
                 "they know your number and address, what to do in an emergency, and the rule about not opening "
                 "the door. Start with short trial runs."]},

    # ---- chores and helping out
    {"id": "family.parenting.chores_by_age",
     "any": ["chore", "chores"],
     "also": [["year old", "years old", "year olds", "toddler*", "preschooler*", "age appropriate", "by age",
               "at what age", "what age", "teen", "teens", "teenager*", "tween*"]],
     "answers": ["Age-appropriate chores: at 2 to 3, putting toys away and helping feed a pet; at 4 to 5, setting "
                 "the table and making their bed; at 6 to 8, folding laundry, emptying the dishwasher and watering "
                 "plants; at 9 to 12, vacuuming, loading the dishwasher and simple cooking; and teens can do their "
                 "own laundry, mow the lawn and cook a meal."]},
    {"id": "family.parenting.kids_help",
     "any": ["help around the house", "help out around", "help with chores", "help with the chores",
             "do their chores", "do chores", "do his chores", "do her chores", "chore chart*", "help at home",
             "help more at home", "pitch in", "clean their room", "clean up their", "tidy their room",
             "clean his room", "clean her room", "pick up their toys"],
     "also": [KIDS + ["my kids", "the kids", "family", "everyone"]],
     "answers": ["Give each child a couple of set jobs that match their age, put them on a chart, and do them at "
                 "the same time every day, like a 10-minute tidy after dinner. Make it fun with music or a timer, "
                 "praise effort over perfection, and link screen time or allowance to finishing their jobs. Doing "
                 "chores alongside them at first helps a lot."]},
    {"id": "family.household.chores_fair",
     "any": ["split chores", "split the chores", "divide chores", "divide the chores", "share chores",
             "share the chores", "chores fairly", "fair share", "split housework", "divide housework",
             "share housework", "split the housework", "divide the housework", "share the housework",
             "chore system", "chore schedule", "who does what"],
     "answers": ["List every job, including the invisible ones like planning meals, buying gifts and booking "
                 "appointments, then divide them by time and preference so it feels fair, not just equal. A chore "
                 "chart on the fridge with jobs that rotate weekly keeps it clear, and a quick weekly check-in lets "
                 "you rebalance when someone's swamped."]},

    # ---- behavior
    {"id": "family.parenting.tantrums",
     "any": ["tantrum*", "meltdown*", "melt down", "melts down", "throws fits", "throwing fits", "screaming fits",
             "hitting", "biting", "hits me", "bites"],
     "also": [KIDS + ["threenager"]],
     "not": ["dog", "puppy", "cat", "kitten", "teething", "nails"],
     "answers": ["Stay calm and keep them safe, then wait it out without giving in or arguing; once they've calmed "
                 "down, name the feeling, like 'You were angry the tower fell.' Head off common triggers, hunger, "
                 "tiredness and sudden transitions, with snacks, naps and five-minute warnings, and offer simple "
                 "choices like 'red cup or blue cup?' so they feel some control."]},
    {"id": "family.parenting.kindness",
     "any": ["be kind", "to be kind", "kindness", "kinder", "empathy", "empathetic", "compassion*", "be generous",
             "generosity", "be grateful", "gratitude", "thankful", "share with", "be nice to", "good person",
             "good people"],
     "also": [["teach", "teaching", "raise", "raising", "encourage", "instill", "help my", "get my", "learn"],
              KIDS],
     "answers": ["Kids learn kindness mostly by watching you, so model it: thank people, help neighbors, and talk "
                 "about how others might feel. Point out and praise kind acts when you see them, read books about "
                 "feelings together, and give them real chances to help, like baking for a neighbor or choosing "
                 "toys to donate."]},
    {"id": "family.parenting.manners",
     "any": ["manners", "polite", "politeness", "say please", "say thank you", "etiquette"],
     "also": [["teach", "teaching", "learn", "get my", "encourage", "raise", "raising", "help my"], KIDS],
     "answers": ["Start with the basics and practice them daily: please, thank you and excuse me, greeting people "
                 "with eye contact, waiting their turn to talk, and table manners like chewing with their mouth "
                 "closed. Model them yourself, role-play situations like meeting new people, and praise them when "
                 "they remember instead of only correcting slip-ups."]},
    {"id": "family.parenting.disagree",
     "any": ["disagree*", "different parenting", "same page", "argue about", "fight about", "different ideas",
             "different views", "clash", "clashing", "undermin*", "can not agree", "cannot agree", "do not agree",
             "never agree", "how strict", "too strict", "stricter", "more strict", "too soft", "too lenient",
             "more lenient", "good cop", "bad cop"],
     "also": [["parenting", "discipline", "raising", "the kids", "our kids", "our children", "our son",
               "our daughter", "rules", "screen time", "bedtime"], PARTNER + ["co parent", "ex"]],
     "answers": ["That's very common. Talk it through privately, never in front of the kids, and start with what you "
                 "agree on, like the values you want to raise them with. Settle a few key rules you'll both enforce "
                 "the same way, back each other up in the moment and adjust later in private, and a parenting class "
                 "or counselor helps if you keep getting stuck."]},

    # ---- discipline and character
    {"id": "family.parenting.discipline",
     "any": ["discipline", "disciplining", "punish", "punishment", "punishments", "punishing", "time out",
             "time outs", "timeout", "timeouts", "consequences", "misbehav*", "behave", "behaving", "listen to me",
             "does not listen", "will not listen", "not listening"],
     "also": [KIDS],
     "not": ["self discipline", "dog", "dogs", "puppy", "cat", "kitten", "school", "teacher", "classroom", "student*"],
     "answers": ["Positive discipline works best: set a few clear rules, explain them, and follow through calmly "
                 "every time. Use natural or logical consequences, like a toy going away for the day if it's thrown, "
                 "short time-outs for little ones, and plenty of praise for good behavior, which works better than "
                 "punishment. Research links spanking and yelling to worse behavior over time."]},
    {"id": "family.parenting.responsibility",
     "any": ["responsib*", "independen*", "self reliant", "accountab*"],
     "also": [["teach", "teaching", "raise", "raising", "encourage", "help my", "get my", "learn", "build",
               "instill", "more"], KIDS],
     # "Are oldest children more responsible?" asks about birth order (birth_order.py).
     "not": ["birth order", "firstborns", "first borns", "oldest children", "eldest children", "oldest kids",
             "eldest kids", "youngest children", "youngest kids", "middle children", "middle kids",
             "i am the oldest", "i am the eldest", "i am the youngest", "i am the middle"],
     "answers": ["Give them real jobs that match their age, like feeding a pet, packing their school bag or helping "
                 "cook, and let them own the results, including small natural consequences when they forget. A "
                 "simple routine chart, an allowance tied to bigger tasks, and praise for effort teach more than "
                 "reminders or lectures."]},
    {"id": "family.parenting.role_model",
     "any": ["role model", "role models", "good example", "set an example", "lead by example", "set a good example",
             "be an example"],
     "also": [["parent", "parents", "parenting", "mom", "dad", "mother", "father", "my kids", "my children",
               "our kids", "my son", "my daughter", "children", "kids"]],
     "not": ["siblings", "my brother", "my sister", "younger brother", "younger sister", "little brother",
             "little sister", "coach", "teacher", "athlete*", "celebrit*", "work", "team"],
     "answers": ["Kids copy what you do far more than what you say, so live the values you want them to learn: be "
                 "kind and honest, handle stress and mistakes calmly, apologize when you're wrong, and keep your "
                 "promises. Treating others, including your partner, with respect and letting them see you work "
                 "hard, read and look after your health teaches the most."]},
    {"id": "family.parenting.good_parent",
     "any": ["good parent", "better parent", "great parent", "best parent", "good mom", "good dad", "better mom",
             "better dad", "good mother", "good father", "better mother", "better father", "good mum",
             "better mum", "parenting tips", "parenting advice", "tips for parents", "advice for parents"],
     "not": ["new parent*", "first time", "newborn*", "baby", "teen*", "toddler*", "dog", "pet", "cat"],
     "answers": ["The basics matter most: lots of warmth and attention, clear rules you enforce calmly and "
                 "consistently, and routines kids can count on. Listen to them, praise effort over results, model "
                 "the behavior you want to see, and apologize when you get it wrong. Nobody is a perfect parent, so "
                 "look after yourself too."]},

    # ---- teens
    {"id": "family.parenting.teen_distance",
     "any": ["talk to me", "open up", "spend time with", "pulling away", "pulled away", "distant", "shuts me out",
             "shut me out", "ignores me", "ignoring me", "does not want to", "withdrawn", "stays in their room",
             "stays in his room", "stays in her room", "attitude", "moody", "rude to me", "talks back",
             "back talk", "talks to me", "talking to me", "barely talks", "never talks", "does not talk",
             "will not talk", "stopped talking", "tells me nothing", "one word answers", "connect with him",
             "connect with her", "connect with them", "connect with my", "reconnect with", "bond with him",
             "bond with her", "bond with my", "closer to him", "closer to her", "closer to my"],
     "also": [["teen", "teens", "teenager", "teenagers", "teen's", "teenager's", "teenage", "teenaged",
               "adolescent*", "13 year old",
               "14 year old", "15 year old", "16 year old", "17 year old"]],
     "answers": ["Some pulling away is a normal part of growing up, so try not to take it personally. Catch them in "
                 "low-pressure moments, like car rides, late-night snacks or walks, and listen more than you "
                 "lecture. Invite them to things they actually like, let them bring a friend, and keep one fixed "
                 "ritual, like a weekly family dinner."]},

    # ---- babies and little ones
    {"id": "family.parenting.baby_crying",
     "any": ["stop crying", "keeps crying", "crying a lot", "cries a lot", "cries all the time", "crying all the time",
             "will not stop crying", "soothe", "calm my", "colic*", "fussy"],
     "also": [["baby", "babies", "newborn*", "infant*", "baby's", "month old"]],
     "answers": ["Run through the usual causes first: hunger, a wet diaper, tiredness, gas, or being too hot or "
                 "cold. Then try the '5 S's': swaddling, holding them on their side, shushing, gentle swinging and "
                 "letting them suck on a pacifier. If the crying is constant, high-pitched or comes with a fever, "
                 "call your pediatrician, and it's okay to lay the baby down safely and take a breather."]},
    {"id": "family.parenting.bond_baby",
     "any": ["bond with", "bonding with", "bond better", "connect with", "closer to"],
     "also": [["baby", "newborn*", "infant*", "new dad", "new mom", "new parent*", "first time dad",
               "first time mom", "month old"]],
     "answers": ["Skin-to-skin cuddles, lots of holding and taking over a regular job, like bath time or a night "
                 "feed with a bottle, are the best ways to bond. Talk, sing and read to your baby, since they learn "
                 "your voice quickly, and carry them in a sling on walks. Bonding builds over weeks, so don't worry "
                 "if it isn't instant."]},
    {"id": "family.parenting.new_sibling",
     "any": ["new sibling", "new baby", "baby brother", "baby sister", "second baby", "second child",
             "another baby", "baby on the way", "expecting", "pregnant", "new brother", "new sister"],
     "also": [["prepare", "prep", "get ready", "ready for", "adjust", "jealous*", "react*", "tell my", "explain",
               "help my", "introduce", "cope"],
              ["toddler", "toddlers", "toddler's", "my son", "my daughter", "my kids", "my child", "my children",
               "our son", "our daughter", "our kids", "older child", "first child", "firstborn", "my oldest",
               "older one", "year old", "years old", "preschooler", "preschooler's"]],
     "not": ["dog", "dogs", "cat", "cats", "puppy", "kitten", "pet", "pets"],
     "answers": ["Tell them a few months before the birth, read picture books about becoming a big brother or "
                 "sister, and let them help pick something for the baby. Keep their routine steady, making big "
                 "changes like a new bed or potty training well before or after the birth. Once the baby arrives, "
                 "give them a special helper job and some one-on-one time every day."]},

    # ---- sleep
    {"id": "family.parenting.baby_sleep",
     "any": ["baby to sleep", "baby sleep", "newborn sleep", "baby sleeping", "baby will not sleep",
             "baby does not sleep", "sleep training", "sleep train", "baby to nap", "baby nap*", "newborn to sleep",
             "infant sleep", "baby to fall asleep"],
     "not": ["dog", "puppy", "cat", "kitten", "bird"],
     "answers": ["Newborns sleep 14 to 17 hours a day in short stretches, so aim for safe sleep and a simple routine: "
                 "put them down on their back in a bare crib, swaddle young babies, and keep nights dark, quiet and "
                 "boring, with white noise if it helps. Watch for sleepy cues like yawning or eye rubbing and put "
                 "them down drowsy but awake."]},
    {"id": "family.parenting.baby_schedule",
     "any": ["on a schedule", "baby schedule", "baby routine", "schedule for my baby", "routine for my baby",
             "feeding schedule", "nap schedule", "daily schedule", "daily routine", "on a routine", "into a routine"],
     "also": [["baby", "babies", "baby's", "newborn*", "infant*", "month old"]],
     "answers": ["From about 2 to 4 months, most babies settle into a loose eat, play, sleep rhythm: feed when they "
                 "wake, keep them up for a short play time, about 60 to 90 minutes at that age, then put them down at "
                 "the first sleepy signs. Start each day at the same time, keep the same bedtime routine, and expect "
                 "the pattern to shift every few months."]},
    {"id": "family.parenting.twins",
     "any": ["twins", "twin babies", "twin boys", "twin girls"],
     "also": [["raise", "raising", "tips", "advice", "how do i", "how can i", "having", "expecting", "parent",
               "parenting", "manage", "handle", "cope", "pregnant with"]],
     "not": ["identical", "fraternal", "difference", "what are", "what is", "fight*", "argu*", "bicker*"],
     "answers": ["Get both babies on the same feeding and sleep schedule early on, accept every offer of help, and "
                 "keep a simple log of feeds and diapers. As they grow, give each twin one-on-one time, their own "
                 "friends and activities, and avoid comparing them or always dressing them alike. Local twin parent "
                 "groups are great for tips and hand-me-downs."]},
    {"id": "family.parenting.sleep_through",
     "any": ["sleep through the night", "sleeping through the night", "wakes up at night", "waking up at night",
             "keeps waking", "night waking", "wakes up every", "wake up at night", "wakes at night"],
     "also": [KIDS + ["my little one"]],
     "not": ["dog", "puppy", "cat", "kitten", "husband", "wife", "partner"],
     "answers": ["Most toddlers sleep through once they can settle themselves: keep a short, same-every-night "
                 "routine (bath, pajamas, books, lights out), put them down drowsy but awake, and keep night "
                 "wake-ups brief and boring, with no lights, screens or play. An early bedtime, around 7 to 8 pm, "
                 "helps too, since overtired kids wake more."]},
    {"id": "family.parenting.bedtime",
     "any": _BEDTIME + ["to sleep", "get to sleep", "getting to sleep"],  # "getting my toddler to sleep"
     "also": [KIDS],
     "not": ["dog", "puppy", "cat", "kitten", "husband", "wife", "partner", "sleep over", "sleepover*",
             "sleep through the night",
             "sleeping through the night", "wakes up at night", "waking up at night", "keeps waking"],
     "answers": ["A simple routine in the same order every night works best: bath, pajamas, brushing teeth, two or "
                 "three books, a song or a cuddle, then lights out, in about 20 to 30 minutes. Screens off an hour "
                 "before, a cool, dark room and a steady bedtime, around 7 to 8 pm for young kids, make a big "
                 "difference, and a toddler clock helps early risers."]},

    # ---- eating
    {"id": "family.parenting.picky_eaters",
     "any": ["picky", "fussy eater*", "fussy eating", "will not eat", "refuses to eat", "only eats", "try new foods",
             "try new food", "eat more vegetables", "eat their vegetables", "eat vegetables", "eat veggies",
             "eat more veggies",
             # ask-side wordings: when a picky-eater ask says "without a fight", the sibling-fighting entry
             # matched "fight" in the ask clause and outranked this one
             "try new dinners", "try new meals", "try new dishes", "try new things at dinner", "chicken nuggets",
             "nuggets", "dinner battles", "mealtime battles", "mealtime battle", "dinnertime battles",
             "eat what i cook", "eat what we eat", "eat what i make", "eat what i serve", "only eat",
             "will only eat", "try vegetables"],
     "also": [KIDS + ["family", "my kids", "the kids"]],
     "not": ["dog", "puppy", "cat", "kitten", "pet", "recipe", "recipes", "lunch box", "lunchbox", "packed lunch"],
     "answers": ["Picky eating is very common in young kids and usually fades by school age. Serve a small portion "
                 "of a new food next to favorites without pressure, since it can take 10 to 15 tries before they "
                 "accept it, and let them help shop and cook. Dips like hummus or ranch help vegetables go down, "
                 "and skip cooking separate meals."]},

    # ---- planning a family
    {"id": "family.planning.ready",
     "any": ["starting a family", "start a family", "ready for kids", "ready for a baby", "ready to have kids",
             "ready to have a baby", "ready to be parents", "ready to become parents", "ready for children",
             "ready to have children", "have kids", "having kids", "have a baby", "having a baby", "have children"],
     "also": [["ready", "how do we know", "how do i know", "right time", "should we", "when should", "prepare",
               "thinking about"]],
     "not": ["toddler", "my baby", "our baby", "baby shower", "gift*", "sibling", "second", "another", "dog", "pet"],
     "answers": ["There's rarely a perfect moment, but good signs are a stable relationship where you both want it, a "
                 "budget that covers childcare with a small safety cushion, and support from family or friends "
                 "nearby. Talk through how you'd share night feeds, work and chores, and book a preconception "
                 "check-up and start a prenatal vitamin with folic acid."]},
    {"id": "family.planning.sibling_gap",
     "any": ["age gap", "age difference", "years apart", "how far apart", "space our kids", "space them",
             "spacing", "space between"],
     "also": [["sibling*", "kids", "children", "baby", "babies", "second child", "another child", "pregnancy",
               "pregnancies", "second baby"]],
     "not": ["partner", "husband", "wife", "boyfriend", "girlfriend", "dating", "relationship"],
     "answers": ["There's no perfect gap, but many parents aim for 2 to 3 years, close enough for the kids to play "
                 "together with time to recover in between; doctors suggest waiting at least 18 months between "
                 "giving birth and getting pregnant again. Closer gaps mean intense early years but shared "
                 "interests, while 4 years or more brings less rivalry."]},
    {"id": "family.adoption",
     "any": ["adopt a child", "adopting a child", "adopt a baby", "adopting a baby", "adoption process",
             "adoption work", "how to adopt", "how do i adopt", "how do we adopt", "foster to adopt",
             "adopt from foster care", "adopting from foster care", "international adoption", "adopting a kid",
             "adopt a kid", "thinking about adoption", "thinking about adopting"],
     "not": ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten*", "kitty", "pet", "pets", "rescue", "shelter",
             "animal*", "rabbit*", "bunny", "bunnies", "hamster*", "guinea pig*", "bird*", "horse*"],
     "answers": ["There are three main routes: adopting from foster care, which costs little or nothing and has many "
                 "older kids waiting, domestic infant adoption through an agency or attorney, and international "
                 "adoption. Each involves an application, a home study with background checks, training, a match "
                 "with a child and a court hearing; private adoptions often cost $20,000 to $50,000."]},

    {"id": "family.parenting.single_parent",
     "any": ["single parent*", "single mom*", "single dad*", "single mother*", "single father*", "solo parent*",
             "raising kids alone", "raising my kids alone", "raising a child alone", "parenting alone",
             "raising them alone", "raising him alone", "raising her alone"],
     "answers": [SINGLE_PARENT]},
    {"id": "family.parenting.move",
     "any": ["move", "moving", "relocat*", "new house", "new city", "new town", "new home", "new state",
             "new country"],
     "also": [["adjust", "cope", "help my", "help our", "help kids", "help the kids", "transition", "settle",
               "prepare", "tell my", "tell our", "upset", "sad about", "make friends"], KIDS],
     "not": ["dog", "puppy", "cat", "kitten", "pet", "school", "new school", "classroom", "grade"],
     "answers": ["Tell them early and keep it upbeat, involve them in choices like decorating their new room, and "
                 "keep everyday routines steady through the move. Visit the new neighborhood, school and parks "
                 "beforehand if you can, help them say goodbye and stay in touch with old friends, and give it "
                 "time; most kids settle in within a few months."]},

    # ---- school    # ---- school    # ---- school
    {"id": "family.parenting.school_start",
     "any": ["kindergarten", "starting school", "start school", "first day of school", "preschool", "pre k",
             "first grade", "new school", "daycare"],
     "also": [["ready", "prepare", "prep", "nervous", "help her", "help him", "help my", "get ready", "adjust",
               "anxious", "scared", "worried", "settle"], KIDS + ["she", "he"]],
     "not": ["teacher", "i am starting", "lunch*", "supplies", "clothes", "outfit*"],
     "answers": ["Practice the everyday skills: using the bathroom alone, opening lunch containers, putting on "
                 "shoes and a coat, and following simple directions. Read books about starting school, visit the "
                 "school or playground beforehand, and shift to the school-day sleep schedule a couple of weeks "
                 "early. On the first day, keep goodbyes short and cheerful."]},
    {"id": "family.parenting.homework",
     "any": ["homework"],
     "also": [["help my", "help with", "helping my", "get my", "make my", "struggl*", "fight*", "battle*",
               "refuses", "will not do", "motivat*", "focus"], KIDS],
     "answers": ["Set up a quiet, regular homework spot and time, like right after a snack, and stay nearby to "
                 "help them get started rather than doing it for them. Ask questions that help them work it out, "
                 "break big tasks into chunks with short breaks, and praise effort. If they're stuck every night, "
                 "a quick chat with the teacher helps."]},
    {"id": "family.parenting.reading",
     "any": ["read more", "love reading", "love to read", "like reading", "like to read", "enjoy reading",
             "interested in reading", "into reading", "reluctant reader*", "hates reading", "does not like reading",
             "does not like to read", "to read books", "reading habit*"],
     "also": [KIDS + ["student*"]],
     "answers": ["Let them choose what they read, including comics, graphic novels and books about their hobbies, "
                 "and read aloud together every day, even after they can read alone. Keep books in every room, "
                 "visit the library often, and let them see you reading too. Series like Dog Man, Magic Tree House "
                 "and Diary of a Wimpy Kid hook a lot of reluctant readers."]},

    # ---- travel with kids
    {"id": "family.parenting.car_ride",
     "any": ["car ride*", "road trip*", "long drive*", "car trip*", "in the car", "long trip*", "long flight*",
             "plane ride*", "on the plane", "on a plane"],
     "also": [["entertain*", "keep my kids", "keep the kids", "keep them busy", "bored", "busy", "games",
               "activities", "things to do", "occupied", "happy"], KIDS],
     "answers": ["Car games like I Spy, 20 Questions and the license plate game, kids' audiobooks and podcasts, a busy "
                 "bag with stickers, Wikki Stix and a magnetic drawing board, and a snack pack for each kid help a "
                 "lot. Plan a stop every 2 hours to run around, and save screens or a new small toy for the last "
                 "stretch."]},

    # ---- big talks    # ---- big talks
    {"id": "family.parenting.talk_death",
     "any": ["death", "dying", "died", "passed away", "grief", "grieving", "loss of", "losing a"],
     "also": [["talk to my", "talk to our", "talk with my", "explain", "tell my", "tell our", "help my", "help our",
               "talk to kids", "talk to children", "talk to a child", "talk to a kid"], KIDS + ["grandkid*"]],
     "answers": ["Use simple, honest words like 'died' rather than 'went to sleep', which can confuse or scare young "
                 "children. Explain that the body stopped working and doesn't hurt anymore, answer questions as "
                 "they come, even repeated ones, and show them that feeling sad is okay. Picture books like "
                 "Lifetimes or The Invisible String can help."]},
]
