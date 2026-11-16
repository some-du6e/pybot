"""Modules propose candidate replies. Each file here defines MODULE (or MODULES), an object with:

    name       unique dotted name, e.g. "smalltalk"
    keywords   normalized words that route a turn to it (or always = True)
    priority   tie-breaker in the arbiter (default 0)
    propose(turn, ctx) -> list of Candidate
"""
