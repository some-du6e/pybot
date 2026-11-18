"""What the user says about themselves, kept in memory["user"] for the whole conversation.

learn(memory, turn) reads one message and records what it states:

    name   "I'm Sam", "my name is Priya", "call me Jo", "Hi, this is Anna", "I go by Liz"
    place  "I live in Denver, Colorado", "I'm from Spain", "I just moved to Leeds", "I'm in New York City"
    kids   [(relation, age)]: "my daughter is 8", "I have a 5-year-old son", "my kids are 4 and 7"
    pets   [(kind, name)]: "I have a golden retriever named Max", "my cat's name is Luna"
    job    "I'm a nurse", "I work as a teacher"
    diet   "vegetarian", "vegan", "gluten-free"...; allergy "I'm allergic to peanuts"

Each value keeps the user's own capitals ("Denver, Colorado"). A later statement replaces an
earlier one. Never a name: "I'm planning a trip", "I'm tired", "I'm a teacher", "I'm from Spain",
"I'm Canadian", "call me back": a word after "I'm" counts only when it is a known first name
or a capitalized word that is not an everyday one (pybot/memory/first_names.py).
"""

import re

from .first_names import NAMES, NOT_NAMES, WORDLIKE

KEY = "user"

_GREET = r"(?:(?:hi|hello|hey|hiya|howdy|greetings|yo|well|so|oh|ok|okay|yes|yeah|um|and|by the way|btw|actually)(?: there)? )*"
# "my name is X" and "call me X" are unambiguous phrasings: any word that is not a common one is a name.
_EXPLICIT = [re.compile(p) for p in (
    r"\bmy (?:first )?name(?: is|'s|s)(?: actually| just)? (?P<n>[a-z][a-z'-]+)",
    r"\b(?:you can |please |just |everyone |people |friends |they )?call me (?P<n>[a-z][a-z'-]+)",
    r"\bi (?:go|usually go) by (?P<n>[a-z][a-z'-]+)",
    r"\bi am (?:called|named) (?P<n>[a-z][a-z'-]+)",
)]
# "I'm Sam", "Hi, this is Anna": the whole sentence is the introduction, so "I'm Sam and I need..."
# passes but "I'm planning a trip" never offers "planning" as a name at all.
_INTRO = re.compile(r"^" + _GREET + r"(?:i am|this is|it is) (?P<n>[a-z][a-z'-]+)"
                    r"(?: (?:here|again|by the way|btw))?(?: (?:and|from|nice|pleased|good|glad|how|i)\b.*)?$")
# "Sam here, quick question": only a known first name, since the first word of a message is capitalized anyway.
_HERE = re.compile(r"^" + _GREET + r"(?P<n>[a-z]+) here\b")
# Words that follow "my name is" or "call me" without being a name.
_NOT_AFTER = frozenset("""
a an the is not on in at of for to too and or but so very really kind hard long short spelled spelt
pronounced written common unusual unique different same similar weird funny strange also actually still
being your my his her their what when if back later tomorrow tonight soon anytime crazy old silly
whatever anything something nothing sir madam maam again now then
""".split())
_SUFFIXES = ("ing", "ed", "ful", "ous", "less", "able", "ible", "ive", "ish", "ical", "ness")
_FUNCTION = frozenset("am is are was the a an to in of and my from for on at with".split())

# Where the user lives now ("I live in", "we just moved to", "I'm based in", "I'm in"), and where they
# are from ("I'm from", "I grew up in"). A bare "I'm in" or "I'm from" takes only a capitalized place:
# "I'm in a hurry", "I'm in love", "I'm from work" are not places.
_LIVE = re.compile(r"\b(?:i|we) (?:currently |now |still |actually |also )?(?:(?P<v>live|am living|are living|reside|"
                   r"am based|are based|am located|are located|moved|just moved|recently moved|am moving|are moving) "
                   r"(?:in|to|near|outside|around)|(?:am|are) (?:currently |actually |also )?in) (?:the )?(?P<p>[a-z][a-z' ]*)")
_FROM = re.compile(r"\b(?:i|we) (?:am|are|come|came|was|were) (?:originally |actually |also )?(?:from|born in)|"
                   r"\b(?:i|we) grew up in")
_FROM_PLACE = re.compile(r"(?:" + _FROM.pattern + r") (?:the )?(?P<p>[a-z][a-z' ]*)")
# Where the place ends: "I live in Denver and I...", "I'm from Spain but...", "I'm in Paris for a week".
_PLACE_END = re.compile(r" (?:and|but|so|with|where|which|because|since|for|now|right now|at the moment|currently|"
                        r"these days|this|next|last|area|i|we|my|our|what|how|can|could|do|is|are|it|that|who|"
                        r"when|any|until|till|to|on|by|near|about|of|as|originally|too|though)\b.*$")
_NOT_PLACE = frozenset("a an my our your his her their here there school college high bed town love charge "
                       "trouble pain work home middle bad good shape debt need luck fact".split())
# A place phrase ending in one of these is a school year, a class or a room, never a town: "I'm in
# Grade 9", "I'm in Year 10", "I'm in the third grade", "we are in the living room", "I'm in art class".
_NOT_PLACE_END = frozenset("""
grade grades year years class classes form room rooms bedroom kitchen bathroom basement garage attic office
hallway lobby lab dorm dorms campus hospital clinic car bus train line queue process stage phase mood habit
rut slump team group club league program programme course semester term kindergarten preschool daycare
gym mall library store shop church hotel airport meeting session shower bath
""".split())
# A place phrase made only of these is a kind of place, not one the user lives in: "we live near the
# beach", "I live in the city", "we moved to the suburbs" ("Long Beach" and "Mexico City" are fine).
_GENERIC_PLACE = frozenset("""
beach beaches coast seaside sea ocean lake lakes mountains mountain hills woods forest desert city cities
suburbs suburb countryside country village neighborhood neighbourhood area region apartment flat house
building uni park garden yard backyard island islands north south east west northern southern eastern
western central middle big small little same new old inner rural local nearby quiet busy cold warm hot
tropical coastal
""".split())

_NUM = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
        "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16,
        "seventeen": 17, "eighteen": 18}
_AGE = r"(?P<age>\d{1,2}|" + "|".join(_NUM) + r")"
_KID = r"(?P<rel>son|daughter|boy|girl|kid|child|baby|toddler|teen|teenager|stepson|stepdaughter|grandson|granddaughter)"
_KIDS = r"(?:kids|children|boys|girls|sons|daughters|twins|grandkids|grandchildren)"
_KID_AGE = [re.compile(p) for p in (
    r"\bmy (?:little |young |youngest |oldest |eldest |older |younger |baby |teenage )?" + _KID +
    r"(?: \w+)?(?:,? who)? (?:is|just turned|turned|will be|is turning|is about) " + _AGE + r"\b(?! (?:minutes|hours|days|percent|times))",
    r"\b(?:a|an|my|our) " + _AGE + r" (?:year|yr|month)s? old " + _KID,
    r"\b" + _KID + r" (?:who is |aged |age )" + _AGE + r"\b",
    # "My son is allergic to peanuts and his 8th birthday is Saturday": the age he is turning.
    r"\bmy " + _KID + r"\b[^.?!]{0,60}?\b(?:his|her) " + _AGE + r"(?:st|nd|rd|th)? birthday\b",
    r"\bmy " + _KID + r"(?:'s| s) " + _AGE + r"(?:st|nd|rd|th)? birthday\b",
)]
_KIDS_AGES = re.compile(r"\b(?:my |our |two |three |)" + _KIDS + r"(?: are| aged| ages| age|,? who are)? (?P<ages>(?:\d{1,2}|"
                        + "|".join(_NUM) + r")(?:(?: and|,| ) ?(?:\d{1,2}|" + "|".join(_NUM) + r"))+)\b")

_PET = (r"(?P<kind>dog|dogs|puppy|puppies|cat|cats|kitten|kittens|rabbit|bunny|hamster|guinea pig|parrot|bird|"
        r"budgie|fish|goldfish|turtle|tortoise|snake|lizard|gecko|horse|ferret|labrador|lab|golden retriever|"
        r"retriever|poodle|beagle|terrier|bulldog|german shepherd|husky|chihuahua|dachshund|corgi|pug|collie|spaniel)")
_PET_HAVE = re.compile(r"\b(?:i|we) (?:have|have got|got|just got|just adopted|adopted|own) (?:a|an|one|two|three|my|our)?"
                       r" ?(?:new |little |young |old |senior |rescue |\w+ year old |\w+ month old )?" + _PET +
                       r"(?: (?:named|called) (?P<name>[a-z]+))?\b")
_PET_NAME = re.compile(r"\bmy " + _PET + r"(?:'s name is| is (?:named|called)| (?:named|called)) (?P<name>[a-z]+)")
_PET_ONLY = re.compile(r"^(?:new |little |old |pet )?" + _PET + r"$")


def is_pet(phrase):
    """Whether a phrase names a pet: "dog", "golden retriever"; not "zodiac sign" or "body type"."""
    return _PET_ONLY.match(phrase) is not None


# The last word of a job: "a nurse", "a software engineer", "a stay at home mom", "a police officer".
_JOB_HEADS = ("teacher nurse doctor student engineer developer programmer designer chef cook lawyer accountant "
              "manager writer artist musician photographer pilot firefighter officer mechanic electrician plumber "
              "carpenter farmer scientist researcher pharmacist dentist vet veterinarian therapist worker librarian "
              "barista waiter waitress server cashier driver consultant analyst agent architect journalist editor "
              "professor coach trainer freelancer entrepreneur owner paramedic soldier caregiver nanny babysitter "
              "mom dad parent retiree hairdresser receptionist secretary tutor dancer actor actress").split()
JOB_WORDS = " ".join(_JOB_HEADS)
_JOB = re.compile(r"\bi (?:am|work as|have been|used to be|was) (?:a|an) (?P<job>(?:\w+ ){0,3}?(?:"
                  + "|".join(sorted(_JOB_HEADS, key=len, reverse=True)) + r"))\b")
_DIETS = ("vegetarian", "vegan", "pescatarian", "gluten free", "dairy free", "lactose intolerant", "diabetic",
          "celiac", "keto", "on a diet", "kosher", "halal")
_DIET = re.compile(r"\b(?:i am|we are|i have been|i went|i eat|i follow a) (?:a |mostly |strictly |fully |now |also )?(?P<d>"
                   + "|".join(_DIETS) + r")\b")
_ALLERGY = re.compile(r"\b(?:i am|we are|i have an?|my \w+ is) (?:very |severely |really |also )?allergic to (?P<a>[a-z ]+?)"
                      r"(?= and | but | so | what | how | can | do |$)")


def facts(memory):
    """The user's facts so far, {} when nothing has been learned."""
    return memory.get(KEY) or {}


def _words(raw):
    """(word, starts a sentence) for each word the user typed."""
    out = []
    for m in re.finditer(r"[A-Za-z][A-Za-z'-]*", raw):
        before = raw[:m.start()].rstrip(" \t\"'(")
        out.append((m.group(0), not before or before[-1] in ".!?\n"))
    return out


def _capitalized(phrase, raw):
    """Whether the user capitalized `phrase` where capitals mean something: not at the start of a
    sentence, and not in a message typed in Title Case or all caps ("Hi I Am Fine")."""
    want = phrase.split()
    words = _words(raw)
    lower = [w.lower() for w, _ in words]
    for i in range(len(words) - len(want) + 1):
        if lower[i:i + len(want)] != want:
            continue
        if not all(w[0].isupper() and not w.isupper() for w, _ in words[i:i + len(want)]):
            continue
        if words[i][1] and len(want) == 1:
            continue
        rest = [w for j, (w, start) in enumerate(words) if not start and not i <= j < i + len(want)
                and w not in ("I", "I'm", "I've", "I'll", "I'd")]
        if any(w[0].isupper() and w.lower() in _FUNCTION for w in rest):
            return False  # Title Case: "Hi I Am Fine"
        return True
    return False


def _raw_form(phrase, raw):
    """`phrase` as the user typed it: "denver colorado" -> "Denver, Colorado"."""
    pat = r"[\s,.-]+".join(re.escape(w) for w in phrase.split())
    m = re.search(r"(?<![A-Za-z])" + pat + r"(?![A-Za-z])", raw, re.I)
    got = m.group(0).strip(" ,.-") if m else phrase
    return got if any(c.isupper() for c in got) else got.title()


def _name_ok(word, raw, explicit):
    if len(word) < 2 or word in _NOT_AFTER or word in NOT_NAMES or word.endswith(_SUFFIXES):
        return False
    if word in WORDLIKE:
        return _capitalized(word, raw)
    return word in NAMES or _capitalized(word, raw) or (explicit and len(word) > 2)


def find_name(turn):
    """The first name the message gives the user, as typed ("Sam", "Siobhan"), or ""."""
    raw = turn.raw or ""
    for pat in _EXPLICIT:
        m = pat.search(turn.text)
        if m and _name_ok(m.group("n"), raw, True):
            return _raw_form(m.group("n"), raw)
    for sentence in turn.sentences:
        m = _INTRO.match(sentence)
        if m and _name_ok(m.group("n"), raw, False):
            return _raw_form(m.group("n"), raw)
        m = _HERE.match(sentence)
        if m and m.group("n") in NAMES and m.group("n") not in WORDLIKE:
            return _raw_form(m.group("n"), raw)
    return ""


_PURE_INTRO = re.compile(r"^" + _GREET + r"(?P<lead>i am|this is|it is|my (?:first )?name is|my name's|my names|"
                         r"(?:you can )?call me|i go by) (?P<n>[a-z][a-z'-]+)(?: (?:here|again|by the way|btw))?"
                         r"(?: from(?: [a-z]+){1,3})?(?: (?:and )?(?:it is |i am )?(?:nice|pleased|glad|good|great) "
                         r"to (?:meet|chat with|talk to|talk with) you)?$")


_HERE_ONLY = re.compile(r"^" + _GREET + r"(?P<n>[a-z]+) here[!.]*$")


def find_name_in(sentence, raw):
    """Whether a normalized sentence is only an introduction: "hi i am sam", "my name is priya nice to
    meet you". "i am sam and i need a recipe" asks for something too, so it is not."""
    m = _PURE_INTRO.match(sentence)
    if m:
        return _name_ok(m.group("n"), raw, not m.group("lead").startswith(("i am", "this", "it")))
    m = _HERE_ONLY.match(sentence)  # "hey there, nora here": a known first name only
    return bool(m) and m.group("n") in NAMES and m.group("n") not in WORDLIKE


def _place(m, raw, bare):
    place = _PLACE_END.sub("", m.group("p")).strip()
    words = place.split()
    if not words or len(words) > 4 or words[0] in _NOT_PLACE:
        return ""
    if words[-1] in _NOT_PLACE_END or all(w in _GENERIC_PLACE for w in words):
        return ""
    if bare and not _capitalized(words[0], raw) and not _capitalized(place, raw):
        return ""
    return _raw_form(place, raw)


def find_place(turn):
    """Where the user lives now, as typed ("Denver, Colorado"), or ""."""
    raw = turn.raw or ""
    for sentence in turn.sentences:
        for m in _LIVE.finditer(sentence):
            got = _place(m, raw, bare=not m.group("v"))
            if got:
                return got
    return ""


def find_origin(turn):
    """Where the user is from ("I'm from Spain", "I grew up in Ohio"), or ""."""
    raw = turn.raw or ""
    for sentence in turn.sentences:
        for m in _FROM_PLACE.finditer(sentence):
            got = _place(m, raw, bare=True)
            if got:
                return got
    return ""


def _age(s):
    return int(s) if s.isdigit() else _NUM.get(s, 0)


def find_kids(turn):
    kids = []
    for pat in _KID_AGE:
        for m in pat.finditer(turn.text):
            age = _age(m.group("age"))
            if 0 < age < 19 and (m.group("rel"), age) not in kids:
                kids.append((m.group("rel"), age))
    m = _KIDS_AGES.search(turn.text)
    if m:
        for a in re.findall(r"\d{1,2}|" + "|".join(_NUM), m.group("ages")):
            if 0 < _age(a) < 19:
                kids.append(("kid", _age(a)))
    return kids


def find_pets(turn):
    pets = []
    for pat in ((_PET_HAVE,) if turn.question else (_PET_NAME, _PET_HAVE)):  # "what's my dog called?" names none
        for m in pat.finditer(turn.text):
            name = m.group("name") or ""
            if name and (name in _NOT_AFTER or name in ("and", "who", "that")):
                name = ""
            pets.append((m.group("kind"), _raw_form(name, turn.raw or "") if name else ""))
    return pets


def learn(memory, turn):
    """Record what this message says about the user. Returns the facts it found."""
    found = {}
    name = find_name(turn)
    if name:
        found["name"] = name
    place = find_place(turn)
    if place:
        found["place"] = place
    origin = find_origin(turn)
    if origin:
        found["origin"] = origin
    kids = find_kids(turn)
    if kids:
        found["kids"] = kids
    pets = find_pets(turn)
    if pets:
        found["pets"] = pets
    m = _JOB.search(turn.text)
    if m:
        found["job"] = m.group("job")
    m = _DIET.search(turn.text)
    if m:
        found["diet"] = m.group("d")
    m = _ALLERGY.search(turn.text)
    if m:
        found["allergy"] = m.group("a").strip()
    if found:
        store = memory.setdefault(KEY, {})
        for k, v in found.items():
            if k in ("kids", "pets"):
                old = [x for x in store.get(k, []) if x not in v]
                store[k] = old + v
            else:
                store[k] = v
    return found
