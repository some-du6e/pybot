"""The user's own facts: learn them from every message, greet an introduction by name, and answer
"what's my name?", "where do I live?", "how old is my daughter?", "what's my dog called?" or "what
do you know about me?" from what they said earlier in the conversation.

    "Hi, I'm Sam!"                      -> "Nice to meet you, Sam! What can I help you with today?"
    "I'm Sam and I need a recipe"       -> name remembered; the recipe modules answer
    later: "Do you remember my name?"   -> "Of course, you're Sam."
    "What's my name?" (never told)      -> "You haven't told me your name yet. What should I call you?"

Extraction lives in pybot/memory/user_facts.py (memory["user"]); other modules can read the same
facts with user_facts.facts(ctx.memory) to tailor an answer to the user's place, kids or pets.
"""

import copy
import re

from ..compose.text import pick
from ..core import arbiter, router
from ..core.types import Candidate, Context
from ..memory import user_facts
from ..understanding.normalize import make_turn, normalize

# Sentences that may sit around an introduction without asking anything else.
_SOCIAL = re.compile(r"^(?:(?:hi|hello|hey|hiya|howdy|greetings|good (?:morning|afternoon|evening)|there|again|"
                     r"nice|pleased|glad|good|great|to|meet|meeting|you|chat|talk|talking|with|how|are|is|it|going|"
                     r"doing|today|what is up|whats up|sup|ok|okay|so|well|and|thanks|thank|by the way|btw) ?)*\??$")
_HOW_ARE_YOU = re.compile(r"\bhow (?:are you|are you doing|is it going|have you been)\b|\bwhat is up\b|\bhow are things\b")

_LEAD = r"^(?:(?:so|and|hey|ok|okay|um|wait|oh|well|quick question|also|but|now|then|by the way|btw) )*"
_ASK_NAME = re.compile(_LEAD + r"(?:(?:what is|what was|tell me|say|do you (?:still )?(?:remember|know|recall)|can you "
                       r"(?:remember|tell me|recall)|did you (?:get|catch|remember)|you (?:remember|know)) (?:what )?my name"
                       r"(?: (?:is|was))?(?: again| then| now)?|what (?:did i (?:say|tell you) )?my name (?:is|was)|"
                       r"who am i|what (?:do|should|will) you call me|what am i called|what name did i (?:give|tell)"
                       r"(?: you)?)(?: again| then)?(?: ?\?)?$")
_ASK_PLACE = re.compile(_LEAD + r"(?:(?:do you (?:remember|know|recall)|can you (?:remember|tell me)) )?(?:where|what "
                        r"(?:city|town|country|state)) (?:do|did) i (?:say i )?(?:live|am living|said i (?:live|lived))"
                        r"(?: in)?(?: again)?(?: ?\?)?$")
_ASK_ORIGIN = re.compile(_LEAD + r"(?:(?:do you (?:remember|know|recall)|can you (?:remember|tell me)) )?(?:where|what "
                         r"(?:city|town|country|state)) (?:am i|i am|did i say i (?:am|was)|was i) from(?: again)?(?: ?\?)?$")
_ASK_KID_AGE = re.compile(_LEAD + r"(?:(?:do you (?:remember|know|recall)|can you (?:remember|tell me)) )?how old "
                          r"(?:is|are) my (?P<rel>son|daughter|kid|kids|child|children|boy|girl|baby|boys|girls|twins)"
                          r"(?: again)?(?: ?\?)?$")
_ASK_PET = re.compile(_LEAD + r"(?:(?:do you (?:remember|know|recall)|can you (?:remember|tell me)) )?(?:what is|what "
                      r"was) my (?P<kind>[a-z ]+?)(?:'s| s) name(?: again)?(?: ?\?)?$|" + _LEAD +
                      r"what (?:is|was) my (?P<kind2>[a-z ]+?) (?:called|named)(?: again)?(?: ?\?)?$|" + _LEAD +
                      r"what (?:kind of |sort of |type of )?(?:pet|pets|animal|animals) do (?:i|we) have(?: again)?(?: ?\?)?$")
_ASK_JOB = re.compile(_LEAD + r"(?:what do i do for (?:a living|work)|what is my job|what (?:job|work) do i do|"
                      r"what did i say i do(?: for (?:a living|work))?)(?: again)?(?: ?\?)?$")
_ASK_ABOUT_ME = re.compile(_LEAD + r"(?:what do you (?:know|remember) about me|what have i told you(?: about "
                           r"(?:me|myself))?|tell me what you (?:know|remember) about me|what do you know of me)"
                           r"(?: so far)?(?: ?\?)?$")


# A follow-up that only tells us about the user, usually answering the question the last reply
# asked: "I'm interested in history and culture.", "I really like working with people.", "I live in
# a small apartment, so a fish might be a good choice.", "I live in Denver, Colorado."
_FACT = re.compile(r"^(?:(?:yes|yeah|well|oh|ok|okay|actually|honestly|mostly|mainly|usually|definitely|"
                   r"probably|i think|i guess|i would say|um|hmm|so)(?: |$))*(?:i|we|my|our)\b")
# Reactions and wrap-ups are not facts: "I like that idea", "I'll try that", "I see. So...".
_REACTION = re.compile(r"^(?:(?:yes|yeah|well|oh|ok|okay|actually|so) )*(?:(?:i|we) (?:like|love|liked|loved) "
                       r"(?:that|this|it|those|these|the sound|the idea|your|them|how)\b|(?:i|we) (?:will|shall|might|"
                       r"may|can|could|should|would|guess i will|think i will|think i will try)\b|i see\b|i understand\b|"
                       r"i get it\b|i know\b|i agree\b|i appreciate\b|i did not know\b|i never knew\b|i had no idea\b|"
                       r"(?:i|we) have (?:tried|done|heard|seen|read)\b|i am (?:glad|happy|excited|sure|not sure|"
                       r"going to|definitely going|so glad|relieved)\b)")
# A request that wants something near the user: their place answers it.
_LOCAL = re.compile(r"\b(?:near me|nearby|near here|around here|in my area|my area|close to me|close by|local|"
                    r"locally|in my city|in my town|where i live|around me|in town)\b")
_LOCAL_KINDS = (
    (re.compile(r"\b(?:park|parks|trail|trails|hike|hikes|hiking|walks|dog park|beach|beaches|outdoors|nature)\b"),
     "{Place}'s parks and recreation website lists its parks, off-leash areas and trail maps, and AllTrails shows "
     "trails around {place} with recent reviews and photos. A local Facebook or Reddit group for {place} is great "
     "for insider favorites too."),
    (re.compile(r"\b(?:class|classes|workshop|workshops|seminar|seminars|course|courses|lesson|lessons|meetup|"
                r"meetups|club|clubs|group|groups|camp|camps|bootcamp|training)\b"),
     "Meetup and Eventbrite list upcoming events in {place}, and {place}'s public library, community colleges and "
     "coworking spaces often run free or low-cost sessions. Searching the topic plus \"{place}\" on Google usually "
     "turns up the main local organizers."),
    (re.compile(r"\b(?:restaurant|restaurants|cafe|cafes|coffee|(?<!dog )(?<!cat )(?<!pet )(?<!baby )food|eat|bar|bars|"
                r"bakery|pizza|brunch|dinner|lunch)\b"),
     "Google Maps and Yelp, sorted by rating, are the quickest way to find good spots in {place}, and local food "
     "blogs or the {place} subreddit give honest picks from people who live there."),
    (re.compile(r"\b(?:event|events|things to do|concert|concerts|festival|festivals|activities|activity|shows)\b"),
     "Eventbrite, the city's tourism website and local news listings show what's on in {place} this week, and "
     "many museums and parks there run free days or family events."),
    (re.compile(r"\b(?:doctor|doctors|dentist|dentists|vet|vets|clinic|therapist|plumber|mechanic|groomer|"
                r"daycare|school|schools|gym|gyms|salon|barber|store|stores|shop|shops|buy|shopping|groceries|"
                r"supermarket|supplies|pharmacy)\b"),
     "Search Google Maps for options in {place} and read the most recent reviews, and ask neighbors on Nextdoor or "
     "a local {place} Facebook group who they trust. Calling two or three to compare prices and availability "
     "helps you choose."),
)
# Words of a local request that say where, not what: a plain reply that shares none of the
# others with the request does not cover it.
_WHERE_WORDS = frozenset("near nearby local locally area around here there close town city some good best great "
                         "what where which places place things find looking know any with that this your have "
                         "about recommend suggest nice also there are is for the and can could".split())
# The plain ask of a conversation's area, for re-asking it with the facts the user just gave.
_AREA_ASKS = (
    (re.compile(r"\b(?:career|careers|job|jobs|profession|line of work|for a living|work for me|occupation)\b"),
     "What jobs would suit me?"),
    (re.compile(r"\b(?:pet|pets)\b"), "Which pet should I get?"),
    (re.compile(r"\binstruments?\b"), "Which instrument should I learn?"),
    (re.compile(r"\b(?:hobby|hobbies)\b"), "What hobby should I try?"),
    (re.compile(r"\b(?:trip|travel|traveling|travelling|vacation|holiday|destination|destinations)\b"),
     "Where should I go?"),
    (re.compile(r"\b(?:book|books|novel|novels)\b"), "What books should I read?"),
    (re.compile(r"\b(?:movie|movies|film|films|tv show|tv shows|series)\b"), "What should I watch?"),
    (re.compile(r"\b(?:gift|gifts|present|presents)\b"), "What gift should I get?"),
)
# An earlier ask that chooses between options ("not sure what career to choose", "which pet should
# I get?", "any ideas?"): only then does a canned area ask fit the facts the user adds.
_CHOOSING = re.compile(
    r"\b(?:not sure (?:what|which|where|how|if|whether)|do not know (?:what|which|where)|can not decide|"
    r"undecided|torn between|which (?:\w+ ){0,3}(?:should|would|could|do you|is|are|to)|what (?:\w+ ){0,3}"
    r"(?:should|could|would) (?:i|we) (?:get|choose|pick|do|learn|try|read|watch|play|study|go|buy|visit|"
    r"start)|help me (?:choose|pick|decide|find|figure out|come up)|recommend\w*|suggest\w*|ideas?|options?|"
    r"what (?:kind|type|sort) of)\b")
# A message that asks for something itself keeps its own reply: "I'd like to work from home more",
# "I'm not sure what to eat before a game", "I need something cheap".
_OWN_ASK = re.compile(
    r"\b(?:i|we) (?:really |also |just |still |actually |would really )?(?:want|wanted|need|needed|would like|"
    r"would love|would prefer|am looking|are looking|am trying|are trying|am hoping|are hoping|hope to|plan to|"
    r"am planning|are planning|wonder|am wondering|was wondering|am curious|wish|am not sure|are not sure|"
    r"do not know|can not decide)\b")
# A fact about someone else is not the user's: "My sister lives in Paris", "Our son is 5".
_THIRD = re.compile(
    r"^(?:(?:yes|yeah|well|oh|ok|okay|actually|so|and|but) )*(?:my|our) (?:\w+ )?(?:friend|friends|sister|"
    r"sisters|brother|brothers|mom|mum|mother|dad|father|parents|husband|wife|partner|boyfriend|girlfriend|"
    r"fiance|fiancee|spouse|son|sons|daughter|daughters|kid|kids|child|children|baby|toddler|teen|teenager|"
    r"boss|manager|coworker|coworkers|colleague|colleagues|neighbor|neighbors|family|grandma|grandmother|"
    r"grandpa|grandfather|grandparents|aunt|uncle|cousin|cousins|roommate|roommates|niece|nephew|grandson|"
    r"granddaughter|teacher|students|team|dog|dogs|cat|cats|puppy|kitten|pet|pets)\b")
# Foods a stated diet or allergy rules out, so a re-asked answer that names them is dropped.
_MEAT = ("meat chicken beef pork bacon ham sausage sausages steak steaks turkey lamb veal duck venison salami "
         "pepperoni prosciutto chorizo meatball meatballs meatloaf burger burgers hotdog hotdogs ribs brisket")
_SEAFOOD = "fish salmon tuna cod tilapia trout halibut sardines anchovies shrimp prawns crab lobster scallops " \
           "mussels clams oysters shellfish seafood sushi"
_DAIRY = "milk cheese butter cream yogurt yoghurt dairy whey ghee parmesan mozzarella feta cheddar"
_GLUTEN = "wheat bread pasta flour barley rye couscous seitan noodles crackers bagel bagels croissant pizza beer"
_RULED_OUT = {
    "vegetarian": _MEAT + " " + _SEAFOOD + " gelatin",
    "vegan": _MEAT + " " + _SEAFOOD + " " + _DAIRY + " gelatin egg eggs honey mayonnaise mayo omelet omelette",
    "pescatarian": _MEAT,
    "gluten free": _GLUTEN, "celiac": _GLUTEN,
    "dairy free": _DAIRY, "lactose intolerant": _DAIRY,
    "keto": "bread pasta rice potato potatoes sugar oatmeal oats noodles tortillas cereal",
    "kosher": "pork bacon ham shrimp prawns crab lobster shellfish",
    "halal": "pork bacon ham wine beer",
}
_ALLERGENS = {
    "nut": "nut nuts almond almonds walnut walnuts cashew cashews pecan pecans hazelnut hazelnuts pistachio "
           "pistachios peanut peanuts macadamia",
    "peanut": "peanut peanuts", "shellfish": "shrimp prawns crab lobster scallops mussels clams oysters shellfish",
    "egg": "egg eggs omelet omelette mayonnaise mayo", "dairy": _DAIRY, "milk": _DAIRY, "lactose": _DAIRY,
    "gluten": _GLUTEN, "wheat": _GLUTEN, "soy": "soy tofu edamame tempeh miso", "fish": _SEAFOOD,
    "seafood": _SEAFOOD, "sesame": "sesame tahini",
}
# "gluten-free pasta", "almond milk" or "veggie burgers" are fine for the diet they name.
_FREE_FORM = re.compile(r"\b(?:gluten free|dairy free|vegan|vegetarian|plant based|veggie|meatless|almond|oat|"
                        r"soy|coconut|rice|cashew|egg free|nut free|meat free|sugar free|low carb|keto|tofu) "
                        r"[a-z]+(?: [a-z]+)?")
_FALLBACKS = ("fallback", "core.fallback")
_SKIP = ("conversation", "conv_closing")


def _signature(text):
    """The first words of a reply, to tell when a reply would repeat an earlier one."""
    return " ".join(normalize(text).split()[:8])


def _has_word(words, text):
    return any(re.search(r"\b" + re.escape(w) + r"\b", text) for w in words)


def _rules_out(f, text):
    """Whether `text` names a food the user's stated diet or allergy rules out."""
    text = normalize(text)
    diet = _RULED_OUT.get(f.get("diet") or "")
    if diet:
        if _has_word(diet.split(), _FREE_FORM.sub(" ", text)):
            return True
    for word in (f.get("allergy") or "").split():
        base = word[:-1] if word.endswith("s") and len(word) > 3 else word
        foods = _ALLERGENS.get(base, base + " " + base + "s").split()
        if base not in ("to", "and", "the", "of") and _has_word(foods, text):
            return True
    return False


def _kid_word(rel, n):
    if rel == "kid":
        return "kids" if n > 1 else "child"
    return rel


def _about(f):
    """What we know about the user, as one short sentence, or ""."""
    parts = []
    if f.get("name"):
        parts.append("your name is " + f["name"])
    if f.get("place"):
        parts.append("you live in " + f["place"])
    elif f.get("origin"):
        parts.append("you're from " + f["origin"])
    if f.get("job"):
        parts.append("you work as " + ("an " if f["job"][0] in "aeiou" else "a ") + f["job"])
    kids = f.get("kids") or []
    if kids:
        ages = " and ".join(str(a) for _, a in kids)
        parts.append("your " + ("kids are " if len(kids) > 1 else _kid_word(kids[0][0], 1) + " is ") + ages)
    for kind, name in (f.get("pets") or [])[:2]:
        parts.append("you have a " + kind + (" named " + name if name else ""))
    if f.get("diet"):
        parts.append("you're " + f["diet"])
    if f.get("allergy"):
        parts.append("you're allergic to " + f["allergy"])
    if not parts:
        return ""
    if len(parts) == 1:
        return parts[0]
    return ", ".join(parts[:-1]) + " and " + parts[-1]


class UserFacts(object):
    name = "user_facts"
    keywords = frozenset(("i", "my", "me", "we", "our", "name", "names", "here", "this", "called"))
    priority = 4

    def propose(self, turn, ctx):
        found = user_facts.learn(ctx.memory, turn)
        f = user_facts.facts(ctx.memory)
        text = turn.text.rstrip(" ?")
        ask = turn.text
        if _ASK_NAME.match(ask):
            name = f.get("name")
            if name:
                return [Candidate(pick(ctx.rng, ("Your name is %s." % name, "You're %s! You told me earlier." % name)),
                                  0.96, self.name, "user_facts.name")]
            if text == "who am i":
                return []  # no name given: "who am I?" is likely the bigger question
            return [Candidate("You haven't told me your name yet. What should I call you?", 0.9, self.name,
                              "user_facts.name_unknown")]
        if _ASK_PLACE.match(ask) or _ASK_ORIGIN.match(ask):
            origin = _ASK_ORIGIN.match(ask)
            place = (f.get("origin") or f.get("place")) if origin else (f.get("place") or f.get("origin"))
            if place:
                verb = "You're from %s." if (origin and f.get("origin")) or not f.get("place") else "You live in %s."
                return [Candidate(verb % place, 0.96, self.name, "user_facts.place")]
            return [Candidate("You haven't told me where you're %s yet. Where is it?" % ("from" if origin else "based"),
                              0.85, self.name, "user_facts.place_unknown")]
        m = _ASK_KID_AGE.match(ask)
        if m:
            kids = f.get("kids") or []
            rel = m.group("rel")
            fit = [k for k in kids if k[0] == rel or rel in ("kids", "children", "kid", "child")
                   or k[0] == "kid"] or kids
            if fit:
                if len(fit) == 1:
                    return [Candidate("You said your %s is %d." % (_kid_word(fit[0][0], 1), fit[0][1]), 0.95,
                                      self.name, "user_facts.kids")]
                ages = ", ".join(str(a) for _, a in fit[:-1]) + " and " + str(fit[-1][1])
                return [Candidate("You said your kids are %s." % ages, 0.95, self.name, "user_facts.kids")]
            return [Candidate("You haven't told me yet. How old is your %s?" % rel.rstrip("s") if not rel.endswith("ren")
                              else "You haven't told me yet. How old are your children?", 0.85, self.name,
                              "user_facts.kids_unknown")]
        m = _ASK_PET.match(ask)
        kind = m and (m.group("kind") or m.group("kind2")) or ""
        if m and (not kind or user_facts.is_pet(kind)):  # "What is my zodiac sign called?" is not about a pet
            pets = f.get("pets") or []
            named = [p for p in pets if p[1] and (not kind or kind in p[0] or p[0] in kind)] or [p for p in pets if p[1]]
            if named and (m.group("kind") or m.group("kind2")):
                return [Candidate("Your %s is called %s." % (named[0][0], named[0][1]), 0.95, self.name,
                                  "user_facts.pets")]
            if pets and not (m.group("kind") or m.group("kind2")):
                kinds = [p[0] + (" named " + p[1] if p[1] else "") for p in pets[:3]]
                return [Candidate("You told me you have a %s." % " and a ".join(kinds), 0.95, self.name,
                                  "user_facts.pets")]
            if pets or kind:
                return [Candidate("You haven't told me its name yet. What's it called?", 0.85, self.name,
                                  "user_facts.pets_unknown")]
        if _ASK_JOB.match(ask) and f.get("job"):
            job = f["job"]
            return [Candidate("You said you're %s %s." % ("an" if job[0] in "aeiou" else "a", job), 0.95, self.name,
                              "user_facts.job")]
        if _ASK_ABOUT_ME.match(ask):
            about = _about(f)
            if about:
                return [Candidate("So far you've told me that %s." % about, 0.95, self.name, "user_facts.about")]
            return [Candidate("Not much yet! Tell me a bit about yourself, like your name or what you're working on, "
                              "and I'll keep it in mind while we chat.", 0.85, self.name, "user_facts.about_unknown")]
        name = found.get("name")
        if name and self._just_intro(turn):
            if _HOW_ARE_YOU.search(turn.text):
                text = pick(ctx.rng, ("Nice to meet you, %s! I'm doing well, thanks for asking. What can I help you "
                                      "with today?", "Hi %s, nice to meet you! I'm doing great, thanks. What's on "
                                      "your mind today?")) % name
            else:
                text = pick(ctx.rng, ("Nice to meet you, %s! What can I help you with today?",
                                      "Hi %s, nice to meet you! What's on your mind today?")) % name
            return [Candidate(text, 0.97, self.name, "user_facts.intro")]
        if ctx.history and not turn.question and self._only_facts(turn):
            c = self._in_context(turn, ctx, found)
            if c:
                return [c]
        return []

    def _only_facts(self, turn):
        """Whether the message tells us about the user and asks nothing: not thanks, not a reaction."""
        if not turn.sentences or turn.wordset & {"thanks", "thank", "cheers"}:
            return False
        first = turn.sentences[0]
        if not _FACT.match(first) or _REACTION.match(first) or _THIRD.match(first):
            return False
        return not any(_OWN_ASK.search(s) for s in turn.sentences)

    def _best(self, turn, ctx):
        """The arbiter's pick among the other modules for `turn`. Runs them on a copy of the
        conversation state, so this turn's rng and memory stay as the other modules left them."""
        own = Context(ctx.seed, copy.deepcopy(ctx.memory), ctx.history)
        found, priorities = [], {}
        for m in router.modules_for(turn):
            if m.name == self.name or m.name in _SKIP:
                continue
            priorities[m.name] = getattr(m, "priority", 0)
            for c in m.propose(turn, own) or ():
                if not c.module:
                    c.module = m.name
                found.append(c)
        return arbiter.choose(found, priorities)

    def _usable(self, c, earlier):
        return (c is not None and c.module not in _FALLBACKS and c.score >= 0.45
                and _signature(c.text) not in earlier)

    def _in_context(self, turn, ctx, found):
        """Answer the earlier request again with the facts this message adds: "I'm interested in
        history and culture." after "Which cities should I visit in Europe?" gets Europe's history
        sights. Never repeats an earlier reply, and keeps a plain answer that is clearly stronger."""
        users = [normalize(u or "") for u, _ in ctx.history]
        earlier = {_signature(r) for _, r in ctx.history if r}
        place = found.get("place")
        if place:
            for u in reversed(users[-2:]):
                if _LOCAL.search(u):
                    return self._local(place, u, turn, ctx, earlier)
        asks = [ctx.history[-1][0] or ""]
        for pat, ask in _AREA_ASKS:
            if any(pat.search(u) and _CHOOSING.search(u) for u in users[-2:]):
                asks.append(ask)
                break
        f = user_facts.facts(ctx.memory)
        plain = None
        for ask in asks:
            c = self._best(make_turn(turn.raw + " " + ask), ctx)
            if not self._usable(c, earlier) or _rules_out(f, c.text):
                continue
            alone = self._best(make_turn(ask), ctx)
            if alone is not None and _signature(alone.text) == _signature(c.text):
                continue  # the user's facts did not change the answer: it would ignore what they said
            if plain is None:
                plain = self._best(turn, ctx)
            if self._usable(plain, earlier) and plain.score > c.score + 0.15:
                return None
            return Candidate(c.text, 0.99, self.name, "user_facts.context")
        return None

    def _local(self, place, request, turn, ctx, earlier):
        """The user's place, given after a request for something near them: ask the request again
        for that place, or, for places, services and outings, point to where locals find them. A
        plain reply that already talks about the city and the request stays."""
        city = place.split(",")[0].strip()
        asked = _LOCAL.sub("in " + city, request, count=1)
        c = self._best(make_turn(asked), ctx)
        if self._usable(c, earlier) and city.lower() in normalize(c.text):
            return Candidate(c.text, 0.99, self.name, "user_facts.local")
        plain = self._best(turn, ctx)
        if self._usable(plain, earlier) and city.lower() in normalize(plain.text):
            said = set(normalize(plain.text).split())
            if any(w in said for w in request.split() if len(w) > 3 and w not in _WHERE_WORDS):
                return None
        for pat, text in _LOCAL_KINDS:
            if pat.search(request):
                return Candidate(text.format(place=city, Place=city), 0.99, self.name, "user_facts.local")
        return None

    def _just_intro(self, turn):
        """Whether every sentence is the introduction or a greeting around it ("Hi! I'm Sam. How are you?")."""
        for sentence in turn.sentences:
            if user_facts.find_name_in(sentence, turn.raw or ""):
                continue
            if not _SOCIAL.match(sentence):
                return False
        return True


MODULE = UserFacts()
