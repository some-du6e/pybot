"""An artist's best-known songs, for "Which Johnny Cash songs should I put on a playlist for my
grandpa?", "What are Dolly Parton's best songs?", "Where do I start with Fleetwood Mac?".

One row per artist: (names, extra `not` words, answer). Names are whole-word phrases of the
normalized text (accents and "&" drop: "beyonc", "simon garfunkel", "ac dc"). Names that are also
ordinary words (Queen, Prince, Eagles, Drake, Nirvana, Madonna, U2, Carpenters) carry their own
`not` words. Similar-artist asks belong to modules/music_similar.py, new releases to the trends
module, and tours, tickets and learning to play a song to their own entries, so those words are
in _NOT."""

_SONG_ASK = ["song", "songs", "hits", "hit songs", "tracks", "playlist*", "best of", "greatest hits", "essentials",
             "classics", "best known", "singles", "tunes", "where to start", "where do i start", "start with",
             "get into", "listen to first", "favorite songs", "his best", "her best", "their best", "best stuff"]

_NOT = ["similar", "sound like", "sounds like", "artists like", "bands like", "singers like", "music like",
        "more like", "ticket*", "tour", "tours", "touring", "concert*", "newest", "latest", "new album*",
        "new song", "new songs", "new single*", "new music", "upcoming", "this year", "lyrics to", "how old",
        "net worth", "married", "learn*", "chords", "guitar", "piano", "ukulele", "sheet music", "cover band*",
        "who sang", "who sings", "who wrote", "mean", "means", "meaning"]

_ROWS = [
    # ---- country and classic country
    (["patsy cline"], [],
     "Patsy Cline's essentials are Crazy, I Fall to Pieces, Walkin' After Midnight, She's Got You and Sweet Dreams, "
     "and Back in Baby's Arms and You Belong to Me make lovely additions."),
    (["johnny cash"], [],
     "Johnny Cash's classics are Ring of Fire, I Walk the Line, Folsom Prison Blues, A Boy Named Sue and Man in "
     "Black, plus Jackson, his duet with June Carter, and his late cover of Hurt."),
    (["dolly parton"], [],
     "Start with Jolene, 9 to 5, Coat of Many Colors, I Will Always Love You, which she wrote long before Whitney "
     "Houston's version, and Islands in the Stream with Kenny Rogers. Here You Come Again is a fun upbeat pick."),
    (["willie nelson"], [],
     "Willie Nelson's best-known songs are On the Road Again, Always on My Mind, Blue Eyes Crying in the Rain, "
     "Mammas Don't Let Your Babies Grow Up to Be Cowboys with Waylon Jennings, and Crazy, which he wrote for "
     "Patsy Cline."),
    (["loretta lynn"], [],
     "Loretta Lynn's classics are Coal Miner's Daughter, You Ain't Woman Enough, Don't Come Home A-Drinkin', Fist "
     "City and You're Lookin' at Country, plus her duets with Conway Twitty like After the Fire Is Gone."),
    (["hank williams"], [],
     "Hank Williams's essentials are Your Cheatin' Heart, I'm So Lonesome I Could Cry, Hey, Good Lookin', "
     "Jambalaya (On the Bayou), Cold, Cold Heart and Lovesick Blues."),
    (["john denver"], [],
     "John Denver's best-loved songs are Take Me Home, Country Roads, Annie's Song, Rocky Mountain High, Leaving on "
     "a Jet Plane, Sunshine on My Shoulders and Thank God I'm a Country Boy."),
    (["kenny rogers"], [],
     "Kenny Rogers's essentials are The Gambler, Lucille, Coward of the County, Lady, She Believes in Me and "
     "Islands in the Stream with Dolly Parton."),
    (["garth brooks"], [],
     "Garth Brooks's biggest songs are Friends in Low Places, The Dance, The Thunder Rolls, If Tomorrow Never "
     "Comes, Callin' Baton Rouge and Unanswered Prayers."),
    (["george strait"], [],
     "George Strait's classics are Amarillo by Morning, All My Ex's Live in Texas, Check Yes or No, The Chair, "
     "I Cross My Heart and Troubadour."),
    (["reba mcentire", "reba"], [],
     "Reba McEntire's best-known songs are Fancy, Does He Love You with Linda Davis, The Night the Lights Went Out "
     "in Georgia, Is There Life Out There and I'm a Survivor."),
    (["shania twain"], [],
     "Shania Twain's hits are Man! I Feel Like a Woman!, You're Still the One, That Don't Impress Me Much, Any Man "
     "of Mine, From This Moment On and Forever and for Always."),
    # ---- crooners, jazz, soul
    (["frank sinatra", "sinatra"], ["nancy sinatra"],
     "Frank Sinatra's signature songs are Fly Me to the Moon, My Way, Strangers in the Night, New York, New York, "
     "The Way You Look Tonight and Come Fly with Me, and I've Got You Under My Skin is a romantic pick."),
    (["dean martin"], [],
     "Dean Martin's best-loved songs are That's Amore, Everybody Loves Somebody, Volare, Ain't That a Kick in the "
     "Head and Sway, plus Let It Snow! Let It Snow! Let It Snow! at Christmas."),
    (["nat king cole"], [],
     "Nat King Cole's classics are Unforgettable, Mona Lisa, L-O-V-E, When I Fall in Love, Smile, Nature Boy and "
     "The Christmas Song."),
    (["ella fitzgerald"], [],
     "Ella Fitzgerald's essentials are Dream a Little Dream of Me and Cheek to Cheek with Louis Armstrong, A-Tisket, "
     "A-Tasket, Summertime, Mack the Knife from her live Berlin album, and her Cole Porter and Gershwin songbooks."),
    (["louis armstrong"], [],
     "Louis Armstrong's best-known songs are What a Wonderful World, Hello, Dolly!, La Vie en Rose, When the Saints "
     "Go Marching In and Mack the Knife."),
    (["ray charles"], [],
     "Ray Charles's classics are Georgia on My Mind, Hit the Road Jack, What'd I Say, I Got a Woman, Unchain My "
     "Heart and I Can't Stop Loving You."),
    (["aretha franklin", "aretha"], [],
     "Aretha Franklin's essentials are Respect, (You Make Me Feel Like) A Natural Woman, Think, Chain of Fools, I "
     "Say a Little Prayer and Ain't No Way."),
    (["etta james"], [],
     "Etta James's best-loved songs are At Last, I'd Rather Go Blind, Something's Got a Hold on Me, Tell Mama and "
     "A Sunday Kind of Love."),
    (["marvin gaye"], [],
     "Marvin Gaye's essentials are What's Going On, Let's Get It On, I Heard It Through the Grapevine, Sexual "
     "Healing, and Ain't No Mountain High Enough with Tammi Terrell."),
    (["stevie wonder"], [],
     "Stevie Wonder's classics are Superstition, Isn't She Lovely, Sir Duke, Signed, Sealed, Delivered I'm Yours, "
     "Higher Ground, You Are the Sunshine of My Life and I Just Called to Say I Love You."),
    (["the temptations", "temptations"], ["temptation"],
     "The Temptations' classics are My Girl, Ain't Too Proud to Beg, Just My Imagination, Papa Was a Rollin' "
     "Stone, The Way You Do the Things You Do and Get Ready."),
    (["the supremes", "supremes", "diana ross"], [],
     "The Supremes' hits are Stop! In the Name of Love, Baby Love, You Can't Hurry Love, Where Did Our Love Go and "
     "You Keep Me Hangin' On, and Diana Ross's solo classics include Ain't No Mountain High Enough and I'm Coming "
     "Out."),
    (["whitney houston", "whitney"], [],
     "Whitney Houston's biggest songs are I Will Always Love You, I Wanna Dance with Somebody, Greatest Love of All, "
     "How Will I Know, I Have Nothing and Saving All My Love for You."),
    (["tina turner"], [],
     "Tina Turner's best-known songs are What's Love Got to Do with It, The Best, Proud Mary, Private Dancer, We "
     "Don't Need Another Hero and River Deep, Mountain High."),
    (["barbra streisand", "streisand"], [],
     "Barbra Streisand's classics are The Way We Were, People, Evergreen, Woman in Love, Don't Rain on My Parade "
     "and Memory."),
    (["neil diamond"], [],
     "Neil Diamond's best-loved songs are Sweet Caroline, Cracklin' Rosie, Song Sung Blue, America, Forever in Blue "
     "Jeans, I'm a Believer, a hit for the Monkees, and You Don't Bring Me Flowers with Barbra Streisand."),
    (["celine dion"], [],
     "Celine Dion's biggest songs are My Heart Will Go On, Because You Loved Me, It's All Coming Back to Me Now, "
     "The Power of Love and I'm Alive."),
    # ---- rock and roll, 60s and 70s
    (["elvis presley", "elvis"], ["costello"],
     "Elvis's biggest songs are Hound Dog, Jailhouse Rock, Heartbreak Hotel, Love Me Tender, Can't Help Falling in "
     "Love, Suspicious Minds and Blue Suede Shoes; Always on My Mind and If I Can Dream are gentler picks."),
    (["buddy holly"], [],
     "Buddy Holly's classics are That'll Be the Day, Peggy Sue, Everyday, Not Fade Away, Rave On and Words of Love."),
    (["chuck berry"], [],
     "Chuck Berry's essentials are Johnny B. Goode, Roll Over Beethoven, Maybellene, Sweet Little Sixteen, Rock and "
     "Roll Music and No Particular Place to Go."),
    (["roy orbison"], [],
     "Roy Orbison's best-loved songs are Oh, Pretty Woman, Crying, Only the Lonely, In Dreams, Running Scared and "
     "You Got It."),
    (["the beatles", "beatles"], [],
     "The Beatles songs everyone knows are Hey Jude, Let It Be, Yesterday, Here Comes the Sun, Come Together, Twist "
     "and Shout, A Hard Day's Night and In My Life, and Abbey Road is the album to hear start to finish."),
    (["rolling stones"], [],
     "The Rolling Stones' biggest songs are (I Can't Get No) Satisfaction, Paint It Black, Gimme Shelter, Sympathy "
     "for the Devil, Start Me Up, Angie, Wild Horses and You Can't Always Get What You Want."),
    (["bob dylan"], [],
     "Bob Dylan's essentials are Like a Rolling Stone, Blowin' in the Wind, The Times They Are a-Changin', Mr. "
     "Tambourine Man, Knockin' on Heaven's Door, Tangled Up in Blue and Don't Think Twice, It's All Right."),
    (["simon and garfunkel", "simon garfunkel"], [],
     "Simon & Garfunkel's classics are The Sound of Silence, Mrs. Robinson, Bridge over Troubled Water, The Boxer, "
     "Scarborough Fair and Cecilia."),
    (["beach boys"], [],
     "The Beach Boys' best-known songs are Good Vibrations, Wouldn't It Be Nice, God Only Knows, Surfin' U.S.A., "
     "California Girls, Kokomo and Barbara Ann."),
    (["the carpenters", "karen carpenter"], ["carpentry", "hire", "contractor*"],
     "The Carpenters' classics are (They Long to Be) Close to You, We've Only Just Begun, Top of the World, "
     "Yesterday Once More, Superstar and Rainy Days and Mondays."),
    (["elton john"], [],
     "Elton John's biggest songs are Your Song, Tiny Dancer, Rocket Man, Bennie and the Jets, Candle in the Wind, "
     "I'm Still Standing, Don't Let the Sun Go Down on Me and Can You Feel the Love Tonight."),
    (["billy joel"], [],
     "Billy Joel's best-loved songs are Piano Man, Uptown Girl, Just the Way You Are, Only the Good Die Young, "
     "Vienna, We Didn't Start the Fire and She's Always a Woman."),
    (["abba"], [],
     "ABBA's hits are Dancing Queen, Mamma Mia, Waterloo, Take a Chance on Me, The Winner Takes It All, Fernando, "
     "Super Trouper and Gimme! Gimme! Gimme!, and the ABBA Gold album collects nearly all of them."),
    (["fleetwood mac"], [],
     "Fleetwood Mac's essentials are Dreams, Go Your Own Way, The Chain, Landslide, Rhiannon, Everywhere and Don't "
     "Stop, and Rumours is the album to hear first."),
    (["queen"], ["elizabeth*", "king*", "royal*", "drag", "prom", "beauty", "dairy", "bed", "size", "bee", "bees",
                 "ant", "ants", "chess", "disney", "princess*", "snow", "homecoming", "queen of", "dancing queen"],
     "Queen's biggest songs are Bohemian Rhapsody, Don't Stop Me Now, We Will Rock You, We Are the Champions, "
     "Another One Bites the Dust, Somebody to Love, Radio Ga Ga and Under Pressure with David Bowie."),
    (["led zeppelin"], [],
     "Led Zeppelin's essentials are Stairway to Heaven, Whole Lotta Love, Kashmir, Black Dog, Immigrant Song, Rock "
     "and Roll and Ramble On."),
    (["pink floyd"], [],
     "Pink Floyd's best-known songs are Comfortably Numb, Wish You Were Here, Another Brick in the Wall (Part 2), "
     "Money, Time and Shine On You Crazy Diamond, and The Dark Side of the Moon is the album to start with."),
    (["the eagles", "eagles"], ["philadelphia", "football", "nfl", "bird*", "super bowl", "bald", "eagle scout*",
                                "team", "game"],
     "The Eagles' classics are Hotel California, Take It Easy, Desperado, Peaceful Easy Feeling, Lyin' Eyes, Life "
     "in the Fast Lane and Tequila Sunrise."),
    (["bruce springsteen", "springsteen"], [],
     "Bruce Springsteen's essentials are Born to Run, Thunder Road, Dancing in the Dark, Born in the U.S.A., The "
     "River, Glory Days and Streets of Philadelphia."),
    (["bee gees"], [],
     "The Bee Gees' classics are Stayin' Alive, How Deep Is Your Love, Night Fever, You Should Be Dancing, To Love "
     "Somebody, Massachusetts and Too Much Heaven."),
    (["bob marley"], [],
     "Bob Marley's essentials are One Love, Three Little Birds, No Woman, No Cry, Redemption Song, Is This Love, "
     "Could You Be Loved and Buffalo Soldier, all on the Legend album."),
    # ---- 80s and 90s
    (["michael jackson"], [],
     "Michael Jackson's essentials are Billie Jean, Thriller, Beat It, Smooth Criminal, Man in the Mirror, Don't "
     "Stop 'Til You Get Enough, Black or White and Rock with You."),
    (["madonna"], ["painting*", "virgin mary", "and child", "statue", "renaissance", "icon*"],
     "Madonna's biggest hits are Like a Prayer, Vogue, Material Girl, Like a Virgin, Holiday, Into the Groove, Papa "
     "Don't Preach and Hung Up."),
    (["prince"], ["harry*", "william*", "charles*", "george*", "princess*", "royal*", "disney", "frog", "fresh prince",
                  "persia", "little prince", "charming", "caspian", "edward island", "crown prince"],
     "Prince's essentials are Purple Rain, When Doves Cry, Kiss, Little Red Corvette, 1999, Let's Go Crazy and "
     "Raspberry Beret."),
    (["cher"], [],
     "Cher's biggest hits are Believe, If I Could Turn Back Time, Gypsys, Tramps & Thieves, I Got You Babe with "
     "Sonny, Strong Enough and The Shoop Shoop Song."),
    (["bon jovi"], [],
     "Bon Jovi's biggest songs are Livin' on a Prayer, You Give Love a Bad Name, It's My Life, Wanted Dead or "
     "Alive, Always and Bad Medicine."),
    (["ac dc"], ["current", "power", "adapter", "volt*", "electric*", "charger", "converter"],
     "AC/DC's essentials are Back in Black, Highway to Hell, Thunderstruck, You Shook Me All Night Long, T.N.T. and "
     "Hells Bells."),
    (["nirvana"], ["buddhis*", "meditat*", "enlighten*", "spiritual", "reach nirvana", "pure nirvana"],
     "Nirvana's essential songs are Smells Like Teen Spirit, Come as You Are, Heart-Shaped Box, Lithium, In Bloom "
     "and All Apologies, and MTV Unplugged in New York is a great listen too."),
    (["u2"], ["spy plane", "plane", "aircraft"],
     "U2's biggest songs are With or Without You, One, I Still Haven't Found What I'm Looking For, Beautiful Day, "
     "Where the Streets Have No Name, Sunday Bloody Sunday and Pride (In the Name of Love)."),
    # ---- today
    (["coldplay"], [],
     "Coldplay's best-known songs are Yellow, The Scientist, Clocks, Fix You, Viva la Vida, Paradise, Something "
     "Just Like This and A Sky Full of Stars."),
    (["adele"], [],
     "Adele's essentials are Someone Like You, Rolling in the Deep, Hello, Set Fire to the Rain, Skyfall, Easy on "
     "Me and Make You Feel My Love."),
    (["taylor swift"], [],
     "Taylor Swift's essentials span her eras: Love Story and You Belong with Me from her country start, Shake It "
     "Off, Blank Space and Style from 1989, then All Too Well, Cruel Summer and Anti-Hero."),
    (["ed sheeran"], [],
     "Ed Sheeran's biggest songs are Shape of You, Perfect, Thinking Out Loud, Photograph, Castle on the Hill, Bad "
     "Habits and The A Team."),
    (["beyonce", "beyonc"], [],
     "Beyonce's essentials are Crazy in Love, Single Ladies, Halo, Formation, Love on Top, Run the World (Girls), "
     "Drunk in Love and Texas Hold 'Em."),
    (["bruno mars"], [],
     "Bruno Mars's biggest songs are Uptown Funk with Mark Ronson, Just the Way You Are, Grenade, Locked Out of "
     "Heaven, 24K Magic, That's What I Like and Leave the Door Open."),
    (["billie eilish"], [],
     "Billie Eilish's best-known songs are Ocean Eyes, bad guy, when the party's over, everything i wanted, "
     "Happier Than Ever, What Was I Made For? and Birds of a Feather."),
    (["lady gaga"], [],
     "Lady Gaga's essentials are Just Dance, Poker Face, Bad Romance, Born This Way, Shallow with Bradley Cooper, "
     "Rain on Me and Die With a Smile with Bruno Mars."),
    (["rihanna"], [],
     "Rihanna's biggest songs are Umbrella, We Found Love, Diamonds, Only Girl (In the World), Work, Disturbia and "
     "Rude Boy."),
    (["drake"], ["duck*", "bird*", "francis drake", "sir francis", "bell"],
     "Drake's essentials are Hotline Bling, God's Plan, One Dance, Started from the Bottom, Hold On, We're Going "
     "Home, In My Feelings and Passionfruit."),
    (["eminem"], [],
     "Eminem's biggest songs are Lose Yourself, Stan, The Real Slim Shady, Without Me, Mockingbird, Not Afraid and "
     "Love the Way You Lie with Rihanna."),
    (["the weeknd", "weeknd"], [],
     "The Weeknd's essentials are Blinding Lights, Save Your Tears, Starboy, Can't Feel My Face, The Hills, Die for "
     "You and I Feel It Coming."),
    (["ariana grande"], [],
     "Ariana Grande's biggest songs are thank u, next, 7 rings, Into You, Side to Side, positions, no tears left to "
     "cry and Dangerous Woman."),
    (["olivia rodrigo"], [],
     "Olivia Rodrigo's essentials are drivers license, good 4 u, deja vu, traitor, vampire, get him back! and "
     "brutal."),
    (["harry styles"], [],
     "Harry Styles's biggest songs are As It Was, Watermelon Sugar, Sign of the Times, Adore You, Late Night "
     "Talking and Matilda."),
    (["kendrick lamar"], [],
     "Kendrick Lamar's essentials are Swimming Pools, Alright, King Kunta, HUMBLE., DNA., Money Trees and Not Like "
     "Us."),
]



def _triggers(names):
    """The names, their possessives ("Queen's best songs" normalizes to "queen's", which the bare name
    does not match) and the name joined to a song word ("Patsy Cline songs", "songs by ABBA"). A message
    with both counts two hits, so it outranks an occasion list like birthday songs (0.72)."""
    out = []
    for n in names:
        out += [n, n + "'s", n + " songs", n + "'s songs", n + " hits", n + "'s hits", n + " playlist*",
                "songs by " + n, "playlist of " + n]
    return out


ENTRIES = [
    {"id": "music.artist_songs." + names[0].replace(" ", "_"),
     "any": _triggers(names),
     "also": [_SONG_ASK],
     "not": _NOT + extra,
     "weight": 0.05,  # beats general playlist tips (0.61) on "a playlist of Johnny Cash songs"
     "ask": "",
     "answers": [text]}
    for names, extra, text in _ROWS
]
