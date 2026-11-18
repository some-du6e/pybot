"""Fields and the sources that cover them, for asks like "Where can I find more information about
the Rosetta Stone?" (pybot/modules/learn_more.py).

Rows, most specific first; the first row whose words the subject uses wins:
  id      the note of the reply; its head is an area id (education, music...), so the follow-up
          layers see the reply in the conversation's area
  words   whole words, plural-blind ("volcano" takes "volcanoes"); a phrase with a space must
          appear as written
  text    the reply. It starts with a word that reads in lowercase too, since the module puts
          "For more on <subject>, " in front when the ask names a subject
  lead    False: never put the subject in front (the text names what it is about)

GENERAL answers a subject that is a name ("the Silk Road", "La Tomatina") in no field.
"""

AREAS = [
    {"id": "music.sources.opener",
     "words": "opening act, opening acts, opener, openers, opening band, support act, warm up act",
     "lead": False,
     "text": "The quickest way is the venue's or the headliner's website and social media, which "
             "list the opening acts for each show, and setlist.fm logs who played on which night. "
             "Once you have the name, look them up on Spotify, Bandcamp or Instagram to hear more "
             "and catch their own tour dates."},
    {"id": "family.sources.volunteer",
     "words": "volunteer, volunteering, volunteers, charity, charities, nonprofit, nonprofits",
     "text": "Start with VolunteerMatch and Idealist, which list local and remote opportunities you "
             "can filter by cause and schedule, and your city's volunteer center or library often "
             "posts local needs. Most charities also have a volunteer page on their website, so "
             "contacting one you care about directly works well."},
    {"id": "family.sources.genealogy",
     "words": "family history, genealogy, ancestry, ancestor, ancestors, family tree, family trees, "
              "family roots, family name, surname, surnames",
     "text": "Start with FamilySearch, which is free, and Ancestry or MyHeritage, which have huge "
             "record collections and family-tree tools; many libraries give free access to "
             "Ancestry. Ask older relatives for names, dates and photos first, and national archives "
             "hold census, immigration and military records."},
    {"id": "technology.sources.ai",
     "words": "machine learning, deep learning, artificial intelligence, ai, nlp, natural language "
              "processing, neural network, neural networks, large language models, chatbot, "
              "chatbots, computer vision",
     "text": "Good places to start are Andrew Ng's free courses on Coursera and DeepLearning.AI, "
             "fast.ai's practical lessons and Google's Machine Learning Crash Course. For language "
             "tasks, the Hugging Face course is free and hands-on, and 3Blue1Brown's YouTube series "
             "explains neural networks visually."},
    {"id": "technology.sources.coding",
     "words": "coding, programming, programmer, programmers, code, python, javascript, java, html, "
              "css, web development, software development, computer science, data science",
     "text": "Good places to start are freeCodeCamp and The Odin Project, which are free and "
             "project-based, and Codecademy or Khan Academy for interactive lessons. For reference, "
             "MDN Web Docs covers HTML, CSS and JavaScript, the official Python tutorial is "
             "excellent, and Stack Overflow answers almost any error message."},
    {"id": "travel.sources.cars",
     "words": "car, cars, vehicle, vehicles, electric car, electric cars, electric vehicle, electric "
              "vehicles, ev, evs, hybrid, hybrids, suv, suvs, truck, trucks, motorcycle, motorcycles",
     "text": "Start with the maker's official site for specs and prices, then Edmunds, Car and Driver "
             "or What Car? for reviews and comparisons, and Consumer Reports for reliability "
             "ratings. For safety, check the crash-test results from the IIHS and NHTSA, or Euro "
             "NCAP in Europe."},
    {"id": "travel.sources.transit",
     "words": "subway, subways, metro, underground, tube, transit, railway, railways, railroad, "
              "railroads, train, trains, tram, trams, streetcar, streetcars",
     "text": "Start with the transit agency's own website, which usually covers its history, maps "
             "and projects; many big systems also run a museum or an arts program, like the New "
             "York Transit Museum and MTA Arts & Design. Transport museums, books and enthusiast "
             "forums go into even more detail."},
    {"id": "education.sources.teaching",
     "words": "teaching, teacher, teachers, classroom, classrooms, instruction, instructional, "
              "curriculum, curricula, pedagogy, lesson plan, lesson plans, differentiated, "
              "differentiation, montessori, homeschool, homeschooling, special education, literacy",
     "text": "Good places to start are Edutopia, with practical articles and classroom videos, ASCD, "
             "which publishes research-based books and guides, and Cult of Pedagogy, whose site and "
             "podcast explain teaching strategies in plain language. Your school or district can "
             "also point you to workshops and courses."},
    {"id": "education.sources.space",
     "words": "space, planet, planets, mercury, venus, mars, jupiter, saturn, uranus, neptune, pluto, "
              "moon, moons, galaxy, galaxies, nebula, universe, cosmos, astronomy, astronomer, "
              "astronomers, astronaut, astronauts, nasa, telescope, telescopes, hubble, rocket, "
              "rockets, comet, comets, asteroid, asteroids, meteor, meteors, eclipse, eclipses, "
              "black hole, black holes, solar system, spacecraft, rover, rovers, space station",
     "text": "Start with NASA's website: its science pages explain every planet, moon and mission in "
             "plain language, with stunning images, and ESA's site covers the European missions. "
             "Crash Course Astronomy on YouTube is excellent for videos, and a local planetarium or "
             "astronomy club can show you the real thing through a telescope."},
    {"id": "education.sources.earth",
     "words": "geology, geological, geologist, volcano, volcanoes, volcanic, earthquake, earthquakes, "
              "mineral, minerals, fossil, fossils, dinosaur, dinosaurs, glacier, glaciers, cave, "
              "caves, canyon, canyons, plate tectonics, tectonic, erosion, landform, landforms, "
              "crystal, crystals, gemstone, gemstones",
     "text": "Start with the U.S. Geological Survey (USGS) website, which explains volcanoes, "
             "earthquakes, rocks and landforms clearly and even has live data. Britannica and Khan "
             "Academy cover the basics well, and a natural history museum is the best way to see "
             "fossils and minerals up close."},
    {"id": "education.sources.nature",
     "words": "animal, animals, wildlife, species, bird, birds, whale, whales, shark, sharks, "
              "dolphin, dolphins, elephant, elephants, lion, lions, tiger, tigers, bear, bears, "
              "penguin, penguins, ocean, oceans, reef, reefs, coral, rainforest, rainforests, jungle, "
              "ecosystem, ecosystems, habitat, habitats, endangered, extinct, insect, insects, bee, "
              "bees, butterfly, butterflies, frog, frogs, reptile, reptiles, snake, snakes, octopus, "
              "marine life, sea creatures, creatures, zoo, zoos, nature, primate, primates, mammal, "
              "mammals, migration",
     "text": "Good places to start are National Geographic and the Smithsonian's National Zoo, which "
             "have free, well-written animal profiles, and the WWF site covers habitats and "
             "endangered species. BBC Earth's documentaries with David Attenborough are wonderful to "
             "watch, and the iNaturalist app helps you identify wildlife you spot yourself."},
    {"id": "education.sources.climate",
     "words": "climate, climate change, environment, environmental, pollution, recycling, renewable, "
              "renewables, renewable energy, solar energy, solar power, wind power, sustainability, "
              "sustainable, carbon, emissions, greenhouse, global warming, conservation, "
              "deforestation, plastic waste",
     "text": "Start with NASA's climate site and NOAA, which explain the science with clear data and "
             "graphs, and Our World in Data, which has charts on emissions, energy and pollution by "
             "country. The EPA's website covers practical steps at home, and groups like WWF and the "
             "Nature Conservancy share news from their projects."},
    {"id": "food.sources.nutrition",
     "words": "nutrition, nutritional, nutrient, nutrients, vitamin, vitamins, supplement, "
              "supplements, protein, calories, diet, diets, dietary, fiber, carbs, carbohydrates, "
              "healthy eating, superfood, superfoods",
     "text": "Good places to start are Harvard's Nutrition Source and the NHS healthy eating pages, "
             "which are evidence-based and free of sales pitches, and the USDA's MyPlate site has "
             "simple guides and meal ideas. A registered dietitian is the best person for advice "
             "tailored to you."},
    {"id": "health.sources.sleep",
     "words": "sleep, sleeping, insomnia, sleep apnea, dream, dreams, dreaming, nightmare, "
              "nightmares, circadian, jet lag, melatonin, nap, naps, napping, snoring",
     "text": "Good places to start are the Sleep Foundation and the American Academy of Sleep "
             "Medicine's Sleep Education site, which explain sleep problems and habits in plain "
             "language, and the NHS pages on insomnia are practical too. If poor sleep goes on for "
             "weeks, a doctor can check for problems like sleep apnea."},
    {"id": "sports.sources.fitness",
     "words": "exercise, exercises, exercising, workout, workouts, fitness, strength training, "
              "weightlifting, weight lifting, running, jogging, yoga, pilates, stretching, cardio, "
              "gym, bodybuilding, calisthenics, hiit",
     "text": "Good places to start are the NHS fitness pages and the American College of Sports "
             "Medicine's guides, which are evidence-based and free, and YouTube channels like Yoga "
             "With Adriene or Jeff Nippard for form and routines. A certified personal trainer or "
             "physical therapist can tailor a plan to you."},
    {"id": "health.sources",
     "words": "health, healthy, medical, medicine, medicines, disease, diseases, illness, illnesses, "
              "condition, conditions, symptom, symptoms, disorder, disorders, mental health, "
              "anxiety, depression, therapy, diabetes, cancer, allergy, allergies, asthma, vaccine, "
              "vaccines, injury, injuries, treatment, treatments, migraine, migraines, blood "
              "pressure, heart disease, adhd, autism, dementia, arthritis",
     "text": "Stick to trusted medical sites: the Mayo Clinic, the NHS website and MedlinePlus explain "
             "conditions, treatments and warning signs in plain language, and the CDC covers "
             "prevention. Your doctor or pharmacist is the best source for advice about your own "
             "situation."},
    {"id": "hobbies.sources.art",
     "words": "art, arts, artist, artists, artwork, artworks, painting, paintings, painter, painters, "
              "sculpture, sculptures, sculptor, gallery, galleries, mural, murals, graffiti, street "
              "art, masterpiece, masterpieces, impressionism, impressionist, art history, art "
              "movement, art movements, mosaic, mosaics",
     "text": "Start with museum websites: the Met's Heilbrunn Timeline of Art History and MoMA's "
             "collection pages are free and well written, and Google Arts & Culture lets you zoom "
             "into thousands of artworks from museums worldwide. Smarthistory has short, friendly "
             "videos on most artists and movements."},
    {"id": "education.sources.history",
     "words": "history, historical, historic, ancient, archaeology, archaeological, archaeologist, "
              "artifact, artifacts, artefact, artefacts, war, wars, battle, battles, empire, empires, "
              "civilization, civilizations, civilisation, dynasty, dynasties, pharaoh, pharaohs, "
              "egypt, egyptian, egyptians, rome, roman, romans, greece, greek, greeks, medieval, "
              "middle ages, viking, vikings, aztec, aztecs, maya, mayan, mayans, inca, incas, "
              "mesopotamia, hieroglyph, hieroglyphs, hieroglyphics, rosetta stone, pyramid, "
              "pyramids, castle, castles, knight, knights, revolution, revolutions, monarchy, "
              "explorer, explorers, colonial, century, centuries, holocaust, civil war, "
              "world war, cold war, renaissance, samurai, emperor, emperors, mummy, mummies, "
              "tomb, tombs, ruins, monument, monuments",
     "text": "Good places to start are Britannica and the websites of big museums like the British "
             "Museum and the Smithsonian, which publish free, well-researched articles and photos "
             "of their collections. Khan Academy and Crash Course World History explain the "
             "background in short videos, and your local library can point you to good books."},
    {"id": "music.sources.dance",
     "words": "ballet, dance, dances, dancing, dancer, dancers, choreography, choreographer, salsa, "
              "tango, flamenco, tap dance, ballroom, contemporary dance",
     "text": "Good places to start are the websites of big companies like the Royal Ballet and Alvin "
             "Ailey, which post videos and guides to their work, and YouTube has full performances "
             "and beginner tutorials for most styles. A drop-in class at a local dance studio is the "
             "best way to learn it yourself."},
    {"id": "music.sources",
     "words": "music, musical, musician, musicians, band, bands, singer, singers, songwriter, "
              "song, songs, album, albums, concert, concerts, genre, genres, composer, composers, "
              "orchestra, orchestras, symphony, jazz, blues, hip hop, rap, rapper, rappers, opera, "
              "classical music, punk, reggae, k pop, country music, rock band, rock music, "
              "guitarist, drummer, pianist, discography",
     "text": "Start with AllMusic and Wikipedia for background, and the artist pages on Spotify or "
             "Apple Music, which have bios, full discographies and similar artists to explore. For "
             "news and tour dates, follow the official websites and social media accounts, and "
             "Bandcamp is great for smaller and independent acts."},
    {"id": "entertainment.sources.games",
     "words": "video game, video games, videogame, videogames, gameplay, gaming, gamer, console, "
              "consoles, playstation, xbox, nintendo, rpg, rpgs, board game, board games, "
              "boardgame, boardgames, tabletop, minecraft, fortnite, zelda, pokemon, elden ring",
     "text": "Start with the game's official site and its fan wiki (most big games have one on "
             "Fandom), which cover characters, maps and mechanics in depth, and YouTube gameplay "
             "videos show how it plays. For reviews, try IGN, PC Gamer or Metacritic, and for board "
             "games, BoardGameGeek has rules, reviews and forums."},
    {"id": "entertainment.sources.books",
     "words": "book, books, author, authors, novel, novels, novelist, poem, poems, poetry, poet, "
              "poets, literature, literary, writer, writers, fiction, nonfiction, memoir, memoirs, "
              "shakespeare",
     "text": "Start with the author's website and Goodreads for background, reviews and what to read "
             "next, and Wikipedia for the publication history. Your local library has the books, "
             "plus free e-books through apps like Libby, and for classics, LitCharts and SparkNotes "
             "explain the themes and characters."},
    {"id": "entertainment.sources.film",
     "words": "movie, movies, film, films, cinema, filmmaker, filmmakers, tv show, tv shows, "
              "television, sitcom, sitcoms, episode, episodes, actor, actors, actress, actresses, "
              "director, directors, documentary, documentaries, netflix, hollywood, anime",
     "text": "Start with IMDb for the full cast, crew and trivia, and Rotten Tomatoes or Letterboxd "
             "for reviews from critics and viewers. The official website and social accounts post "
             "news and behind-the-scenes clips, and YouTube has interviews and making-of "
             "featurettes."},
    {"id": "sports.sources",
     "words": "sport, sports, team, teams, player, players, athlete, athletes, league, leagues, "
              "olympic, olympics, olympian, olympians, champion, champions, championship, "
              "championships, tournament, tournaments, football, soccer, basketball, baseball, "
              "hockey, tennis, golf, cricket, rugby, boxing, wrestling, cycling, marathon, "
              "marathons, formula 1, formula one, nfl, nba, mlb, nhl, fifa, world cup, super bowl, "
              "coach, coaches, stadium, stadiums, gymnastics, gymnast, swimmer, swimmers",
     "text": "Start with the official league or team website for stats, schedules and news, and ESPN "
             "and BBC Sport for the latest results and stories. Olympics.com and each sport's "
             "governing body have great athlete profiles and history, and sports documentaries on "
             "Netflix or YouTube go behind the scenes."},
    {"id": "pets.sources",
     "words": "pet, pets, dog, dogs, puppy, puppies, cat, cats, kitten, kittens, breed, breeds, "
              "vet, vets, veterinarian, hamster, hamsters, rabbit, rabbits, parrot, parrots, "
              "guinea pig, guinea pigs, aquarium fish, horse, horses",
     "text": "Good places to start are the ASPCA and the RSPCA, which have reliable care and behavior "
             "guides for cats, dogs and small pets, and the American Kennel Club and The "
             "International Cat Association have detailed breed profiles. Your vet is the best "
             "source for advice on your own pet, and rescue groups know their animals inside out."},
    {"id": "home.sources.garden",
     "words": "garden, gardens, gardening, gardener, plant, plants, flower, flowers, seed, seeds, "
              "tree, trees, vegetable garden, soil, compost, composting, houseplant, houseplants, "
              "succulent, succulents, herb garden, lawn, lawns, shrub, shrubs, orchid, orchids, "
              "permaculture",
     "text": "Start with the Royal Horticultural Society (RHS) website, which has clear plant "
             "profiles and growing guides, and in the US your state's university extension service "
             "gives advice for your local climate. The Old Farmer's Almanac is handy for planting "
             "dates, and local garden centers and clubs are full of practical tips."},
    {"id": "food.sources",
     "words": "food, foods, cooking, cook, recipe, recipes, cuisine, cuisines, dish, dishes, baking, "
              "bread, pastry, ingredient, ingredients, chef, chefs, culinary, spice, spices, "
              "fermentation, barbecue, vegan cooking, wine, wines, cheese, cheeses, coffee, tea",
     "text": "Good places to start are Serious Eats and BBC Good Food, which have well-tested recipes "
             "and clear explanations of techniques, and America's Test Kitchen goes deep on why "
             "things work. YouTube cooking channels are great for watching it done, and a local "
             "cooking class lets you learn hands-on."},
    {"id": "education.sources.culture",
     "words": "culture, cultures, cultural, tradition, traditions, traditional, festival, festivals, "
              "celebration, celebrations, holiday, holidays, custom, customs, ritual, rituals, "
              "heritage, folklore, ceremony, ceremonies, mythology, myths, legend, legends, "
              "indigenous, religion, religions",
     "text": "Good places to start are the Smithsonian's Center for Folklife and Cultural Heritage "
             "and National Geographic, which have articles and videos on traditions around the "
             "world, and documentaries and cookbooks are a fun way in. A local cultural center, "
             "embassy or community festival lets you experience it firsthand."},
    {"id": "weather.sources",
     "words": "weather, forecast, forecasts, storm, storms, hurricane, hurricanes, tornado, "
              "tornadoes, thunderstorm, thunderstorms, lightning, meteorology, meteorologist, "
              "blizzard, blizzards, monsoon, monsoons, el nino",
     "text": "Start with your national weather service, like the National Weather Service "
             "(weather.gov) in the US or the Met Office in the UK, for forecasts, warnings and clear "
             "explainers, and NOAA's education pages for how weather works. For storms, the "
             "National Hurricane Center and apps like Windy show live tracking."},
    {"id": "fashion.sources",
     "words": "fashion, style, styles, clothing, clothes, outfit, outfits, designer, designers, "
              "sewing, wardrobe, streetwear, menswear, womenswear",
     "text": "Good places to start are Vogue and the Business of Fashion for news and trends, and "
             "museum sites like the Met's Costume Institute and the V&A for fashion history. For "
             "your own style, YouTube stylists and Pinterest boards are great for ideas you can "
             "try."},
    {"id": "family.sources.parenting",
     "words": "parenting, parent, parents, toddler, toddlers, baby, babies, newborn, newborns, "
              "infant, infants, child development, kids, children, child, teen, teens, teenager, "
              "teenagers, pregnancy, pregnant, breastfeeding, potty training",
     "text": "Good places to start are HealthyChildren.org from the American Academy of Pediatrics "
             "and the CDC's child development pages, which cover milestones, health and behavior "
             "by age, and Zero to Three for babies and toddlers. Your pediatrician, local library "
             "and parent groups are great for advice and activities near you."},
    {"id": "travel.sources",
     "words": "travel, trip, trips, destination, destinations, city, cities, country, countries, "
              "landmark, landmarks, tourist, tourists, tourism, national park, national parks, "
              "island, islands, beach, beaches, town, towns, village, villages, region, regions, "
              "sightseeing, attraction, attractions",
     "text": "Start with the official tourism board website for events, opening hours and practical "
             "tips, then Lonely Planet, Rick Steves and Wikivoyage, which have excellent free "
             "guides. For national parks, the park's own site (NPS.gov in the US) has maps, alerts "
             "and permits, and YouTube travel vlogs give you a feel for the place."},
    {"id": "money.sources",
     "words": "money, finance, finances, financial, invest, investing, investment, investments, "
              "stock, stocks, stock market, budget, budgeting, retirement, tax, taxes, credit, "
              "debt, savings, mortgage, mortgages, loan, loans, banking, crypto, cryptocurrency, "
              "bitcoin, insurance, economics, economy",
     "text": "Start with Investopedia, which explains financial terms and strategies clearly, and free "
             "government sites like the CFPB (consumerfinance.gov) in the US or MoneyHelper in the "
             "UK for unbiased guidance. Your library has good personal finance books, and a "
             "fee-only financial adviser can help with your own situation."},
    {"id": "work.sources",
     "words": "job, jobs, career, careers, profession, professions, occupation, occupations, "
              "internship, internships, industry, industries, workplace, entrepreneur, "
              "entrepreneurs, entrepreneurship, startup, startups, small business",
     "text": "Start with the Bureau of Labor Statistics' Occupational Outlook Handbook, which covers "
             "pay, training and job outlook for hundreds of careers, and LinkedIn and Glassdoor for "
             "real job posts, company reviews and salaries. Professional associations in the field "
             "are great for events, mentoring and newsletters."},
    {"id": "education.sources.language",
     "words": "language, languages, spanish, french, german, italian, japanese, chinese, mandarin, "
              "korean, portuguese, arabic, russian, grammar, vocabulary, idiom, idioms, etymology, "
              "dialect, dialects, linguistics, sign language, word origins",
     "text": "Good places to start are Merriam-Webster and the Oxford dictionaries for meanings and "
             "usage, and Etymonline for where words come from. To learn a language itself, Duolingo "
             "or Babbel are good for daily practice, and podcasts and YouTube channels in the "
             "language help a lot with listening."},
    {"id": "technology.sources",
     "words": "technology, technologies, tech, app, apps, software, computer, computers, phone, "
              "phones, smartphone, smartphones, gadget, gadgets, device, devices, robot, robots, "
              "robotics, programming, internet, electronics, invention, inventions, engineering, virtual "
              "reality, vr, drone, drones, 3d printing, smart home, wearable, wearables, "
              "blockchain, cybersecurity",
     "text": "Start with the maker's official website and documentation, which are the most accurate "
             "sources, and tech sites like The Verge, Wired and Ars Technica, which explain new "
             "technology in plain language. YouTube explainers and reviews show it in action, and "
             "for coding, MDN Web Docs and freeCodeCamp are excellent and free."},
    {"id": "education.sources.science",
     "words": "science, sciences, scientific, scientist, scientists, chemistry, chemical, chemicals, "
              "physics, biology, cell, cells, atom, atoms, molecule, molecules, dna, gene, genes, "
              "genetics, evolution, experiment, experiments, electricity, magnet, magnets, "
              "magnetism, gravity, element, elements, periodic table, microscope, bacteria, virus, "
              "viruses, photosynthesis, human body, brain, weather, meteorology",
     "text": "Good places to start are Khan Academy and Crash Course on YouTube, which explain the "
             "science clearly and for free, and Britannica for a reliable overview. For new "
             "discoveries in plain language, try Science News or New Scientist, and a local science "
             "museum often has hands-on exhibits."},
]

GENERAL = {"id": "education.sources.any",
           "text": "Start with Wikipedia for an overview, then follow the sources at the bottom of "
                   "the article to more detailed reading; Britannica is another reliable summary. "
                   "Your local library can help too, since librarians are great at finding books "
                   "and databases on almost anything."}
