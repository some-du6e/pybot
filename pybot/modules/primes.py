"""Prime checks, prime factors and prime lists: "Is 91 a prime number?", "is 2 prime or
composite?", "my kid's homework asks whether 51 is prime", "What are the prime factors of 84?",
"List the prime numbers up to 50", "the first 10 primes". Replies lead with the answer and show
the factor that decides it. The number and the word prime must sit together in one ask
("is N prime", "prime factors of N"), so "prime time", "a prime spot" and numbers elsewhere in a
story get nothing. pybot/modules/arithmetic.py leaves primes to this module."""

import re

from ..core.types import Candidate

SCORE = 0.95
_MAX_CHECK = 10 ** 12  # trial division up to 10**6: fast enough per reply
_MAX_LIST = 1000
_MAX_FIRST = 100

_N = r"(\d{1,3}(?:,\d{3})+|\d{1,13})"
_KIND = r"(prime|composite)"
_TAIL = r"(?:\s+numbers?)?(?:\s+or\s+(?:a\s+)?(?:prime|composite|not)(?:\s+numbers?)?)?"
_IS = re.compile(r"(?:^|[\s,.;:!?(\"'])(?:is|whether|if)\s+(?:the\s+number\s+)?" + _N
                 + r"\s+(?:is\s+)?(?:a\s+|an\s+)?" + _KIND + _TAIL + r"\s*(?=[?.!,;\"')]|$)", re.I)
_BARE = re.compile(r"^\s*" + _N + r"\s+(?:is\s+)?(?:a\s+)?" + _KIND + r"(?:\s+numbers?)?\s*\?", re.I)
_FACTORS = re.compile(r"prime\s+factor(?:s|ization|isation)?\s+(?:of|for)\s+(?:the\s+number\s+)?" + _N, re.I)
_UP_TO = re.compile(r"primes?(?:\s+numbers?)?\s+(?:up\s+to|under|below|less\s+than|smaller\s+than|from\s+1\s+to"
                    r"|from\s+one\s+to|between\s+1\s+and|to)\s+" + _N, re.I)
_FIRST = re.compile(r"first\s+(\d{1,3})\s+prime(?:\s+numbers?|s)", re.I)


def _int(s):
    return int(s.replace(",", ""))


def _fmt(n):
    return "{:,}".format(n) if n >= 10000 else str(n)


def _factor(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out.append(n)
    return out


def _primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"[:min(2, n + 1)]
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(2, n + 1) if sieve[i]]


def _listing(nums):
    words = [_fmt(n) for n in nums]
    if len(words) == 1:
        return words[0]
    return ", ".join(words[:-1]) + " and " + words[-1]


def _hint(n, d):
    if d == 2:
        return " Every even number bigger than 2 can be split in half, so none of them is prime."
    if d == 3:
        return " A quick test: its digits add up to %d, a multiple of 3, so 3 divides it." % sum(map(int, str(n)))
    if d == 5:
        return " Any number ending in 0 or 5 can be divided by 5."
    return ""


def check_reply(n, kind="prime"):
    if n == 0:
        return ("No, 0 isn't prime (or composite): it can be divided by every number, and primes are whole "
                "numbers above 1 with exactly two factors, 1 and themselves.")
    if n == 1:
        return ("No, 1 isn't prime. Primes need exactly two different factors, 1 and the number itself, but 1 has "
                "just one factor, so mathematicians leave it out of both groups: not prime and not composite. The "
                "first prime is 2.")
    if n == 2:
        return "Yes, 2 is prime, and it's the only even prime: every other even number can be divided by 2."
    fs = _factor(n)
    if len(fs) == 1:
        text = "Yes, %s is prime: nothing divides it evenly except 1 and itself." % _fmt(n)
        if kind == "composite":
            text = "No, %s isn't composite, it's prime: nothing divides it evenly except 1 and itself." % _fmt(n)
        if n > 100:
            text += " To check, you only need to try primes up to its square root, about %s." % _fmt(int(n ** 0.5))
        return text
    d = fs[0]
    lead = "Yes, %s is composite" % _fmt(n) if kind == "composite" else "No, %s isn't prime" % _fmt(n)
    text = "%s: %s = %s x %s." % (lead, _fmt(n), _fmt(d), _fmt(n // d))
    if len(fs) > 2:
        text = text[:-1] + ", and broken all the way down, %s = %s." % (_fmt(n), " x ".join(_fmt(f) for f in fs))
    return text + _hint(n, d)


def factors_reply(n):
    if n < 2:
        return "%d has no prime factors: prime factors only exist for whole numbers bigger than 1." % n
    fs = _factor(n)
    if len(fs) == 1:
        return "%s is prime, so its only prime factor is itself." % _fmt(n)
    powers = []
    for f in sorted(set(fs)):
        k = fs.count(f)
        powers.append(_fmt(f) if k == 1 else "%s^%d" % (_fmt(f), k))
    text = "%s = %s." % (_fmt(n), " x ".join(_fmt(f) for f in fs))
    if len(powers) < len(fs):
        text = text[:-1] + ", or %s in powers." % " x ".join(powers)
    return text + " Its distinct prime factors are %s." % _listing(sorted(set(fs)))


def upto_reply(n):
    ps = _primes_upto(n)
    if not ps:
        return "There are no prime numbers up to %d: the smallest prime is 2." % n
    if len(ps) <= 30:
        return "The prime numbers up to %s are %s: %d of them." % (_fmt(n), _listing(ps), len(ps))
    return ("There are %d prime numbers up to %s. The first ten are %s, and the largest is %s."
            % (len(ps), _fmt(n), _listing(ps[:10]), _fmt(ps[-1])))


def first_reply(k):
    ps = []
    n = 1
    while len(ps) < k:
        n += 1
        if all(n % p for p in ps if p * p <= n):
            ps.append(n)
    return "The first %d prime numbers are %s." % (k, _listing(ps))


class Primes(object):
    name = "primes"
    keywords = frozenset(("prime", "primes", "composite"))
    priority = 5

    def propose(self, turn, ctx):
        raw = turn.raw or ""
        if len(raw) > 400 or not re.search(r"\d", raw):
            return []
        m = _FACTORS.search(raw)
        if m:
            n = _int(m.group(1))
            if n <= _MAX_CHECK:
                return [Candidate(factors_reply(n), SCORE, self.name, "primes.factors")]
        m = _IS.search(raw) or _BARE.search(raw)
        if m:
            n = _int(m.group(1))
            if n <= _MAX_CHECK:
                return [Candidate(check_reply(n, m.group(2).lower()), SCORE, self.name, "primes.check")]
        m = _FIRST.search(raw)
        if m and 1 <= int(m.group(1)) <= _MAX_FIRST:
            return [Candidate(first_reply(int(m.group(1))), SCORE, self.name, "primes.first")]
        m = _UP_TO.search(raw)
        if m and 2 <= _int(m.group(1)) <= _MAX_LIST:
            return [Candidate(upto_reply(_int(m.group(1))), SCORE, self.name, "primes.upto")]
        return []


MODULE = Primes()
