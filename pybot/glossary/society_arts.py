"""Social studies and arts terms: history, government, culture and community, communication,
visual art and colors."""

TERMS = [
    # history
    {"term": "history",
     "sense": ["study", "past", "school", "subject", "class", "learn", "learning", "historians", "events"],
     "def": "History is the study of the past: what happened, who was involved and why, pieced together from written "
            "records, artifacts and other evidence. It helps us understand how the world today came to be."},
    {"term": "civilization", "aka": ["civilisation"],
     "def": "A civilization is a large, organized society with cities, a government, writing, specialized jobs and "
            "shared culture. Ancient Egypt, Mesopotamia, the Indus Valley, ancient China, the Maya and Rome were "
            "early civilizations."},
    {"term": "ancient civilization", "aka": ["ancient civilizations", "ancient civilisation"], "no_plural": True,
     "def": "Ancient civilizations were the first large, organized societies, which built cities and developed "
            "writing thousands of years ago. The earliest include Mesopotamia and Egypt (around 3500 to 3000 BC), the "
            "Indus Valley, ancient China, Greece, Rome and the Maya."},
    {"term": "archaeology", "aka": ["archeology"],
     "def": "Archaeology is the study of the human past through the things people left behind, like tools, pottery, "
            "bones and buildings. Archaeologists dig carefully at sites and date what they find to learn how people "
            "lived."},
    {"term": "artifact", "aka": ["artefact"],
     "def": "An artifact is an object made or used by people in the past, like a tool, coin, pot or piece of jewelry. "
            "Archaeologists study artifacts to learn how people lived long ago."},
    {"term": "pharaoh",
     "def": "A pharaoh was a king or queen of ancient Egypt, seen as both a ruler and a god on Earth. Famous pharaohs "
            "include Tutankhamun, Ramses II and Cleopatra, the last active pharaoh."},
    {"term": "hieroglyphics", "aka": ["hieroglyphs", "hieroglyph", "hieroglyphic"], "no_plural": True,
     "def": "Hieroglyphics were the writing system of ancient Egypt, using hundreds of picture symbols for sounds and "
            "ideas. The Rosetta Stone, found in 1799, helped scholars finally decode them in the 1820s."},
    {"term": "mummy", "sense": ["egypt", "egyptian", "egyptians", "ancient", "pharaoh", "tomb", "pyramid", "history",
                                "preserved", "wrapped"],
     "def": "A mummy is a body preserved after death. Ancient Egyptians removed the organs, dried the body with salt "
            "called natron and wrapped it in linen, believing the person would need it in the afterlife."},
    {"term": "pyramids of egypt", "aka": ["egyptian pyramids", "great pyramid", "great pyramid of giza",
                                          "pyramids of giza", "the pyramids"],
     "def": "The pyramids of Egypt are huge stone tombs built for pharaohs over 4,000 years ago. The Great Pyramid of "
            "Giza, built for King Khufu around 2560 BC, was the tallest human-made structure in the world for nearly "
            "4,000 years."},
    {"term": "democracy",
     "def": "Democracy is a system of government where the people hold the power, usually by voting in free "
            "elections to choose their leaders. It began in ancient Athens; today most democracies are "
            "representative, meaning citizens elect officials to make laws for them."},
    {"term": "monarchy",
     "def": "A monarchy is a country ruled by a king, queen or emperor, a position usually passed down in a family. In "
            "constitutional monarchies like the United Kingdom, the monarch is mostly ceremonial and elected leaders "
            "run the government."},
    {"term": "republic",
     "def": "A republic is a country without a monarch, where the head of state is elected or chosen and power rests "
            "with the people and their representatives. The United States, France and India are republics."},
    {"term": "dictatorship",
     "def": "A dictatorship is a government where one person or a small group holds total power, without free "
            "elections or limits from courts or a parliament."},
    {"term": "government",
     "def": "A government is the group of people and institutions that run a country, state or city: they make laws, "
            "collect taxes and provide services like schools, roads and defense. In the US it has three branches: "
            "legislative, executive and judicial."},
    {"term": "constitution",
     "def": "A constitution is a country's basic set of rules, laying out how the government works, what powers it "
            "has and what rights citizens have. The US Constitution was written in 1787 and is the oldest written "
            "national constitution still in use."},
    {"term": "bill of rights",
     "def": "The Bill of Rights is the first ten amendments to the US Constitution, adopted in 1791. They protect "
            "freedoms like speech, religion, the press and assembly, and the right to a fair trial."},
    {"term": "declaration of independence",
     "def": "The Declaration of Independence is the document, written mainly by Thomas Jefferson and adopted on July "
            "4, 1776, announcing that the 13 American colonies were breaking away from British rule. It's why the US "
            "celebrates Independence Day on the Fourth of July."},
    {"term": "magna carta",
     "def": "The Magna Carta is a charter King John of England was forced to sign in 1215. It said even the king had "
            "to obey the law and protected rights like a fair trial, influencing later documents such as the US "
            "Constitution."},
    {"term": "renaissance", "aka": ["the renaissance"],
     "def": "The Renaissance was a period of renewed art, science and learning in Europe from about the 1300s to the "
            "1600s, starting in Italy. It produced artists and thinkers like Leonardo da Vinci, Michelangelo and "
            "Galileo, and the printing press helped spread its ideas."},
    {"term": "industrial revolution", "aka": ["the industrial revolution"],
     "def": "The Industrial Revolution was the shift from hand-made goods to machines and factories, starting in "
            "Britain around 1760 and spreading through the 1800s. Steam engines, railways and textile mills changed "
            "how people worked and moved many into cities."},
    {"term": "middle ages", "aka": ["the middle ages", "medieval times", "medieval period", "dark ages"],
     "def": "The Middle Ages, or medieval period, is the time in Europe from about 500 to 1500 AD, between the fall of "
            "the Roman Empire and the Renaissance. It was the age of castles, knights, kings, the Catholic Church's "
            "great power and the Black Death."},
    {"term": "feudalism", "aka": ["feudal system"],
     "def": "Feudalism was the social system of medieval Europe: kings granted land to nobles in exchange for loyalty "
            "and soldiers, knights served the nobles, and peasants farmed the land in return for protection."},
    {"term": "knight", "sense": ["medieval", "middle", "ages", "castle", "castles", "armor", "king", "history",
                                 "sword", "horse", "chivalry"],
     "def": "A knight was a mounted warrior in medieval Europe who served a king or lord in return for land. Knights "
            "wore armor, trained from boyhood as pages and squires, and were expected to follow a code of honor "
            "called chivalry."},
    {"term": "stone age",
     "def": "The Stone Age is the earliest period of human history, lasting millions of years until about 3000 BC, "
            "when people made tools and weapons from stone. Most people lived as hunter-gatherers until farming "
            "began near its end."},
    {"term": "bronze age",
     "def": "The Bronze Age followed the Stone Age, from about 3300 to 1200 BC in the Middle East and Europe, when "
            "people learned to make tools and weapons from bronze, a mix of copper and tin. The first cities and "
            "writing appeared during this time."},
    {"term": "iron age",
     "def": "The Iron Age came after the Bronze Age, starting around 1200 BC in the Middle East and later elsewhere, "
            "when people began making stronger, cheaper tools and weapons from iron."},
    {"term": "roman empire", "aka": ["ancient rome", "the roman empire"],
     "def": "The Roman Empire was one of history's largest empires, ruled from Rome and stretching from Britain to "
            "Egypt at its peak around 117 AD. Romans built roads, aqueducts and the Colosseum, and their Latin "
            "language and laws still shape the world; the western half fell in 476 AD."},
    {"term": "ancient greece",
     "def": "Ancient Greece was a civilization of city-states like Athens and Sparta that flourished from about 800 to "
            "300 BC. It gave the world democracy, the Olympic Games, philosophers like Socrates and Aristotle, and "
            "much of Western theater and science."},
    {"term": "ancient egypt",
     "def": "Ancient Egypt was a civilization along the Nile River in northeast Africa that lasted about 3,000 years, "
            "from around 3100 BC. It's famous for its pharaohs, pyramids, mummies and hieroglyphic writing."},
    {"term": "empire",
     "def": "An empire is a group of countries or territories ruled by one powerful state or emperor. The Roman, "
            "Mongol and British Empires each controlled huge areas; at its height, the British Empire covered about a "
            "quarter of the world's land."},
    {"term": "colony",
     "sense": ["history", "colonies", "british", "settlers", "country", "empire", "america", "american",
               "independence", "ruled", "colonial", "thirteen", "13"],
     "def": "A colony is a territory controlled and settled by a distant country. The 13 American colonies, for "
            "example, belonged to Britain until they declared independence in 1776."},
    {"term": "silk road",
     "def": "The Silk Road was a network of trade routes linking China with the Middle East and Europe from about 130 "
            "BC to the 1400s. Merchants carried silk, spices, paper and gunpowder along it, and ideas and religions "
            "spread with them."},
    {"term": "great wall of china", "aka": ["great wall"],
     "def": "The Great Wall of China is a series of walls and forts built over about 2,000 years to protect China's "
            "northern border from invaders. Most of what stands today was built during the Ming dynasty, and all its "
            "branches together stretch over 21,000 km."},
    {"term": "civil rights movement",
     "def": "The civil rights movement was the struggle in the US, mainly in the 1950s and 1960s, to end racial "
            "segregation and discrimination against Black Americans. Leaders like Martin Luther King Jr. and Rosa "
            "Parks used peaceful protest, leading to laws like the Civil Rights Act of 1964."},
    {"term": "cold war",
     "def": "The Cold War was the long rivalry from about 1947 to 1991 between the United States and its allies and "
            "the Soviet Union and its allies. They never fought directly but competed in an arms race, the space race "
            "and proxy wars, until the Soviet Union collapsed."},
    {"term": "slavery",
     "def": "Slavery is a system in which people are owned by others and forced to work without pay or freedom. It "
            "existed in many societies; the transatlantic slave trade forced millions of Africans to the Americas, "
            "and the US abolished slavery in 1865 with the 13th Amendment."},
    {"term": "revolution", "sense": ["history", "war", "american", "french", "government", "king", "people",
                                     "overthrow", "independence", "political"],
     "def": "In history, a revolution is a sudden, major change in government, often when people overthrow their "
            "rulers. The American Revolution (1775 to 1783) won independence from Britain, and the French Revolution "
            "(1789) ended the monarchy in France."},
    # government and community
    {"term": "community",
     "def": "A community is a group of people who live in the same area or share something in common, like a "
            "neighborhood, a school or a club. Members help each other and share places such as parks, libraries and "
            "fire stations."},
    {"term": "citizen",
     "def": "A citizen is a legal member of a country, with rights like voting and protection by its laws, and "
            "responsibilities like obeying laws, paying taxes and serving on juries. Being a good citizen also means "
            "helping your community."},
    {"term": "citizenship",
     "def": "Citizenship is being a legal member of a country, with the rights and responsibilities that come with "
            "it, like voting and obeying laws. People get it by birth or by applying, which is called "
            "naturalization."},
    {"term": "volunteer", "aka": ["volunteering"],
     "def": "Volunteering is giving your time to help others without being paid, like serving meals at a food bank, "
            "cleaning up a park or tutoring kids. It builds community and is a great way to meet people and learn "
            "skills."},
    {"term": "mayor",
     "def": "A mayor is the elected leader of a city or town government. Mayors run city services like police, parks "
            "and trash collection and work with the city council to make local laws and budgets."},
    {"term": "law", "sense": ["government", "rules", "rule", "police", "court", "courts", "congress", "citizens",
                              "legal", "community"],
     "def": "A law is an official rule made by a government that everyone must follow, enforced by police and courts. "
            "Speed limits, seatbelt rules and laws against stealing keep people safe and treat everyone fairly."},
    {"term": "election",
     "def": "An election is when people vote to choose their leaders or decide on an issue. In a democracy, regular "
            "free elections let citizens pick everyone from the mayor to the president."},
    {"term": "tax", "aka": ["taxes"], "no_plural": True,
     "sense": ["government", "pay", "money", "income", "sales", "community", "public", "services", "citizens"],
     "def": "A tax is money people and businesses must pay to the government, through things like income tax and "
            "sales tax. Taxes pay for public services such as schools, roads, hospitals, police and parks."},
    {"term": "public service",
     "def": "A public service is something the government provides for everyone, usually paid for with taxes, like "
            "schools, libraries, police, fire departments, trash collection and public transportation."},
    # culture
    {"term": "culture",
     "def": "Culture is the shared way of life of a group of people: their language, beliefs, customs, food, music, "
            "art, clothing and celebrations. It's passed from generation to generation, like how Lunar New Year "
            "traditions are passed down in Chinese families."},
    {"term": "tradition",
     "def": "A tradition is a custom or belief passed down from one generation to the next, like decorating a tree at "
            "Christmas, lighting candles at Diwali or eating a special meal together on a holiday."},
    {"term": "custom", "sense": ["culture", "cultures", "tradition", "traditions", "country", "people", "society",
                                 "family", "social"],
     "def": "A custom is a usual way of doing something that's accepted in a society or group, like shaking hands when "
            "you meet, bowing in Japan or taking your shoes off before entering a home."},
    {"term": "heritage", "aka": ["cultural heritage"],
     "def": "Heritage is what's handed down from past generations: traditions, language, beliefs, buildings and "
            "historic places. A family's heritage might include recipes, stories and the country its ancestors came "
            "from."},
    {"term": "festival",
     "def": "A festival is a special time of celebration, often yearly, with events like music, food, dancing and "
            "rituals. Diwali, the festival of lights, Carnival in Brazil and Oktoberfest in Germany are famous "
            "festivals."},
    {"term": "immigration",
     "def": "Immigration is moving to a new country to live there permanently. People immigrate for jobs, education, "
            "safety or to join family, and immigrants bring their foods, languages and traditions with them."},
    {"term": "cherry blossom", "aka": ["sakura", "cherry blossoms"],
     "def": "Cherry blossoms, or sakura, are the pale pink flowers of cherry trees, which bloom for only a week or two "
            "each spring. In Japan they're a symbol of how beautiful and short life is, and people gather under them "
            "for picnics called hanami."},
    # communication
    {"term": "communication",
     "def": "Communication is sharing information, ideas and feelings with others, through speaking, writing, "
            "listening, body language or pictures. Good communication means saying things clearly and listening "
            "carefully to the other person."},
    {"term": "body language",
     "def": "Body language is the messages we send without words, through posture, gestures, facial expressions and "
            "eye contact. Crossed arms can look defensive, while leaning in and nodding shows you're listening."},
    {"term": "nonverbal communication", "aka": ["non verbal communication", "nonverbal cues"],
     "def": "Nonverbal communication is everything we communicate without words: facial expressions, gestures, "
            "posture, eye contact, tone of voice and personal space. A smile and steady eye contact can say more "
            "than a sentence."},
    {"term": "verbal communication",
     "def": "Verbal communication is sharing ideas with spoken or written words, like conversations, phone calls, "
            "speeches and emails. Speaking clearly, choosing simple words and checking that you were understood make "
            "it work."},
    {"term": "active listening",
     "def": "Active listening means giving someone your full attention and showing you understand: making eye contact, "
            "nodding, not interrupting, and repeating back what you heard (\"So you're saying...\") before you "
            "respond."},
    {"term": "eye contact",
     "def": "Eye contact is looking directly at someone's eyes while you talk or listen. In many cultures it signals "
            "honesty and attention, though holding it for a few seconds at a time feels more natural than staring."},
    # visual art
    {"term": "art", "sense": ["drawing", "painting", "paintings", "artist", "artists", "creative", "music",
                              "sculpture", "museum", "school", "class"],
     "def": "Art is anything people create to express ideas, feelings or beauty: painting, drawing, sculpture, "
            "photography, music, dance and more. The Mona Lisa, a song and a hand-thrown pot are all art."},
    {"term": "sculpture",
     "def": "A sculpture is a three-dimensional work of art made by carving, modeling, casting or assembling "
            "materials like stone, clay, metal or wood. Michelangelo's David and the Statue of Liberty are famous "
            "sculptures."},
    {"term": "mosaic",
     "def": "A mosaic is a picture or pattern made from many small pieces of colored glass, stone or tile set into "
            "cement or plaster. Ancient Romans decorated floors with them, and they're still popular in walls and "
            "tabletops."},
    {"term": "collage",
     "def": "A collage is artwork made by gluing different materials, like photos, magazine cutouts, fabric and "
            "paper, onto a surface to build a new picture."},
    {"term": "portrait",
     "def": "A portrait is a painting, drawing or photograph of a person, usually focusing on the face and expression. "
            "The Mona Lisa by Leonardo da Vinci is the most famous portrait in the world; a self-portrait is one the "
            "artist makes of themselves."},
    {"term": "landscape", "sense": ["art", "painting", "paintings", "drawing", "photography", "artist", "picture"],
     "def": "In art, a landscape is a painting, drawing or photo of natural scenery, like mountains, fields, rivers or "
            "forests. Van Gogh's Wheat Field with Cypresses is a famous one."},
    {"term": "still life",
     "def": "A still life is an artwork showing objects that don't move, like a bowl of fruit, flowers in a vase or "
            "bottles on a table. It's a classic way to practice light, shadow and shape."},
    {"term": "abstract art",
     "def": "Abstract art doesn't try to show things as they look in real life; it uses shapes, colors, lines and "
            "textures to express ideas or feelings. Wassily Kandinsky and Jackson Pollock were famous abstract "
            "artists."},
    {"term": "impressionism",
     "def": "Impressionism was an art movement that began in France in the 1870s. Painters like Claude Monet and "
            "Pierre-Auguste Renoir used quick, visible brushstrokes and bright colors to capture light and everyday "
            "moments outdoors."},
    {"term": "watercolor", "aka": ["watercolour", "watercolors", "watercolor painting"],
     "def": "Watercolor is paint made of pigment mixed with water, which goes on in thin, see-through layers. Artists "
            "build up color from light to dark and leave the white paper showing for highlights."},
    {"term": "acrylic paint", "aka": ["acrylics", "acrylic"],
     "def": "Acrylic paint is a fast-drying, water-based paint that becomes water-resistant when dry. It's popular "
            "with beginners because it's cheap, cleans up with water and works on canvas, paper, wood and more."},
    {"term": "canvas", "sense": ["paint", "painting", "paintings", "art", "artist", "oil", "acrylic", "draw"],
     "def": "A canvas is a strong cloth, usually cotton or linen, stretched tight over a wooden frame for painting on. "
            "It's coated with a primer called gesso so paint sticks well."},
    {"term": "sketch", "sense": ["drawing", "draw", "art", "artist", "pencil", "painting"],
     "def": "A sketch is a quick, rough drawing that captures the main shapes or idea of something, often done in "
            "pencil before a finished drawing or painting."},
    {"term": "origami",
     "def": "Origami is the Japanese art of folding paper into shapes like cranes, flowers and animals, usually from "
            "a single square sheet with no cutting or glue. The paper crane is the classic first model."},
    {"term": "calligraphy",
     "def": "Calligraphy is the art of beautiful, decorative handwriting, made with a special pen or brush that "
            "creates thick and thin strokes. It's practiced in many cultures, from Chinese and Arabic to Western "
            "lettering."},
    {"term": "graffiti",
     "def": "Graffiti is writing or drawings painted or sprayed on walls and other public surfaces. Done without "
            "permission it's vandalism, but street art murals are now celebrated in many cities."},
    {"term": "mural",
     "def": "A mural is a large painting made directly on a wall or ceiling. Michelangelo's Sistine Chapel ceiling "
            "and Diego Rivera's murals in Mexico are famous examples."},
    # colors
    {"term": "color wheel", "aka": ["colour wheel"],
     "def": "A color wheel is a circle that arranges colors to show how they relate. It has the primary colors (red, "
            "yellow, blue), the secondary colors made by mixing them (orange, green, purple) and the tertiary colors "
            "in between; colors opposite each other, like red and green, are complementary."},
    {"term": "primary colors", "aka": ["primary colours", "primary color", "primary colour", "three primary colors"],
     "no_plural": True,
     "def": "The primary colors are the three colors you can't make by mixing others. In paint they're red, yellow "
            "and blue, and mixing them gives you all the other colors; for light, as on screens, they're red, green "
            "and blue."},
    {"term": "secondary colors", "aka": ["secondary colours", "secondary color", "secondary colour"],
     "no_plural": True,
     "def": "The secondary colors are orange, green and purple, made by mixing two primary colors: red and yellow "
            "make orange, yellow and blue make green, and blue and red make purple."},
    {"term": "tertiary colors", "aka": ["tertiary colours", "tertiary color", "tertiary colour", "intermediate colors"],
     "no_plural": True,
     "def": "Tertiary colors are made by mixing a primary color with the secondary color next to it on the color "
            "wheel, giving shades like red-orange, yellow-green and blue-violet."},
    {"term": "complementary colors", "aka": ["complementary colours", "complementary color", "complementary colour"],
     "no_plural": True,
     "def": "Complementary colors sit opposite each other on the color wheel, like red and green, blue and orange, or "
            "yellow and purple. Side by side they make each other look brighter, which is why artists use them for "
            "contrast."},
    {"term": "warm colors", "aka": ["warm colours", "warm color"], "no_plural": True,
     "def": "Warm colors are reds, oranges and yellows, the colors of fire and sunshine. They feel energetic and cozy "
            "and seem to come toward you in a picture."},
    {"term": "cool colors", "aka": ["cool colours", "cool color"], "no_plural": True,
     "def": "Cool colors are blues, greens and purples, the colors of water, sky and plants. They feel calm and "
            "relaxing and seem to move back into the distance in a picture."},
    {"term": "neutral colors", "aka": ["neutral colours", "neutrals", "neutral color"], "no_plural": True,
     "def": "Neutral colors are black, white, gray, beige, cream and brown: shades without strong color that go with "
            "almost anything. They're popular for walls and wardrobe basics because they let brighter colors stand "
            "out."},
    {"term": "hue",
     "def": "A hue is a pure color family, like red, blue or yellow, as it appears on the color wheel. Adding white, "
            "black or gray to a hue makes tints, shades and tones of it."},
    {"term": "tint", "sense": ["color", "colors", "colour", "white", "paint", "art", "shade", "hue", "lighter"],
     "def": "A tint is a color made lighter by adding white. Pink is a tint of red, and baby blue is a tint of blue."},
    {"term": "shade", "sense": ["color", "colors", "colour", "colours", "black", "paint", "art", "tint", "hue",
                                "darker"],
     "def": "A shade is a color made darker by adding black. Navy is a shade of blue and maroon is a shade of red."},
    {"term": "pigment",
     "def": "A pigment is a substance that gives something its color. Paints and inks are made from pigments, and in "
            "nature chlorophyll makes leaves green and melanin colors your skin, hair and eyes."},
    {"term": "monochromatic", "aka": ["monochrome", "monochromatic color scheme"],
     "def": "Monochromatic means using different tints, tones and shades of a single color, like an outfit or room in "
            "light blue, mid blue and navy. It looks calm and put-together."},

    # society
    {"term": "cultural diversity", "aka": ["diversity of cultures", "multiculturalism", "multicultural society"],
     "def": "Cultural diversity means many different cultures living side by side, with their own languages, "
            "religions, foods, traditions and ways of seeing the world, like in big cities such as Toronto or London "
            "where hundreds of languages are spoken. It brings fresh ideas and perspectives, and respect and "
            "curiosity help everyone get along."},
    {"term": "diversity and inclusion", "aka": ["inclusion", "diversity equity and inclusion", "dei"],
     "def": "Diversity and inclusion means welcoming people of different backgrounds, like race, gender, age, ability, "
            "religion and culture, and making sure everyone is treated fairly and feels they belong and can take part."},
    {"term": "globalization", "aka": ["globalisation"],
     "def": "Globalization is the way countries are becoming more connected through trade, travel, technology and "
            "culture, so products, ideas and people move around the world faster. It's why your phone might be "
            "designed in California, assembled in China and sold everywhere."},
    {"term": "stereotype", "aka": ["stereotypes", "stereotyping"],
     "def": "A stereotype is an oversimplified belief that everyone in a group is the same, like assuming all teenagers "
            "are lazy. Stereotypes ignore individual differences and can lead to prejudice and unfair treatment."},
    {"term": "prejudice",
     "def": "Prejudice is an unfair opinion about a person or group formed without good reason or knowledge, often "
            "based on race, religion, gender or nationality. Acting on it is discrimination."},
    {"term": "discrimination",
     "def": "Discrimination is treating people unfairly because of who they are, such as their race, gender, age, "
            "religion or disability, like refusing someone a job or a home. Many countries have laws against it."},
    {"term": "human rights",
     "def": "Human rights are the basic rights and freedoms every person has, simply for being human, like life, "
            "freedom of speech and religion, education, fair trials and freedom from slavery and torture. The United "
            "Nations set them out in the Universal Declaration of Human Rights in 1948."},
    {"term": "equality", "sense": ["rights", "people", "gender", "racial", "fair", "fairness", "society", "women",
                                   "equal", "opportunity", "pay", "everyone"],
     "def": "Equality means every person has the same rights, status and opportunities, regardless of race, gender, "
            "religion or background, like equal pay for equal work and equal treatment under the law."},
    {"term": "empathy",
     "def": "Empathy is understanding and sharing another person's feelings, imagining what it's like to be in their "
            "shoes. Listening without judging and asking how someone feels are ways to practice it."},
    {"term": "etiquette",
     "def": "Etiquette is the set of customs for polite behavior in a society or situation, like saying please and "
            "thank you, keeping your phone away at dinner, or arriving on time for a wedding."},
    {"term": "united nations", "aka": ["the un", "u n"],
     "def": "The United Nations is an international organization founded in 1945, after World War II, to keep peace, "
            "protect human rights and help countries cooperate. Nearly every country, 193 in all, is a member, and "
            "its headquarters is in New York."},
]
