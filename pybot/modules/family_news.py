"""Family news shared without a question: react first, add one useful point, ask a natural follow-up.

"My sister just had a baby girl!", "My grandmother passed away last week.", "My parents are visiting
this weekend.", "I have a lot of cousins." The relative is echoed from the user's own words ("your
sister") with matching pronouns. Messages that ask something, or that sound worried or stuck, are
left to the knowledge entries and the fallback, except loss and illness, where worry is expected.
"""

import re

from ..core.types import Candidate
from . import family_statements

_REL = (r"(?:mom|mum|mother|mommy|dad|father|daddy|parents|sister|sisters|brother|brothers|sibling|siblings|"
        r"grandma|grandmother|nana|granny|grandpa|grandfather|grandparents|aunt|auntie|uncle|cousin|cousins|"
        r"niece|nephew|son|daughter|kids|children|husband|wife|partner|in laws|mother in law|father in law|"
        r"sister in law|brother in law|stepmom|stepdad|stepmother|stepfather|family|twin|twins|baby|"
        r"best friend|godmother|godfather|godson|goddaughter|grandson|granddaughter|grandkids|grandchildren)")
_ADJ = r"(?:(?:older|younger|little|big|baby|twin|great|late|eldest|oldest|youngest|middle|new|step|dear) )?"
_WHO = re.compile(r"\b(?:my|our) (" + _ADJ + _REL + r"(?:'s " + _ADJ + _REL + r")?)\b")

_FEMALE = {"mom", "mum", "mother", "mommy", "sister", "grandma", "grandmother", "nana", "granny", "aunt", "auntie",
           "niece", "daughter", "wife", "mother in law", "sister in law", "stepmom", "stepmother", "godmother",
           "goddaughter", "granddaughter"}
_MALE = {"dad", "father", "daddy", "brother", "grandpa", "grandfather", "uncle", "nephew", "son", "husband",
         "father in law", "brother in law", "stepdad", "stepfather", "godfather", "godson", "grandson"}

_WORRY = re.compile(r"\b(?:stress\w*|worr\w+|nervous|anxious|scared|afraid|trouble|problem\w*|hate|annoy\w*|upset|"
                    r"struggl\w+|hard time|difficult|overwhelm\w*|not sure|do not know|do not want|unsure|help|"
                    r"advice|tips|ideas|suggestions?|recommend\w*|wondering|confused|frustrat\w+|angry|mad|fight\w*|"
                    r"argu\w+|jealous|sad|lonely|tired|exhausted|dread\w*|not looking forward|awkward|tense|ugh)\b")
_SAD_OK = ("loss", "illness")
# A stated need is the real ask, even after sad news ("...and I need to write a eulogy").
_NEED = re.compile(r"\b(?:need|needs|want to|wants to|would like|looking for|trying to|planning|plan to|how|what|"
                   r"which|where|should|could you|can you|any)\b")
_PET = re.compile(r"\b(?:dog|dogs|puppy|pup|cat|cats|kitten|kitty|pet|pets|hamster|goldfish|fish|bird|parrot|rabbit|"
                  r"bunny|horse|guinea pig|turtle|lizard|snake)\b")

# (kind, pattern), checked in order; the first match wins.
_KINDS = [
    ("loss", re.compile(r"\b(?:passed away|passed on|died|death of my|funeral)\b|\blost my " + _ADJ + _REL + r"\b")),
    ("illness", re.compile(r"\b(?:in (?:the )?hospital|is sick|is very sick|is ill|has cancer|has been diagnosed|"
                           r"was diagnosed|diagnosed with|had surgery|is having surgery|having surgery|had a stroke|"
                           r"had a heart attack|is in hospice)\b")),
    ("grandparent", re.compile(r"\b(?:became|become|becoming|going to be|gonna be|about to be|will be|am now) an? "
                               r"(?:grandparent|grandma|grandpa|grandmother|grandfather|granny|nana)\b|"
                               r"\b(?:first|new) (?:grandchild|grandbaby|grandson|granddaughter)\b")),
    ("aunt", re.compile(r"\b(?:became|become|becoming|going to be|gonna be|about to be|will be|am now|am) an? "
                        r"(?:new )?(?:aunt|auntie|uncle|godmother|godfather)\b")),
    ("big_sibling", re.compile(r"\b(?:became|become|becoming|going to be|gonna be|about to be|will be|am now) an? "
                               r"(?:big|older) (?:sister|brother|sibling)\b|"
                               r"\bi (?:have|got) an? new (?:baby )?(?:sister|brother|sibling)\b")),
    ("pregnant", re.compile(r"\b(?:we are|i am|we're|i'm|she is|wife is|partner is|we just found out|"
                            r"i just found out|found out) (?:pregnant|expecting|having a baby)\b|"
                            r"\b(?:found out|just found out) (?:we are|i am|that we are|that i am) "
                            r"(?:pregnant|expecting)\b")),
    ("birth", re.compile(r"\b(?:had (?:a|her|his|their) (?:baby|son|daughter|little)|gave birth|welcomed (?:a|their|"
                         r"her|his) (?:baby|son|daughter)|baby (?:girl|boy) (?:was born|arrived)|was born|"
                         r"new baby (?:girl|boy|niece|nephew|cousin|grandson|granddaughter))\b")),
    ("engaged", re.compile(r"\b(?:got engaged|is engaged|are engaged|just engaged|popped the question)\b")),
    ("wedding", re.compile(r"\b(?:getting married|got married|is marrying|are marrying|tied the knot|eloped|"
                           r"wedding is)\b")),
    ("graduation", re.compile(r"\b(?:graduated|graduating|graduates|got into|got accepted|was accepted)\b")),
    ("retirement", re.compile(r"\b(?:retired|retiring|retires)\b")),
    ("milestone", re.compile(r"\b(?:first steps|first step|first word|first words|first tooth|lost (?:his|her|a) "
                             r"(?:first )?tooth|learned to (?:walk|ride|swim|read)|started (?:school|kindergarten|"
                             r"preschool|walking|talking|crawling))\b")),
    ("birthday", re.compile(r"\bbirthday (?:is )?(?:today|tomorrow|this week|this weekend|coming up)\b|"
                            r"\bit is my \w+(?:'s)? birthday\b|"
                            r"\b(?:turns?|turning|is turning) \d+ (?:today|tomorrow|this week|this weekend)\b")),
    ("visit", re.compile(r"\b(?:visiting|coming to visit|coming to stay|coming over|in town|staying with us|"
                         r"staying with me|coming home)\b|\bcoming (?:over )?for (?:thanksgiving|christmas|easter|"
                         r"the holidays|dinner|the weekend|a visit|a week)\b")),
    ("moving", re.compile(r"\b(?:moving to|are moving(?! in with)|is moving(?! in with)|moving away|moved to|"
                         r"moved away|relocating)\b")),
    ("big_family", re.compile(r"\b(?:big family|large family|huge family|big extended family|(?:lots|a lot|tons|a ton|loads) of "
                              r"(?:cousins|aunts|uncles|siblings|relatives|brothers|sisters|nieces|nephews)|"
                              r"(?:many|so many) (?:cousins|aunts|uncles|siblings|relatives)|"
                              r"\d+ (?:siblings|cousins|brothers|sisters|aunts|uncles)|"
                              r"(?:two|three|four|five|six|seven|eight|nine|ten) (?:older |younger |little |big )?"
                              r"(?:siblings|brothers|sisters|cousins)|"
                              r"(?:youngest|oldest|eldest|middle) (?:of|child|kid|sibling|one)|only child|"
                              r"(?:my|our) family is (?:really |very |pretty |quite |so |super )?(?:big|large|huge))\b")),
]
# The user is one of the couple ("my wife and I just got married", "we got engaged").
_US = re.compile(r"\b(?:and i|we|i) (?:just |finally |recently )?(?:got|are|am|were|have|is) ?(?:getting )?"
                 r"(?:married|engaged|eloped)\b|\bwe (?:just )?eloped\b")
# Visiting someone else is not company arriving ("the kids are visiting their grandparents").
_AWAY = re.compile(r"\bvisiting (?:my|our|their|his|her|the|a) ")
# "Guess what? My sister got engaged!" is news, not a question.
_OPENER = re.compile(r"^(?:guess what|you know what|big news|great news|good news|sad news|some news|exciting news)"
                     r" ?[?!.,]? ?")
# "My grandma is teaching me how to knit" shares news; its "how" is no question.
_TAUGHT_HOW = re.compile(r"\b(?:teaching|taught|teaches|showing|showed|shows) me how to\b")
_PET_FAMILY = re.compile(r"\b(?:is|are) (?:also |really |definitely )?(?:part of|a member of|members of|one of) (?:the|our|"
                         r"my) family\b|\b(?:is|are) (?:like )?family (?:too|to us|to me)\b")
_THINKING = re.compile(r"\b(?:thinking about|been thinking about|thinking of|miss|missing) (?:my|our) family\b")


def _who(text, default):
    """The relative as the user named them, turned around ("my little brother" -> "your little brother")."""
    m = _WHO.search(text)
    if not m:
        return default, "they", "them", "their"
    phrase = m.group(1)
    head = phrase.split("'s ")[-1]
    for adj in ("older ", "younger ", "little ", "big ", "baby ", "twin ", "great ", "late ", "eldest ", "oldest ",
                "youngest ", "middle ", "new ", "step ", "dear "):
        if head.startswith(adj):
            head = head[len(adj):]
    if head in _FEMALE:
        return "your " + phrase, "she", "her", "her"
    if head in _MALE:
        return "your " + phrase, "he", "him", "his"
    return "your " + phrase, "they", "them", "their"


def _cap(s):
    return s[:1].upper() + s[1:]


def _reply(kind, text):
    who, subj, obj, pos = _who(text, "them")
    are = "are" if subj == "they" else "is"
    if kind == "loss":
        if who == "them":
            return ("I'm so sorry for your loss. Losing someone you love is really hard, and there's no right way to "
                    "feel right now. Would you like to tell me a little about them?")
        return ("I'm so sorry about %s. Losing someone you love is really hard, and there's no right way to feel "
                "right now. Would you like to tell me a little about %s?" % (who, obj))
    if kind == "illness":
        about = "that" if who == "them" else who
        gets = "they get" if subj == "they" else subj + " gets"
        return ("I'm sorry to hear about %s; it's a worrying time for the whole family. I hope %s good care and a "
                "smooth recovery. How are you holding up?" % (about, gets))
    if kind == "grandparent":
        return ("Congratulations on becoming a grandparent! Many people say it's one of life's great joys: all the "
                "cuddles and fun, with fewer 3 a.m. feeds. Is it a grandson or a granddaughter?")
    if kind == "aunt":
        return ("Congratulations, that's exciting news! Being an aunt or uncle is a special role: you get the fun "
                "outings and cuddles, and you become one more trusted grown-up in their life. Do you know yet if it's "
                "a boy or a girl?")
    if kind == "big_sibling":
        return ("Congratulations on becoming a big sibling! Babies love watching their older brothers and sisters, "
                "and you can help a lot by singing, reading or fetching diapers. What's the baby's name?")
    if kind == "pregnant":
        return ("Congratulations, that's wonderful news! If you haven't yet, now's a good time to book a first "
                "prenatal appointment and start a prenatal vitamin with folic acid. How are you feeling?")
    if kind == "birth":
        if who == "them" or "baby" in who:
            return ("Congratulations, what wonderful news! The first weeks with a newborn are a sweet blur, and a "
                    "home-cooked meal or help with errands is often the most welcome gift. What's the baby's name?")
        return ("Congratulations to %s, and welcome to the new baby! The first weeks with a newborn are a sweet blur, "
                "so a home-cooked meal or help with errands is often the most welcome gift. What's the baby's name?"
                % who)
    if kind in ("engaged", "wedding") and _US.search(text):
        return ("Congratulations to you both, that's wonderful news! Enjoy this happy stretch, and take a moment "
                "to soak it in before the planning or thank-you notes begin. How did it all happen?")
    if kind == "engaged":
        target = "them" if who == "them" else who
        return ("Congratulations to %s, that's such happy news! An engagement dinner or a card with a framed photo "
                "of the couple is a lovely way to celebrate. Do they have a wedding date in mind?" % target)
    if kind == "wedding":
        target = "them" if who == "them" else who
        return ("Congratulations to %s! A wedding in the family is such a happy time, and offering to help with one "
                "small job, like the playlist or the welcome table, means a lot. Do you have a role in the wedding?"
                % target)
    if kind == "graduation":
        target = "them" if who == "them" else who
        return ("Congratulations to %s, that's a huge achievement! A celebration dinner and a card saying exactly "
                "what you're proud of make it extra special. What's next for %s?" % (target, obj))
    if kind == "retirement":
        target = "them" if who == "them" else who
        return ("Congratulations to %s! Retirement is a big milestone after years of work, and a family dinner or a "
                "small party with a memory book from friends and coworkers is a lovely way to mark it. What %s %s "
                "looking forward to most?" % (target, are, subj))
    if kind == "milestone":
        return ("What a special milestone! Snap a photo or jot down the date in their baby book; these moments go by "
                "so fast. How old %s %s now?" % (are, subj if who != "them" else "they"))
    if kind == "birthday":
        target = "them" if who == "them" else who
        return ("Happy birthday to %s! A favorite meal, a heartfelt card and a little time together make the day "
                "special. Are you doing anything to celebrate?" % target)
    if kind == "visit":
        return ("That sounds lovely! Having family around is a great excuse for a favorite meal together and an easy "
                "outing, with some downtime too. Do you have anything planned while they're here?")
    if kind == "moving":
        return ("That's a big change! Moving can be exciting and stressful at the same time, and keeping a few "
                "familiar routines helps everyone settle in faster. Where are you moving to?")
    if kind == "big_family":
        if re.search(r"\b(?:youngest|baby of)\b", text):
            return ("Being the youngest has its perks: lots of people looking out for you, and older siblings who "
                    "already broke in your parents. Are you close with your brothers and sisters?")
        if re.search(r"\b(?:oldest|eldest)\b", text):
            return ("Being the oldest often means being the trailblazer and the one the younger ones look up to, which "
                    "can be a lot of responsibility. Are you close with your younger siblings?")
        if re.search(r"\bmiddle\b", text):
            return ("Middle children are often the peacemakers and the most independent of the bunch, since they "
                    "learn to find their own way. Are you close with your siblings?")
        if re.search(r"\bonly child\b", text):
            return ("Being an only child has its upsides, like plenty of one-on-one time with your parents, and close "
                    "friends and cousins often feel like siblings. Did you enjoy growing up that way?")
        aunts, uncles = re.search(r"\baunts\b", text), re.search(r"\buncles\b", text)
        if aunts or uncles:
            named = "aunts and uncles" if aunts and uncles else "aunts" if aunts else "uncles"
            return ("How lovely to have so many %s! They can be a wonderful source of support, fun and family "
                    "stories, and a big extended family usually means lively holidays. Is there one you're especially "
                    "close to?" % named)
        if re.search(r"\b(?:nieces|nephews)\b", text):
            return ("How fun to have so many nieces and nephews! You get all the fun of kids with fewer of the rules, "
                    "and the time you spend with them is something they'll remember. Do you see them often?")
        if re.search(r"\bcousins\b", text):
            return ("How fun to have so many cousins! They often turn into lifelong friends, and big families make "
                    "for lively get-togethers. Do you all see each other often?")
        return ("A big family is never boring: lively holidays, plenty of people in your corner and always someone "
                "to talk to. Are you close with your siblings and relatives?")
    return ""


class FamilyNews(object):
    name = "family_news"
    keywords = frozenset("""
        mom mum mother dad father parents sister sisters brother brothers sibling siblings grandma grandmother
        nana granny grandpa grandfather grandparents grandparent aunt auntie uncle cousin cousins niece nephew son
        daughter kids children husband wife partner family baby pregnant expecting engaged married wedding
        passed died funeral hospital graduated graduating retired retiring retires birthday visiting moving
        aunts uncles relatives youngest oldest eldest middle grandchild grandbaby grandson granddaughter steps
        tooth eloped laws coming stay staying visit child only twin twins adopted adopting adopt stepdad stepmom
        stepfather stepmother stepbrother stepsister stepbrothers stepsisters stepsiblings stepparent anniversary
        reunion gave welcomed nieces nephews grandkids grandchildren sons daughters kid mama papa
        mom's mum's mother's dad's father's sister's brother's grandma's grandpa's grandmother's grandfather's
        aunt's uncle's cousin's son's daughter's husband's wife's partner's family's niece's nephew's""".split())
    priority = 2

    def propose(self, turn, ctx):
        text = _OPENER.sub("", turn.text)
        if text == turn.text and (turn.qtype != "statement" or turn.question):
            return []
        if "?" in text:
            return []
        if _NEED.search(_TAUGHT_HOW.sub(" ", text)):
            return []
        if _PET.search(text) and (_PET_FAMILY.search(text) or not _WHO.search(text)):
            if _PET_FAMILY.search(text) and not _WORRY.search(text):
                pet = _PET.search(text).group(0)
                ask = ("What are their names?" if pet.endswith("s") and pet not in ("fish", "guinea pig")
                       else "What's your %s's name?" % pet)
                return [Candidate("Pets really are family! They're there for every high and low, and they love you no "
                                  "matter what. %s" % ask, 0.8, self.name, "family_news.pet_family")]
            return []
        for kind, rx in _KINDS:
            if rx.search(text):
                if kind == "visit" and _AWAY.search(text):
                    break  # the user is the visitor: family_statements answers "I'm visiting my cousins"
                if kind not in _SAD_OK and _WORRY.search(text):
                    return []
                reply = _reply(kind, text)
                if not reply:
                    return []
                score = 0.78 if kind == "big_family" else 0.85
                return [Candidate(reply, score, self.name, "family_news." + kind)]
        # Facts rather than news ("I have a twin sister.", "My grandma is teaching me to knit.").
        found = None if _WORRY.search(text) else family_statements.reply(turn, text)
        if found:
            return [Candidate(found[1], 0.8, self.name, "family_news." + found[0])]
        if _THINKING.search(text) and not _WORRY.search(text) and len(turn.words) <= 12:
            return [Candidate("Family is a big thing to have on your mind. Is something going on with them at the "
                              "moment, or are you just missing them?", 0.5, self.name, "family_news.thinking")]
        return []


MODULE = FamilyNews()
