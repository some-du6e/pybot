"""Which instruments make up a kind of band or a music tradition, for "What instruments are in a
mariachi band?", "What instruments are used in traditional African music?", "What does a steel band
play on?", "What's in a big band?" (task #687). Before this, these got the beginner-instruments
list or the Afrobeats artists.

One row per ensemble: (names, answer). Names are whole-word phrases of the normalized text; ones
that are also a food or a dance (salsa, tango) only come as "X band" or "X music". The symphony
orchestra is music.concert.orchestra_instruments, Indian classical music aspects_more.py, and
choosing, learning or buying an instrument are other asks, so those words are in _NOT."""

_ASK = ["instrument", "instruments", "instrumentation", "lineup", "line up", "made up of", "make up",
        "consist*", "sections", "how many musicians", "how many players", "who plays what", "played on",
        "play on"]

_NOT = ["choose", "choosing", "pick", "picking", "should i", "should he", "should she", "should my",
        "easiest", "hardest", "best instrument", "learn*", "lesson*", "rent*", "buy*", "cost*", "price*",
        "hire", "hiring", "book a", "booking", "song", "songs", "playlist*"]

_ROWS = [
    (["mariachi", "mariachis", "mexican music", "mexican band*", "mexican folk music"],
     "A mariachi band, from western Mexico, is built on violins and trumpets plus three kinds of guitar: the "
     "regular Spanish guitar, the small, high-pitched vihuela that strums the rhythm, and the guitarron, a "
     "big, deep-bellied acoustic bass. Many groups add a folk harp, and the players all sing too."),
    (["steel band*", "steel drum band*", "steel orchestra*", "steelband*", "steel pan*", "steelpan*",
      "calypso music", "music of trinidad", "trinidad music", "caribbean music"],
     "A steel band, from Trinidad and Tobago, is made of steelpans: oil drums with the tops hammered into "
     "tuned notes. They run from the high tenor or lead pans through double seconds, guitar and cello pans "
     "down to the bass pans, backed by an engine room of drum kit, congas, cowbells and the iron, a car "
     "brake drum hit with metal beaters."),
    (["gamelan*", "indonesian music", "balinese music", "javanese music", "music of bali", "music of java"],
     "A gamelan, the traditional orchestra of Java and Bali in Indonesia, is mostly percussion played with "
     "mallets: bronze metallophones like the saron and gender, rows of small kettle gongs called bonang, big "
     "hanging gongs, and kendang drums that lead the tempo. Javanese gamelan can add a bamboo flute "
     "(suling), a two-string fiddle (rebab), a zither and singers."),
    (["bluegrass"],
     "A classic bluegrass band is all acoustic strings: banjo, picked fast three-finger style, mandolin, "
     "fiddle, acoustic guitar and upright bass, often with a Dobro, a resonator guitar played with a slide. "
     "There are no drums; the mandolin's off-beat chop and the bass keep time while the players trade solos "
     "and sing high, close harmonies."),
    (["salsa band*", "salsa music", "salsa orchestra*", "salsa group*", "cuban music", "afro cuban",
      "latin band*", "latin music"],
     "Salsa runs on percussion and brass: congas, bongos (the bongo player switches to a hand-held cowbell "
     "in the chorus), timbales with cowbells, and claves or a guiro, over a piano playing repeating "
     "montunos and a bass. Trumpets and trombones punch out the horn lines, with a lead singer answered by "
     "a chorus."),
    (["samba", "batucada", "brazilian music", "music of brazil", "bossa nova"],
     "Samba, from Brazil, is built on percussion: big surdo bass drums keep the beat, with the caixa snare, "
     "the repinique that calls the breaks, tamborims, agogo bells, ganza shakers and the cuica, a friction "
     "drum that squeaks. A Rio carnival samba school's bateria can have 200 or more drummers, and smaller "
     "groups add the cavaquinho, a small four-string guitar, plus guitar and pandeiro (a tambourine)."),
    (["big band*", "swing band*", "jazz orchestra*", "swing orchestra*"],
     "A swing-era big band has about 17 players in four sections: five saxophones (two altos, two tenors and "
     "a baritone), four trumpets, four trombones, and a rhythm section of piano, guitar, double bass and "
     "drums. Duke Ellington, Count Basie and Glenn Miller led the famous ones in the 1930s and 40s."),
    (["jazz", "jazz band*", "jazz combo*", "jazz trio*", "jazz quartet*", "jazz quintet*", "jazz ensemble*",
      "jazz group*"],
     "Jazz is usually played by a rhythm section of piano, double bass and drums, often with guitar, plus "
     "horns out front: saxophone, trumpet and sometimes trombone or clarinet. A small combo has three to six "
     "players who each take a solo over the tune's chords, while a swing big band has about 17, with full "
     "sections of saxes, trumpets and trombones."),
    (["string quartet*", "chamber music", "chamber group*", "chamber ensemble*", "piano trio*", "string trio*",
      "wind quintet*", "piano quintet*", "string quintet*"],
     "Chamber music is played by small groups with one player per part. A string quartet is two violins, a "
     "viola and a cello; a piano trio is piano, violin and cello; and a wind quintet is flute, oboe, "
     "clarinet, bassoon and French horn. Haydn shaped the string quartet, and Mozart and Beethoven wrote "
     "famous ones."),
    (["klezmer", "jewish music", "jewish folk music", "jewish wedding band*"],
     "Klezmer, the dance and wedding music of Eastern European Jews, centers on the clarinet, which wails "
     "and laughs over the tune, with violin, accordion, trumpet or trombone, double bass or tuba, and drums. "
     "Older bands also used the tsimbl, a hammered dulcimer."),
    (["celtic music", "celtic band*", "irish music", "irish traditional", "traditional irish", "irish folk",
      "irish band*", "irish session*", "scottish music", "scottish folk", "traditional scottish", "trad music",
      "trad session*"],
     "Irish and Scottish traditional music is played on fiddle, tin whistle, wooden flute, button accordion "
     "or concertina, and uilleann pipes in Ireland or Highland bagpipes in Scotland, with the bodhran, a "
     "hand-held frame drum, for rhythm. Modern bands add guitar, bouzouki, tenor banjo and the Celtic harp, "
     "and players swap reels and jigs at pub sessions."),
    (["african music", "african musical", "music of africa", "music from africa", "music in africa",
      "african drum*", "african instrument*", "african folk", "african tribal", "west african",
      "african traditional", "traditional african"],
     "Traditional African music is rich in drums and percussion: the djembe and the talking drum, which "
     "bends its pitch like speech, in West Africa, plus shakers, bells and xylophones like the balafon. "
     "Melodies come from the kora, a 21-string harp-lute played by Mande griots, the mbira or thumb piano of "
     "Zimbabwe, and fiddles and flutes, and the singing is often call and response."),
    (["marching band*", "drumline*", "drum line*", "drum corps"],
     "A marching band has woodwinds (flutes, clarinets, saxophones), brass (trumpets, mellophones, trombones, "
     "baritones and sousaphones or tubas) and a drumline of snare, tenor and bass drums and cymbals. Many "
     "school bands add a front ensemble of marimbas, vibraphones and keyboards on the sideline, plus a color "
     "guard with flags."),
    (["brass band*", "brass ensemble*", "second line band*", "new orleans band*"],
     "A British-style brass band has about 25 players, all brass plus percussion: cornets instead of "
     "trumpets, a flugelhorn, tenor horns, baritones, euphoniums, trombones and tubas, which they call "
     "basses. A New Orleans brass band is smaller and louder: trumpets, trombones, saxophones, a sousaphone "
     "and a snare and bass drum."),
    (["school band*", "concert band*", "wind band*", "wind ensemble*", "symphonic band*"],
     "A school concert band has woodwinds (flutes, clarinets, saxophones, sometimes oboes and bassoons), "
     "brass (trumpets, French horns, trombones, euphoniums and tubas) and percussion (snare, bass drum, "
     "cymbals, timpani and mallet instruments like the xylophone). Unlike an orchestra, it has no violins or "
     "cellos."),
    (["rock band*", "rock group*", "rock music", "punk band*", "metal band*", "garage band*"],
     "A standard rock band has lead vocals, electric guitar (often two, a lead and a rhythm guitarist), bass "
     "guitar and drums, and many add keyboards or synths. The bass and drums lock together as the rhythm "
     "section, while the guitars play riffs, chords and solos through amplifiers."),
    (["country band*", "country music", "country group*"],
     "A country band usually has acoustic and electric guitars, bass, drums, fiddle and the pedal steel "
     "guitar that gives country its weeping slide sound, often with piano, banjo or harmonica as well."),
    (["flamenco", "spanish music", "spanish folk music"],
     "Flamenco, from Andalusia in southern Spain, rests on three things: the guitar, the cante (singing) and "
     "the baile (dance), driven by palmas, rhythmic hand claps, and the dancers' footwork. Modern groups add "
     "the cajon, a box drum from Peru that Paco de Lucia's band brought in during the 1970s, and sometimes "
     "flute, violin or bass."),
    (["reggae", "reggae band*", "ska band*"],
     "A reggae band is usually drums, bass guitar, a rhythm guitar playing the off-beat chop called the "
     "skank, keyboards or organ and vocals, often with horns and hand percussion. The bass carries the "
     "groove, and the drummer's one drop rhythm puts the accent on the third beat."),
    (["funk band*", "funk music"],
     "A funk band has drums, an electric bass that often slaps and pops, a choppy rhythm guitar, keyboards "
     "such as organ or clavinet, and a horn section of trumpet, saxophone and trombone, all locked onto the "
     "first beat of the bar, as James Brown taught his bands."),
    (["zydeco", "cajun music", "cajun band*"],
     "Zydeco, the dance music of Louisiana's Black Creoles, is led by the accordion, with the frottoir, a "
     "metal rubboard worn like a vest and scraped with spoons, plus drums, electric bass and guitar. Cajun "
     "bands lean more on fiddle and accordion."),
    (["tango music", "tango orchestra*", "tango band*", "orquesta tipica", "argentine music",
      "music of argentina"],
     "A traditional tango orchestra, the orquesta tipica, has bandoneons, the square button accordions that "
     "give tango its sound, with violins, piano and double bass. Astor Piazzolla's smaller quintet added "
     "electric guitar."),
    (["taiko"],
     "Japanese taiko groups play big barrel drums, from the huge odaiko to the mid-sized nagado-daiko and "
     "the high, tight shime-daiko, plus small hand gongs and the shinobue bamboo flute, with shouts and "
     "big, choreographed strokes."),
    (["japanese music", "japanese traditional", "traditional japanese", "japanese instrument*",
      "japanese folk"],
     "Traditional Japanese music uses the koto, a 13-string zither, the three-string shamisen, the "
     "shakuhachi bamboo flute and taiko drums, while gagaku court music adds the sho mouth organ and the "
     "hichiriki, a double-reed pipe."),
    (["chinese music", "chinese traditional", "traditional chinese", "chinese orchestra*", "chinese folk",
      "chinese instrument*"],
     "A Chinese traditional orchestra has four sections: bowed strings led by the two-string erhu, plucked "
     "strings like the pipa (a lute), guzheng (a zither) and yangqin (a hammered dulcimer), winds such as "
     "the dizi bamboo flute and the sheng mouth organ, and percussion with drums, gongs and cymbals."),
    (["arabic music", "arab music", "middle eastern music", "middle eastern instrument*",
      "arabic instrument*", "egyptian music", "turkish music", "persian music"],
     "Arabic and Middle Eastern music is played on the oud, a fretless lute, the qanun, a plucked zither, "
     "the ney, a reed flute, and the violin, with the darbuka goblet drum and the riq, a tambourine, for "
     "rhythm. Persian music adds the santur, a hammered dulcimer, and the long-necked tar and setar."),
    (["andean", "music of the andes", "peruvian music", "bolivian music", "music of peru",
      "music of bolivia"],
     "Andean music from Peru, Bolivia and Ecuador uses panpipes (the siku or zampona), the quena, a notched "
     "bamboo flute, the charango, a small 10-string guitar once made from an armadillo shell, plus guitar "
     "and the bombo, a deep drum."),
    (["hawaiian music", "hawaiian instrument*", "hula music", "traditional hawaiian"],
     "Hawaiian music uses the ukulele, slack-key and steel guitar, and for traditional hula the ipu, a gourd "
     "drum, the pahu, a sharkskin drum, and uliuli, feathered gourd rattles."),
    (["polka"],
     "A polka band is built around the accordion or concertina, with clarinet, trumpet, a tuba or bass "
     "playing the oom-pah, and drums, sometimes with banjo or violin."),
]

ENTRIES = [
    {"id": "music.ensemble." + names[0].rstrip("*").replace(" ", "_"),
     "any": names,
     "also": [_ASK],
     "not": _NOT,
     "weight": 0.1,  # over the beginner-instruments list row (0.52) that "instruments" reaches
     "ask": "",
     "answers": [text]}
    for names, text in _ROWS
]
