"""Family facts shared without a question, beyond news: "I have a twin sister.", "I'm adopted.", "My sister
and I are very close.", "My grandma is teaching me to knit.", "My family is from Mexico."

Not a module (no MODULE): modules/family_news.py calls reply() after its own news kinds, with the same
guards (no question, no stated need, no worry). Each reply reacts, adds one useful point and asks one
natural question, echoing the relative from the user's words.
"""

import re

from ..knowledge.family.celebrations import GIFTS

REL = (r"(?:mom|mum|mother|mommy|dad|father|daddy|parents|sister|sisters|brother|brothers|sibling|siblings|"
       r"grandma|grandmother|nana|granny|grandpa|grandfather|grandparents|aunt|auntie|aunts|uncle|uncles|cousin|"
       r"cousins|niece|nephew|son|daughter|kids|children|husband|wife|partner|in laws|mother in law|father in law|"
       r"sister in law|brother in law|stepmom|stepdad|stepmother|stepfather|family|twin|grandson|granddaughter|"
       r"grandkids|grandchildren|great grandma|great grandpa|great grandmother|great grandfather|godmother|"
       r"godfather)")
ADJ = r"(?:(?:older|younger|little|big|baby|twin|great|late|eldest|oldest|youngest|middle|new|step|dear) )?"
_MY = r"\bmy " + ADJ + REL

_FEMALE = {"mom", "mum", "mother", "mommy", "sister", "grandma", "grandmother", "nana", "granny", "aunt", "auntie",
           "niece", "daughter", "wife", "mother in law", "sister in law", "stepmom", "stepmother", "godmother",
           "granddaughter", "great grandma", "great grandmother"}
_MALE = {"dad", "father", "daddy", "brother", "grandpa", "grandfather", "uncle", "nephew", "son", "husband",
         "father in law", "brother in law", "stepdad", "stepfather", "godfather", "grandson", "great grandpa",
         "great grandfather"}
_ADJS = ("older ", "younger ", "little ", "big ", "baby ", "twin ", "great ", "late ", "eldest ", "oldest ",
         "youngest ", "middle ", "new ", "step ", "dear ")

# Hard times are not small talk: "I'm staying with my parents since I lost my job."
_HARD = re.compile(r"\b(?:lost my job|laid off|fired|broke up|break up|divorc\w*|separat\w+|evict\w*|homeless|"
                   r"afford|money|sick|ill|hospital|surgery|depress\w*|cancer|dying|died|passed away|funeral|"
                   r"nursing home|care home|assisted living|hospice|cemetery|grave|abus\w*|drunk|alcohol\w*|"
                   r"prison|jail|custody|court|ptsd|trauma\w*|injur\w*|wounded|killed)\b")


def who(phrase):
    """("your little brother", subject, object, possessive) for "little brother"."""
    head = phrase.split("'s ")[-1]
    for adj in _ADJS:
        if head.startswith(adj):
            head = head[len(adj):]
    shown = "your " + phrase.replace(" in law", "-in-law").replace("in laws", "in-laws")
    shown = shown.replace("great grand", "great-grand")
    if head in _FEMALE:
        return shown, "she", "her", "her"
    if head in _MALE:
        return shown, "he", "him", "his"
    return shown, "they", "them", "their"


def _rel(m):
    return who(m.group("rel"))


# ---------------------------------------------------------------- the kinds, in matching order

def _anniversary(m, turn, text):
    n = int(m.group("n") or m.group("n2"))
    theme = GIFTS.get(n)
    theme = ", traditionally the %s anniversary" % theme[0] if theme else ""
    ours = re.search(r"\b(?:our|we|my wife and i|my husband and i|my partner and i)\b", text)
    if m.group("n2"):
        if ours:
            return ("Congratulations to you both! %d years of marriage is a real milestone%s. What's your secret to "
                    "making it last?" % (n, theme))
        return ("That's wonderful! %d years of marriage is a real milestone%s. Do they have a secret to making it "
                "last?" % (n, theme))
    if ours:
        return ("Happy anniversary to you both! %d years is a real milestone%s. Are you doing anything special to "
                "celebrate?" % (n, theme))
    asked = ("How are they celebrating?" if re.search(r"\b(?:celebrating|will celebrate|is coming up|are coming up|"
                                                        r"next|this weekend|soon)\b", text)
             else "How did they celebrate?")
    return "Congratulations to them! %d years together is a wonderful milestone%s. %s" % (n, theme, asked)


def _twin(m, turn, text):
    if m.group("parent"):
        return ("Twins are double the fun and double the work! A shared routine for meals and sleep saves your "
                "sanity, and a little one-on-one time with each helps them feel like individuals. How old are they?")
    if m.group("sibs"):
        return ("Twins in the family must keep things lively! Twins often share a special bond, even when their "
                "personalities are total opposites. Are they identical or fraternal?")
    return ("How fun to have a twin! Many twins say they share a bond like no other, even when their personalities "
            "are total opposites. Are you two identical or fraternal?")


def _adopted(m, turn, text):
    if m.group("self"):
        return ("Thanks for sharing that with me. Every adoption story is different: some people feel completely "
                "settled, some are curious about their birth family, and many feel a bit of both. How do you feel "
                "about it?")
    if m.group("parent") or re.search(r"\b(?:my|our) " + ADJ + r"(?:son|daughter|kids|children|child|baby) "
                                      r"(?:is|was|are|were)\b", text):
        return ("What a wonderful way to grow a family! Building trust and steady routines comes first, and talking "
                "openly about their adoption story from early on helps kids feel secure. How old is your child?")
    return ("Family is about love more than biology, and an adopted brother, sister or cousin is every bit as much "
            "family. Are you two close?")


def _step(m, turn, text):
    if m.group("remarried"):
        return ("That's a big change for the whole family. Getting to know a stepparent takes time, and it's okay "
                "to feel happy, unsure or a bit of both. How are you feeling about it?")
    if re.search(r"\bstep ?(?:brother|sister|sibling)", text):
        return ("Step-siblings can turn into real friends, especially with a few shared interests and some patience "
                "while everyone adjusts. How do you all get along?")
    return ("Stepfamilies come in all shapes: some stepparents become like a second mom or dad, while other "
            "relationships take a few years to warm up. How do you two get along?")


def _close(m, turn, text):
    name, subj, obj, pos = _rel(m)
    together = "you two" if subj != "they" else "you all"
    return ("That's wonderful! A close bond with %s is a real gift: someone who knows your whole story and is always "
            "in your corner. What do %s like to do together?" % (name, together))


def _far(m, turn, text):
    # Only far away: an abroad word, or a capitalized place in what the user typed ("lives in Australia").
    if not (m.group("abroad") or re.search(r"\b(?:lives?|living|moved|moving) (?:in|to) (?:the )?[A-Z][a-z]+",
                                           turn.raw)):
        return ""
    name, subj, obj, pos = _rel(m)
    return ("Having %s far away makes every visit feel special. A regular video call at a set time and a family "
            "group chat for photos keep you close in between. When did you last see %s?" % (name, obj))


def _served(m, turn, text):
    name, subj, obj, pos = _rel(m)
    if m.group("past") or m.group("vet"):
        return ("That's something to be really proud of. Veterans often have remarkable stories, and recording them "
                "is a gift for the whole family; the Library of Congress Veterans History Project even collects "
                "them. Did %s ever share stories about %s service?" % (subj, pos))
    return ("That's something to be proud of, and it can be hard having %s away. Letters and care packages mean a "
            "lot to people serving far from home. Where %s %s stationed?"
            % (obj, "are" if subj == "they" else "is", subj))


# (pattern, the skill as a verb, question while learning, question about a skill learned long ago)
_SKILLS = [
    (r"knit\w*", "knit", "What are you making first?", "Do you still knit?"),
    (r"crochet\w*", "crochet", "What are you making first?", "Do you still crochet?"),
    (r"sew\w*", "sew", "What are you making first?", "Do you still sew?"),
    (r"quilt\w*", "quilt", "What are you making first?", "Do you still quilt?"),
    (r"cook\w*", "cook", "What's the first dish you're learning?", "What's your favorite thing to cook?"),
    (r"bak(?:e|ing)\w*", "bake", "What's the first thing you're baking?", "What's your favorite thing to bake?"),
    (r"fish(?:ing)?", "fish", "Have you caught anything yet?", "Do you still fish?"),
    (r"garden\w*", "garden", "What are you growing?", "Do you still garden?"),
    (r"driv(?:e|ing)", "drive", "How's it going so far?", "How did the lessons go?"),
    (r"paint\w*", "paint", "What do you like to paint?", "Do you still paint?"),
    (r"(?:play )?chess", "play chess", "Have you beaten them yet?", "Do you still play?"),
    (r"(?:play )?(?:the )?piano", "play the piano", "What are you learning to play?", "Do you still play?"),
    (r"(?:play )?(?:the )?guitar", "play the guitar", "What are you learning to play?", "Do you still play?"),
    (r"woodwork\w*|carv\w+", "work with wood", "What are you building?", "Do you still make things?"),
    (r"(?:ride|riding) a bike", "ride a bike", "How's it going so far?", "Do you still ride?"),
    (r"swim\w*", "swim", "How's it going so far?", "Do you still swim?"),
    (r"danc\w+", "dance", "What style are you learning?", "Do you still dance?"),
]
_SKILLS = [(re.compile(r"(?:" + rx + r")\b"), act, ask, past_ask) for rx, act, ask, past_ask in _SKILLS]


def _teaching(m, turn, text):
    name, subj, obj, pos = _rel(m)
    rest = text[m.end():]
    past = m.group("past")
    for rx, act, ask, past_ask in _SKILLS:
        if rx.match(rest):
            if past:
                return ("That's a lovely memory! A skill learned from %s comes with stories attached, and it's "
                        "something you can pass down someday too. %s" % (name, past_ask))
            return ("That's lovely! Learning to %s from %s is a gift that comes with stories and memories, and it's "
                    "a skill you can pass down someday too. %s" % (act, name, ask))
    if past:
        return ("That's a lovely memory! Things learned from %s come with stories attached, and they're something you "
                "can pass down someday too. Do you still do it?" % name)
    return ("That's lovely! Learning from %s is a gift that comes with stories and memories, and it's something you "
            "can pass down someday too. How's it going so far?" % name)


def _time_with(m, turn, text):
    name, subj, obj, pos = _rel(m)
    return ("That sounds lovely! Time with %s is the kind you remember: good food, old stories and a slower pace. "
            "What do you usually do together?" % name)


def _school(m, turn, text):
    name, subj, obj, pos = _rel(m)
    are = "are" if subj == "they" else "is"
    stage = m.group("stage")
    if stage in ("college", "university"):
        return ("That's a big milestone, for you as much as for %s! The first semester brings a lot of change, so a "
                "regular check-in call and a care package go a long way. Where %s %s going?" % (obj, are, subj))
    if stage in ("middle school", "high school", "secondary school"):
        return ("That's a big step! New schedules, lockers and teachers can feel like a lot at first, so a calm "
                "routine and an easy chat about the day help %s settle in. How %s %s feeling about it?"
                % (obj, are, subj))
    return ("What a big milestone! The first weeks can bring a few tears and tired evenings, so a calm morning "
            "routine and an early bedtime help a lot. How %s %s feeling about it?" % (are, subj))


def _heritage(m, turn, text):
    raw = turn.raw
    place = re.search(r"\b(?:from|in) (?:the )?([A-Z][a-zA-Z]+(?: [A-Z][a-zA-Z]+)?)", raw)
    if place:
        return ("That's a rich heritage to have! Family recipes, holidays and stories from %s are worth keeping "
                "alive and passing on. Do you still keep any traditions from there?" % place.group(1))
    nat = re.search(r"\b(?:is|are) ([A-Z][a-z]+(?:an|ian|ese|ish|ic|i|ch))\b", raw)
    if nat:
        return ("That's a rich heritage to have! %s family recipes, holidays and stories are worth keeping alive and "
                "passing on. Do you still keep any traditions going?" % nat.group(1))
    return ""


def _reunion(m, turn, text):
    if re.search(r"\b(?:every|each|annual|yearly|once a year)\b", text):
        return ("That's a wonderful tradition! A yearly reunion keeps cousins close and gives everyone something to "
                "look forward to. Where do you usually hold it?")
    return ("How fun! A family reunion is a great chance to catch up with everyone and swap old stories. Where is it "
            "being held?")


def _stay_home(m, turn, text):
    if m.group("role") in ("dad", "father"):
        return ("That's a big, rewarding job! Stay-at-home dads are more common than ever: in the US, about one in "
                "five stay-at-home parents is a father. How old are your kids?")
    return ("That's a big, rewarding job, and more than full-time. A little time that's just yours, like a walk, a "
            "class or coffee with a friend, helps you recharge. How old are your kids?")


def _wedding_guest(m, turn, text):
    if m.group("role"):
        return ("What an honor! Being in the wedding party is a lovely role, and if there's a speech, a short, warm "
                "story and a toast to the couple is all you need. Are you excited?")
    return ("How fun! A family wedding is a great chance to celebrate and catch up with everyone. Have you got your "
            "outfit and gift sorted?")


def _our_baby(m, turn, text):
    if m.group("nth"):
        return ("Congratulations, what wonderful news! The first weeks are a sweet blur, so accept every offer of "
                "meals and help, and give your older one a special job with the baby. What's the baby's name?")
    return ("Congratulations, and welcome to parenthood! The first weeks are a sweet blur of feeds and naps, so "
            "accept every offer of meals and help, and sleep when you can. What's the baby's name?")


def _rel_pregnant(m, turn, text):
    name, subj, obj, pos = _rel(m)
    head = m.group("rel").split()[-1]
    if head in ("mom", "mum", "mother", "stepmom", "stepmother"):
        return ("Congratulations, a new baby brother or sister is on the way! It's a big change, and helping get "
                "the nursery ready is a fun way to be part of it. When is the baby due?")
    if head in ("daughter", "law") and "daughter" in m.group("rel"):
        return ("Congratulations, you're going to be a grandparent! Many say it's one of life's great joys. When "
                "is the baby due?")
    if head in ("sister", "law"):
        return ("Congratulations to %s, and to you, since you're going to be an aunt or uncle! A meal, a hand with "
                "the nursery or just checking in means a lot during pregnancy. When is the baby due?" % name)
    return ("Congratulations to %s, that's wonderful news! A meal, a hand with the nursery or just checking in means "
            "a lot during pregnancy. When is the baby due?" % name)


def _visiting(m, turn, text):
    name, subj, obj, pos = _rel(m)
    return ("How fun! A trip to see %s is always a good chance to catch up. Are you staying with %s?" % (name, obj))


# ---------------------------------------------------------------- everyday facts (task #148)
# A fact like "we're really close" or "my dad's a nurse" used to get one stock line for every fact; each kind
# below reacts to what was said.

_DEG = r"(?:very |really |super |so |pretty |quite |extremely |incredibly )?"
_NUMW = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
_NUMS = r"(?:two|three|four|five|six|seven|eight|nine|ten|[2-9]|1[0-2])"
_SAY = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
        11: "eleven", 12: "twelve"}


def _be(subj):
    return "are" if subj == "they" else "is"


def _close_family(m, turn, text):
    return ("That's wonderful! A close family is a real gift: people who know your whole story and are always in "
            "your corner. What do you all love doing together?")


def _small_family(m, turn, text):
    return ("A small family has its perks: more one-on-one time, calmer holidays and often a really close bond, and "
            "close friends can become family too. Are you close with the relatives you have?")


def _matters(m, turn, text):
    return ("That's lovely to hear. The people who know us best are a big part of what makes life good, and small "
            "habits like a regular call or a shared meal keep those bonds strong. What do you love most about them?")


def _miss(m, turn, text):
    name, subj, obj, pos = _rel(m)
    if name == "your family":
        name = "family"
    return ("Missing %s is hard, especially when you're far apart. A quick video call, a voice message or planning "
            "your next visit can help you feel closer in between. When did you last see %s?" % (name, obj))


def _apart(m, turn, text):
    return ("That happens in a lot of families as everyone gets busy or moves away, and it's often easy to bridge: a "
            "family group chat, a regular video call or one yearly get-together keeps everyone connected. Would you "
            "like to see them more often?")


_KID_N = re.compile(r"\b(" + _NUMS + r"|an?|one) (?:(?:young|little|grown|adult|teenage|baby) )?(?:sons?|daughters?|"
                    r"boys?|girls?|kids?|child|children)\b")


def _count(n):
    return _NUMW.get(n) or (int(n) if n.isdigit() else 1)


def _kids(m, turn, text):
    if m.group("n2"):
        count = _count(m.group("n2"))
    else:
        count = sum(_count(n) for n in _KID_N.findall(text)) or 1
    told_ages = re.search(r"\b\d+ (?:year|month)s? old\b|\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten) "
                          r"and (?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)\b|\b(?:toddler|teen|teenager|"
                          r"baby|newborn|twins)s?\b", text)
    if count == 1:
        kid = m.group("kid") or "child"
        if kid in ("son", "boy"):
            pron = "he"
        elif kid in ("daughter", "girl"):
            pron = "she"
        else:
            kid, pron = "child", "they"
        if told_ages:
            return ("How lovely! Every age brings something new to enjoy, along with a few new challenges. What is "
                    "%s into these days?" % pron if pron != "they" else
                    "How lovely! Every age brings something new to enjoy, along with a few new challenges. What are "
                    "they into these days?")
        return ("How lovely! Every age brings something new to enjoy, along with a few new challenges. How old is "
                "your %s?" % kid)
    ask = "What keeps you busiest with them these days?" if told_ages else "How old are they?"
    return ("Having %s kids keeps life busy and full of fun! A little one-on-one time with each of them goes a long "
            "way, even ten minutes at bedtime. %s" % (_SAY.get(count, "several"), ask))


# (job pattern, one line about the work); the first match wins.
_JOBS = [
    (r"nurse", "Nurses do some of the most caring and demanding work there is, often through long shifts on their "
               "feet."),
    (r"doctor|physician|surgeon|pediatrician|dentist|pharmacist|veterinarian",
     "It takes years of training and a lot of long days to look after people's health like that."),
    (r"teacher|professor|principal", "Teachers shape a lot of young lives, and they usually have the best stories "
                                     "from the classroom."),
    (r"coach", "Good coaches shape a lot of young lives, on the field and off it."),
    (r"firefighter|fireman", "Firefighters do brave, demanding work, and most of their calls are medical emergencies "
                             "and rescues, not just fires."),
    (r"police officer|policeman|policewoman|cop|detective|sheriff", "Police work is demanding and unpredictable, so "
                                                                    "support from home means a lot."),
    (r"paramedic|emt", "Paramedics handle emergencies every shift, which takes a cool head and a big heart."),
    (r"pilot|flight attendant", "Flying takes a lot of training, and it comes with great stories from all over the "
                                "world."),
    (r"farmer|rancher", "Farming is hard, early-morning work that feeds the rest of us."),
    (r"chef|cook|baker", "Having a chef in the family makes every holiday meal something to look forward to."),
    (r"(?:software )?engineer|programmer|developer|scientist|architect", "That's work for a real problem solver."),
    (r"lawyer|attorney|judge", "Law takes years of study and a lot of careful reading, writing and arguing."),
    (r"mechanic|electrician|plumber|carpenter|welder|builder|contractor",
     "Skilled trades are always in demand, and it's handy to have one in the family!"),
    (r"artist|painter|musician|singer|writer|author|actor|actress|photographer|dancer|designer",
     "Making a living from creative work takes real talent and dedication."),
    (r"pastor|priest|minister|rabbi|imam|preacher", "That's a role that touches a lot of lives, through people's "
                                                    "happiest and hardest days."),
    (r"truck driver|trucker", "Long-haul driving means a lot of time on the road, so time at home is precious."),
    (r"librarian|social worker|counselor|therapist|caregiver",
     "That's work that quietly makes a big difference in a lot of people's lives."),
]
_JOB_RX = "|".join("(?:%s)" % rx for rx, _ in _JOBS)
_JOBS = [(re.compile(r"^(?:%s)$" % rx), line) for rx, line in _JOBS]


def _job(m, turn, text):
    name, subj, obj, pos = _rel(m)
    job = m.group("job") or m.group("jobs") or ""
    line = next((line for rx, line in _JOBS if rx.match(job)), "")
    if m.group("jobs"):
        subj, pos = "they", "their"
    return ("That's a job to be proud of! %s Have you ever thought about following in %s footsteps?" % (line, pos))


def _enlisted(m, turn, text):
    name, subj, obj, pos = _rel(m)
    return ("That's a big step for %s, and something to be proud of! Basic training is tough, so letters, photos and "
            "care packages from home mean a lot. How is the family feeling about it?" % name)


def _cook(m, turn, text):
    name, subj, obj, pos = _rel(m)
    return ("Lucky you! A great cook in the family makes every holiday meal something to look forward to, and it's "
            "worth getting %s best recipes written down. What's %s best dish?" % (pos, pos))


def _stories(m, turn, text):
    name, subj, obj, pos = _rel(m)
    return ("Those stories are a family treasure! Try recording %s telling a few favorites on your phone, so everyone "
            "can keep them for years. Which one is your favorite?" % obj)


def _trait(m, turn, text):
    name, subj, obj, pos = _rel(m)
    return ("It sounds like %s %s really special, and it's lovely to have someone like that in your life. What's "
            "your favorite memory with %s?" % (name, _be(subj), obj))


def _ordinal(n):
    if 10 <= n % 100 <= 20:
        return "%dth" % n
    return "%d%s" % (n, {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))


def _age(m, turn, text):
    name, subj, obj, pos = _rel(m)
    age = int(m.group("age"))
    verb = m.group("v")
    if verb in ("just turned", "turned"):
        if age < 30:
            return ""
        return ("Happy %s birthday to %s! That's a wonderful milestone, and a card full of family memories makes a "
                "lovely keepsake. Did you all get together to celebrate?" % (_ordinal(age), name))
    if age < 85:
        return ""
    span = "a whole century of" if age >= 100 else "nearly a century of" if age >= 95 else "so much"
    was = "were" if subj == "they" else "was"
    return ("What an amazing age! %s %s seen %s change, so ask %s about life when %s %s young and record the "
            "answers for the family. What's %s secret to a long life?"
            % (_cap(name), "have" if subj == "they" else "has", span, obj, subj, was, pos))


def _cap(s):
    return s[:1].upper() + s[1:]


def _live_with(m, turn, text):
    name, subj, obj, pos = _rel(m)
    if m.group("rel2") and re.search(r"\b(?:parents|mom|mum|mother|dad|father)\b", m.group("rel2")):
        return ("Plenty of adults live with their parents these days, and it can be a great way to save money and stay "
                "close. Pitching in around the house and giving each other some space keeps it easy. How do you like "
                "it?")
    if not re.search(r"grand|parent|mom|mum|mother|dad|father|in law|aunt|uncle", name):
        return ("Sharing a home with %s can be a lot of fun, with someone to split meals, chores and bills with and "
                "plenty of time to catch up. How are you finding it?" % name)
    return ("Sharing a home with %s has real perks: extra hands, family stories and a close bond across generations, "
            "plus a few compromises on space and routines. How do you all like living together?" % name)


def _college(m, turn, text):
    name, subj, obj, pos = _rel(m)
    return ("That's exciting! College is a big chapter, and a care package or a quick call during exam weeks means a "
            "lot. What %s %s studying?" % (_be(subj), subj))


def _grew_up(m, turn, text):
    name, subj, obj, pos = _rel(m)
    if "cousin" in text:
        return ("Cousins you grow up with often feel more like siblings: a lifetime of shared memories, holidays and "
                "inside jokes. Are you still close today?")
    return ("Growing up together builds a special bond, with a lifetime of shared memories and inside jokes. Are you "
            "still close today?")


def _grateful(m, turn, text):
    return ("It's lovely that you see how much they've done for you. Telling them, in a card, a letter or just out "
            "loud, means more than almost any gift. Have you ever told them how you feel?")


def _routine(m, turn, text):
    return ("That sounds lovely! Regular time together like that is what families remember most, and it keeps "
            "everyone connected as life gets busy. What's your favorite part of it?")


def _group_chat(m, turn, text):
    return ("A family group chat is one of the easiest ways to stay close: photos, inside jokes and quick news all in "
            "one place. Who's the most active one in it?")


_N = r"(?P<n>\d{1,2})(?:st|nd|rd|th)?"
KINDS = [
    ("anniversary", re.compile(r"\b(?:celebrated|celebrating|celebrate|celebrates|just had|had|have|has|is|it is) "
                               r"(?:their|our|his|her|my|the) " + _N + r" (?:wedding )?anniversary\b|\b(?:have been|has "
                               r"been|were|are|been) married (?:for )?(?P<n2>\d{1,2}) years\b"), _anniversary),
    ("twin", re.compile(r"\b(?P<self>i have an? (?:identical |fraternal )?twin(?: sister| brother)?|i am an? "
                        r"(?:identical |fraternal )?twin|we are (?:identical |fraternal )?twins|my twin (?:sister|"
                        r"brother) and i)\b|(?P<parent>\b(?:i have|we have|i am a (?:mom|mum|dad|parent|mother|"
                        r"father) (?:of|to)) (?:identical |fraternal |\w+ year old |newborn |baby )?(?:twins|twin (?:boys|girls|"
                        r"sons|daughters|babies))\b|\b(?:my|our) "
                        r"twins (?:are|just|turned)\b)|(?P<sibs>\bi have twin (?:sisters|brothers)\b|\bmy (?:sisters|"
                        r"brothers|siblings) are twins\b)"), _twin),
    ("adopted", re.compile(r"(?P<self>\bi (?:am|was) adopted\b)|(?P<parent>\bwe (?:just |recently |finally )?(?:adopted|"
                           r"are adopting|are going to adopt|will adopt) (?:a |an |our |two |three )?(?:baby|child|"
                           r"son|daughter|boy|girl|little|kids|children|siblings?)\b)|\b(?:my|our) " + ADJ + r"(?:son|daughter|"
                           r"brother|sister|kids|children|child|cousin|siblings) (?:is|was|are|were) adopted\b"),
     _adopted),
    ("step", re.compile(r"\bi have (?:a |two |three )?(?:stepdad|stepmom|stepfather|stepmother|step dad|step mom|"
                        r"step father|step mother|stepparent|step parent|stepbrothers?|stepsisters?|step brothers?|"
                        r"step sisters?|step siblings|stepsiblings)\b|(?P<remarried>\bmy (?:mom|mum|dad|mother|father) "
                        r"(?:remarried|got remarried|is remarried|married again)\b)"), _step),
    ("close", re.compile(r"\bmy (?P<rel>" + ADJ + REL + r") and i (?:are|were|have always been|have been) (?:very |really "
                         r"|super |so |pretty |extremely )?close\b|\bi am (?:very |really |super |so |pretty )?close "
                         r"(?:to|with) my (?P<rel2>" + ADJ + REL + r")\b|\bmy (?P<rel3>" + ADJ + REL + r") is (?:also )?"
                         r"my best friend\b"), _close),
    ("far", re.compile(r"\bmy (?P<rel>" + ADJ + REL + r") (?:lives|live|is living|are living|moved|has moved|have "
                       r"moved) (?:(?P<abroad>abroad|overseas|far away|across the country|in another (?:state|country)"
                       r"|in a different (?:state|country))|in|to)\b"), _far),
    ("served", re.compile(r"\bmy (?P<rel>" + ADJ + REL + r") (?P<past>was|served|fought) in (?:the )?(?:army|navy|"
                          r"marines|marine corps|air force|military|coast guard|national guard|war|world war\w*|"
                          r"vietnam|korea|korean war|gulf war|iraq|afghanistan)\b|\bmy (?P<rel2>" + ADJ + REL
                          + r") (?:is|was) an? (?:army |navy |air force |military |war |marine )?(?P<vet>veteran)\b"
                          r"|\bmy (?P<rel3>" + ADJ + REL + r") (?:is|is still|has been|is serving) in the (?:army|navy|"
                          r"marines|marine corps|air force|military|coast guard|national guard)\b"), _served),
    ("teaching", re.compile(r"\bmy (?P<rel>" + ADJ + REL + r") (?:is teaching|(?P<past>taught|showed|used to teach)|is "
                            r"showing|teaches|has been teaching) me (?:how )?(?:to )?"), _teaching),
    ("time_with", re.compile(r"\b(?:spending|spend|spent|going to spend|will spend) (?:the |this |a |next |some |my |"
                             r"our )?(?:weekend|day|week|summer|holidays|holiday|christmas|thanksgiving|easter|"
                             r"afternoon|evening|time|vacation|break|spring break) (?:at|with) my (?P<rel>" + ADJ + REL
                             + r")\b|\bi am (?:staying|going to stay|sleeping over) (?:with|at) my (?P<rel2>" + ADJ
                             + REL + r")\b"), _time_with),
    ("school", re.compile(r"\b(?:my|our) (?P<rel>" + ADJ + r"(?:son|daughter|kid|child|kids|children|twins|boy|girl|little "
                          r"one)) (?:is|are|will be|just) (?:starting|started|going to start|beginning) (?P<stage>high "
                          r"school|middle school|secondary school|college|university|kindergarten|preschool|pre k|"
                          r"school|first grade|1st grade|daycare|nursery|primary school)\b"), _school),
    ("heritage", re.compile(r"\bmy (?:family|parents|mom|mum|dad|mother|father|grandparents|grandmother|grandfather|"
                            r"grandma|grandpa|ancestors|family's roots|roots|family's) (?:is|are|was|were|came|come|"
                            r"comes) (?:originally )?(?:from|[a-z]+(?:an|ian|ese|ish|ic|i|ch)\b)"), _heritage),
    ("reunion", re.compile(r"\b(?:we have|we hold|my family has|my family holds|we are having|we are going to|i am "
                           r"going to|we go to|i go to) (?:a |an |our |the |my )?(?:big |annual |yearly )?(?:family )?"
                           r"reunion\b|\bfamily reunion (?:every|each)\b"), _reunion),
    ("stay_home", re.compile(r"\bi am a (?:stay at home|stay home|full time) (?P<role>dad|mom|mum|parent|mother|father)"
                             r"\b"), _stay_home),
    ("wedding_guest", re.compile(r"\b(?:going to|attending|invited to|go to|heading to|flying to|traveling to) my (?P<rel>"
                                 + ADJ + REL + r")'s wedding\b|\bi am (?:a |the )?(?P<role>bridesmaid|maid of honor|"
                                 r"best man|groomsman|flower girl|ring bearer) (?:at|in|for) my (?P<rel2>" + ADJ + REL
                                 + r")'s wedding\b"), _wedding_guest),
    ("our_baby", re.compile(r"\b(?:we|i) (?:just |recently |finally )?(?:had|welcomed) (?:our|a|my) (?P<nth>second |"
                            r"third |fourth |fifth )?(?:new |baby |little )*(?:baby|son|daughter|child|boy|girl|one)\b"
                            r"|\bi (?:just )?gave birth\b"), _our_baby),
    ("pregnant", re.compile(r"\bmy (?P<rel>" + ADJ + r"(?:sister|sister in law|daughter|daughter in law|cousin|mom|mum|"
                            r"mother|stepmom|stepmother|aunt|niece|best friend)) (?:is|just found out she is|just "
                            r"announced she is) (?:pregnant|expecting|having a baby)\b"), _rel_pregnant),
    ("visiting", re.compile(r"\b(?:i am|we are|i will be|we will be) (?:visiting|going to visit|going to see|seeing|"
                            r"flying to see|driving to see|heading to see|flying out to see) my (?P<rel>" + ADJ + REL
                            + r")\b"), _visiting),
    # ---- everyday facts (task #148)
    ("close_family", re.compile(r"\bwe are (?:a |such a )?" + _DEG + r"(?:close|close knit|tight knit|tight)"
                                r"(?: family| bunch| group)?\b(?! to\b| by\b| with\b)|\b(?:my|our) family is (?:a )?" + _DEG
                                + r"(?:close|close knit|tight knit)\b(?! to\b| by\b)|\b(?:we|my family|our family) (?:all )?gets? along " + _DEG
                                + r"well\b|\bwe have (?:always )?been " + _DEG + r"close\b|\bi (?:come from|have|grew "
                                r"up in) (?:a |such a )?" + _DEG + r"(?:close|close knit|tight knit|loving) family\b"),
     _close_family),
    ("small_family", re.compile(r"\b(?:i come from|i have|i grew up in|we are|it is|we have) (?:a |such a )?" + _DEG
                                + r"(?:small|tiny) family\b|\b(?:my|our) family is " + _DEG + r"(?:small|tiny)\b|"
                                r"\bit (?:is|was) (?:always )?(?:just|only) (?:me and my|the (?:two|three|four) of "
                                r"us)\b"), _small_family),
    ("matters", re.compile(r"\b(?:my )?family (?:is|means) (?:really |very |so |super |incredibly |extremely |"
                           r"the most )?(?:important|everything|the world|a lot|so much)(?: to me)?\b|\bfamily (?:always )?comes "
                           r"first\b|\bi (?:really )?(?:love|adore) my family\b|\bmy family is my (?:everything|world|"
                           r"rock)\b"), _matters),
    ("miss", re.compile(r"\bi (?:really |truly |so |just |do )?miss (?:them|my (?P<rel>" + ADJ + REL + r"))\b|\b(?:i am "
                        r"|been )?missing (?:them|my (?P<rel2>" + ADJ + REL + r"))\b"), _miss),
    ("apart", re.compile(r"\bwe (?:do not|never|rarely|hardly ever|hardly|barely) (?:really )?(?:see|talk to|visit|"
                         r"speak to|call|text) each other\b|\bwe (?:do not|never|rarely|hardly ever|hardly|barely) "
                         r"(?:really )?(?:see|talk|visit|speak|get together)(?: much| often| anymore| very often| as "
                         r"much)\b|\bwe have (?:drifted|grown) apart\b|\bwe (?:all )?live " + _DEG + r"(?:far apart|"
                         r"far from each other|far away from each other|in different (?:states|countries|cities|parts "
                         r"of the country))\b"), _apart),
    ("kids", re.compile(r"\b(?:i|we) (?:have|have got) (?P<n>" + _NUMS + r"|an?|one) (?:(?:young|little|grown|adult|"
                        r"grown up|teenage|wonderful|amazing|beautiful|great|lovely) )?(?P<kid>kids|children|sons|"
                        r"daughters|boys|girls|little ones|son|daughter|kid|child)\b(?! in\b| at\b| from\b)|\bi am "
                        r"(?:a )?(?:mom|mum|dad|mother|father|parent) (?:of|to) (?P<n2>" + _NUMS + r"|one)\b"), _kids),
    ("enlisted", re.compile(r"\bmy (?P<rel>" + ADJ + REL + r") (?:just )?(?:joined|enlisted in|is joining|is enlisting "
                            r"in|signed up for|is going into|went into|is leaving for|left for) the (?:army|navy|"
                            r"marines|marine corps|air force|military|coast guard|national guard|space force)\b|\bmy "
                            r"(?P<rel2>" + ADJ + REL + r") (?:just )?(?:enlisted|left for basic training|is in basic "
                            r"training|started basic training|is at boot camp|left for boot camp)\b"), _enlisted),
    ("cook", re.compile(r"\bmy (?P<rel>" + ADJ + REL + r")(?:'s| is| was) (?:a |an |such a |the )?" + _DEG
                        + r"(?:great|amazing|wonderful|fantastic|excellent|good|incredible|awesome|talented|best) "
                        r"(?:cook|baker|chef)\b|\bmy (?P<rel2>" + ADJ + REL + r") (?:makes|cooks|bakes) the best\b"),
     _cook),
    ("job", re.compile(r"\bmy (?P<rel>" + ADJ + REL + r")(?:'s| is| was| works as| worked as| used to be| is now| just "
                       r"became| became| is training to be| is studying to be| is going to be)(?: a| an)(?: retired| "
                       r"former| school| high school| middle school| elementary school| registered| volunteer| "
                       r"professional| head| local)? (?P<job>" + _JOB_RX + r")\b(?!'s|s\b)|\bmy (?P<rel2>" + ADJ + REL
                       + r") (?:are|were) (?:both |all )?(?P<jobs>" + _JOB_RX + r")s\b"), _job),
    ("stories", re.compile(r"\bmy (?P<rel>" + ADJ + REL + r") (?:always |still )?(?:tells|told|used to tell|loves "
                           r"telling|loves to tell|has)(?: me| us)?(?: \w+){0,3} stories\b"), _stories),
    ("trait", re.compile(r"\bmy (?P<rel>" + ADJ + REL + r")(?:'s| is| was) (?:such an? |the |an? |always so |always )?"
                         + _DEG + r"(?:best|funniest|kindest|nicest|smartest|wisest|sweetest|coolest|strongest|"
                         r"bravest|amazing|awesome|wonderful|funny|kind|sweet|wise|smart|cool|strong|brave|special|"
                         r"inspiring|hilarious|generous|caring|loving|patient)\b(?! at\b| of\b| (?:cook|baker|chef|"
                         r"driver|student|player|singer|dancer)\b)|\bmy (?P<rel2>" + ADJ + REL + r")(?:'s| is| was) my "
                         r"(?:hero|role model|inspiration|rock)\b"), _trait),
    ("age", re.compile(r"\bmy (?P<rel>" + ADJ + REL + r") (?P<v>just turned|turned|is now|is) (?P<age>\d{2,3})(?: years "
                       r"old| years young)?\b(?! (?:years? )?(?:today|tomorrow|this|next|on)\b)"), _age),
    ("live_with", re.compile(r"\bmy (?P<rel>" + ADJ + REL + r") (?:lives|live|is living|are living|moved in|have moved "
                             r"in|has moved in|are moving in|is moving in|stays|stay) with (?:us|me)\b|\b(?:we|i) "
                             r"(?:still )?(?:live|am living|are living|moved back in|moved in) with my (?P<rel2>" + ADJ
                             + REL + r")\b"), _live_with),
    ("college", re.compile(r"\bmy (?P<rel>" + ADJ + REL + r") (?:is|just started|started|goes to|is in|is at|is away "
                           r"at|is off to|left for|went off to) (?:college|university|uni)\b"), _college),
    ("grew_up", re.compile(r"\bwe (?:all )?grew up together\b|\bgrew up (?:with|together with|alongside|next door to) "
                           r"(?:my |our )?(?P<rel>" + ADJ + r"(?:cousins?|siblings?|brothers?|sisters?))\b"), _grew_up),
    ("grateful", re.compile(r"\b(?:worked|work|works|working) (?:so |really |very |incredibly )?hard (?:for|to give|"
                            r"to provide for|to support|to raise) (?:us|me|our family|the family|my family|my "
                            r"(?:siblings|brothers|sisters))\b|\bi am (?:so |really |very |truly )?(?:grateful|"
                            r"thankful) (?:for|to) my\b|\bsacrificed (?:so much|a lot|everything) (?:for|to give) "
                            r"(?:us|me)\b"), _grateful),
    ("group_chat", re.compile(r"\b(?:we|my|our) (?:whole |entire |big )?(?:family )?(?:have|has|are in|all have|all "
                              r"share) (?:a |our |this |an )?(?:big )?(?:family )?(?:group chat|group text|text "
                              r"thread|whatsapp group)\b|\b(?:we|my family|our family) (?:have|has) (?:a |our )?family "
                              r"chat\b"), _group_chat),
    ("routine", re.compile(r"\b(?:we|my family|our family) (?:always |usually |still |all |often |try to )*"
                           r"(?:have(?! to\b)|has(?! to\b)|eats?|shares?|cooks?|makes?|do|does|plays?|watch|watches|go|"
                           r"goes)\b(?: [\w']+){0,6} (?:every|each|on) (?:sunday|monday|tuesday|wednesday|"
                           r"thursday|friday|saturday|weekend|week|night|summer|year|christmas|thanksgiving|holiday)s?\b"
                           r"|\b(?:we|my family|our family) (?:all )?(?:love|loves|like|likes|enjoy|enjoys) (?:to )?\w+(?: \w+){0,3} "
                           r"together\b|\bwe (?:have|do) "
                           r"(?:a |our )?(?:weekly |monthly |yearly |annual |big )?family (?:game night|movie night|"
                           r"dinner|pizza night|night)\b"), _routine),
]


class _Rel(object):
    """A match whose relative may sit in any of the pattern's rel groups."""
    __slots__ = ("_m",)

    def __init__(self, m):
        self._m = m

    def group(self, name):
        if name == "rel":
            for g in ("rel", "rel2", "rel3"):
                v = self._m.groupdict().get(g)
                if v:
                    return v
            return "family"
        return self._m.groupdict().get(name)

    def end(self):
        return self._m.end()


def reply(turn, text):
    """(kind, reply) for a family fact shared without a question, or None."""
    if _HARD.search(text):
        return None
    for kind, rx, make in KINDS:
        m = rx.search(text)
        if m:
            out = make(_Rel(m), turn, text)
            return (kind, out) if out else None
    return None
