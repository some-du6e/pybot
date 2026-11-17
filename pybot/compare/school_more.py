"""School pairs the subject tables were missing (task #216): dialect vs language, analog vs
digital clocks and high vs low sounds."""

PAIRS = [
    {"id": "language.dialect_language",
     "sides": [["dialect", "dialects"], ["language", "languages"]],
     "answer": "A dialect is a regional or social version of a language, with its own accent, words and grammar, like "
               "Scottish English or Bavarian German, while a language is the whole system its dialects belong to. "
               "Speakers of two dialects can usually understand each other, though the line is partly political: "
               "Swedish and Norwegian are understandable to each other's speakers yet count as separate languages."},
    {"id": "time.analog_digital_clock",
     "sides": [["analog", "analogue", "analog clock", "analogue clock", "clock with hands"],
               ["digital", "digital clock"]],
     "also": [["clock", "clocks", "watch", "watches", "time"]],
     "tight": True,
     "answer": "An analog clock shows the time with hands moving around a numbered face: the short hand points to the "
               "hour and the long hand to the minutes. A digital clock shows the time as numbers, like 7:45, so it's "
               "quicker to read exactly, while an analog face makes it easier to see how much time has passed or is "
               "left."},
    {"id": "sound.high_low",
     "sides": [["high", "high pitched", "high pitch", "higher"], ["low", "low pitched", "low pitch", "lower"]],
     "also": [["sound", "sounds", "pitch", "note", "notes", "tone", "tones", "noise", "noises"]],
     "tight": True,
     "answer": "A high sound comes from fast vibrations, many per second, like a whistle or a bird's chirp, while a "
               "low sound comes from slow vibrations, like a drum or a tuba. That speed is called the frequency. "
               "Small or short things, like little bells and short strings, tend to make high sounds, and big or "
               "long ones make low sounds."},
]
