"""Small value types passed between the pipeline stages."""

import random


class Candidate(object):
    """One proposed reply. `score` is the module's confidence that this is the best reply,
    on the shared scale documented in SWARM.md (0.95+ exact intent, 0.6-0.9 strong match,
    0.3-0.6 topical, below 0.1 fallback)."""

    __slots__ = ("text", "score", "module", "note")

    def __init__(self, text, score, module="", note=""):
        self.text = text
        self.score = float(score)
        self.module = module
        self.note = note

    def __repr__(self):
        return "Candidate(%r, %.3f, %r)" % (self.text[:40], self.score, self.module)


class Turn(object):
    """What the user said this turn, prepared once so modules can match it cheaply.

    raw       the message exactly as typed
    text      normalized: lowercase, typos and chat-speak fixed, contractions expanded,
              punctuation reduced to spaces except ? and apostrophes
    padded    " " + text + " ", for whole-word phrase tests: " dog " in turn.padded
    words     tokens of `text`
    wordset   frozenset(words)
    question  True when the message asks something

    Filled by make_turn from understanding/asks.py (see docs/understanding.md):
    sentences normalized sentences, in order
    focus     normalized text of the ask clause ("any easy lunch ideas ?")
    qtype     kind of ask: definition, used_for, list, comparison, howto, advice, yesno,
              why, when, quantity, opinion, explain, fact, request or statement
    subject   what the ask is about, articles stripped ("easy lunch"); "" if unknown
    topic     what the context clauses are about ("peru with mum in may"); "" if none
    asks      ((qtype, subject), ...) for every ask in the message, in order
    """

    __slots__ = ("raw", "text", "padded", "words", "wordset", "question", "tags",
                 "sentences", "focus", "qtype", "subject", "topic", "asks")

    def __init__(self, raw, text, words, question):
        self.raw = raw
        self.text = text
        self.padded = " " + text + " "
        self.words = words
        self.wordset = frozenset(words)
        self.question = question
        self.tags = set()
        self.sentences = (text,) if text else ()
        self.focus = text
        self.qtype = "statement"
        self.subject = ""
        self.topic = ""
        self.asks = ()

    def has(self, phrase):
        """Whole-word phrase test on the normalized text."""
        return (" " + phrase + " ") in self.padded

    def has_any(self, phrases):
        return any((" " + p + " ") in self.padded for p in phrases)


class Context(object):
    """Per-conversation state handed to modules: a seeded rng, memory, and history."""

    __slots__ = ("rng", "memory", "history", "seed")

    def __init__(self, seed, memory, history):
        self.seed = seed
        self.rng = random.Random(seed)
        self.memory = memory
        self.history = history
