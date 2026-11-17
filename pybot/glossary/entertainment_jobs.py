"""Jobs in film, TV, theater, music and games: "What is the role of a theater director?", "What does a
stage manager do?", "What's a foley artist?". Each definition says what the job does day to day, in the
field's own words (play, film, set, show), so "What does a gaffer do on a film set?" still gets it.
How to become one is in pybot/knowledge/work/become.py; directors and producers in general are
pybot/knowledge/entertainment/origins.py and screen.py."""

TERMS = [
    # ---- theater ----
    {"term": "theater director", "aka": ["theatre director", "stage director", "play director"],
     "def": "A theater director brings a play or musical to life: they interpret the script, cast the actors, plan "
            "where everyone moves on stage (called blocking) and run rehearsals, guiding the actors' performances. "
            "They also work with the set, costume, lighting and sound designers so the whole show tells one story."},
    {"term": "stage manager",
     "def": "A stage manager runs a play or show behind the scenes: they schedule rehearsals, record every move and "
            "cue in the prompt book, and during each performance call the light, sound and scene changes over a "
            "headset. Once the show opens, they keep it running the way the director set it."},
    {"term": "choreographer",
     "def": "A choreographer creates the dance moves for a show, musical, music video, film or dance company, "
            "shaping steps and formations to fit the music and story, then teaches and rehearses the dancers until "
            "it's tight. On a musical they work closely with the director; Bob Fosse and Jerome Robbins are famous "
            "ones."},
    {"term": "dramaturg", "aka": ["dramaturge"],
     "def": "A dramaturg is a theater's script and research expert: they help choose plays, research a play's "
            "history and world for the director and actors, and help playwrights shape new scripts in rehearsal. "
            "They often write the program notes too."},
    {"term": "playwright",
     "def": "A playwright writes plays: the story, characters and dialogue performed on stage, often reworking a "
            "new script with the director and actors during rehearsals. Shakespeare, Arthur Miller, August Wilson "
            "and Lin-Manuel Miranda are famous playwrights."},
    {"term": "stagehand",
     "def": "A stagehand works backstage at a theater or concert, moving scenery and props, running the curtain "
            "and the ropes that fly scenery in and out, and building and taking down sets. They usually dress in "
            "black so the audience doesn't notice them during scene changes."},
    {"term": "set designer", "aka": ["scenic designer", "stage designer"],
     "def": "A set designer, or scenic designer, creates the physical world of a play, film or TV show: they "
            "sketch and build models of the sets, choose furniture and colors to fit the story and period, and work "
            "with carpenters and painters to make it real and safe for the actors."},
    {"term": "costume designer",
     "def": "A costume designer decides what every character wears in a play, film or TV show: they research the "
            "period and each personality, sketch designs and oversee how outfits are made, bought or altered, so "
            "the clothes help tell the story. Edith Head won eight Oscars for it."},
    {"term": "lighting designer", "aka": ["lighting director"],
     "def": "A lighting designer plans all the lighting for a play, concert or event: where each light hangs, its "
            "color and brightness, and how it changes in every scene to set the mood and guide the audience's eye. "
            "The changes are programmed into a lighting desk as cues."},
    {"term": "sound designer",
     "def": "A sound designer creates everything you hear in a play, film or video game apart from the dialogue: "
            "sound effects, background ambience and how music and effects are mixed. In theater they also plan the "
            "speakers and microphones so every seat hears clearly."},
    {"term": "prop master", "aka": ["props master", "property master", "props manager"],
     "def": "A prop master finds, makes or buys every object the actors handle in a play, film or TV show, like "
            "phones, letters, food and fake weapons, and keeps track of them so each one is in the right place for "
            "every scene."},
    # ---- film and TV ----
    {"term": "casting director",
     "def": "A casting director finds the actors for a film, TV show, play or commercial: they read the script, "
            "suggest names, run auditions and screen tests, then present their favorites to the director and "
            "producers, who make the final choice. They also negotiate deals with actors' agents."},
    {"term": "screenwriter", "aka": ["scriptwriter", "script writer", "screen writer", "screenplay writer"],
     "def": "A screenwriter writes the script for a film or TV show: the story, scenes, dialogue and short action "
            "lines, in a set format where one page is about one minute of screen time. They rewrite drafts with "
            "notes from the producers and director; Aaron Sorkin and Greta Gerwig are well-known screenwriters."},
    {"term": "cinematographer", "aka": ["director of photography"],
     "def": "A cinematographer, or director of photography, decides how a film looks: they choose the cameras, "
            "lenses, framing, camera moves and lighting with the director, and lead the camera and lighting crews "
            "on set. Roger Deakins (1917, Blade Runner 2049) is one of the best known."},
    {"term": "film editor", "aka": ["movie editor"],
     "def": "A film editor cuts the raw footage of a movie or show into the finished story: they choose the best "
            "takes, the order of shots and the rhythm of each scene, usually in software like Avid or Premiere Pro. "
            "Working with the director, they can change the pace, mood and even the plot."},
    {"term": "production designer",
     "def": "A production designer is in charge of the whole look of a film or TV show's world: the sets, "
            "locations, props and color palette. They lead the art department and work with the director and "
            "cinematographer from early planning so every space fits the story."},
    {"term": "assistant director", "aka": ["first assistant director"],
     "def": "An assistant director, or first AD, runs the film set for the director: they plan the shooting "
            "schedule, keep each day on time, call 'quiet on set' and 'rolling', and coordinate the cast, crew and "
            "extras. Despite the name, they rarely direct scenes."},
    {"term": "showrunner",
     "def": "A showrunner is the person in charge of a TV series day to day, usually its head writer and an "
            "executive producer: they run the writers' room, approve scripts, casting and edits, and manage the "
            "budget. Shonda Rhimes (Grey's Anatomy) and Vince Gilligan (Breaking Bad) are well-known showrunners."},
    {"term": "script supervisor",
     "def": "A script supervisor tracks continuity on a film or TV set: they note what was shot in each take, "
            "where props and costumes were and how each line was said, so shots match when they're edited "
            "together. Their notes also tell the editor which takes the director liked."},
    {"term": "gaffer",
     "def": "A gaffer is the chief lighting technician on a film or TV set: they plan and run the lights and power "
            "to create the look the cinematographer wants, leading the electrical crew. Their right-hand person "
            "is called the best boy."},
    {"term": "key grip", "aka": ["film grip"],
     "def": "A key grip leads the grips on a film set, the crew who build and move the rigs that hold cameras and "
            "shape light: dollies, cranes, tracks and flags. They work with the gaffer to set up each shot safely."},
    {"term": "boom operator", "aka": ["boom op"],
     "def": "A boom operator holds the long pole with a microphone on the end, the boom mic, just out of the "
            "camera's frame on a film or TV set, following the actors to record clean dialogue for the sound "
            "mixer."},
    {"term": "foley artist", "aka": ["foley"],
     "def": "A foley artist recreates everyday sounds for a film or show in a studio while watching the picture: "
            "footsteps, rustling clothes, doors and punches, often with odd props, like snapping celery for "
            "breaking bones. It's named after Jack Foley, who started it at Universal in the 1920s."},
    {"term": "stunt double", "aka": ["stunt performer", "stuntman", "stuntwoman", "stunt man", "stunt woman",
                                    "stunt actor", "stunt person"],
     "def": "A stunt double performs the dangerous scenes in a film or TV show in place of an actor, such as "
            "fights, falls, car chases and fire stunts, using training, padding, harnesses and careful rehearsal "
            "with a stunt coordinator. They're chosen to look like the actor from a distance."},
    {"term": "body double",
     "def": "A body double stands in for an actor in shots where only part of the body is seen, like hands, a "
            "back view or a nude or athletic scene, so a film can show skills or looks the actor doesn't have. "
            "Stunt doubles take the dangerous scenes."},
    {"term": "film extra", "aka": ["background actor", "movie extra", "extra in a movie", "extra in a film",
                                  "background extra"],
     "def": "A film extra, or background actor, appears in the background of scenes, as crowds, diners or people "
            "walking past, without speaking lines. It's usually paid by the day with lots of waiting around, and "
            "casting agencies post calls for extras online."},
    {"term": "voice actor", "aka": ["voice artist", "voice over artist", "voiceover artist", "voice over actor",
                                   "voice actress"],
     "def": "A voice actor performs with their voice alone, for animated films and cartoons, video games, "
            "audiobooks, commercials and dubbing, recording lines in a studio booth to match the character or the "
            "picture. Tom Kenny, the voice of SpongeBob, is a famous one."},
    {"term": "location scout", "aka": ["location manager"],
     "def": "A location scout searches for real places to film a movie, show or ad, photographing spots that match "
            "the script and checking permits, parking, noise and cost. The location manager then books the place "
            "and runs it during the shoot."},
    {"term": "storyboard artist",
     "def": "A storyboard artist draws a film, show or ad shot by shot, like a comic strip, before filming starts, "
            "so the director and crew can plan camera angles, action and timing. Animated films are storyboarded "
            "from start to finish."},
    {"term": "visual effects artist", "aka": ["vfx artist", "special effects artist"],
     "def": "A visual effects artist creates images that can't be filmed for real, like explosions, creatures, "
            "crowds and whole worlds, in software like Nuke, Maya and Houdini, and blends them with the live "
            "footage of a film or show. Industrial Light & Magic is the best-known studio."},
    {"term": "animator",
     "def": "An animator brings characters and objects to life by creating the frames that make them move: drawing "
            "by hand, posing 3D models in software like Maya or Blender, or moving puppets bit by bit for "
            "stop-motion. A Pixar film has teams of animators working for years."},
    {"term": "intimacy coordinator",
     "def": "An intimacy coordinator plans and supervises intimate scenes in film, TV and theater so the actors are "
            "safe and consenting: they agree on boundaries in advance, choreograph the scene and make sure only "
            "the crew who are needed are present."},
    {"term": "talent agent", "aka": ["acting agent", "theatrical agent", "hollywood agent", "actors agent"],
     "def": "A talent agent finds work for actors, musicians, writers or models: they send clients to auditions, "
            "pitch them to casting directors and negotiate their contracts and pay, usually for 10% of what the "
            "client earns. CAA, WME and UTA are the biggest agencies."},
    {"term": "film critic", "aka": ["movie critic", "film reviewer", "movie reviewer"],
     "def": "A film critic watches new movies and reviews them in print, online or on video, judging the story, "
            "acting and directing to help audiences decide what to see. Roger Ebert was the most famous, and "
            "Rotten Tomatoes and Metacritic collect critics' scores."},
    {"term": "music supervisor",
     "def": "A music supervisor chooses and licenses the songs used in a film, TV show, ad or video game, working "
            "with the director on what fits each scene and clearing the rights with labels and publishers. A good "
            "placement can make an old song a hit again, like 'Running Up That Hill' in Stranger Things."},
    # ---- music and touring ----
    {"term": "roadie",
     "def": "A roadie is a crew member who travels with a band on tour, setting up and taking down the stage, "
            "instruments, amps and lights at each venue and fixing gear during the show. Specialists include "
            "guitar techs, drum techs and riggers."},
    {"term": "tour manager", "aka": ["road manager"],
     "def": "A tour manager runs a band's or artist's tour on the road: travel, hotels, schedules and money, and "
            "making sure everyone gets to soundcheck and the show on time. They're the link between the artist, "
            "the venues and the promoters."},
    {"term": "concertmaster", "aka": ["concertmistress", "concert master", "leader of the orchestra"],
     "def": "A concertmaster is the lead first violinist of an orchestra: they tune the orchestra before a concert, "
            "play the violin solos, set the bowing for the string players and act as the link between the "
            "conductor and the musicians."},
    {"term": "session musician", "aka": ["session player", "studio musician", "session guitarist",
                                        "session drummer"],
     "def": "A session musician is a hired player who records parts on other artists' albums, film scores and "
            "commercials, or backs them on tour, without being a member of the band. The Wrecking Crew in 1960s "
            "Los Angeles played on hundreds of hits."},
    # ---- games ----
    {"term": "game designer", "aka": ["video game designer", "board game designer"],
     "def": "A game designer decides how a video game or board game plays: the rules, goals, levels, characters' "
            "abilities and what makes it fun, then tests and tweaks it with playtesters. They work with "
            "programmers, artists and writers to build it."},
    {"term": "level designer",
     "def": "A level designer builds the individual stages, maps or missions of a video game: the layout, "
            "challenges, enemies, puzzles and pacing, using the game's editor tools, then playtests them until "
            "they're fun and fair."},
]
