"""Two discounts stacked: "30% off, then an extra 20% off: is that 50%?", "40% off plus a 15% coupon".

The second discount comes off the already-reduced price, so the module works out the real total
from the two percentages in the raw message (normalizing drops the % sign) and answers at 0.8: a
computed answer on the user's own numbers beats a general deals tip.
"""

import re

from ..core.types import Candidate

SCORE = 0.8

_PCT = re.compile(r"(\d{1,2}(?:\.\d+)?)\s?(?:%|percent\b)", re.I)
# The two discounts must be stacked, not compared ("is 30% off better than 20% off?").
_STACK = re.compile(r"\b(?:extra|additional|another|on top|then|stack\w*|plus|combined|add up|adds up|double"
                    r"|two discounts|same as|equal|on sale price|off the sale|already (?:on sale|marked down|discounted)"
                    r"|coupon|code)\b", re.I)
# The user names a total to check ("is that 50%?", "the same as half off?"). "How much is it?" names none.
_CLAIM = re.compile(r"\b(?:same as|equal|equals|add up to|adds up to)\b|(?<!how much )(?<!what )\b(?:is that|is it)\b"
                    r"|\b(?:does that|does it) (?:mean|equal|make|come to|add)", re.I)
# Two offers to choose between are not stacked: "20% off or 15% off plus free shipping?", "store A has
# 30% off and store B has 25%". Tested on the words between the two percentages.
_ALTERNATIVE = re.compile(r"\b(?:or|versus|vs|store b|shop b|other store|other shop|another store|another shop"
                          r"|the other one|other site|another site)\b", re.I)
_DISCOUNT = re.compile(r"\b(?:off|discount\w*|coupon\w*|markdown\w*|sale)\b", re.I)
_NOT = re.compile(r"\b(?:tip|tips|tax|interest|apr|grade|battery|body fat|humidity|chance|probability|odds|tariff"
                  r"|commission|raise|salary|return on)\b", re.I)


def _fmt(x):
    return ("%.0f" % x) if abs(x - round(x)) < 0.05 else ("%.1f" % x)


class DiscountStack(object):
    name = "discount_stack"
    keywords = frozenset(("off", "discount", "discounts", "coupon", "coupons", "extra", "additional", "stack",
                          "stacked", "stacking", "markdown", "plus"))
    priority = 0

    def propose(self, turn, ctx):
        raw = turn.raw or ""
        spans = list(_PCT.finditer(raw))
        found = [float(m.group(1)) for m in spans]
        if len(found) < 2 or not _STACK.search(raw) or not _DISCOUNT.search(raw) or _NOT.search(raw):
            return []
        if _ALTERNATIVE.search(raw[spans[0].end():spans[1].start()]):
            return []
        a, b = found[0], found[1]
        if not (0 < a < 100 and 0 < b < 100):
            return []
        left = (100 - a) * (100 - b) / 100.0
        total = 100 - left
        added = a + b
        claimed = found[2] if len(found) > 2 else None
        if claimed is not None and abs(claimed - total) < 0.6:
            head = "Yes, that's %s%% off in total" % _fmt(total)
        elif claimed is not None:
            head = "No, it's %s%% off, not %s%%" % (_fmt(total), _fmt(claimed))
        elif _CLAIM.search(raw):
            head = "No, it's %s%% off, not %s%%" % (_fmt(total), _fmt(added))
        else:
            head = "You save %s%% in total, not %s%%" % (_fmt(total), _fmt(added))
        text = ("%s: the second discount comes off the already-reduced price. %s%% off leaves %s%% of the price, and "
                "%s%% off that leaves %s%%. On a $100 item you'd pay $%s." % (head, _fmt(a), _fmt(100 - a), _fmt(b),
                                                                              _fmt(left), _fmt(left)))
        return [Candidate(text, SCORE, self.name, "discount_stack")]


MODULE = DiscountStack()
