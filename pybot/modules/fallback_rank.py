"""Ranking signals for the fallback's topic choice (pybot/modules/fallback.py).

Trigger points say which topics fit the message: one per trigger, a quarter more per extra
word, double in the ask clause (turn.focus). These signals say which of them fits what is
actually asked:

- Subject: the thing the user owns and asks about ("my puppy", "my laptop", "my car", "my
  lawn", or a body part with an ailment word: "my knee hurts"). Topics about that kind of
  thing (CLASSES) outrank topics matched only by context words, so "My puppy is scared of
  the vacuum cleaner. What should I do?" gets a pet answer, not vacuuming tips, while "My
  dog and I love hiking. Any good trails?" still gets hiking. Family members are a weak
  subject ("My toddler won't eat..."): they only break ties in favor of topics about
  them, since "my son" is often just who the ask is for.
- Subsumed: a match inside a longer match of another topic in the head of the ask counts
  as context: in "what are some fun party games", "party games" outranks "party". In the
  rest of the ask the longer phrase gets no such say ("tips for improving my communication
  skills" at work stays a work topic).
- Beneficiary: a person after "for" in the ask ("a good gift for a new mom") is who the
  ask is for, not what it is about, so matches there count as context.
- Ties: equal points prefer the narrower topic (more `also` gates: anniversary x celebrate
  over celebrate), then matches in the head of the ask ("common injuries | for runners").

Tried and dropped (val went down): extra points for a topic whose name or `also` words
appear in the head of the ask. They beat entity topics that cover the aspect without
listing it ("what should I pack | for a ski trip" wants the ski topic, not packing tips).
"""

import re

# ---------------------------------------------------------------- topic names


def _inflect(base):
    out = {base, base + "s", base + "ing", base + "ed"}
    if base.endswith(("s", "x", "z", "ch", "sh")):
        out.add(base + "es")
    if base.endswith("y") and len(base) > 2 and base[-2] not in "aeiou":
        out.update((base[:-1] + "ies", base[:-1] + "ied"))
    if base.endswith("e"):
        out.update((base[:-1] + "ing", base + "d"))
    return out


def forms(word):
    """The forms of one topic-name word: "names" -> names, name, named, naming. Exact
    forms, never prefixes, so "care" is not "car"."""
    bases = {word}
    if word.endswith("ies") and len(word) > 4:
        bases.add(word[:-3] + "y")
    elif word.endswith(("ches", "shes", "sses", "xes")):
        bases.add(word[:-2])
    elif word.endswith("s") and not word.endswith(("ss", "us", "is")):
        bases.add(word[:-1])
    if word.endswith("ing") and len(word) > 5:
        b = word[:-3]
        bases.update((b, b + "e"))
        if b[-1] == b[-2]:
            bases.add(b[:-1])
    out = set()
    for b in bases:
        out.update(_inflect(b))
    return out


def name_words(topic_id):
    """Every form of the words in a topic's name: "weather.storm_names" -> storm, storms,
    name, names, named, naming..."""
    out = set()
    for w in topic_id.split(".", 1)[-1].split("_"):
        if w:
            out.update(forms(w))
    return frozenset(out)


# ---------------------------------------------------------------- subjects

# Owned things whose problems are the topic: "my <word>". Body parts count only with an
# ailment word, since "my legs" is also a workout ask.
SUBJECTS = {
    "pet": ("dog", "dogs", "puppy", "puppies", "pup", "cat", "cats", "kitten", "kittens", "kitty",
            "hamster", "rabbit", "bunny", "parrot", "budgie", "bird", "birds", "fish", "goldfish",
            "turtle", "tortoise", "gecko", "lizard", "snake", "ferret", "guinea", "pet", "pets",
            "horse", "pony", "terrier", "retriever", "labrador", "poodle", "beagle", "bulldog"),
    "device": ("phone", "phones", "smartphone", "iphone", "android", "laptop", "laptops", "computer",
               "computers", "pc", "mac", "macbook", "tablet", "ipad", "wifi", "router", "printer",
               "tv", "television", "monitor", "keyboard", "headphones", "earbuds", "smartwatch",
               "camera", "console", "xbox", "playstation", "email", "inbox"),
    "vehicle": ("car", "cars", "truck", "suv", "van", "minivan", "motorcycle", "motorbike", "scooter",
                "tires", "tyres", "brakes", "engine", "windshield", "headlights", "transmission"),
    "plant": ("plant", "plants", "houseplant", "houseplants", "garden", "lawn", "grass", "yard",
              "tomato", "tomatoes", "roses", "flowers", "tree", "trees", "seedlings", "succulent",
              "succulents", "cactus", "herbs", "orchid", "orchids"),
    "body": ("back", "neck", "knee", "knees", "shoulder", "shoulders", "head", "stomach", "skin",
             "eyes", "eye", "teeth", "tooth", "gums", "feet", "foot", "ankle", "ankles", "wrist",
             "wrists", "hand", "hands", "leg", "legs", "arm", "arms", "hip", "hips", "joints",
             "throat", "ears", "ear", "elbow", "muscles", "muscle", "calf", "calves", "toe", "toes"),
    "family": ("kid", "kids", "child", "children", "son", "sons", "daughter", "daughters", "toddler",
               "toddlers", "baby", "teen", "teens", "teenager", "teenagers", "parents", "mom", "dad",
               "mother", "father", "mum", "husband", "wife", "partner", "sister", "brother",
               "siblings", "grandma", "grandpa", "grandmother", "grandfather", "grandparents",
               "grandson", "granddaughter", "niece", "nephew", "boyfriend", "girlfriend"),
}
_AILMENT = re.compile(r"(?:^| )(?:hurt|hurts|hurting|ache|aches|aching|achy|pain|painful|sore|injur[a-z]*"
                      r"|pulled|strain|strained|sprain[a-z]*|swollen|swelling|stiff|itch[a-z]*|rash"
                      r"|cramp[a-z]*|throb[a-z]*|bleed[a-z]*|bruis[a-z]*|tingl[a-z]*|numb)(?= |$)")

# Topics about each kind of subject: by area, or by a word of the topic's name.
CLASSES = {
    "pet": (("pets",), ()),
    "device": (("tech",), ()),
    "vehicle": (("transport",), ()),
    "plant": ((), ("garden", "lawn", "tomatoes", "houseplants", "flowers", "compost", "plants", "seeds",
                   "pollination")),
    "body": (("health",), ("injury", "pain", "sprain", "recovery")),
    "family": (("family",), ()),
}
STRONG = frozenset(("pet", "device", "vehicle", "plant", "body"))

_WORD_CLASS = {}
for _cls, _words in SUBJECTS.items():
    for _w in _words:
        _WORD_CLASS.setdefault(_w, _cls)
_OWNED = re.compile(r"(?:^| )([a-z]+ )?(?:my|our) (?:(?:little|new|old|older|young|baby|youngest|oldest|"
                    r"elderly|senior|teenage|[0-9]+ year old) )?([a-z]+)('s)?(?= |$)")
_HAVE = re.compile(r"(?:^| )(?:i|we) (?:have|got|adopted|own) (?:a|an|two|three) ([a-z]+)(?: ([a-z]+))?(?= |$)")


def subject(text, focus):
    """(class, word) for the thing the ask is about, or None. Takes the text with "'s" kept.
    The ask clause is read first; two strong classes in one place ("my cat broke my phone")
    give None. A family member the ask is for ("a gift for my mom") or whose thing it is
    ("my daughter's party") is not a subject; a pet's or a device's thing still is."""
    for source, in_focus in ((focus, True), (text, False)):
        found = []
        for m in _OWNED.finditer(source):
            cls = _WORD_CLASS.get(m.group(2))
            if cls and not (cls == "family" and (m.group(3) or m.group(1) in ("for ", "to ", "with "))):
                found.append((cls, m.group(2)))
        if not in_focus:
            for m in _HAVE.finditer(source):
                # "a dog and a cat", "a senior dog": the first word that names a subject
                word = next((w for w in m.groups() if w in _WORD_CLASS), None)
                if word:
                    found.append((_WORD_CLASS[word], word))
        found = [(c, w) for c, w in found if c != "body" or _AILMENT.search(text)]
        if not found:
            continue
        strong = set(c for c, _ in found if c in STRONG)
        if len(strong) > 1:
            return None
        for cls, word in found:
            if cls in strong or not strong:
                return cls, word
    return None


# ---------------------------------------------------------------- the ask clause

# The head of an ask ends at its first preposition: "how many bones | are in the human
# body", "what should i pack | for the beach". The head says what is asked.
_HEAD_END = frozenset(("in", "on", "at", "for", "of", "with", "from", "about", "during", "after",
                       "before", "into", "without", "between"))
_PEOPLE = ("mom|mum|mother|moms|dad|father|dads|parent|parents|kid|kids|child|children|son|sons|daughter"
           "|daughters|baby|babies|toddler|toddlers|teen|teens|teenager|teenagers|husband|wife|boyfriend"
           "|girlfriend|partner|friend|friends|boss|coworker|coworkers|colleague|colleagues|grandma|grandpa"
           "|grandmother|grandfather|grandparents|sister|brother|family|men|women|man|woman|guy|guys|girl"
           "|girls|boy|boys|him|her|them|someone|everyone|guests|nephew|niece|aunt|uncle|newborn|infant")
_FOR_PERSON = re.compile(r" for (?:a |an |the |my |our |your |his |her |their |some |me and )?"
                         r"(?:new |little |young |older |elderly |teenage |[0-9]+ year old )?"
                         r"(?:[a-z]+ )?(?:" + _PEOPLE + r")(?= |$)")


def head(focus):
    out = []
    for w in focus.split():
        if w in _HEAD_END:
            break
        out.append(w)
    return " " + " ".join(out) + " "


class Signals(object):
    """Per-turn ranking signals, made once per rank() call."""
    __slots__ = ("subj", "strong", "focus", "head", "for_person")

    def __init__(self, text, focus, raw_text, raw_focus, question=True):
        self.subj = subject(raw_text, raw_focus)
        self.strong = self.subj is not None and self.subj[0] in STRONG
        self.focus = focus
        # A statement has no head: "I have a new puppy at home and house training is going badly."
        self.head = head(focus) if question else focus
        self.for_person = [m.group() + " " for m in _FOR_PERSON.finditer(focus)]

    def asked(self, match, phrases):
        """Does this trigger match count as part of the ask? In the ask clause, not inside a
        longer match of another topic in the head (`phrases`), and not the person the ask
        is for."""
        m = " " + match + " "
        if m not in self.focus:
            return False
        if any(m in p for p in self.for_person):
            return False
        return not any(len(p) > len(m) and m in p for p in phrases)

    def about(self, topic, matched):
        """Is this topic about the subject: its area, its name, or a trigger on the subject word."""
        cls, word = self.subj
        areas, names = CLASSES[cls]
        if topic.id.split(".", 1)[0] in areas:
            return True
        if any(n in topic.names for n in names):
            return True
        return word in matched
