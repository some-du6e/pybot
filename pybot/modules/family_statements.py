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
