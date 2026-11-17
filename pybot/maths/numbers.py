"""Exact rationals, number words and number formatting for the arithmetic module.

Q is a small exact rational (n/d in lowest terms, d > 0) so "1/2 + 1/4" is 3/4 and
"0.1 + 0.2" is 0.3, never 0.30000000000000004. Irrational results (most square roots,
fractional powers) are plain floats; fmt() marks those "about".

words_to_digits() turns spelled numbers into digits before parsing: "twelve times eight" ->
"12 times 8", "one hundred and five" -> "105", "a dozen" -> "12". It leaves "a" and "an" alone
unless a scale word follows ("a hundred"), and keeps "and" that joins two separate numbers
("two and three" -> "2 and 3")."""

import math
import re


class Q(object):
    """An exact rational n/d in lowest terms with d > 0."""

    __slots__ = ("n", "d")

    def __init__(self, n, d=1):
        if d == 0:
            raise ZeroDivisionError("zero denominator")
        if d < 0:
            n, d = -n, -d
        g = math.gcd(n, d)
        if g > 1:
            n, d = n // g, d // g
        self.n = n
        self.d = d

    @classmethod
    def parse(cls, text):
        """'12', '3.5', '.25', '3/4' -> Q."""
        text = text.replace(",", "")
        if "/" in text:
            a, b = text.split("/", 1)
            return cls(int(a), int(b))
        if "." in text:
            whole, frac = text.split(".", 1)
            scale = 10 ** len(frac)
            return cls(int(whole or "0") * scale + int(frac or "0"), scale)
        return cls(int(text))

    def is_int(self):
        return self.d == 1

    def __float__(self):
        return self.n / self.d

    def __neg__(self):
        return Q(-self.n, self.d)

    def __abs__(self):
        return Q(abs(self.n), self.d)

    def __add__(self, o):
        return Q(self.n * o.d + o.n * self.d, self.d * o.d)

    def __sub__(self, o):
        return Q(self.n * o.d - o.n * self.d, self.d * o.d)

    def __mul__(self, o):
        return Q(self.n * o.n, self.d * o.d)

    def __truediv__(self, o):
        if o.n == 0:
            raise ZeroDivisionError("division by zero")
        return Q(self.n * o.d, self.d * o.n)

    def pow_int(self, k):
        if k >= 0:
            return Q(self.n ** k, self.d ** k)
        if self.n == 0:
            raise ZeroDivisionError("zero to a negative power")
        return Q(self.d ** -k, self.n ** -k)

    def _key(self, o):
        return self.n * o.d, o.n * self.d

    def __eq__(self, o):
        return isinstance(o, Q) and self.n == o.n and self.d == o.d

    def __ne__(self, o):
        return not self.__eq__(o)

    def __lt__(self, o):
        a, b = self._key(o)
        return a < b

    def __le__(self, o):
        a, b = self._key(o)
        return a <= b

    def __gt__(self, o):
        a, b = self._key(o)
        return a > b

    def __ge__(self, o):
        a, b = self._key(o)
        return a >= b

    def __hash__(self):
        return hash((self.n, self.d))

    def __repr__(self):
        return "Q(%d, %d)" % (self.n, self.d)


ZERO = Q(0)
ONE = Q(1)


def to_float(v):
    return float(v)


def isqrt_exact(n):
    """The integer square root of n when n is a perfect square, else None."""
    if n < 0:
        return None
    r = math.isqrt(n) if hasattr(math, "isqrt") else int(math.sqrt(n))
    while r * r > n:
        r -= 1
    while (r + 1) * (r + 1) <= n:
        r += 1
    return r if r * r == n else None


def iroot_exact(n, k):
    """The integer k-th root of n (n may be negative for odd k) when exact, else None."""
    if n < 0:
        if k % 2 == 0:
            return None
        r = iroot_exact(-n, k)
        return -r if r is not None else None
    r = int(round(n ** (1.0 / k)))
    for c in (r - 1, r, r + 1):
        if c >= 0 and c ** k == n:
            return c
    return None


# ---------------------------------------------------------------- formatting

def fmt_int(n):
    """12345 -> '12,345'; 2024 -> '2024' (four-digit numbers read like years, so no comma)."""
    return "{:,}".format(n) if abs(n) >= 10000 else str(n)


def _terminating(q):
    """Number of decimal places when q has a finite decimal form, else None."""
    d = q.d
    twos = fives = 0
    while d % 2 == 0:
        d //= 2
        twos += 1
    while d % 5 == 0:
        d //= 5
        fives += 1
    return max(twos, fives) if d == 1 else None


def fmt_decimal(x, places=2):
    """A float rounded to `places` decimals with trailing zeros dropped: 7.0710 -> '7.07'."""
    s = "{:,.{p}f}".format(x, p=places)
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def fmt_frac(q, mixed=True):
    """Q(11, 8) -> '1 3/8' (or '11/8' with mixed=False); integers print plainly."""
    if q.d == 1:
        return fmt_int(q.n)
    sign = "-" if q.n < 0 else ""
    n = abs(q.n)
    if mixed and n > q.d:
        return "%s%d %d/%d" % (sign, n // q.d, n % q.d, q.d)
    return "%s%d/%d" % (sign, n, q.d)


def fmt(v, prefer_fraction=False):
    """(text, exact) for a result: Q -> '96', '2.5', '3/8'; float -> '7.07' with exact False.

    Non-terminating rationals print as a fraction when prefer_fraction, else as a rounded
    decimal with exact False (the caller adds the fraction: 'about 3.33, or 3 1/3')."""
    if isinstance(v, float):
        if v != v or v in (float("inf"), float("-inf")):
            return "", False
        if abs(v) >= 1e15 or (v != 0 and abs(v) < 1e-4):
            return sci(v), False
        places = 2 if abs(v) >= 1 else 3
        return fmt_decimal(v, places), False
    if v.d == 1:
        return fmt_int(v.n), True
    places = _terminating(v)
    if prefer_fraction:
        return fmt_frac(v), True
    if places is not None and places <= 6:
        whole = abs(v.n) // v.d
        frac = abs(v.n) % v.d * 10 ** places // v.d
        sign = "-" if v.n < 0 else ""
        return "%s%s.%s" % (sign, fmt_int(whole), str(frac).rjust(places, "0")), True
    x = float(v)
    places = 2 if abs(x) >= 1 else 3
    return fmt_decimal(x, places), False


def sci(x):
    """1.0715e301 -> 'about 1.07 x 10^301' style text without the 'about'."""
    if x == 0:
        return "0"
    e = int(math.floor(math.log10(abs(x))))
    m = x / 10 ** e
    if abs(m) >= 9.995:
        m /= 10
        e += 1
    return "%s × 10^%d" % (fmt_decimal(m, 2), e)


def digits_of(n):
    return len(str(abs(n)))


# ---------------------------------------------------------------- number words

UNITS = {"zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
         "eight": 8, "nine": 9}
TEENS = {"ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
         "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19}
TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fourty": 40, "fifty": 50, "sixty": 60,
        "seventy": 70, "eighty": 80, "ninety": 90}
SCALES = {"thousand": 1000, "million": 10 ** 6, "billion": 10 ** 9}
_ALL = set(UNITS) | set(TEENS) | set(TENS) | set(SCALES) | {"hundred", "dozen"}
NUMBER_WORDS = frozenset(_ALL)

_WORD = "(?:%s)" % "|".join(sorted(_ALL, key=lambda w: (-len(w), w)))
_RUN = re.compile(r"\b(?:(?:a|an) (?=(?:hundred|thousand|million|billion|dozen)\b))?%s"
                  r"(?:(?: |-| and )%s)*\b" % (_WORD, _WORD))


def _kind(w):
    if w in UNITS:
        return "unit"
    if w in TEENS:
        return "teen"
    if w in TENS:
        return "ten"
    if w == "hundred":
        return "hundred"
    if w == "dozen":
        return "dozen"
    return "scale"


def _groups(words):
    """Split number words into numbers: ['twenty', 'five'] -> [25]; ['two', 'and', 'three'] ->
    [2, 'and', 3]. Returns a list of ints and literal 'and' strings."""
    out = []
    total = current = 0
    last = None
    started = False

    def flush():
        if started:
            out.append(total + current)

    i = 0
    while i < len(words):
        w = words[i]
        if w in ("a", "an"):
            # only reached before a scale word (the regex lookahead guarantees it)
            current = 1
            started = True
            last = "unit"
            i += 1
            continue
        if w == "and":
            nxt = words[i + 1] if i + 1 < len(words) else ""
            if last in ("hundred", "scale") and _kind(nxt) in ("unit", "teen", "ten"):
                i += 1
                continue
            flush()
            out.append("and")
            total = current = 0
            last = None
            started = False
            i += 1
            continue
        k = _kind(w)
        ok = (
            last is None
            or (k == "unit" and last in ("ten", "hundred", "scale"))
            or (k in ("teen", "ten") and last in ("hundred", "scale"))
            or (k == "hundred" and last in ("unit", "teen", "ten"))
            or (k == "dozen" and last in ("unit", "teen", "ten", None))
            or (k == "scale" and last in ("unit", "teen", "ten", "hundred", "dozen"))
        )
        if not ok:
            flush()
            total = current = 0
            last = None
            started = False
            continue
        started = True
        if k in ("unit", "teen", "ten"):
            current += (UNITS.get(w) if k == "unit" else TEENS.get(w) if k == "teen" else TENS[w])
        elif k == "hundred":
            current = (current or 1) * 100
        elif k == "dozen":
            current = (current or 1) * 12
        else:
            total += (current or 1) * SCALES[w]
            current = 0
        last = k
        i += 1
    flush()
    return out


def words_to_digits(text):
    """Replace spelled numbers in lowercase text with digits."""
    if not any(w in text for w in ("zero", "one", "two", "three", "four", "five", "six", "seven",
                                   "eight", "nine", "ten", "eleven", "twelve", "teen", "twenty",
                                   "thirty", "forty", "fourty", "fifty", "sixty", "seventy",
                                   "eighty", "ninety", "hundred", "thousand", "million",
                                   "billion", "dozen")):
        return text

    def repl(m):
        words = m.group(0).replace("-", " ").split()
        return " ".join(str(g) for g in _groups(words))

    return _RUN.sub(repl, text)
