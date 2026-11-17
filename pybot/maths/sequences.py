"""Counting requests and number patterns for the arithmetic module.

count_reply(text) answers "count to 20", "count from 5 to 15", "count by 5s", "count backwards
from 10", "count the even numbers up to 20" and "count to 10 in Spanish". pattern_reply(text)
finds a run of three or more numbers ("2, 4, 6, 8", "1, 2, 4, 8, ?", "5, 10, __, 20") next to a
pattern cue and names the rule: a constant gap, a constant ratio, square, cube or triangular
numbers, Fibonacci-style sums, gaps that grow steadily, primes, or two patterns taking turns.
neighbor_reply(text) answers "what comes after 99?" and "what number is between 7 and 9?".

Every reply here needs the words around the numbers to be filler (_FILLER below), so "my kids
are 2, 4 and 6" or "I can count on you" stay silent."""

import re

from .calc import _FILLER as _CALC_FILLER, expand_contractions
from .numbers import Q, fmt, fmt_int, isqrt_exact, iroot_exact, words_to_digits

_COUNT_FILLER = _CALC_FILLER | frozenset("""
to learn learning together loud let us lets practice practise show teach all way the numbers
slowly with up please count counting want start begin beginning help me now just for out and
going could kindly would like
""".split())

_SEQ_FILLER = _CALC_FILLER | frozenset("""
next number numbers pattern patterns sequence series term terms comes come coming missing continue
complete completes fill blank blanks rule rules find figure out which after following follows goes go
here there trying to a an in of this these that it list puzzle give show look at for and or on
logic spot guess solve should would could might be the next one ones up following any idea ideas
clue thoughts think sure explain why stuck hint
""".split())

_PLURAL_STEPS = {"twos": 2, "threes": 3, "fours": 4, "fives": 5, "sixes": 6, "sevens": 7, "eights": 8,
                 "nines": 9, "tens": 10, "elevens": 11, "twelves": 12, "twenties": 20, "twenty fives": 25,
                 "fifties": 50, "hundreds": 100}

LANGUAGES = {
    "spanish": "uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince "
               "dieciséis diecisiete dieciocho diecinueve veinte",
    "french": "un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize "
              "dix-sept dix-huit dix-neuf vingt",
    "german": "eins zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn vierzehn "
              "fünfzehn sechzehn siebzehn achtzehn neunzehn zwanzig",
    "italian": "uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici "
               "quindici sedici diciassette diciotto diciannove venti",
    "portuguese": "um dois três quatro cinco seis sete oito nove dez",
    "japanese": "ichi ni san shi go roku shichi hachi kyū jū",
    "mandarin": "yī èr sān sì wǔ liù qī bā jiǔ shí",
    "hindi": "ek do teen chaar paanch chhah saat aath nau das",
}
LANGUAGES["chinese"] = LANGUAGES["mandarin"]
_LANG_NOTES = {
    "japanese": " Four and seven also have the forms yon and nana.",
    "mandarin": " Those are pinyin, with the tone marks; the characters are 一 二 三 四 五 六 七 八 九 十.",
    "chinese": " That's Mandarin in pinyin; the characters are 一 二 三 四 五 六 七 八 九 十.",
}


def _prep(text):
    s = expand_contractions(text.lower().replace("’", "'").replace("…", " ... "))
    for word, n in sorted(_PLURAL_STEPS.items(), key=lambda kv: -len(kv[0])):
        s = re.sub(r"\b%s\b" % word, "%ds" % n, s)
    return words_to_digits(s)


def _only(words, allowed):
    return all(w in allowed for w in words)


def _words(text):
    return re.findall(r"[a-z]+", text)


# ---------------------------------------------------------------- counting

_COUNT = re.compile(
    r"\b(?:skip )?count(?:ing)?\b"
    r"(?: (?P<dir>backwards|backward|back|down|up))?"
    r"(?: (?:the )?(?P<parity>even|odd)(?: numbers)?)?"
    r"(?: (?:from|starting (?:at|from|with)) (?P<start>\d+))?"
    r"(?: (?:in|by) (?P<step1>\d+)'?s?)?"
    r"(?: (?:up )?(?:to|until|till|through) (?P<end>\d+))?"
    r"(?: (?:in|by) (?P<step2>\d+)'?s?)?"
    r"(?: (?:in|by) (?P<parity2>evens|odds))?"
    r"(?: (?:from|starting (?:at|from|with)) (?P<start2>\d+))?"
    r"(?: (?:down )?to (?P<end2>\d+))?"
    r"(?: in (?P<lang>[a-z]+))?")


def _list(nums):
    return ", ".join(fmt_int(n) for n in nums)


def count_reply(text):
    s = _prep(text)
    if "count" not in s:
        return ""
    for clause in re.split(r"(?<=[.!?])\s+|\s*[;:]\s*", s):
        out = _count_clause(clause.strip(" ?!.,"))
        if out:
            return out
    return ""


def _count_clause(clause):
    m = _COUNT.search(clause)
    if not m:
        return ""
    rest = _words(clause[:m.start()] + " " + clause[m.end():])
    if not _only(rest, _COUNT_FILLER):
        return ""
    g = m.groupdict()
    start = g["start"] or g["start2"]
    end = g["end"] or g["end2"]
    step = g["step1"] or g["step2"]
    parity = g["parity"] or ({"evens": "even", "odds": "odd"}.get(g["parity2"]) if g["parity2"] else None)
    down = g["dir"] in ("down", "back", "backward", "backwards")
    lang = g["lang"]
    if not (start or end or step or parity or down or lang):
        return ""
    if lang:
        return _count_language(lang, start, end, down)
    start = int(start) if start else None
    end = int(end) if end else None
    step = int(step) if step else (2 if parity else 1)
    if step <= 0 or step > 1000:
        return ""
    if down:
        hi = start if start is not None else (end if end is not None and g["end"] else 10)
        lo = end if end is not None and start is not None else (0 if step > 1 else 1)
        if hi is None or hi < lo or hi > 1000:
            return ""
        nums = list(range(hi, lo - 1, -step))
        if len(nums) > 100:
            return ""
        tail = ", blast off!" if nums[-1] in (0, 1) and step == 1 and hi <= 20 else "."
        return "Counting down from %s: %s%s" % (fmt_int(hi), _list(nums), tail)
    if parity:
        lo = start if start is not None else (2 if parity == "even" else 1)
        if (lo % 2 == 0) != (parity == "even"):
            lo += 1
        hi = end if end is not None else 20
        nums = list(range(lo, hi + 1, 2))
        if not nums or len(nums) > 100:
            return ""
        return "The %s numbers %s are %s. %s" % (
            parity, "from %d to %d" % (lo, hi) if start is not None else "up to %s" % fmt_int(hi), _list(nums),
            "Each one is 2 more than the last." if parity == "even" else
            "They're the numbers that leave 1 over when you split them into pairs.")
    if step > 1:
        lo = start if start is not None else step
        hi = end if end is not None else lo + step * 9
        if hi < lo:
            return ""
        nums = list(range(lo, hi + 1, step))
        if len(nums) > 100:
            return ""
        note = _step_note(step, lo)
        return "Counting by %ds: %s.%s" % (step, _list(nums), (" " + note) if note else "")
    lo = start if start is not None else 1
    if end is None or end < lo:
        return ""
    if end - lo > 99:
        return _long_count(lo, end)
    nums = list(range(lo, end + 1))
    if lo == 1 and end <= 20:
        return "Sure, here we go: %s! Want to try counting back down from %d next?" % (_list(nums), end)
    return "Here you go: %s." % _list(nums)


def _step_note(step, lo):
    if lo % step:
        return ""
    if step == 2:
        return "Those are the even numbers, each one 2 more than the last."
    if step == 5:
        return "Every number ends in 5 or 0."
    if step == 10:
        return "Each one adds another ten, so only the tens digit changes."
    if step == 3 or step == 4:
        return "Those are the %d times table." % step
    return ""


def _long_count(lo, hi):
    seconds = hi - lo + 1
    minutes = int(round(seconds / 60.0))
    first = _list(range(lo, lo + 10))
    last = _list(range(hi - 2, hi + 1))
    when = ("about %d minutes" % minutes) if minutes < 120 else ("about %d hours" % (minutes // 60))
    return ("That's a long count! It goes %s and on one at a time all the way up to %s. At one number a "
            "second, it takes %s." % (first, last, when))


def _count_language(lang, start, end, down):
    words = LANGUAGES.get(lang)
    if not words:
        return ""
    words = words.split()
    lo = int(start) if start else 1
    hi = int(end) if end else 10
    if down:
        lo, hi = (int(end) if end and start else 1), (int(start) if start else 10)
    if lo < 1 or hi > len(words) or hi < lo:
        return ""
    picked = words[lo - 1:hi]
    if down:
        picked = list(reversed(picked))
    return "Here's %d to %d in %s: %s.%s" % (
        hi if down else lo, lo if down else hi, lang.capitalize(), ", ".join(picked), _LANG_NOTES.get(lang, ""))


# ---------------------------------------------------------------- what comes before or after

_NEIGHBOR = [
    ("after", re.compile(r"\b(?:what|which) (?:number )?(?:comes|is|goes) (?:right |just )?after (-?\d+)\b")),
    ("after", re.compile(r"\bwhat is the (?:next )?number after (-?\d+)\b")),
    ("before", re.compile(r"\b(?:what|which) (?:number )?(?:comes|is|goes) (?:right |just )?before (-?\d+)\b")),
    ("before", re.compile(r"\bwhat is the number before (-?\d+)\b")),
    ("between", re.compile(r"\b(?:what|which) (?:numbers? )?(?:comes |come |is |are |goes )?(?:in )?between "
                           r"(-?\d+) and (-?\d+)\b")),
    ("next_parity", re.compile(r"\b(?:what is )?the next (even|odd) number after (\d+)\b")),
]


def neighbor_reply(text):
    s = _prep(text).strip(" ?!.")
    for kind, rx in _NEIGHBOR:
        m = rx.search(s)
        if not m:
            continue
        if not _only(_words(s[:m.start()] + " " + s[m.end():]), _SEQ_FILLER):
            return ""
        if kind == "after":
            n = int(m.group(1))
            return "%s comes after %s." % (fmt_int(n + 1), fmt_int(n)) + _after_note(n)
        if kind == "before":
            n = int(m.group(1))
            return "%s comes just before %s." % (fmt_int(n - 1), fmt_int(n))
        if kind == "between":
            a, b = sorted((int(m.group(1)), int(m.group(2))))
            inside = list(range(a + 1, b))
            if not inside:
                return "There's no whole number between %d and %d, because they're right next to each other." % (a, b)
            if len(inside) == 1:
                return "%s is the number between %s and %s." % (fmt_int(inside[0]), fmt_int(a), fmt_int(b))
            if len(inside) <= 20:
                return "The whole numbers between %s and %s are %s." % (fmt_int(a), fmt_int(b), _list(inside))
            return ""
        if kind == "next_parity":
            n = int(m.group(2))
            nxt = n + 1 if (n + 1) % 2 == (0 if m.group(1) == "even" else 1) else n + 2
            return "The next %s number after %s is %s." % (m.group(1), fmt_int(n), fmt_int(nxt))
    return ""


def _after_note(n):
    if n + 1 in (100, 1000, 10000, 100000, 1000000):
        return " That's where the count moves up to a new place: %s." % fmt_int(n + 1)
    return ""


# ---------------------------------------------------------------- patterns

_ITEM = r"(?:-?\d+(?:\.\d+)?|_+|\?|\.\.\.|blank)"
_SEP = r"(?:\s*,\s*(?:and\s+)?|\s+(?:and\s+)?|\s*;\s*)"
_RUN = re.compile(r"(?<![\w.\-/])%s(?:%s%s){2,}(?![\w/])" % (_ITEM, _SEP, _ITEM))
_CUE = re.compile(r"\b(?:next|pattern|patterns|sequence|series|missing|continue|complete|blank|rule|comes after|"
                  r"fill in|what comes|goes next|follows)\b")


def _items(run):
    parts = [p for p in re.split(r"\s*,\s*(?:and\s+)?|\s+(?:and\s+)?|\s*;\s*", run.strip()) if p]
    out = []
    for p in parts:
        if re.match(r"^-?\d+(?:\.\d+)?$", p):
            out.append(Q.parse(p.lstrip("-")) * (Q(-1) if p.startswith("-") else Q(1)))
        else:
            out.append(None)
    return out


def pattern_reply(text):
    s = _prep(text)
    m = None
    for cand in _RUN.finditer(s):
        if m is None or len(cand.group(0)) > len(m.group(0)):
            m = cand
    if not m:
        return ""
    items = _items(m.group(0))
    # a trailing "..." or "?" asks for the next term; drop it
    trailing = False
    while items and items[-1] is None and len(items) > 1:
        items.pop()
        trailing = True
    known = [v for v in items if v is not None]
    gaps = [i for i, v in enumerate(items) if v is None]
    if len(known) < 3 or len(gaps) > 1:
        return ""
    outside = s[:m.start()] + " " + s[m.end():]
    if not (_CUE.search(s) or trailing or gaps):
        return ""
    if not _only(_words(outside), _SEQ_FILLER):
        return ""
    if gaps:
        return _missing(items, gaps[0])
    rule = find_rule(known)
    if rule is None:
        return _no_rule(known)
    more = re.search(r"\bnext (2|3) (?:numbers|terms)\b", s)
    return _describe(known, rule, ask_rule=bool(re.search(r"\brule\b", s)), more=int(more.group(1)) if more else 1)


def _seq_text(vals):
    return ", ".join(_t(v) for v in vals)


def _t(v):
    return fmt(v)[0]


def _is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def _next_prime(n):
    k = n + 1
    while not _is_prime(k):
        k += 1
    return k


def _arith(vals):
    d = vals[1] - vals[0]
    return all(vals[i + 1] - vals[i] == d for i in range(len(vals) - 1)), d


def find_rule(vals):
    """(name, detail, next value) for the first rule that fits every term, or None."""
    n = len(vals)
    ok, d = _arith(vals)
    if ok:
        return ("arith", d, vals[-1] + d)
    if all(v != Q(0) for v in vals):
        r = vals[1] / vals[0]
        if r != Q(1) and all(vals[i + 1] / vals[i] == r for i in range(n - 1)):
            return ("geom", r, vals[-1] * r)
    if all(v.is_int() and v.n > 0 for v in vals):
        ints = [v.n for v in vals]
        roots = [isqrt_exact(x) for x in ints]
        if None not in roots and all(roots[i + 1] == roots[i] + 1 for i in range(n - 1)):
            k = roots[-1] + 1
            return ("squares", k, Q(k * k))
        croots = [iroot_exact(x, 3) for x in ints]
        if None not in croots and all(croots[i + 1] == croots[i] + 1 for i in range(n - 1)):
            k = croots[-1] + 1
            return ("cubes", k, Q(k ** 3))
        tri = [_tri_index(x) for x in ints]
        if n >= 4 and None not in tri and all(tri[i + 1] == tri[i] + 1 for i in range(n - 1)):
            k = tri[-1] + 1
            return ("triangular", k, Q(k * (k + 1) // 2))
    if n >= 4 and all(vals[i + 2] == vals[i + 1] + vals[i] for i in range(n - 2)):
        return ("fib", None, vals[-1] + vals[-2])
    diffs = [vals[i + 1] - vals[i] for i in range(n - 1)]
    if n >= 4:
        ok, d2 = _arith(diffs)
        if ok and d2 != Q(0):
            return ("grow", (diffs, d2), vals[-1] + diffs[-1] + d2)
        if all(x != Q(0) for x in diffs):
            r = diffs[1] / diffs[0]
            if r != Q(1) and r.is_int() and all(diffs[i + 1] / diffs[i] == r for i in range(len(diffs) - 1)):
                return ("gapgeom", (diffs, r), vals[-1] + diffs[-1] * r)
    if n >= 4 and all(v.is_int() for v in vals):
        ints = [v.n for v in vals]
        if all(_is_prime(x) for x in ints) and all(_next_prime(ints[i]) == ints[i + 1] for i in range(n - 1)):
            return ("primes", None, Q(_next_prime(ints[-1])))
    if n >= 5:
        evens, odds = vals[0::2], vals[1::2]
        ok_e, de = _arith(evens)
        ok_o, do = _arith(odds)
        if ok_e and ok_o and len(odds) >= 2:
            nxt = evens[-1] + de if n % 2 == 0 else odds[-1] + do
            return ("alternate", (evens, de, odds, do), nxt)
    return None


def _tri_index(x):
    # x = k(k+1)/2  <=>  8x + 1 is a perfect square
    r = isqrt_exact(8 * x + 1)
    if r is None or (r - 1) % 2:
        return None
    return (r - 1) // 2


def _gap(d):
    return ("+%s" % _t(d)) if d >= Q(0) else _t(d)


def _ratio_words(r):
    """How each term follows from the one before: 'is double the one before'."""
    if r == Q(2):
        return "is double the one before"
    if r == Q(3):
        return "is triple the one before"
    if r == Q(1, 2):
        return "is half the one before"
    if r.is_int():
        return "is %s times the one before" % _t(r)
    if r.n == 1 and r.d > 0:
        return "is the one before divided by %d" % r.d
    return "is the one before times %s" % _t(r)


def _rule_sentence(vals, rule):
    """How the pattern works, as one sentence ending with the next term."""
    name, detail, nxt = rule
    shown = _seq_text(vals + [nxt])
    nt = _t(nxt)
    if name == "arith":
        d = detail
        if d == Q(0):
            return "Every number in the pattern is the same."
        how = "adds %s" % _t(d) if d > Q(0) else "takes away %s" % _t(-d)
        return "The pattern %s each time: %s.%s" % (how, shown, _family(vals, d))
    if name == "geom":
        return "Each number %s: %s." % (_ratio_words(detail), shown)
    if name == "squares":
        k = detail
        roots = [isqrt_exact(v.n) for v in vals[:3]]
        return "These are square numbers (%s and so on), so next comes %d × %d = %s." % (
            ", ".join("%d × %d" % (r, r) for r in roots), k, k, nt)
    if name == "cubes":
        k = detail
        return "These are cube numbers, so next comes %d × %d × %d = %s." % (k, k, k, nt)
    if name == "triangular":
        return ("These are the triangular numbers: the gaps grow by 1 each time (%s), so the next gap is +%d."
                % (", ".join(_gap(vals[i + 1] - vals[i]) for i in range(len(vals) - 1)), detail))
    if name == "fib":
        a, b = vals[-2], vals[-1]
        famous = [_t(v) for v in vals[:3]] in (["0", "1", "1"], ["1", "1", "2"], ["1", "2", "3"])
        return "Each number is the sum of the two before it (%s + %s = %s)%s." % (
            _t(a), _t(b), nt, ", the Fibonacci sequence" if famous else "")
    if name == "grow":
        diffs, d2 = detail
        return "The gaps %s by %s each time (%s), so the next gap is %s: %s." % (
            "grow" if d2 > Q(0) else "shrink", _t(abs(d2)), ", ".join(_gap(d) for d in diffs),
            _gap(diffs[-1] + d2), shown)
    if name == "gapgeom":
        diffs, r = detail
        return "The gaps %s (%s), so the next gap is %s." % (
            "double each time" if r == Q(2) else "are multiplied by %s each time" % _t(r),
            ", ".join(_gap(d) for d in diffs), _gap(diffs[-1] * r))
    if name == "primes":
        return ("These are prime numbers, which divide evenly only by 1 and themselves, and %s is the next "
                "prime after %s." % (nt, _t(vals[-1])))
    if name == "alternate":
        evens, de, odds, do = detail
        return "Two patterns take turns: %s (%s each time) and %s (%s each time)." % (
            _seq_text(evens), _gap(de), _seq_text(odds), _gap(do))
    return ""


def _family(vals, d):
    """' These are the even numbers.' for counting patterns a learner will recognise."""
    if not (d.is_int() and d.n > 0 and all(v.is_int() and v.n > 0 for v in vals)):
        return ""
    step, first = d.n, vals[0].n
    if step == 2:
        return " These are the %s numbers." % ("even" if first % 2 == 0 else "odd")
    if 3 <= step <= 12 and first % step == 0:
        return " These are the multiples of %d, the %d times table." % (step, step)
    if step in (25, 50, 100, 1000) and first % step == 0:
        return " That's counting in %ds." % step
    return ""


def _describe(vals, rule, ask_rule=False, more=1):
    """'The next number is 12. The pattern adds 2 each time: ...' (rule first when the user asked
    for the rule; several terms when they asked for the next two or three)."""
    nxt = [rule[2]]
    ext = list(vals) + nxt
    while len(nxt) < more:
        r = find_rule(ext)
        if r is None or r[0] != rule[0]:
            break
        nxt.append(r[2])
        ext.append(r[2])
    how = _rule_sentence(vals, rule) if len(nxt) == 1 else _rule_sentence(ext[:-1], find_rule(ext[:-1]))
    if not how:
        return ""
    if len(nxt) > 1:
        names = ", ".join(_t(v) for v in nxt[:-1]) + " and " + _t(nxt[-1])
        lead = "The next %s numbers are %s." % ({2: "two", 3: "three"}.get(len(nxt), str(len(nxt))), names)
        return "%s %s" % (lead, how)
    nt = _t(nxt[0])
    if ask_rule:
        return "%s So the next number is %s." % (how, nt) if nt not in how else how
    return "The next number is %s. %s" % (nt, how)


def _missing(items, gap):
    """Fill one blank with an arithmetic or geometric rule fitted on the known terms."""
    known = [(i, v) for i, v in enumerate(items) if v is not None]
    (i0, v0), (i1, v1) = known[0], known[1]
    step = (v1 - v0) / Q(i1 - i0)
    if all(v == v0 + step * Q(i - i0) for i, v in known):
        val = v0 + step * Q(gap - i0)
        full = [v if v is not None else val for v in items]
        how = "adds %s" % _t(step) if step >= Q(0) else "takes away %s" % _t(-step)
        return "The missing number is %s. The pattern %s each time: %s." % (_t(val), how, _seq_text(full))
    if v0 != Q(0) and i1 - i0 == 1 and v1 != Q(0):
        r = v1 / v0
        def at(i):
            return v0 * (r.pow_int(i - i0) if i >= i0 else Q(1) / r.pow_int(i0 - i))
        if all(v == at(i) for i, v in known):
            val = at(gap)
            full = [v if v is not None else val for v in items]
            return "The missing number is %s. Each number %s: %s." % (_t(val), _ratio_words(r), _seq_text(full))
    return ""


def _no_rule(vals):
    gaps = ", ".join(_gap(vals[i + 1] - vals[i]) for i in range(len(vals) - 1))
    return ("I can't see one simple rule in %s: the gaps go %s, and they don't double, repeat or grow "
            "steadily. If there are more numbers in the pattern, send them and I'll take another look." % (
                _seq_text(vals), gaps))
