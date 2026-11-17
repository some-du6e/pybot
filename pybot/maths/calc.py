"""Read one clause of a message as an arithmetic ask and evaluate it, without eval.

analyze(clause) returns a Result or None. A clause counts as an ask only when, after its
operator words and set phrases are rewritten into symbols ("twelve times eight" -> "12 * 8",
"the square root of 81" -> "sqrt 81", "20% of 150"), every word left is a filler from _FILLER
("what", "is", "calculate", "can", "you", "please", ...). That one test is what keeps numbers in
stories silent: "I have 2 kids and 3 dogs" leaves "have", "kids" and "dogs".

Result.kind is one of: calc (a parsed expression), check ("is 7 x 8 = 56?"), compare ("which is
bigger, 1/2 or 1/3?"), convert ("3/4 as a decimal"), pct_what ("what percent of 80 is 20"),
pct_change, discount, markup, reduce, tip, stats (mean, median, mode, range) and difference."""

import math
import re

from .numbers import Q, ONE, ZERO, fmt, iroot_exact, isqrt_exact, words_to_digits

# ---------------------------------------------------------------- tree

class Num(object):
    __slots__ = ("value", "text", "frac", "pct")

    def __init__(self, value, text, frac=False):
        self.value = value
        self.text = text
        self.frac = frac
        self.pct = False


class Op(object):
    """op is one of + - * / ^ of sqrt cbrt neg pct; b is None for the one-argument ops."""

    __slots__ = ("op", "a", "b", "paren")

    def __init__(self, op, a, b=None):
        self.op = op
        self.a = a
        self.b = b
        self.paren = False


class Result(object):
    __slots__ = ("kind", "tree", "value", "nums", "extra", "how", "money")

    def __init__(self, kind, tree=None, value=None, nums=(), extra=None):
        self.kind = kind
        self.tree = tree
        self.value = value
        self.nums = nums
        self.extra = extra
        self.how = False
        self.money = ""


class Undefined(Exception):
    """Division by zero, or an even root of a negative number."""


class TooBig(Exception):
    pass


# ---------------------------------------------------------------- rewriting

_NUM = r"(?:\d+ \d+/\d+|\d+/\d+|\d*\.\d+|\d+)"
_LIST = r"(%s(?:(?:, ?and |, ?| and | & )%s)+)" % (_NUM, _NUM)

_ORDINALS = {"second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8,
             "ninth": 9, "tenth": 10, "eleventh": 11, "twelfth": 12, "twentieth": 20,
             "hundredth": 100, "thousandth": 1000}
_FRACTION_PLURALS = {"halves": 2, "thirds": 3, "quarters": 4, "fourths": 4, "fifths": 5, "sixths": 6,
                     "sevenths": 7, "eighths": 8, "ninths": 9, "tenths": 10, "elevenths": 11,
                     "twelfths": 12, "twentieths": 20, "hundredths": 100, "thousandths": 1000}
_FRACTION_SINGULARS = dict(_ORDINALS, half=2, quarter=4)
del _FRACTION_SINGULARS["second"]

_SUBS = [
    # powers and roots
    (re.compile(r"\b(?:raised )?to the power of\b|\braised to(?: the power(?: of)?)?\b|\bto the power\b"), " ^ "),
    (re.compile(r"\bto the (\d+)(?:st|nd|rd|th)(?: power)?\b"), r" ^ \1 "),
    (re.compile(r"\bto the (%s)(?: power)?\b" % "|".join(_ORDINALS)), lambda m: " ^ %d " % _ORDINALS[m.group(1)]),
    (re.compile(r"\bsquared\b"), " ^ 2 "),
    (re.compile(r"\bcubed\b"), " ^ 3 "),
    (re.compile(r"\b(?:the )?square of (%s)" % _NUM), r" \1 ^ 2 "),
    (re.compile(r"\b(?:the )?cube of (%s)" % _NUM), r" \1 ^ 3 "),
    (re.compile(r"\b(?:the )?cube ?root (?:of )?|\bcbrt (?:of )?"), " cbrt "),
    (re.compile(r"\b(?:the )?square ?root (?:of )?|\bsqrt (?:of )?|\b(?:the )?root of "), " sqrt "),
    # fraction words
    (re.compile(r"\b(\d+) (%s)\b" % "|".join(_FRACTION_PLURALS)),
     lambda m: " %s/%d " % (m.group(1), _FRACTION_PLURALS[m.group(2)])),
    (re.compile(r"\b(?:a|one|1) (%s)\b" % "|".join(_FRACTION_SINGULARS)),
     lambda m: " 1/%d " % _FRACTION_SINGULARS[m.group(1)]),
    (re.compile(r"\bhalf\b"), " 1/2 "),
    (re.compile(r"\b(\d+) and (\d+/\d+)"), r" \1 \2 "),
    (re.compile(r"\b(?:double|twice)(?: of)? "), " 2 * "),
    (re.compile(r"\b(?:triple|thrice)(?: of)? "), " 3 * "),
    # percent
    (re.compile(r"\bper ?cent\b|\bpct\b"), " % "),
    # operator words
    (re.compile(r"\bplus\b|\badded to\b"), " + "),
    (re.compile(r"\bminus\b|\btake ?away\b"), " - "),
    (re.compile(r"\bmultiplied by\b|\bmultiply by\b|\btimes\b"), " * "),
    (re.compile(r"(?<=[\d)])\s*x\s*(?=[\d(.])"), " * "),
    (re.compile(r"\bdivided by\b|\bdivide by\b|(?<=\d) over (?=\d)"), " / "),
]

# Set phrases that become expressions: (pattern, template over the groups).
_FORMS = [
    (re.compile(r"\b(?:the )?sum of " + _LIST), "sum"),
    (re.compile(r"\b(?:the )?product of " + _LIST), "product"),
    (re.compile(r"\b(?:the )?quotient of (%s) (?:and|by|/) (%s)" % (_NUM, _NUM)), "quotient"),
    (re.compile(r"\badd (?:up )?" + _LIST), "add_list"),
    (re.compile(r"\badd (%s) to (%s)" % (_NUM, _NUM)), "add_to"),
    (re.compile(r"\bsubtract (%s) from (%s)" % (_NUM, _NUM)), "from"),
    (re.compile(r"\btake (?:away )?(%s) (?:away )?from (%s)" % (_NUM, _NUM)), "from"),
    (re.compile(r"\bsubtract (%s) (?:and|-) (%s)" % (_NUM, _NUM)), "minus"),
    (re.compile(r"\bmultiply (%s) (?:by|and|with|\*) (%s)" % (_NUM, _NUM)), "times"),
    (re.compile(r"\bdivide (%s) (?:by|/) (%s)" % (_NUM, _NUM)), "divide"),
    (re.compile(r"\b(%s) more than (%s)\b" % (_NUM, _NUM)), "add_to"),
    (re.compile(r"\b(%s) (?:less|fewer) than (%s)\b" % (_NUM, _NUM)), "from"),
]

_FILLER = frozenset("""
what whats is are does do did will would could can you u ya please pls plz tell me us
calculate calc compute solve evaluate simplify work out figure find answer result value equal
equals how much quick quickly question hey hi hello ok okay so um uh hmm just exactly real really
actually again mentally in your head for this that problem math maths sum equation homework help
with i need want know wondering was if get be thanks thank thx ty lol haha then now right the
quickie kindly someone anyone wonder curious im am trying check by hand mind many
""".split())

# Clauses whose only expression is a well-known name, not a sum to work out.
_IDIOMS = ("9/11", "24/7", "50/50", "20/20", "7/11", "4/20", "60/40", "80/20", "70/30", "4x4", "2x4",
           "4x2", "6x6", "1/2/3")

_TOKEN = re.compile(r"\s*(?:(\d+ \d+/\d+(?![\d/])|\d+/\d+(?![\d/])|\d*\.\d+|\d+)|([-+*/^()%])|([a-z]+)|(\S))")


_CONTRACTIONS = (("n't", " not"), ("'m", " am"), ("'s", " is"), ("'re", " are"), ("'ll", " will"),
                 ("'ve", " have"), ("'d", " would"))


def expand_contractions(s):
    """"what's" -> "what is", "i'm" -> "i am" (lowercase text with straight apostrophes)."""
    for a, b in _CONTRACTIONS:
        s = s.replace(a, b)
    return s


def _clean(raw):
    s = raw.lower()
    for a, b in (("×", " x "), ("✕", " x "), ("÷", " / "), ("−", "-"), ("–", "-"), ("²", "^2"),
                 ("³", "^3"), ("√", " sqrt "), ("**", "^"), ("’", "'"), ("‘", "'"), ("“", '"'),
                 ("”", '"')):
        s = s.replace(a, b)
    s = " ".join(expand_contractions(s).split())
    s = re.sub(r"(?<![\d.])(\d{1,3})((?:,\d{3})+)(?![\d])", lambda m: m.group(0).replace(",", ""), s)
    return s


def _money(s):
    m = re.search(r"([$£€])\s?\d", s)
    sym = m.group(1) if m else ""
    s = re.sub(r"[$£€]\s?(?=\d)", "", s)
    w = re.search(r"\d\s?(dollars|bucks|euros)\b", s)
    if w:
        sym = sym or ("€" if w.group(1) == "euros" else "$")
        s = re.sub(r"(?<=\d)\s?(?:dollars|bucks|euros)\b", "", s)
    return sym, s


def prepare(raw):
    """(money symbol, rewritten lowercase text) for one clause."""
    s = _clean(raw)
    money, s = _money(s)
    s = words_to_digits(s)
    for rx, rep in _SUBS:
        s = rx.sub(rep, s)
    return money, " ".join(s.split())


# ---------------------------------------------------------------- parsing

class _Parser(object):
    def __init__(self, tokens):
        self.toks = tokens
        self.i = 0

    def peek(self):
        return self.toks[self.i] if self.i < len(self.toks) else None

    def take(self):
        t = self.toks[self.i]
        self.i += 1
        return t

    def expr(self):
        node = self.term()
        while self.peek() in ("+", "-"):
            op = self.take()
            node = Op(op, node, self.term())
        return node

    def term(self):
        node = self.unary()
        while True:
            t = self.peek()
            if t in ("*", "/"):
                self.take()
                node = Op(t, node, self.unary())
            elif t == "of" and _fraction_like(node):
                self.take()
                node = Op("of", node, self.unary())
            elif t == "(" or isinstance(t, Num) and isinstance(node, Op) and node.paren:
                node = Op("*", node, self.unary())
            else:
                return node

    def unary(self):
        if self.peek() == "-":
            self.take()
            return Op("neg", self.unary())
        if self.peek() == "+":
            self.take()
            return self.unary()
        return self.power()

    def power(self):
        base = self.postfix()
        if self.peek() == "^":
            self.take()
            return Op("^", base, self.unary())
        return base

    def postfix(self):
        node = self.atom()
        while self.peek() == "%":
            self.take()
            node = Op("pct", node)
        return node

    def atom(self):
        t = self.peek()
        if isinstance(t, Num):
            self.take()
            return t
        if t == "(":
            self.take()
            node = self.expr()
            if self.peek() != ")":
                raise ValueError("unclosed bracket")
            self.take()
            if isinstance(node, Op):
                node.paren = True
            return node
        if t in ("sqrt", "cbrt"):
            self.take()
            return Op(t, self.unary())
        raise ValueError("unexpected %r" % (t,))


def _fraction_like(node):
    if isinstance(node, Num):
        return node.frac
    return node.op == "pct" or (node.op == "/" and isinstance(node.a, Num) and isinstance(node.b, Num))


def _num(text):
    frac = "/" in text
    if " " in text:
        whole, part = text.split(" ", 1)
        return Num(Q.parse(whole) + Q.parse(part), text, True)
    return Num(Q.parse(text), text, frac)


def tokenize(s):
    """Numbers become Num, operators stay strings, words stay strings; None on a stray symbol."""
    toks = []
    for m in _TOKEN.finditer(s):
        num, op, word, other = m.groups()
        if num and re.search(r"/0+$", num):
            top, _, bottom = num.rpartition("/")
            toks.extend((_num(top), "/", _num(bottom)))
        elif num:
            toks.append(_num(num))
        elif op:
            toks.append(op)
        elif word:
            toks.append(word)
        elif other in "?!.,:;=\"'":
            continue
        else:
            return None
    return toks


def _split_fillers(toks):
    """(math tokens, ok): drop filler words; any other word means this is not a sum."""
    out = []
    for t in toks:
        if isinstance(t, str) and t.isalpha() and t not in ("of", "sqrt", "cbrt", "x"):
            if t in _FILLER:
                continue
            return None
        out.append(t)
    return out


def parse_expression(s):
    """The tree for an expression string like '12 * 8' (fillers already removed), or None."""
    toks = tokenize(s)
    if toks is None:
        return None
    toks = _split_fillers(toks)
    if not toks:
        return None
    p = _Parser(toks)
    try:
        tree = p.expr()
    except (ValueError, IndexError, ZeroDivisionError):
        return None
    if p.i != len(toks):
        return None
    return tree


# ---------------------------------------------------------------- evaluation

def _lift(v):
    return float(v) if isinstance(v, Q) else v


def _pow(a, b):
    if isinstance(a, Q) and isinstance(b, Q) and b.is_int():
        k = b.n
        if a.n == 0 and k < 0:
            raise Undefined("zero to a negative power")
        size = abs(k) * max(math.log10(abs(a.n)) if a.n else 0, math.log10(a.d))
        if abs(k) <= 2000 and size <= 30:
            return a.pow_int(k)
        if a.n == 0:
            return ZERO
        lg = k * (math.log10(abs(a.n)) - math.log10(a.d)) if a.n else 0
        if lg > 300:
            raise TooBig()
        return float(a) ** k
    fa, fb = _lift(a), _lift(b)
    if fa < 0:
        raise Undefined("negative base")
    try:
        r = fa ** fb
    except OverflowError:
        raise TooBig()
    if isinstance(b, Q) and isinstance(a, Q) and b.d in (2, 3) and not isinstance(r, complex):
        root = _root(a, b.d)
        if isinstance(root, Q):
            return root.pow_int(b.n)
    return r


def _root(v, k):
    if isinstance(v, Q):
        if v.n < 0 and k % 2 == 0:
            raise Undefined("even root of a negative")
        rn = isqrt_exact(v.n) if k == 2 else iroot_exact(v.n, k)
        rd = isqrt_exact(v.d) if k == 2 else iroot_exact(v.d, k)
        if rn is not None and rd is not None:
            return Q(rn, rd)
        x = float(v)
    else:
        x = v
        if x < 0 and k % 2 == 0:
            raise Undefined("even root of a negative")
    return math.copysign(abs(x) ** (1.0 / k), x)


def evaluate(node, steps=None):
    """The value of a tree (Q, or float when inexact). Appends (op, a, b, result) to steps."""
    if isinstance(node, Num):
        return node.value
    if node.op == "neg":
        v = evaluate(node.a, steps)
        return -v
    if node.op == "pct":
        v = evaluate(node.a, steps)
        return v / Q(100) if isinstance(v, Q) else v / 100.0
    if node.op in ("sqrt", "cbrt"):
        v = evaluate(node.a, steps)
        r = _root(v, 2 if node.op == "sqrt" else 3)
        if steps is not None:
            steps.append((node.op, v, None, r))
        return r
    a = evaluate(node.a, steps)
    b = evaluate(node.b, steps)
    op = node.op
    if op == "^":
        r = _pow(a, b)
    elif isinstance(a, Q) and isinstance(b, Q):
        if op == "+":
            r = a + b
        elif op == "-":
            r = a - b
        elif op in ("*", "of"):
            r = a * b
        else:
            if b.n == 0:
                raise Undefined("division by zero")
            r = a / b
    else:
        fa, fb = _lift(a), _lift(b)
        if op == "+":
            r = fa + fb
        elif op == "-":
            r = fa - fb
        elif op in ("*", "of"):
            r = fa * fb
        else:
            if fb == 0:
                raise Undefined("division by zero")
            r = fa / fb
    if steps is not None:
        steps.append((op, a, b, r))
    return r


def count_ops(node):
    if isinstance(node, Num):
        return 0
    return 1 + count_ops(node.a) + (count_ops(node.b) if node.b is not None else 0)


def nums_in(node):
    if isinstance(node, Num):
        return [node]
    out = nums_in(node.a)
    if node.b is not None:
        out += nums_in(node.b)
    return out


# ---------------------------------------------------------------- clause analysis

_PCT = r"(%s) ?%%" % _NUM
_PCT_WORD = r"(?:%|percent|percentage)"

_SPECIAL = [
    ("pct_what", re.compile(r"\bwhat %s of (%s) is (%s)\b" % (_PCT_WORD, _NUM, _NUM)), (2, 1)),
    ("pct_what", re.compile(r"\bwhat %s is (%s) (?:of|out of) (%s)\b" % (_PCT_WORD, _NUM, _NUM)), (1, 2)),
    ("pct_what", re.compile(r"\b(%s) is what %s (?:of|out of) (%s)\b" % (_NUM, _PCT_WORD, _NUM)), (1, 2)),
    ("pct_what", re.compile(r"\b(%s) (?:out of|/) (%s) (?:as an? |in |into an? |to an? )%s(?!\w)"
                            % (_NUM, _NUM, _PCT_WORD)), (1, 2)),
    ("pct_what", re.compile(r"\b(%s) out of (%s) is what %s(?!\w)" % (_NUM, _NUM, _PCT_WORD)), (1, 2)),
    ("pct_change", re.compile(r"(?<!\w)%s (increase|decrease|change|difference|drop|rise|growth) (?:from|between) "
                              r"(%s) (?:to|and) (%s)\b" % (_PCT_WORD, _NUM, _NUM)), (2, 3)),
    ("pct_change", re.compile(r"\b(?:from )?(%s) to (%s) (?:is )?(?:an? )?(?:what )?%s (increase|decrease|change)\b"
                              % (_NUM, _NUM, _PCT_WORD)), (1, 2)),
    ("pct_change", re.compile(r"\bby what %s (?:does|did|is|do) (?:it )?(?:go )?(?:up |down |increase |decrease |change )?"
                              r"(?:from )?(%s) to (%s)\b" % (_PCT_WORD, _NUM, _NUM)), (1, 2)),
    ("discount", re.compile(r"\b%s off (?:of |on )?(%s)\b" % (_PCT, _NUM)), (2, 1)),
    ("discount", re.compile(r"\b%s discount (?:on|off|from|of) (%s)\b" % (_PCT, _NUM)), (2, 1)),
    ("discount", re.compile(r"\b(%s) (?:with|at|minus|less|and|after) (?:a )?%s (?:off|discount)\b" % (_NUM, _PCT)),
     (1, 2)),
    ("discount", re.compile(r"\btake %s off (%s)\b" % (_PCT, _NUM)), (2, 1)),
    ("tip", re.compile(r"\b(?:an? )?%s tip (?:on|for|of) (?:an? |the |my )?(%s)\b" % (_PCT, _NUM)), (2, 1)),
    ("tip", re.compile(r"\btip(?:ping)? (?:of )?%s (?:on|for) (?:an? |the |my )?(%s)\b" % (_PCT, _NUM)), (2, 1)),
    ("markup", re.compile(r"\b(?:increase|raise) (%s) by %s" % (_NUM, _PCT)), (1, 2)),
    ("markup", re.compile(r"\b(%s) (?:increased|raised) by %s" % (_NUM, _PCT)), (1, 2)),
    ("markup", re.compile(r"\b(%s) ?\+ ?%s" % (_NUM, _PCT)), (1, 2)),
    ("markup", re.compile(r"\badd %s to (%s)\b" % (_PCT, _NUM)), (2, 1)),
    ("markup", re.compile(r"\b%s more than (%s)\b" % (_PCT, _NUM)), (2, 1)),
    ("reduce", re.compile(r"\b(?:decrease|reduce|lower|cut) (%s) by %s" % (_NUM, _PCT)), (1, 2)),
    ("reduce", re.compile(r"\b(%s) (?:decreased|reduced|lowered|cut) by %s" % (_NUM, _PCT)), (1, 2)),
    ("reduce", re.compile(r"\b(%s) ?- ?%s" % (_NUM, _PCT)), (1, 2)),
    ("reduce", re.compile(r"\b%s less than (%s)\b" % (_PCT, _NUM)), (2, 1)),
]

_STATS = re.compile(r"\b(?:the )?(average|mean|median|mode|range) (?:of|for) (?:the numbers? )?" + _LIST)
_DIFF = re.compile(r"\b(?:the )?difference (?:between|of) (%s) and (%s)\b" % (_NUM, _NUM))
_COMPARE = [
    re.compile(r"^(?:which|what) (?:number |fraction |one )?is (bigger|larger|greater|more|higher|smaller|less|"
               r"lower)(?: number)?,? (%s) or (%s)$" % (_NUM, _NUM)),
    re.compile(r"^(?:is|are) (%s) (bigger|larger|greater|more|higher|smaller|less|lower) than (%s)$" % (_NUM, _NUM)),
    re.compile(r"^(?:which|what) is (bigger|larger|greater|more|higher|smaller|less|lower),? (%s) or (%s)$"
               % (_NUM, _NUM)),
]
_CONVERT = [
    re.compile(r"\b(?:convert |change |turn |write )?(%s ?%%?) (?:as an?|to an?|into an?|in|to|into) "
               r"(decimal|fraction|percent|percentage|%%)(?: form)?(?!\w)" % _NUM),
]
_EQ_SPLIT = re.compile(r"\s(?:is equal to|equal to|equals|equal|=|makes|make)\s")
_LEAD_STRIP = re.compile(r"^(?:(?:hey|hi|hello|ok|okay|so|um|quick question|question|please)\s*,?\s*)+")
_TAIL_STRIP = re.compile(r"\s*(?:=\s*\??|equals?\s*(?:what)?|equal to\s*(?:what)?|is equal to(?: what)?)?\s*[?!.]*\s*$")
_HOW = re.compile(r"^(?:how (?:do|would|can|should|could) (?:i|you|we|one)|how to)\b")


def _q(text):
    return _num(text).value


_SCORE_PAIR = re.compile(r"(?<![\d./])(\d+(?:\.\d+)?) ?(?:out of|/) ?(\d+(?:\.\d+)?)(?![\d/])")
_SCORE_ASK = re.compile(
    r"\bwhat (?:%|percentage) (?:is|would be|does|do|did) (?:that|this|it)\b"
    r"|\bwhat (?:is|would be|does|was) (?:that|this|it|my (?:score|grade|mark|result)) (?:be |come to )?"
    r"(?:as an? |in |into )?(?:%|percentage)(?!\w)"
    r"|\bwhat (?:%|percentage) (?:did|do|would|will) i (?:get|score|have)\b"
    r"|\bhow many (?:%|percent) (?:is|would be) (?:that|this|it)\b"
    r"|\bwhat is my (?:%|percentage)(?!\w)"
    r"|\b(?:convert|turn|change) (?:that|this|it) (?:in)?to an? (?:%|percentage)(?!\w)")


def story_percent(raw):
    """'I got 45 out of 50 on my test. What percentage is that?' -> pct_what (45, 50), or None.

    The message needs exactly one 'N out of M' (or N/M) pair and one of the asks in _SCORE_ASK, so
    numbers elsewhere in the story never count."""
    _, s = prepare(raw)
    if not _SCORE_ASK.search(s):
        return None
    pairs = _SCORE_PAIR.findall(s)
    if len(pairs) != 1:
        return None
    part, whole = _q(pairs[0][0]), _q(pairs[0][1])
    if whole == ZERO or part > whole:
        return None
    return Result("pct_what", nums=(part, whole), extra="out of")


def _list_values(text):
    parts = re.split(r", ?and |, ?| and | & ", text)
    return [_q(p.strip()) for p in parts if p.strip()]


def _only_fillers(text):
    words = re.findall(r"[a-z]+", text)
    return all(w in _FILLER for w in words)


def _rest(s, m):
    """The clause with the matched span removed; the ask matches only when the rest is filler."""
    return s[:m.start()] + " " + s[m.end():]


def analyze(raw):
    """A Result for one clause, or None when the clause is not an arithmetic ask."""
    cleaned = _clean(raw)
    # "7-eleven", "9-to-5", "covid-19" and dates like 12/25/2024 are names, not sums
    if re.search(r"\d-[a-z]|[a-z]-\d|\d/\d+/\d", cleaned):
        return None
    money, s = prepare(raw)
    if not re.search(r"\d", s):
        return None
    s = _LEAD_STRIP.sub("", s)
    how = bool(_HOW.match(s))
    s = _TAIL_STRIP.sub("", s).strip()
    s = re.sub(r"\b(?:the )?(?:answer|result|value|solution) (?:to|of|for)\b", " ", s)
    s = re.sub(r"\bwhat do you get (?:if|when) you\b|\bwhat do i get (?:if|when) i\b", " ", s)
    s = " ".join(s.split())
    res = _analyze(s)
    if res is not None and res.kind in ("calc", "convert") and _idiom(res.tree, cleaned):
        return None
    if res is not None:
        res.how = how
        res.money = money
    return res


def _analyze(s):
    for kind, rx, (ia, ib) in _SPECIAL:
        m = rx.search(s)
        if m and _only_fillers(_rest(s, m)):
            return Result(kind, nums=(_q(m.group(ia)), _q(m.group(ib))), extra=m)
    m = _STATS.search(s)
    if m and _only_fillers(_rest(s, m)):
        vals = _list_values(m.group(2))
        return Result("stats", nums=tuple(vals), extra=m.group(1))
    m = _DIFF.search(s)
    if m and _only_fillers(_rest(s, m)):
        return Result("difference", nums=(_q(m.group(1)), _q(m.group(2))))
    for rx in _COMPARE:
        m = rx.search(s)
        if m:
            g = m.groups()
            if g[0] in ("bigger", "larger", "greater", "more", "higher", "smaller", "less", "lower"):
                word, a, b = g
                return Result("compare", nums=(_q(a), _q(b)), extra=(word, a, b, "which"))
            a, word, b = g
            return Result("compare", nums=(_q(a), _q(b)), extra=(word, a, b, "is"))
    for rx in _CONVERT:
        m = rx.search(s)
        if m and _only_fillers(_rest(s, m)):
            src = m.group(1).replace(" %", "%")
            target = m.group(2)
            target = "percent" if target in ("percentage", "%") else target
            val = _q(src.rstrip("%")) / Q(100) if src.endswith("%") else _q(src)
            return Result("convert", value=val, extra=(src, target))
    for kind, rx in _FORM_KINDS:
        m = rx.search(s)
        if m and _only_fillers(_rest(s, m)):
            expr = _form_expr(kind, m)
            tree = parse_expression(expr)
            if tree is not None:
                r = _calc(tree)
                if r is not None:
                    r.extra = kind
                return r
    # "is 7 x 8 = 56", "does 6 times 7 equal 42", "7 x 8 = 56"
    parts = _EQ_SPLIT.split(" " + s + " ")
    if len(parts) == 2 and parts[1].strip():
        lhs = re.sub(r"^\s*(?:is it true that|is|does|do|so)\b", " ", parts[0])
        rhs = parts[1].strip()
        if re.fullmatch(r"-?" + _NUM, rhs):
            tree = parse_expression(lhs)
            if tree is not None and count_ops(tree) >= 1:
                try:
                    v = evaluate(tree)
                except (Undefined, TooBig, ZeroDivisionError, OverflowError):
                    return None
                claimed = _q(rhs.lstrip("-"))
                if rhs.startswith("-"):
                    claimed = -claimed
                return Result("check", tree=tree, value=v, nums=(claimed,))
        return None
    s2 = re.sub(r"\bwhat does (.+) (?:equal|make|come to|give)$", r"\1", s)
    s2 = re.sub(r"\bhow much (?:does|do) (.+) (?:equal|make|come to)$", r"\1", s2)
    s2 = re.sub(r"^(?:what|how much) is (.+) (?:equal to|in total|altogether|all together)$", r"\1", s2)
    tree = parse_expression(s2)
    if tree is None:
        return None
    if isinstance(tree, Num):
        if tree.frac and " " not in tree.text:
            return Result("convert", tree=tree, value=tree.value, extra=(tree.text, "decimal"))
        return None
    if tree.op == "pct" and isinstance(tree.a, Num):
        return Result("convert", tree=tree, value=tree.a.value / Q(100), extra=(tree.a.text + "%", "decimal"))
    return _calc(tree)


_FORM_KINDS = [(kind_of, rx) for rx, kind_of in _FORMS]


def _form_expr(kind, m):
    g = m.groups()
    if kind in ("sum", "add_list"):
        return " + ".join(re.split(r", ?and |, ?| and | & ", g[0]))
    if kind == "product":
        return " * ".join(re.split(r", ?and |, ?| and | & ", g[0]))
    if kind == "quotient" or kind == "divide":
        return "%s / %s" % (g[0], g[1])
    if kind == "add_to":
        return "%s + %s" % (g[1], g[0])
    if kind == "from":
        return "%s - %s" % (g[1], g[0])
    if kind == "minus":
        return "%s - %s" % (g[0], g[1])
    if kind == "times":
        return "%s * %s" % (g[0], g[1])
    return ""


def _idiom(tree, cleaned):
    """True for a one-step sum that is really a name written in digits: '9/11', '24/7', 'a 4x4'."""
    if tree is None or count_ops(tree) > 1:
        return False
    for idiom in _IDIOMS:
        if re.search(r"(?<![\d/.])" + re.escape(idiom) + r"(?![\d/.])", cleaned):
            return True
    return False


def _calc(tree):
    steps = []
    try:
        v = evaluate(tree, steps)
    except Undefined as e:
        return Result("undefined", tree=tree, extra=str(e))
    except (TooBig, OverflowError):
        return None
    except ZeroDivisionError:
        return Result("undefined", tree=tree, extra="division by zero")
    if isinstance(v, complex):
        return None
    r = Result("calc", tree=tree, value=v)
    r.nums = tuple(steps)
    return r


def render(node, top=True):
    """The expression in plain symbols: '12 × 8', '(3 + 4) × 2', '√81', '2^10', '20% of 150'."""
    if isinstance(node, Num):
        return node.text if node.frac or "." in node.text else _int_text(node.text)
    op = node.op
    if op == "neg":
        return "-" + render(node.a, False)
    if op == "pct":
        return render(node.a, False) + "%"
    if op == "sqrt":
        return "√" + render(node.a, False)
    if op == "cbrt":
        return "∛" + render(node.a, False)
    sym = {"+": " + ", "-": " - ", "*": " × ", "/": " ÷ ", "^": "^", "of": " of "}[op]
    a = render(node.a, False)
    b = render(node.b, False)
    text = a + sym + b
    if node.paren and not top:
        text = "(" + text + ")"
    return text


def _int_text(t):
    try:
        n = int(t)
    except ValueError:
        return t
    return "{:,}".format(n) if n >= 10000 else str(n)


def value_text(v, prefer_fraction=False):
    return fmt(v, prefer_fraction)
