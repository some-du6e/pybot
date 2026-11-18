"""The ask after a leading acknowledgment: "That's great, thanks. What comes after 10?" -> "What
comes after 10?". Follow-ups often open by acknowledging the last reply, and strict parsers (the
sequence and calendar asks) want only the ask. Which sentences count as an acknowledgment is
coref's rule ("That sounds great.", "Okay, thanks!", "That makes sense.")."""

from .asks import split_sentences
from .coref import _is_ack


def strip_acks(raw):
    """raw without its leading acknowledgment sentences; raw itself when nothing else is left."""
    parts = split_sentences(raw or "")
    i = 0
    while i < len(parts) - 1 and _is_ack(parts[i][0]):
        i += 1
    if not i:
        return raw or ""
    return " ".join(p for p, _ in parts[i:])
