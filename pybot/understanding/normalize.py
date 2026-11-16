"""Normalize what the user typed into a Turn.

Word-level fixes (typos, chat-speak, spelling variants) come from every file in
pybot/understanding/lexicon/ that defines REPLACE = {"wrong": "right", ...}. Add a new
file there for a new batch instead of editing a shared one. Keys and values are lowercase
single words or short phrases; values may be phrases ("u" -> "you", "idk" -> "i do not know").
"""

import importlib
import pkgutil
import re

from ..core.types import Turn

CONTRACTIONS = {
    "i'm": "i am", "im": "i am", "i've": "i have", "i'll": "i will", "i'd": "i would",
    "you're": "you are", "youre": "you are", "you've": "you have", "you'll": "you will", "you'd": "you would",
    "he's": "he is", "she's": "she is", "it's": "it is", "that's": "that is", "thats": "that is",
    "what's": "what is", "whats": "what is", "where's": "where is", "who's": "who is", "how's": "how is",
    "there's": "there is", "here's": "here is", "let's": "let us", "we're": "we are", "they're": "they are",
    "we've": "we have", "they've": "they have", "we'll": "we will", "they'll": "they will",
    "isn't": "is not", "aren't": "are not", "wasn't": "was not", "weren't": "were not",
    "don't": "do not", "dont": "do not", "doesn't": "does not", "doesnt": "does not", "didn't": "did not",
    "didnt": "did not", "can't": "can not", "cant": "can not", "cannot": "can not", "won't": "will not",
    "wont": "will not", "wouldn't": "would not", "shouldn't": "should not", "couldn't": "could not",
    "haven't": "have not", "hasn't": "has not", "hadn't": "had not", "y'all": "you all",
}

_TOKEN = re.compile(r"[a-z0-9]+(?:'[a-z]+)?")
_QUESTION_START = frozenset(("what", "how", "why", "when", "where", "who", "which", "can", "could",
                             "should", "would", "is", "are", "do", "does", "did", "will", "any", "whats"))
_replace = None


def _lexicon():
    global _replace
    if _replace is None:
        table = {}
        pkg = importlib.import_module("pybot.understanding.lexicon")
        names = sorted(i.name for i in pkgutil.iter_modules(pkg.__path__, pkg.__name__ + "."))
        for name in names:
            table.update(getattr(importlib.import_module(name), "REPLACE", {}))
        _replace = table
    return _replace


def normalize(text):
    """Lowercase, unify quotes, expand contractions, apply the lexicon, keep words and '?'."""
    s = text.lower().replace("’", "'").replace("‘", "'").replace("`", "'")
    s = s.replace("?", " ? ")
    table = _lexicon()
    out = []
    for tok in _TOKEN.findall(s) if "?" not in s else re.findall(r"[a-z0-9]+(?:'[a-z]+)?|\?", s):
        tok = CONTRACTIONS.get(tok, tok)
        tok = table.get(tok, tok)
        out.append(tok)
    return " ".join(" ".join(out).split())


def make_turn(raw):
    text = normalize(raw)
    words = [w for w in text.split() if w != "?"]
    question = "?" in text or (bool(words) and words[0] in _QUESTION_START)
    turn = Turn(raw, text, words, question)
    p = _asks.parse(raw)
    turn.sentences, turn.focus, turn.qtype = p.sentences, p.focus, p.qtype
    turn.subject, turn.topic, turn.asks = p.subject, p.topic, p.asks
    return turn


from . import asks as _asks  # noqa: E402  (asks imports normalize() from this module)
