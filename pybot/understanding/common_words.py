"""Words found in so many messages that the trigger indexes (modules/knowledge.py,
modules/fallback.py) file a trigger under one of them only when it has no other word: "what
jobs" goes under "jobs", though more triggers say "jobs" than "what". The index only decides
which triggers get tested, so this list changes speed, never what matches."""

COMMON = frozenset("""
    a about after all also am an and another any are as at be been before being best but by can
    could did do does done each every few for from get go going good got had has have he her here
    him his how i if in into is it its just know like lot lots make many may me might more most
    much must my need new no not of off on one only or other our out over same shall she should so
    some such than that the their them then there these they this those to too up us very want
    was we were what when where which who whom whose why will with would yes you your
""".split())
