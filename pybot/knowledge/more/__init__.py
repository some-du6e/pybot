"""More texts: what to say when the user asks for more ("Any other ideas?", "What else can I
do?", "Are there any other options?") after a reply. Read by pybot/memory/more.py.

Any .py file here (subfolders too) may define MORE = {note: text or [texts]}. The note is the
id the earlier reply came from: a knowledge entry id ("pets.cats.scratching_furniture"), a
fallback topic id ("health.stress"), an examples row id ("food.breakfast"), or a module's own
note ("sleep.routine:tip"). A knowledge entry may carry the same thing as a "more" field.

Write each text as a second answer on the same topic with other items than the first answer:
two or three specific tips or picks the first reply did not name, 150 to 400 characters, no
"also" or "another tip" framing that only makes sense after the first answer. Texts that
share half their content words with the earlier reply are skipped as repeats.
"""
