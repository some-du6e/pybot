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
- Terms (`glossary/music_terms.py`, 95 entries: theory, voices, performance, recording gear,
  release formats, earworm, Mozart effect). A `sense` list must never contain the term's own
  word: "flat" in the list for "flat" let "What is a flat in London?" through.
- Origins (`knowledge/music/origins.py`): 40 genres, 15 instruments, and 22 titles (King of Pop,
  Father of the Blues), which carry weight 0.15 so they beat the genre's origin entry that
  "father of" also reaches. "history" and "roots" count only next to the name ("history of
  jazz"), and learning or trouble words (began, developed, first, get started) are not origin
  cues: "I began playing violin" and "I've developed wrist pain playing piano" are not history.
- Listening, mind, making, singing, playing and concert asks: `knowledge/music/listening.py`,
  `brain.py`, `making.py`, `singing.py`, `playing.py`, `concerts.py`. Where hobby_talk's cells
  catch the same message with a wrong facet (its practice routine for quiet practice, its time
  cell for "how much should I spend"), the entry carries a small weight and a comment.
- Learning an instrument: hobby_talk rows in `knowledge/hobbies/instruments.py`. Popular right
  now: the trends module. Music to sleep to: also `sleep_aspects` (0.72) for its own shapes.

## Measured

- Similar artists plus genre rows: dev +0.00, val +0.06 (1 better, 0 worse). Before, "I love
  Taylor Swift. Can you recommend similar artists?" got the famous painters list and 17 genres
  got the same Taylor Swift / The Weeknd list.
- Terms, origins and titles moved no dev or val reply: they are for unseen prompts, so they only
  merge alongside a change that moves val.

## Open gaps

- "Who are the best X bands?" is typed as a fact ask, and the examples module only takes
  "which/what" fact asks as lists, so genre rows miss it (metal bands got school metals). The
  fix (one alternation in `_FACT_LIST`, plus "start with" in `_PICK`) waits for main's red
  test_examples (#397).
- hobby_talk's time facet misses "how many years" and catches "how much should I spend".
- "What does a conductor do?" with no music word gets the electrical conductor.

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

## Qualified lists, instrument families, world instruments (task #418)

- `knowledge/music/qualified.py`: performers by role (female/male singers, guitarists, drummers, DJs,
  boy bands, girl groups...), songs by occasion, decade or language, and world music genres. A genre
  word in the message hands the ask back to the genre rows; decades with a people word go to the
  decade artist rows in `lists/music_genres.py`.
- `knowledge/music/instrument_families.py`: family x aspect (common members, largest, smallest,
  oldest, easiest, how it sounds) and orchestra superlatives. Comparisons stay with `compare`.
- `glossary/music_world.py`: world and orchestral instruments. Accented letters normalize to a
  space, so "cajón" is matched by the alias "caj n".
- On the dev rows that came from val, the misses were facts about instrument families and world
  music, not more recommendation lists.

## Gear and standing crowds (task #488, Music twins)

- `knowledge/music/instrument_gear.py`: whether a MIDI keyboard makes sound, hooking one up, quiet
  drum practice, key count and weighted keys, small hands, analog vs digital synths, a first synth.
  Software asks ("which free app to make beats") stay with the music software rows.
- `knowledge/music/concert_going.py`: short or stuck behind tall people, pushing to the front,
  staying together in a crowd. Filming etiquette and camera policy are the venue `photos` cell:
  `music.concert.photography` (weight 0.15) now steps aside on rude/allowed/bring asks.
- "stadium show" and "arena shows" count as concerts in `ent.outings` (`_CONCERT`), and the
  famous-stadiums list row skips show, concert and packing asks.
- `knowledge/music/streaming.py`: Premium worth it, fixing repetitive recommendations, lossless,
  family and student plans, moving playlists, pay per stream. `genre_facts.py`: what "world music"
  covers, K-pop vs Western pop, idol training, BTS, the 1990s coastal rap feud, why hits sound alike.
- `knowledge/music/artist_songs.py`: 75 artists' best-known songs, built from a table. Triggers are
  the name, its possessive ("queen's": the bare word misses it) and "X songs" / "songs by X", which
  count as a second hit so a named artist outranks an occasion list (birthday songs, 0.72).
- `knowledge/music/song_meanings.py`: what 26 famous songs are about. Titles that are everyday words
  or films (Imagine, Yesterday, Creep, Africa, American Pie) need the artist or a song word.
- `knowledge/music/aspects_more.py`: Tidal, collaborative playlists, piano and drum tuning,
  drumstick sizes, a first instrument for a young child, ABBA Voyage, concert-video audio, Indian
  classical instruments, guitar smashing, why singers use Auto-Tune, one-hit wonder lists.
- Val note: after batches 1 and 2, Music val (21 prompts) stayed at 19.86% while dev Music went
  49% -> 77%: the val twins ask other aspects than the dev twins, so cover the topic, not the ask.

## Fame, ensembles, drums, tickets, songs (task #687, Music twins round 4)

- `knowledge/music/artist_fame.py`: who-is and why-famous profiles for 55 musicians and composers
  ("Why is Taylor Swift so famous?", "Who was Bob Marley?", "Tell me about Mozart"). Names that are
  ordinary words (Queen, Prince, U2) need a music word too. Song, tour, relationship and death words
  are in its `not` list, so artist_songs.py and the live rows keep those asks. The general people
  glossary (task #62) should skip musicians or reuse these rows.
- `knowledge/music/ensembles.py`: instruments of 29 bands and traditions (mariachi, steel band,
  gamelan, big band, string quartet, African, Celtic, Chinese, Arabic music...). Choosing, learning,
  buying and hiring words keep it off instrument-choice asks; the orchestra is
  music.concert.orchestra_instruments.
- `knowledge/music/aspects_round4.py`: drum kit parts, electronic vs acoustic kits, snare vs kick, a
  neighbour's drumming, cheap / sold-out / pricey concert tickets (the price row, 0.69, also takes
  "cheap"), writing rap, the easiest adult instrument, subgenres. "types of rock" alone is geology, so
  the types-of entry needs a music genre phrase ("rock music", "jazz", "hip hop").
- Measured: the fame and ensemble tables alone moved no dev reply and two val replies by a rounding
  error; with the drum, ticket, rap and subgenre rows the gate measured dev +0.00, val +0.03.
