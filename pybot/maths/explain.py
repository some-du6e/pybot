"""Wording for arithmetic results (calc.analyze): the answer first, then one short line of
working that a person would use in their head: counting on for small sums, jumping by tens and
ones, splitting a factor (12 x 8 = 10 x 8 + 2 x 8), a remainder for uneven division, 10% steps
for percents, a common denominator for fractions."""

import math
import re

from .calc import Num, Op, count_ops, render
from .numbers import Q, fmt, fmt_decimal, fmt_frac, fmt_int

_WORDS = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine",
          10: "ten", 11: "eleven", 12: "twelve"}
_PLACES = (1000, 100, 10, 1)


def _t(v, frac=False):
    return fmt(v, frac)[0]


def _money(v, sym):
    if not sym:
        return _t(v)
    if isinstance(v, Q) and v.is_int():
        return sym + "{:,}".format(v.n)
    x = float(v)
    if abs(x - round(x)) < 1e-9:
        return sym + "{:,}".format(int(round(x)))
    return sym + "{:,.2f}".format(x)


def _times(n):
    return _WORDS.get(n, str(n)) + " times" if n != 1 else "once"


def _parts(n):
    """Place-value parts of a non-negative integer: 245 -> [200, 40, 5]."""
    out = []
    for p in _PLACES:
        d = n // p % 10 * p if p < 1000 else n // 1000 * 1000
        if d:
            out.append(d)
    return out


def _ints(*vals):
    return all(isinstance(v, Q) and v.is_int() and v.n >= 0 for v in vals)


def _join(items):
    items = list(items)
    if len(items) <= 1:
        return "".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


# ---------------------------------------------------------------- plain integer operations

def _add(a, b, r):
    big, small = max(a, b), min(a, b)
    if small == 0:
        return "Adding 0 leaves a number as it is."
    if r <= 20:
        if small <= 4 or r <= 10:
            return "Start at %d and count on %d more: %s." % (
                big, small, ", ".join(str(big + i) for i in range(1, small + 1)))
        if big < 10:
            need = 10 - big
            return "Make a ten first: %d + %d = 10, then %d more makes %d." % (big, need, small - need, r)
        if big % 10 == 0:
            return ""
        return "Add the ones first, %d + %d = %d, then the 10 makes %d." % (big % 10, small, big % 10 + small, r)
    if small < 10:
        ones = big % 10
        if ones and ones + small > 10:
            step = 10 - ones
            return "Go up to the next ten first, %d + %d = %d, then %d more makes %d." % (
                big, step, big + step, small - step, r)
        if ones == 0:
            return ""
        if ones + small == 10:
            return "The ones make a ten: %d + %d = 10." % (ones, small)
        return "Just add the ones: %d + %d = %d." % (ones, small, ones + small)
    if big >= 10000:
        return "Check it backwards: %s - %s = %s." % (fmt_int(r), fmt_int(small), fmt_int(big))
    parts = _parts(small)
    if len(parts) == 1:
        return ""
    total = big
    steps = []
    for p in parts:
        steps.append("%s + %s = %s" % (fmt_int(total), fmt_int(p), fmt_int(total + p)))
        total += p
    names = {1000: "thousands", 100: "hundreds", 10: "tens", 1: "ones"}
    lead = "Add %s one place at a time: " % fmt_int(small) if len(parts) > 2 else \
        "Add the %s first, then the %s: " % (names[_place(parts[0])], names[_place(parts[1])])
    return lead + ", then ".join(steps) + "."


def _place(p):
    for q in _PLACES:
        if p % q == 0:
            return q
    return 1


def _sub(a, b, r):
    if r < 0:
        return "Since %s is bigger than %s, the answer goes below zero: %s - %s = %s, so it's %s." % (
            fmt_int(b), fmt_int(a), fmt_int(b), fmt_int(a), fmt_int(-r), fmt_int(r))
    if b == 0:
        return "Taking away 0 leaves a number as it is."
    if r == 0:
        return "Any number minus itself is 0."
    if a <= 20:
        if b <= 4:
            return "Start at %d and count back %d: %s." % (a, b, ", ".join(str(a - i) for i in range(1, b + 1)))
        if a >= 10 and b < 10:
            ones = a % 10
            if ones >= b:
                return "Take away the ones: %d - %d = %d, which leaves %d." % (ones, b, ones - b, r)
            return "Go down to 10 first, %d - %d = 10, then take away %d more to get %d." % (a, ones, b - ones, r)
        return "Think of it as adding: %d + %d = %d." % (b, r, a)
    if a >= 10000 or b >= 10000:
        return "Check it by adding back: %s + %s = %s." % (fmt_int(r), fmt_int(b), fmt_int(a))
    parts = _parts(b)
    if len(parts) == 1:
        return "Check it by adding back: %s + %s = %s." % (fmt_int(r), fmt_int(b), fmt_int(a))
    total = a
    steps = []
    for p in parts:
        steps.append("%s - %s = %s" % (fmt_int(total), fmt_int(p), fmt_int(total - p)))
        total -= p
    return "Take away %s in parts: " % fmt_int(b) + ", then ".join(steps) + "."


def _mul(a, b, r, first_a=True):
    big, small = max(a, b), min(a, b)
    if small == 0:
        return "Anything times 0 is 0."
    if small == 1:
        return "Multiplying by 1 leaves a number as it is."
    for p, zeros in ((10, "a 0"), (100, "two zeros"), (1000, "three zeros")):
        if p in (a, b):
            other = a if b == p else b
            return "Multiplying by %d puts %s on the end of %s." % (p, zeros, fmt_int(other))
    if big <= 10:
        if small == 2:
            return "Times 2 is the same as doubling: %d + %d = %d." % (big, big, r)
        return "Count in %ds %s: %s." % (big, _times(small), ", ".join(str(big * i) for i in range(1, small + 1)))
    if small <= 12 and big < 1000:
        parts = _parts(big)
        if len(parts) == 1:
            return ""
        prods = []
        for p in parts:
            prods.append(("%s × %s" % (fmt_int(p), small) if first_a == (a == big) else
                          "%s × %s" % (small, fmt_int(p))) + " = " + fmt_int(p * small))
        return "Split %s into %s: %s, so %s = %s." % (
            fmt_int(big), " + ".join(fmt_int(p) for p in parts), _join(prods),
            " + ".join(fmt_int(p * small) for p in parts), fmt_int(r))
    if big < 100:
        parts = _parts(small)
        prods = ["%s × %s = %s" % (fmt_int(p), big, fmt_int(p * big)) for p in parts]
        return "Split %s into %s: %s, so %s = %s." % (
            small, " + ".join(str(p) for p in parts), _join(prods),
            " + ".join(fmt_int(p * big) for p in parts), fmt_int(r))
    return ""


def _div(at, bt, a, b, v):
    if a == 0:
        return "0 ÷ %s = 0. Zero divided by any number is 0." % bt
    q, rem = divmod(a, b)
    if rem == 0:
        return "%s ÷ %s = %s, because %s × %s = %s." % (at, bt, fmt_int(q), bt, fmt_int(q), at)
    vt, exact = fmt(v)
    lead = "%s ÷ %s %s %s." % (at, bt, "=" if exact else "is about", vt)
    if q == 0:
        return lead + " As a fraction, that's %s." % fmt_frac(v, False)
    return lead + " %s goes into %s %s (%s × %s = %s) with %s left over, so it's %s remainder %s, or %s." % (
        bt, at, _times(q) if q <= 12 else "%s times" % fmt_int(q), bt, fmt_int(q), fmt_int(b * q),
        fmt_int(rem), fmt_int(q), fmt_int(rem), fmt_frac(v))


def _pow_text(a_text, k):
    if k == 2:
        return "%s squared" % a_text
    if k == 3:
        return "%s cubed" % a_text
    return "%s to the power of %s" % (a_text, k)


def _power(node, a, k, v):
    a_text = render(node.a)
    vt, exact = fmt(v, _has_frac(node))
    about = "" if exact else "about "
    lead = "%s is %s%s" % (_pow_text(a_text, k), about, vt)
    if k == 0:
        if a == Q(0):
            return "0 to the power of 0 is usually taken to be 1."
        return lead + ". Any number except 0 to the power of 0 is 1."
    if k == 1:
        return lead + ". A power of 1 leaves a number as it is."
    if k < 0:
        pos = node.a.value.pow_int(-k) if isinstance(node.a, Num) and isinstance(node.a.value, Q) else None
        if pos is not None:
            return lead + ". A negative power means 1 divided by the positive power: %s is %s." % (
                _pow_text(a_text, -k), _t(pos))
        return lead + "."
    if isinstance(node.a, Num) and node.a.value == Q(10) and exact:
        return lead + ": a 1 followed by %d zeros." % k
    if k <= 5 and exact:
        return lead + ", because %s = %s." % (" × ".join([a_text] * k), vt)
    return lead + ": %s multiplied by itself %d times." % (a_text, k)


def _root(node, v):
    name = "square root" if node.op == "sqrt" else "cube root"
    arg = node.a
    at = render(arg)
    vt, exact = fmt(v, _has_frac(node))
    if exact:
        mult = " × ".join([vt] * (2 if node.op == "sqrt" else 3))
        return "The %s of %s is %s, because %s = %s." % (name, at, vt, mult, at)
    if node.op == "sqrt" and isinstance(arg, Num) and isinstance(arg.value, Q) and arg.value.is_int():
        n = arg.value.n
        lo = int(math.sqrt(n))
        hi = lo + 1
        return ("The square root of %s is about %s. It sits between %d and %d, since %d × %d = %s and "
                "%d × %d = %s." % (at, vt, lo, hi, lo, lo, fmt_int(lo * lo), hi, hi, fmt_int(hi * hi)))
    return "The %s of %s is about %s." % (name, at, vt)


# ---------------------------------------------------------------- percents and fractions

def pct_of(p, base, v, money="", how=False):
    """'20% of 150 is 30. 10% of 150 is 15, so 20% is 2 x 15 = 30.'"""
    pt = _t(p)
    bt = _money(base, money)
    vt = _money(v, money)
    lead = "%s%% of %s is %s." % (pt, bt, vt)
    method = ""
    if how:
        method = " To find a percentage of a number, multiply by the percentage and divide by 100: %s × %s ÷ 100 = %s." % (
            _t(base), pt, _t(v))
    if p == Q(100):
        return lead + " 100% means all of it." + method
    if p == Q(50):
        return lead + " 50% is half, and half of %s is %s." % (bt, vt) + method
    if p == Q(25):
        return lead + " 25%% is a quarter, so divide by 4: %s ÷ 4 = %s." % (bt, vt) + method
    if p == Q(75):
        quarter = base * Q(1, 4)
        return lead + " 25%% of %s is %s, and 75%% is three times that." % (bt, _money(quarter, money)) + method
    ten = base * Q(1, 10)
    if p == Q(10):
        return lead + " To find 10%, divide by 10." + method
    if p == Q(1):
        return lead + " To find 1%, divide by 100." + method
    if p == Q(5):
        return lead + " 10%% of %s is %s, and 5%% is half of that." % (bt, _money(ten, money)) + method
    if p == Q(15):
        five = base * Q(1, 20)
        return lead + " 10%% of %s is %s and 5%% is %s, so 15%% is %s + %s = %s." % (
            bt, _money(ten, money), _money(five, money), _money(ten, money), _money(five, money), vt) + method
    if p == Q(20):
        return lead + " 10%% of %s is %s, so 20%% is double that." % (bt, _money(ten, money)) + method
    if isinstance(p, Q) and p.is_int() and 0 < p.n < 100 and p.n % 10 == 0:
        return lead + " 10%% of %s is %s, so %s%% is %d × %s = %s." % (
            bt, _money(ten, money), pt, p.n // 10, _money(ten, money), vt) + method
    if how:
        return lead + method
    return lead + " Multiply by %s and divide by 100: %s × %s ÷ 100 = %s." % (pt, _t(base), pt, _t(v))


def _frac_parts(v):
    return (v.n, v.d) if isinstance(v, Q) else None


def _frac_text(n, d):
    return "%d/%d" % (n, d)


def _has_frac(node):
    if isinstance(node, Num):
        return node.frac
    return _has_frac(node.a) or (node.b is not None and _has_frac(node.b))


def _fraction_binary(node, v):
    """Two fractions (or a fraction and a whole number) with + - * / of."""
    a, b = node.a.value, node.b.value
    if not (isinstance(a, Q) and isinstance(b, Q) and isinstance(v, Q)):
        return ""
    vt = fmt_frac(v)
    at, bt = render(node.a), render(node.b)
    op = node.op
    mixed = " " in node.a.text or " " in node.b.text
    if op in ("+", "-"):
        sym = " + " if op == "+" else " - "
        if mixed:
            lcd = a.d * b.d // math.gcd(a.d, b.d)
            na, nb = a.n * (lcd // a.d), b.n * (lcd // b.d)
            return "%s%s%s = %s. As improper fractions over %d, that's %d/%d%s%d/%d = %d/%d." % (
                at, sym, bt, vt, lcd, na, lcd, sym, nb, lcd, na + nb if op == "+" else na - nb, lcd)
        if a.d == b.d:
            word = "add" if op == "+" else "subtract"
            return "%s%s%s = %s. The bottom numbers match, so just %s the tops: %d%s%d = %d." % (
                at, sym, bt, vt, word, a.n, sym, b.n, a.n + b.n if op == "+" else a.n - b.n)
        lcd = a.d * b.d // math.gcd(a.d, b.d)
        na, nb = a.n * (lcd // a.d), b.n * (lcd // b.d)
        raw_n = na + nb if op == "+" else na - nb
        simp = "" if Q(raw_n, lcd).d == lcd else ", which simplifies to %s" % fmt_frac(v, False)
        return "%s%s%s = %s. Over a common denominator of %d, that's %d/%d%s%d/%d = %d/%d%s." % (
            at, sym, bt, vt, lcd, na, lcd, sym, nb, lcd, raw_n, lcd, simp)
    if op in ("*", "of"):
        top, bottom = a.n * b.n, a.d * b.d
        simp = "" if top == v.n and bottom == v.d else ", which simplifies to %s" % fmt_frac(v, False)
        if op == "of":
            lead = "%s of %s is %s." % (_of_name(node.a), bt, vt)
            if b.is_int() and a.d != 1:
                if b.n % a.d == 0:
                    part = b.n // a.d
                    if a.n == 1:
                        return lead + " Divide by %d: %s ÷ %d = %s." % (a.d, bt, a.d, fmt_int(part))
                    return lead + " %s ÷ %d = %s, and %d × %s = %s." % (bt, a.d, fmt_int(part), a.n,
                                                                      fmt_int(part), vt)
                return lead + " Multiply by %d and divide by %d: %s × %d ÷ %d = %s." % (
                    a.n, a.d, bt, a.n, a.d, _t(v))
            return lead + " Multiply the fractions: tops %d × %d = %d, bottoms %d × %d = %d, so %d/%d%s." % (
                a.n, b.n, top, a.d, b.d, bottom, top, bottom, simp)
        if a.is_int() or b.is_int():
            whole, frac = (a, b) if a.is_int() else (b, a)
            return "%s × %s = %s. Multiply the top by %s: %s × %d = %d, giving %d/%d%s." % (
                at, bt, vt, fmt_int(whole.n), fmt_int(whole.n), frac.n, whole.n * frac.n, whole.n * frac.n,
                frac.d, simp)
        return "%s × %s = %s. Multiply the tops (%d × %d = %d) and the bottoms (%d × %d = %d) to get %d/%d%s." % (
            at, bt, vt, a.n, b.n, top, a.d, b.d, bottom, top, bottom, simp)
    if op == "/":
        if b.n == 0:
            return ""
        flip = Q(b.d, b.n)
        top, bottom = a.n * flip.n, a.d * flip.d
        simp = "" if top == v.n and bottom == v.d else ", which simplifies to %s" % fmt_frac(v)
        return "%s ÷ %s = %s. To divide by a fraction, flip it and multiply: %s × %s = %d/%d%s." % (
            at, bt, vt, fmt_frac(a, False), fmt_frac(flip, False), top, bottom, simp)
    return ""


_FRACTION_NAMES = {"1/2": "Half", "1/3": "A third", "1/4": "A quarter", "2/3": "Two thirds",
                   "3/4": "Three quarters"}


def _of_name(node):
    if isinstance(node, Num):
        return _FRACTION_NAMES.get(node.text, node.text)
    return render(node)


# ---------------------------------------------------------------- the calc reply

def _binary(node, v, clause):
    a, b = node.a.value, node.b.value
    op = node.op
    at, bt = render(node.a), render(node.b)
    if op == "of" or (_has_frac(node) and op in ("+", "-", "*", "/")):
        return _fraction_binary(node, v)
    if op == "^":
        if isinstance(b, Q) and b.is_int():
            return _power(node, a, b.n, v)
        return ""
    if not _ints(a, b):
        return _decimal_binary(node, v)
    a, b = a.n, b.n
    if op == "+":
        lead = "%s + %s = %s." % (at, bt, _t(v))
        work = _add(a, b, a + b)
    elif op == "-":
        lead = "%s - %s = %s." % (at, bt, _t(v))
        work = _sub(a, b, a - b)
    elif op == "*":
        if a == 2 and re.search(r"\b(?:double|twice)\b", clause):
            return "Double %s is %s." % (bt, _t(v))
        if a == 3 and re.search(r"\b(?:triple|thrice)\b", clause):
            return "Three times %s is %s." % (bt, _t(v))
        lead = "%s × %s = %s." % (at, bt, _t(v))
        work = _mul(a, b, a * b)
    else:
        return _div(at, bt, a, b, v)
    return lead + (" " + work if work else "")


def _decimal_binary(node, v):
    at, bt = render(node.a), render(node.b)
    sym = {"+": "+", "-": "-", "*": "×", "/": "÷"}[node.op]
    vt, exact = fmt(v)
    lead = "%s %s %s %s %s." % (at, sym, bt, "=" if exact else "is about", vt)
    if node.op in ("+", "-") and ("." in node.a.text or "." in node.b.text):
        return lead + " Line up the decimal points and work column by column, as with whole numbers."
    if node.op == "*" and isinstance(node.b.value, Q) and node.b.value in (Q(10), Q(100), Q(1000)):
        return lead + " Multiplying by %s moves the decimal point %s to the right." % (
            bt, {10: "one place", 100: "two places", 1000: "three places"}[node.b.value.n])
    return lead


def _steps_text(steps, frac):
    out = []
    for op, a, b, r in steps:
        if op in ("sqrt", "cbrt"):
            out.append("%s%s = %s" % ("√" if op == "sqrt" else "∛", _t(a, frac), _t(r, frac)))
        else:
            sym = {"+": "+", "-": "-", "*": "×", "/": "÷", "^": "^", "of": "×"}[op]
            out.append("%s %s %s = %s" % (_t(a, frac), sym, _t(b, frac), _t(r, frac)) if op != "^" else
                       "%s^%s = %s" % (_t(a, frac), _t(b), _t(r, frac)))
    return out


def _has_paren(node):
    if isinstance(node, Num):
        return False
    return node.paren or _has_paren(node.a) or (node.b is not None and _has_paren(node.b))


_RANK = {"+": 1, "-": 1, "*": 2, "/": 2, "of": 2, "^": 3}
_NAME = {"+": "addition", "-": "subtraction", "*": "multiplication", "/": "division", "of": "multiplication",
         "^": "powers"}


def _general(node, v, steps):
    frac = _has_frac(node)
    vt, exact = fmt(v, frac)
    lead = "%s %s %s." % (render(node), "=" if exact else "is about", vt)
    if not steps or len(steps) > 4:
        return lead
    texts = _steps_text(steps, frac)
    if len(texts) == 1:
        return lead
    first = steps[0][0]
    if _has_paren(node):
        intro = "Brackets first"
    elif node.op in _RANK and first in _RANK and _RANK[first] > _RANK[node.op]:
        intro = "%s %s before %s" % (_NAME[first].capitalize(), "come" if first == "^" else "comes",
                                     _NAME[node.op])
    else:
        intro = "Step by step"
    return lead + " %s: %s." % (intro, ", then ".join(texts) if len(texts) == 2 else
                                ", ".join(texts[:-1]) + ", then " + texts[-1])


def calc_reply(res, clause):
    node, v = res.tree, res.value
    steps = list(res.nums)
    if isinstance(node, Op) and node.b is not None and isinstance(node.a, Num) and isinstance(node.b, Num):
        text = _binary(node, v, clause)
        if text:
            return text
    if isinstance(node, Op) and node.op in ("sqrt", "cbrt") and isinstance(node.a, Num):
        return _root(node, v)
    if (isinstance(node, Op) and node.op == "of" and isinstance(node.a, Op) and node.a.op == "pct"
            and isinstance(node.a.a, Num) and isinstance(node.b, Num)):
        return pct_of(node.a.a.value, node.b.value, v, res.money, res.how)
    return _general(node, v, steps)


# ---------------------------------------------------------------- the other kinds

def _pct(v):
    text, exact = fmt(v * Q(100) if isinstance(v, Q) else v * 100)
    return ("" if exact else "about ") + text + "%"


def reply(res, clause):
    """The full reply text for a Result, or '' to stay silent."""
    k = res.kind
    m = res.money
    if k == "calc":
        return calc_reply(res, clause)
    if k == "undefined":
        return _undefined(res)
    if k == "check":
        claimed = res.nums[0]
        sub = calc_reply(_as_calc(res), clause)
        real = _t(res.value, _has_frac(res.tree))
        ok = isinstance(res.value, Q) and res.value == claimed or (
            isinstance(res.value, float) and abs(res.value - float(claimed)) < 1e-9)
        if ok:
            return "Yes, that's right. " + sub
        return "Not quite: %s = %s, not %s. %s" % (render(res.tree), real, _t(claimed), _after_lead(sub))
    if k == "compare":
        return _compare(res)
    if k == "convert":
        return _convert(res)
    if k == "stats":
        return _stats(res.extra, list(res.nums))
    a, b = res.nums
    if k == "pct_what":
        part, whole = a, b
        if whole == Q(0):
            return ""
        share = part / whole
        how = "Divide %s by %s to get %s, then multiply by 100." % (_t(part), _t(whole), _t(share))
        said = res.extra if isinstance(res.extra, str) else res.extra.group(0)
        if "out of" in said:
            cheer = ", great job!" if share >= Q(9, 10) else ", nice work!" if share >= Q(4, 5) else "."
            if res.extra != "out of":
                cheer = "."
            return "%s out of %s is %s%s %s" % (_t(part), _t(whole), _pct(share), cheer, how)
        return "%s is %s of %s. %s" % (_money(part, m), _pct(share), _money(whole, m), how)
    if k == "pct_change":
        old, new = a, b
        if old == Q(0):
            return ""
        change = new - old
        rate = change / old
        if change == Q(0):
            return "There's no change: both numbers are %s, so it's 0%%." % _t(old)
        word = "increase" if change > Q(0) else "decrease"
        return ("Going from %s to %s is a %s %s. The change is %s, and %s ÷ %s = %s, which is %s." % (
            _money(old, m), _money(new, m), _pct(abs(rate)), word, _money(abs(change), m), _t(abs(change)),
            _t(old), _t(abs(rate)), _pct(abs(rate))))
    if k in ("discount", "tip", "markup", "reduce"):
        base, p = a, b
        part = base * p / Q(100)
        if k == "tip":
            total = base + part
            return "%s %s%% tip on %s is %s, so the total comes to %s. %s" % (
                _article(_t(p)).capitalize(), _t(p), _money(base, m), _money(part, m), _money(total, m), _tip_hint(base, p, m))
        if k == "discount":
            return "%s%% off %s is %s. The discount is %s%% of %s = %s, and %s - %s = %s." % (
                _t(p), _money(base, m), _money(base - part, m), _t(p), _money(base, m), _money(part, m),
                _money(base, m), _money(part, m), _money(base - part, m))
        if k == "markup":
            return "%s increased by %s%% is %s: %s%% of %s is %s, and %s + %s = %s." % (
                _money(base, m), _t(p), _money(base + part, m), _t(p), _money(base, m), _money(part, m),
                _money(base, m), _money(part, m), _money(base + part, m))
        return "%s decreased by %s%% is %s: %s%% of %s is %s, and %s - %s = %s." % (
            _money(base, m), _t(p), _money(base - part, m), _t(p), _money(base, m), _money(part, m),
            _money(base, m), _money(part, m), _money(base - part, m))
    if k == "difference":
        big, small = (a, b) if a >= b else (b, a)
        return "The difference between %s and %s is %s: %s - %s = %s." % (
            _t(a), _t(b), _t(big - small), _t(big), _t(small), _t(big - small))
    return ""


def _article(number_text):
    """'an' before numbers said with a vowel sound: 8, 11, 18, 80-89, 800..."""
    t = number_text.replace(",", "")
    if t.startswith("8") or t in ("11", "18") or (len(t) in (5, 8) and t[:2] in ("11", "18")):
        return "an"
    return "a"


def _tip_hint(base, p, m):
    ten = base / Q(10)
    if p == Q(20):
        return "Quick way: 10%% is %s, so double it." % _money(ten, m)
    if p == Q(15):
        return "Quick way: 10%% is %s, plus half of that again." % _money(ten, m)
    if p == Q(10):
        return "Quick way: move the decimal point one place left."
    if p == Q(18):
        return "Quick way: 20%% is %s, then take off a little." % _money(ten * Q(2), m)
    return "That's %s × %s ÷ 100." % (_t(base), _t(p))


def _as_calc(res):
    from .calc import Result
    r = Result("calc", tree=res.tree, value=res.value)
    steps = []
    from .calc import evaluate
    evaluate(res.tree, steps)
    r.nums = tuple(steps)
    return r


def _after_lead(text):
    i = text.find(". ")
    return text[i + 2:] if i >= 0 else ""


def _undefined(res):
    why = res.extra or ""
    node = res.tree
    if "division" in why:
        top = None
        if isinstance(node, Op) and node.op == "/" and isinstance(node.a, Num):
            top = node.a.text
        if top in ("0", "0.0"):
            return ("0 ÷ 0 is undefined: every number times 0 gives 0, so no single answer works. "
                    "Dividing any number by 0 has no answer.")
        if top:
            return ("%s ÷ 0 has no answer: dividing by zero is undefined, because no number times 0 gives %s."
                    % (top, top))
        return "That has no answer, because it divides by zero, and dividing by zero is undefined."
    if "negative" in why and isinstance(node, Op) and node.op == "sqrt":
        inner = render(node.a)
        pos = inner.lstrip("-(").rstrip(")")
        return ("%s has no real square root, because any number times itself is positive or zero. With "
                "imaginary numbers, the square roots of -%s are ±%si, where i is the square root of -1." % (
                    inner, pos, _root_text(pos))) if _root_text(pos) else (
                    "%s has no real square root, because any number times itself is positive or zero." % inner)
    if "zero to a negative" in why:
        return "0 to a negative power is undefined, because it means dividing 1 by 0."
    return ""


def _root_text(pos):
    try:
        n = int(pos)
    except ValueError:
        return ""
    r = int(math.sqrt(n))
    return str(r) if r * r == n else ""


def _compare(res):
    a, b = res.nums
    word, at, bt, form = res.extra
    small_words = ("smaller", "less", "lower")
    show = []
    for v, t in ((a, at), (b, bt)):
        if "/" in t and isinstance(v, Q):
            vt, exact = fmt(v)
            show.append("%s is %s%s" % (t, "" if exact else "about ", vt))
    detail = ""
    if len(show) == 2:
        detail = " %s and %s." % (show[0], show[1])
    elif show:
        detail = " %s." % show[0]
    if a == b:
        return "They're equal: %s and %s are the same number." % (at, bt)
    bigger, smaller = (at, bt) if a > b else (bt, at)
    if form == "which":
        if word in small_words:
            return "%s is smaller than %s.%s" % (smaller, bigger, detail)
        return "%s is bigger than %s.%s" % (bigger, smaller, detail)
    asked_bigger = word not in small_words
    truth = (a > b) if asked_bigger else (a < b)
    rel = "bigger" if a > b else "smaller"
    if truth:
        return "Yes, %s is %s than %s.%s" % (at, rel, bt, detail)
    return "No, %s is %s than %s.%s" % (at, rel, bt, detail)


def _convert(res):
    v = res.value
    src, target = res.extra
    if not isinstance(v, Q):
        return ""
    dec, exact = fmt(v)
    pct = _pct(v)
    if src.endswith("%"):
        if target == "fraction":
            p = _t(v * Q(100))
            frac = fmt_frac(v, False)
            raw = "%s/100" % p
            if "." in p or raw == frac:
                return "%s as a fraction is %s, since %s means %s out of 100." % (src, frac, src, p)
            return "%s as a fraction is %s: %s means %s out of 100, and %s simplifies to %s." % (
                src, frac, src, p, raw, frac)
        return "%s as a decimal is %s: divide by 100." % (src, dec)
    if "/" in src:
        if target == "percent":
            return "%s as a percentage is %s: %s ÷ %d = %s%s, then multiply by 100." % (
                src, pct, v.n, v.d, "" if exact else "about ", dec)
        if target == "fraction":
            return "%s is already a fraction%s." % (src, "" if fmt_frac(v, False) == src else
                                                   "; in lowest terms it's %s" % fmt_frac(v, False))
        if exact:
            return "%s as a decimal is %s (divide %d by %d), which is %s." % (src, dec, v.n, v.d, pct)
        return "%s as a decimal is about %s (divide %d by %d, and the digits repeat), which is %s." % (
            src, dec, v.n, v.d, pct)
    # a decimal or whole number
    if target == "fraction":
        if v.is_int():
            return "%s as a fraction is %s/1." % (src, src)
        places = len(src.split(".", 1)[1]) if "." in src else 0
        scale = 10 ** places
        raw = "%s/%d" % (src.replace(".", "").lstrip("0") or "0", scale)
        frac = fmt_frac(v, False)
        if raw == frac:
            return "%s as a fraction is %s." % (src, frac)
        return "%s as a fraction is %s: %s is %s, which simplifies to %s." % (src, frac, src, raw, frac)
    if target == "percent":
        return "%s as a percentage is %s: multiply by 100." % (src, pct)
    return ""


def _stats(kind, vals):
    shown = _join([_t(v) for v in vals])
    n = len(vals)
    if kind in ("average", "mean"):
        total = Q(0)
        for v in vals:
            total = total + v
        mean = total / Q(n)
        mt, exact = fmt(mean)
        return "The %s of %s is %s%s. Add them up (%s = %s) and divide by how many there are: %s ÷ %d = %s%s." % (
            "average" if kind == "average" else "mean", shown, "" if exact else "about ", mt,
            " + ".join(_t(v) for v in vals), _t(total), _t(total), n, "" if exact else "about ", mt)
    ordered = sorted(vals)
    order_text = ", ".join(_t(v) for v in ordered)
    if kind == "median":
        if n % 2:
            mid = ordered[n // 2]
            return "The median of %s is %s: put them in order (%s) and take the middle one." % (
                shown, _t(mid), order_text)
        lo, hi = ordered[n // 2 - 1], ordered[n // 2]
        med = (lo + hi) / Q(2)
        return ("The median of %s is %s: in order (%s) the two middle numbers are %s and %s, and halfway "
                "between them is %s." % (shown, _t(med), order_text, _t(lo), _t(hi), _t(med)))
    if kind == "mode":
        counts = {}
        for v in vals:
            counts[v] = counts.get(v, 0) + 1
        top = max(counts.values())
        if top == 1:
            return "%s has no mode, because every number appears just once." % shown
        modes = sorted(v for v, c in counts.items() if c == top)
        if len(modes) == 1:
            return "The mode of %s is %s, the number that appears most often (%s)." % (
                shown, _t(modes[0]), _times(top))
        return "%s has %d modes, %s, because each appears %s and no number appears more." % (
            shown, len(modes), _join([_t(x) for x in modes]), _times(top))
    if kind == "range":
        rng = ordered[-1] - ordered[0]
        return "The range of %s is %s: the biggest minus the smallest, %s - %s = %s." % (
            shown, _t(rng), _t(ordered[-1]), _t(ordered[0]), _t(rng))
    return ""
