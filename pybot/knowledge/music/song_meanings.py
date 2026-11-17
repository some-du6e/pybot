"""What a famous song is about: "What is Hotel California actually about?", "Is Every Breath You
Take a love song?", "What's the story behind Jolene?".

One row per song: (titles, words one of which must also be in the message or None, answer).
Titles that are everyday words or another work's name (Imagine, Yesterday, Creep, Africa,
Hallelujah, American Pie the film) need the artist or a song word. Titles are normalized text:
contractions expand ("do not stop believin") and "U.S.A." reads "you s a"."""

_MEANING = ["about", "mean", "means", "meaning", "meanings", "story behind", "the story", "really about",
            "actually about", "inspired", "inspiration", "written about", "write it", "wrote it", "refer*",
            "symbol*", "metaphor", "message", "interpret*", "theory", "theories", "hidden meaning", "love song",
            "real place", "real person", "patriotic", "protest song", "political", "anti war"]

_NOT = ["chords", "learn to play", "tabs", "karaoke", "cover", "covers", "sheet music", "ringtone", "movie", "film",
        "musical", "broadway"]

_ROWS = [
    (["hotel california"], None,
     "Don Henley has called it a song about America's high life gone sour: the 70s music business in Los Angeles, "
     "where fame, money and drugs pull you in and then won't let you go. The hotel isn't real; it stands for that "
     "lifestyle, hence 'you can check out any time you like, but you can never leave.'"),
    (["bohemian rhapsody"], None,
     "Freddie Mercury never explained it. On its face it's a young man confessing to a murder, pleading for his "
     "soul in an operatic trial and then breaking free in a hard-rock finale, and many fans hear Mercury's private "
     "struggle with his identity in it."),
    (["stairway to heaven"], None,
     "Robert Plant has said it's about a woman who gets everything she wants without giving anything back and "
     "thinks she can buy her way into heaven. The song builds from a quiet folk ballad to a hard-rock climax as it "
     "turns toward the hope that 'there's still time to change the road you're on.'"),
    (["american pie"], ["song", "don mclean", "mclean", "music died", "chevy", "levee", "lyrics"],
     "It's Don McLean's coded history of rock and roll. 'The day the music died' is February 3, 1959, when Buddy "
     "Holly, Ritchie Valens and the Big Bopper were killed in a plane crash, and the verses after it are widely "
     "read as the 1960s, with Bob Dylan as the jester and the Rolling Stones at Altamont."),
    (["imagine"], ["john lennon", "lennon", "beatles", "song"],
     "John Lennon's Imagine asks you to picture a world with no countries, religion or possessions, where everyone "
     "lives in peace. Lennon called it 'virtually the Communist Manifesto' with a sugar coating, and Yoko Ono's "
     "poetry inspired it; she's now credited as co-writer."),
    (["born in the you s a", "born in the usa"], None,
     "Despite its fist-pumping chorus, Born in the U.S.A. is a bitter song about a Vietnam veteran who comes home to "
     "no job, no help and a country that has forgotten him. People who only hear the chorus mistake it for a "
     "patriotic anthem, which is why it keeps turning up at political rallies."),
    (["every breath you take"], None,
     "It sounds like a love song, but Sting wrote it about obsession and control after his marriage broke up, and "
     "he has called it sinister and ugly. The narrator is watching someone's every move, which makes it an odd "
     "choice for a wedding."),
    (["smells like teen spirit"], None,
     "Kurt Cobain took the title from graffiti his friend Kathleen Hanna wrote on his wall, 'Kurt smells like Teen "
     "Spirit,' not knowing Teen Spirit was a deodorant. The lyrics mock his generation's apathy and the very idea "
     "of an anthem, which is partly why it became one."),
    (["hey jude"], None,
     "Paul McCartney wrote it in 1968 to comfort John Lennon's five-year-old son Julian while his parents divorced; "
     "it started out as 'Hey Jules.' The message is simple: don't be afraid, let love in and make it better."),
    (["hallelujah"], ["leonard cohen", "cohen", "jeff buckley", "buckley", "song", "lyrics", "shrek"],
     "Leonard Cohen's Hallelujah is about love, desire and faith that never work out perfectly, told through Bible "
     "stories like King David and Bathsheba and Samson and Delilah. Its 'cold and broken hallelujah' is praise that "
     "comes out of heartbreak, and Jeff Buckley's 1994 cover made it famous."),
    (["like a rolling stone"], ["bob dylan", "dylan", "song", "lyrics"],
     "Bob Dylan's Like a Rolling Stone taunts a once-privileged young woman who has lost everything and now has to "
     "get by 'like a complete unknown.' Its sneer at comfort and status made it a defining song of 1965."),
    (["losing my religion"], ["r e m", "rem", "song", "lyrics", "michael stipe", "stipe"],
     "It isn't about religion. In the American South, 'losing my religion' means losing your temper or being at "
     "the end of your rope, and Michael Stipe used it for a song about unrequited love and saying too much."),
    (["wonderwall"], None,
     "Noel Gallagher first said Wonderwall was about his girlfriend Meg Mathews, then later that it's about an "
     "imaginary friend who comes to save you from yourself. The word comes from George Harrison's 1968 album "
     "Wonderwall Music."),
    (["fast car"], ["tracy chapman", "chapman", "luke combs", "song", "lyrics"],
     "Tracy Chapman's Fast Car follows a young woman working at a convenience store and caring for her alcoholic "
     "father, who hopes a fast car and a new city will carry her out of poverty. It's about the dream of escape and "
     "how hard that cycle is to break."),
    (["mr brightside"], None,
     "Brandon Flowers wrote Mr. Brightside after catching his girlfriend cheating on him in a Las Vegas bar, so "
     "it's jealousy and paranoia set to an upbeat rush."),
    (["viva la vida"], None,
     "It's sung by a deposed king looking back on the power he lost: 'I used to rule the world.' Chris Martin "
     "took the title, Spanish for 'long live life,' from a Frida Kahlo painting."),
    (["purple rain"], None,
     "Prince said purple rain is about the end of the world, being with the one you love and letting faith guide "
     "you through it, with the red and blue of a bloody sky blending into purple. The song itself is an apology to "
     "someone he hurt."),
    (["yesterday"], ["beatles", "mccartney", "song", "lyrics"],
     "Yesterday is about a sudden lost love and wishing you could go back to before it ended. Paul McCartney dreamed "
     "the melody and sang 'Scrambled eggs, oh my baby how I love your legs' as a placeholder until the real words "
     "came."),
    (["africa"], ["toto", "song", "lyrics", "rains down"],
     "Toto's David Paich wrote Africa about a lonely man torn between a woman and his longing for a continent he "
     "only knew from documentaries and National Geographic; Paich hadn't been there himself."),
    (["do not stop believin*", "dont stop believin*"], ["journey", "song", "lyrics", "south detroit"],
     "Journey's Don't Stop Believin' is about small-town dreamers, a 'small town girl' and a 'city boy,' chasing "
     "hope and love in a city at night. And no, 'South Detroit' isn't a real place; Steve Perry just liked how it "
     "sounded."),
    (["blowin in the wind", "blowing in the wind"], ["bob dylan", "dylan", "song", "lyrics"],
     "Bob Dylan's Blowin' in the Wind asks questions about war, freedom and justice, like how many roads a man must "
     "walk down before you call him a man. The answer 'blowin' in the wind' is obvious but ignored, and the song "
     "became an anthem of the civil rights movement."),
    (["creep"], ["radiohead", "thom yorke", "song", "lyrics"],
     "Radiohead's Creep is about feeling unworthy of someone you admire: Thom Yorke wrote it about a girl he was "
     "infatuated with at university, and its 'I'm a creep, I'm a weirdo' chorus made it an anthem for outsiders."),
    (["sweet caroline"], None,
     "Neil Diamond has said a magazine photo of young Caroline Kennedy on a pony gave him the title, though the song "
     "was really about his wife at the time, Marcia. It's now a singalong at Boston Red Sox games and weddings."),
    (["billie jean"], None,
     "Billie Jean is about a woman who claims the singer is the father of her child, which he denies. Michael "
     "Jackson said it grew out of the paternity claims some fans made against his brothers."),
    (["jolene"], None,
     "Dolly Parton wrote Jolene about a red-haired bank teller who flirted with her husband, Carl Dean: the song "
     "begs a more beautiful woman not to take her man 'just because you can.' The name came from a young fan who "
     "asked for her autograph."),
    (["piano man"], ["billy joel", "joel", "song", "lyrics"],
     "Billy Joel based Piano Man on six months playing at the Executive Room, a Los Angeles piano bar, under the "
     "name Bill Martin. The regulars in the song, like the bartender who wants to be a movie star, were people he "
     "met there."),
]

ENTRIES = [
    {"id": "music.song_meaning." + titles[0].replace(" ", "_").replace("*", ""),
     "any": titles,
     "also": [_MEANING] + ([needs] if needs else []),
     "not": _NOT,
     "ask": "",
     "answers": [text]}
    for titles, needs, text in _ROWS
]
