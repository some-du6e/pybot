"""Whole-word phrase tests on normalized text, as plain string searches.

Normalized text is words joined by single spaces (normalize.py). The trigger phrases of
modules/knowledge.py, modules/examples.py and modules/trends.py match here: each word of a
phrase matches one whole word of the text, in order. A word is "=" (itself), "s" (itself or its
possessive: "sister" matches "sister's") or "*" (a stem: any word that starts with it and runs on
in letters, digits or apostrophes, except the stem's exceptions in `skip`, so "tent*" passes over
"tenth"; senses.prefix_exceptions).

These are the tests the phrase regexes "(?:^| )piece piece(?= |$)" made, with the same results and
the same match offsets. Compiling one regex per trigger cost seconds of warm() (task #610).
"""

WORD_CHARS = frozenset("abcdefghijklmnopqrstuvwxyz0123456789'")


class Words(object):
    """A phrase as consecutive whole words: parts [(word, how, skip)], how "=", "s" or "*"."""

    __slots__ = ("parts", "needle")

    def __init__(self, parts):
        self.parts = tuple((w, how, frozenset(skip)) for w, how, skip in parts)
        lead = []  # the text every match starts with: the words up to the first one that may run on
        for w, how, _ in self.parts:
            lead.append(w)
            if how != "=":
                break
        self.needle = " " + " ".join(lead)

    def span(self, s, padded=None):
        """(start, end) of the first match in `s`, as re.search reported it (start on the space
        before the first word, or 0), else None. `padded` is " " + s + " " when the caller has it."""
        if not self.parts:
            return None
        if padded is None:
            padded = " " + s + " "
        needle, parts = self.needle, self.parts
        i = padded.find(needle)
        while i >= 0:
            pos = i + 1
            for w, how, skip in parts:
                k = padded.find(" ", pos)
                if k < 0:
                    break
                tok = padded[pos:k]
                if how == "=":
                    if tok != w:
                        break
                elif how == "s":
                    if tok != w and tok != w + "'s":
                        break
                elif not (tok.startswith(w) and WORD_CHARS.issuperset(tok[len(w):]) and tok not in skip):
                    break
                pos = k + 1
            else:
                return (i - 1 if i else 0), pos - 2
            i = padded.find(needle, i + 1)
        return None

    def test(self, padded):
        """Whether the phrase matches the text whose padded form (" " + text + " ") is `padded`."""
        return self.span(None, padded) is not None
