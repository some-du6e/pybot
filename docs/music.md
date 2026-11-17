# Music

Dev Music (10 prompts) is mostly listening, concerts and streaming: a stated taste plus a request
for new music, what is popular, choosing a streaming service, what a first concert is like.
Learning asks are rare there (docs/hobbies.md), so weigh listening shapes first.
Probes: `tests/probes_music.py` (110 invented asks over every facet, plus near misses).

## Who answers what

- Genre picks ("I like reggae", "80s music", "famous opera singers"): examples rows in
  `knowledge/lists/music.py` (the big genres) and `knowledge/lists/music_genres.py` (30 more
  genres, decades and styles). `GENRE_WORDS` there is the `not` list of the generic
  famous-musicians and famous-painters rows, which used to win genre asks on a tie.
- More music like an artist ("I love Taylor Swift, who else?", "bands like Coldplay", "who
  sounds like Adele"): `modules/music_similar.py` with the table in `knowledge/music/artists.py`
  (100 artists). It needs a similarity cue, or a taste statement plus a request for something
  new; tickets, tours, lyrics and "her best songs" are not this. Names that are ordinary words
  (Queen, Drake, Prince, Eagles, Oasis, Nirvana, Madonna) need a music word and have per-row
  `not` words (Queen Elizabeth, Prince Harry, the Philadelphia Eagles). Score 0.78, over the
  trends module's popular-now answer (0.76), which "any more bands like that?" also reached.
- Learning an instrument: hobby_talk rows in `knowledge/hobbies/instruments.py` (take, start,
  first songs, time, practice, lessons, cost per instrument).
- Popular right now, new releases: the trends module.

## Measured

- Similar artists plus genre rows (round 1): dev +0.00, val +0.06 (1 better, 0 worse). Before,
  "I love Taylor Swift. Can you recommend similar artists?" got the famous painters list and
  17 genres got the same Taylor Swift / The Weeknd list.

## Open gaps (probes)

- "Who are the best X bands?" is typed as a fact ask, and the examples module only takes
  "which/what" fact asks as lists, so every genre row misses it (metal bands got school metals).
- No origin or history answers for genres ("Where did reggae come from?", "Who invented rock
  and roll?"), and about 70 theory, voice and recording terms have no glossary entry (BPM, key
  signature, sharps and flats, circle of fifths, semitone, soprano, EP, audio interface).
- "What's a musical scale?" and "What does an orchestra conductor do?" miss the glossary
  because only sport words are dropped as field qualifiers.

## Topic rows and small paths (task #185)

- The fallback `music.*` rows reach almost no val Music prompt: with every ent.* and music.* row
  skipped by the fallback (knowledge and list answers keep the rows' follow-up questions), Music val
  moved -0.09 and Technology +0.11 (one reply each); the dev loss was mostly music.instrument_choice,
  music.discover and music.emotions (5 dev replies).
- "Recording" alone is not music: `music.production` (fallback) and `music.production_software`
  (list) took "a screen recording app", "an app to record lectures" and "a voice recorder" and
  answered with DAWs. Both now need a music word; voice and lecture recorders are
  `knowledge/technology/recording.py`, screen recording `technology.howto.screen_recording`.
- Electronic instruments and studio gear (theremin, drum machine, sampler, loop pedal, vocoder,
  talk box, effects pedal, keytar, electronic drums, digital piano, electric violin, DJ controller,
  mixing desk) are in `glossary/music_electronic.py`; MIDI, amps and audio interfaces are in
  `glossary/music_terms.py`. "Can you recommend a good album?" with no genre is `music.albums`
  (`knowledge/lists/music_albums.py`).
- The trends module counts "who" as a bare-ask word, so "I'm looking for a new band. Who's popular
  right now?" takes the music row from the context, like "What's popular right now?" did.
  None of these moved a dev or val reply.
