"""Venue x aspect tables for pybot/modules/venues.py: theme and water parks, concerts, festivals,
theater, cinemas, film festivals, escape rooms. Every file here may define VENUES = [...]:

    {"id": "water_park",                       # unique per venue; two rows may share an id and cells
     "names": [r"water ?parks?", r"aqua ?parks?"],   # regex fragments, whole words, normalized text
     "not": [r"water park in my backyard"],    # optional: any match drops the venue
     "need": [r"movies?|films?"],              # optional: one must match too
     "keywords": ["water", "waterpark"],       # single words that route the module (router)
     "elsewhere": ["food", "dress"],           # optional: aspects another entry answers; asked, the module stays out
     "defer": {"height": r"roller ?coasters?"},  # optional: an aspect is answered elsewhere when this matches
     "cells": {"bring": "Bring a swimsuit ...", "safety": ("wording one", "wording two")}}

Aspect names are the ones in ASPECTS in pybot/modules/venues.py. Write a cell only where no
knowledge entry or fallback row already answers that ask well (pybot/knowledge/entertainment/
outings.py, stage.py): a venue with no cell for the asked aspect stays silent. Keep cells to two
or three sentences, about 200 to 350 characters, leading with the answer.
"""
