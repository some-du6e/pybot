"""More texts for fallback topics that asks for more land on (pybot/topics ids, format in
pybot/knowledge/more/__init__.py). After a specific first answer, "Any other tips?" is ranked with
the conversation and usually reaches the broad fallback topic of the subject (work.interview,
tech.battery, home.pests...), whose tip repeats the basics; these texts name other items instead.
Picked by running invented first asks, then an ask for more, and keeping the topics they reached
that had no more text (#917, round 2)."""

MORE = {
    "work.interview":
        "A few more interview tips: look up your interviewers on LinkedIn so you know their roles, prepare a "
        "one-minute answer to 'tell me about yourself' that ends with why you want this job, and have a salary "
        "range ready from Glassdoor or Levels.fyi. Bring printed copies of your resume, and it's fine to pause "
        "and think before you answer.",
    "work.remote":
        "A few more remote-work habits: block focus time on your calendar and mute notifications during it, "
        "keep a separate browser profile for work, and end each day by writing down tomorrow's top three tasks. "
        "A proper chair, a monitor at eye level and a quick video chat with a coworker once a week help with "
        "comfort and loneliness.",
    "tech.battery":
        "A few more battery savers: set the screen to lock after 30 seconds, turn off the always-on display, "
        "keyboard vibration and 'Hey Siri' or 'OK Google' listening, and drop the refresh rate to 60 Hz if your "
        "phone offers 120. Fetching email every hour instead of push helps too, and a small power bank covers "
        "the long days.",
    "tech.slow_device":
        "A few more ways to speed it up: swap an old hard drive for an SSD, which makes an older computer feel "
        "new for around 50 dollars, add RAM if you keep many tabs open, and remove browser extensions you don't "
        "use. Task Manager on Windows or Activity Monitor on a Mac shows what is hogging the processor.",
    "sports.tennis":
        "A few more tennis tips: use the continental grip for serves and volleys, split-step as your opponent "
        "hits so you can push off either way, and aim deep crosscourt, where the court is longer and the net is "
        "lower. Watching how Djokovic, Nadal or Serena Williams recover to the middle after each shot teaches "
        "footwork fast.",
    "sports.equipment":
        "A few more gear tips: get fitted for anything that touches your body, like shoes, helmets and rackets, "
        "since the wrong size causes injuries, and look for used gear at sports swap shops, Play It Again Sports "
        "or Facebook Marketplace. A bag with a water bottle, a small towel and a basic first-aid kit covers most "
        "sports.",
    "edu.languages":
        "A few more language tips: learn the thousand most common words first, since they cover most everyday "
        "talk, switch your phone to the language, and rewatch shows you know with subtitles in that language. "
        "Shadowing, repeating a short clip right after the speaker, trains your accent, and language exchanges "
        "on Tandem or HelloTalk are free.",
    "family.activities":
        "A few more family activity ideas: a scavenger hunt in the park or around the house, a pick-your-own "
        "farm or orchard, a volunteer morning at a food bank, a kitchen science experiment like a baking-soda "
        "volcano, or a themed dinner where everyone helps cook food from one country. Kids also love planning "
        "one outing all by themselves.",
    "family.teens":
        "A few more ways to connect with a teen: show interest in their music, games or shows without judging, "
        "keep a regular one-on-one time like a weekend breakfast out, and stay calm when they tell you something "
        "hard so they keep telling you. A few phone-free family dinners a week and a quick 'proud of you' text "
        "go a long way.",
    "home.keep_cool":
        "A few more ways to keep the house cool: set ceiling fans to spin counterclockwise so they push air "
        "down, switch old bulbs to LEDs, which give off far less heat, and fit light-colored or reflective "
        "blinds on south- and west-facing windows. Outside, an awning, shade cloth or a tree over sunny windows "
        "stops heat before it reaches the glass.",
    "home.pests":
        "A few more pest-control tips: keep firewood, mulch and leaf piles away from the walls, trim shrubs so "
        "they don't touch the house, and mend torn window screens. Wiping ant trails with vinegar erases the "
        "scent they follow, and food-grade diatomaceous earth in cracks works on many crawling insects without "
        "harsh chemicals.",
    "cooking.family_dinner":
        "A few more easy family dinners: breakfast for dinner with eggs and pancakes, baked potatoes with a "
        "toppings bar, chicken fajitas, homemade burgers, fried rice with leftover rice and frozen peas, "
        "slow-cooker pulled pork, or quesadillas with whatever cheese and veg you have. A theme per night, like "
        "Pizza Friday, makes planning easier.",
    "cooking.soup":
        "A few more ways to make soup taste better: brown the meat or roast the vegetables first for deeper "
        "flavor, simmer a parmesan rind or stir in a spoon of miso or tomato paste, and use low-sodium stock so "
        "you control the salt. Fresh herbs, a swirl of cream or yogurt, or a drizzle of chili oil at the end "
        "brighten every bowl.",
    "fashion.wedding":
        "A few more wedding-guest tips: for a daytime or outdoor wedding choose lighter colors and fabrics like "
        "linen or chiffon, for an evening one go darker and dressier, and bring a wrap or blazer for a cool "
        "reception. Wear shoes you can stand and dance in, like block heels or loafers, and skip anything that "
        "could upstage the couple.",
    "pets.new_pet":
        "A few more things for a new pet's first weeks: hide cords, cleaning products and toxic plants, keep the "
        "food the shelter or breeder used and switch slowly over a week, and look into pet insurance or a vet "
        "fund early. An ID tag with your phone number, a few toys to rotate and short, calm training sessions "
        "help it settle in.",
    "hobbies.needlework":
        "A few more knitting and crochet tips: master the knit stitch before purl, count your stitches at the "
        "end of each row to catch mistakes early, and use stitch markers to keep your place. Ravelry has "
        "thousands of free patterns sorted by skill level, and a yarn shop or library knitting circle is a "
        "friendly place to get unstuck.",
    "weather.cold":
        "A few more ways to handle the cold: wear mittens rather than gloves, since fingers stay warmer "
        "together, choose wool socks over cotton, which stays damp, and tuck hand warmers into pockets or boots. "
        "At home, put draft stoppers under doors, close the curtains at night, and keep up warm drinks and "
        "regular meals.",
    "work.presentations":
        "A few more presentation tips: open with a short story, a question or a surprising number, keep to "
        "about 10 slides for 20 minutes with large fonts, and end on one clear takeaway or next step. Record a "
        "practice run on your phone to catch filler words and pacing, and arrive early to test the screen and "
        "clicker.",
    "family.gathering":
        "A few more ideas for a family get-together: make name tags or a big family-tree poster so cousins can "
        "place each other, plan one group activity like a photo scavenger hunt, a talent show or lawn games, and "
        "take the group photo early while everyone still looks fresh. A shared online album lets everyone add "
        "their pictures afterward.",
    "weather.sunshine":
        "A few more ways to get enough light: spend 15 minutes outside in the morning, even on cloudy days, use "
        "a 10,000-lux light box for 20 to 30 minutes after waking in the darker months, and bounce daylight "
        "around with mirrors and pale walls. If you rarely see the sun in winter, ask your doctor about a "
        "vitamin D supplement.",
    "tech.phone":
        "A few more phones worth a look: OnePlus and Motorola's Edge line give fast charging and big batteries "
        "for less, the Galaxy Z Flip and Fold suit anyone who wants a folding screen, and the iPhone 16e or a "
        "refurbished iPhone fits a smaller budget. Check how many years of updates a phone gets, since that "
        "decides how long it stays safe.",
    "food.desserts":
        "A few more desserts to try: creme brulee, panna cotta, sticky toffee pudding, lemon bars, key lime pie, "
        "churros with chocolate sauce, baklava or mochi ice cream. For something quick, chocolate-dipped "
        "strawberries, a sundae bar or no-bake peanut butter bars come together in minutes.",
    "work.meetings":
        "A few more ways to run better meetings: invite only the people who need to decide or contribute, book "
        "25 or 50 minutes instead of a full half hour or hour so people get a break, and have someone take notes "
        "and share them the same day. Opening with the one decision you need keeps everyone focused.",
    "cooking.bread":
        "A few more bread tips: weigh the flour instead of using cups, since a cup can vary by 30 grams, use "
        "bread flour for a chewier crumb, and check the dough with the windowpane test, stretching a bit thin "
        "enough to see light through. A pan of hot water in the oven gives a crisp crust, and let the loaf cool "
        "an hour before slicing.",
    "edu.essay":
        "A few more essay tips: open each paragraph with a topic sentence that ties back to your thesis, explain "
        "every quote in your own words instead of letting it stand alone, and end with why your argument "
        "matters, not just a summary. Leave a day between drafting and editing if you can, and check the rubric "
        "before you hand it in.",
    "sports.hockey":
        "A few more hockey basics: offside means an attacker crossed the blue line before the puck, and icing "
        "is shooting the puck from your own half all the way past the far goal line. Minor penalties like "
        "tripping or high-sticking cost two minutes in the box and give the other team a power play, and the "
        "Stanley Cup is the NHL's trophy.",
    "pets.adopt_senior":
        "A few more things to know about adopting an older pet: ask the shelter for its vet records, plan for "
        "checkups twice a year and possible costs for teeth, joints or thyroid, and add ramps or a soft bed for "
        "stiff joints. Many shelters lower or waive fees for senior pets, and some run seniors-for-seniors "
        "programs for older adopters.",
    "fashion.bags":
        "A few more bag styles worth knowing: the satchel with a flat bottom and top handle, the curved saddle "
        "bag, the belt bag worn across the chest, the backpack purse, the wristlet and a structured top-handle "
        "bag for work. Neutral leather in black, tan or brown goes with the most outfits.",
    "sports.swimming":
        "A few more swimming tips: breathe out steadily through your nose underwater so you only inhale when "
        "you turn your head, keep your head down and hips high to cut drag, and kick from the hips with long, "
        "loose legs. Goggles that seal well, a kickboard and a pull buoy make practice easier, and short "
        "intervals build stamina fastest.",
    "fashion.dress_shoes":
        "A few more dress-shoe tips: match your belt to your shoes, keep cedar shoe trees in them to hold their "
        "shape and soak up moisture, and polish leather every few weeks. Break new pairs in at home for short "
        "stretches, use blister pads or have a cobbler stretch the heel if they rub, and treat suede with a "
        "brush and protector spray, not polish.",
    "tech.smart_speaker_privacy":
        "A few more privacy steps for smart speakers: set recordings to auto-delete after three months, turn "
        "off voice purchasing or add a PIN, and keep the speaker out of bedrooms and home offices. Put it on a "
        "guest Wi-Fi network, protect the account with a strong password and two-factor login, and unplug it "
        "for private conversations.",
    "cooking.frying":
        "A few more frying tips: fry in small batches so the oil stays hot, pat food dry first so it doesn't "
        "spatter, and check the heat with a thermometer or a wooden spoon handle, which bubbles when the oil is "
        "ready. Drain fried food on a wire rack instead of paper towels to keep it crisp, and strain cooled oil "
        "to reuse it once or twice.",
    "transport.cycling":
        "A few more cycling tips: make eye contact with drivers at junctions, stay out of the blind spot beside "
        "a turning truck or bus, and wear bright or reflective clothing. Check tire pressure and brakes weekly, "
        "carry a spare tube, tire levers and a mini pump, and register your bike's frame number in case it's "
        "stolen.",
    "cooking.knife":
        "A few more knife tips: cut on a wood or plastic board, never glass or stone, which dulls the edge, wash "
        "and dry knives by hand instead of in the dishwasher, and store them on a magnetic strip or in a block. "
        "A chef's knife, a paring knife and a serrated bread knife cover nearly every job in the kitchen.",
    "sports.coaching":
        "A few more coaching tips: plan each practice on paper with times for every drill, keep instructions "
        "under a minute and show rather than tell, and rotate positions so players learn the whole game. Talk "
        "to parents at the start of the season about playing time and sideline behavior, and end every practice "
        "with a fun game.",
    "sports.baseball":
        "A few more baseball basics: each team gets three outs per inning over nine innings, a batter is out "
        "after three strikes and walks after four balls, and a home run is a ball hit over the outfield fence. "
        "The World Series decides the MLB champion, and the New York Yankees have won it most often, 27 times.",
    "tech.coding":
        "A few more tips for learning to code: build small projects you care about, like a to-do list or a "
        "budget tracker, as soon as you know the basics, code a little every day, and put your work on GitHub. "
        "When stuck, read the error message closely and search it, and sites like Codewars or Exercism give "
        "bite-size practice.",
    "home.decorating":
        "A few more decorating tips: hang curtains high and wide to make windows look bigger, choose a rug big "
        "enough for the front legs of every seat, and hang art so its middle sits at eye level, around 150 cm "
        "(5 feet) up. Group decor in odd numbers, and a large mirror facing a window brightens a small room.",
    "cooking.healthy":
        "A few more ways to cook healthier: fill half the plate with vegetables, use Greek yogurt in place of "
        "sour cream or mayo, and make your own sauces and dressings so you control the sugar and salt. "
        "Batch-cook grains and roast a tray of vegetables on Sunday, and keep frozen vegetables and canned beans "
        "on hand for quick dinners.",
    "pets.health_signs":
        "A few more health checks you can do at home: look at the gums, which should be pink and moist, check "
        "for bad breath or tartar, feel along the body for new lumps, and watch for limping, scratching or head "
        "shaking. Weigh your pet monthly, and a yearly vet visit, twice a year for older pets, catches problems "
        "early.",
    "sports.cycling":
        "A few more cycling tips: set the saddle so your leg is almost straight at the bottom of the pedal "
        "stroke, pump the tires to the pressure printed on the side, and shift gears before a hill, not halfway "
        "up. Padded shorts, gloves and a water bottle make longer rides comfortable.",
    # School topics: other examples and the next facts, for "any other examples?" or "what else?".
    "school.adaptation":
        "A few more adaptations: a giraffe's long neck reaches high leaves, a duck's webbed feet paddle, an "
        "owl's huge eyes see at night, and an arctic fox's coat turns white in winter. Some are behaviors, like "
        "bears hibernating, and plants adapt too: desert plants store water in thick stems, and waxy leaves "
        "stop them drying out.",
    "school.magnets":
        "A few more magnet facts: the pull is strongest at the poles, and if you cut a magnet in half, each "
        "piece gets its own north and south pole. Heating or dropping a magnet can weaken it, a current through "
        "a coil of wire makes an electromagnet, and magnets work inside speakers, electric motors, fridge door "
        "seals and MRI scanners.",
    "school.simple_machines":
        "A few more simple-machine examples: scissors are two levers joined at a pivot, a doorknob and a "
        "steering wheel are wheels and axles, a flagpole uses a pulley, a staircase is an inclined plane, a "
        "knife edge is a wedge, and a jar lid is a screw. A bicycle combines several of them into a compound "
        "machine.",
    "school.food_chain":
        "A few more food-chain terms: a food web links many food chains together, an apex predator like an orca "
        "or a lion has no natural predators, and an omnivore eats both plants and animals. Scavengers like "
        "vultures eat dead animals, and since only about a tenth of the energy passes up each level, top "
        "predators are always few.",
    "school.shapes":
        "A few more shape facts: any four-sided shape is a quadrilateral, so squares, rectangles, rhombuses and "
        "trapezoids all count, and the angles inside a triangle always add up to 180 degrees. On a 3D shape, "
        "the flat sides are faces, the lines where they meet are edges, and the corners are vertices: a cube "
        "has 6, 12 and 8.",
    "school.forces":
        "A few more things about forces: balanced forces cancel out, so an object stays still or keeps moving "
        "steadily, while unbalanced forces make it speed up, slow down or turn. Newton's third law says that "
        "whatever pushes on something gets pushed back just as hard, which is how a rocket's exhaust lifts it, "
        "and a heavier object needs more force to get moving.",
    "school.climate_change":
        "A few more things about climate change: cutting down forests adds to it because trees store carbon, "
        "and farming, especially cattle, releases methane, a strong greenhouse gas. Earth has warmed about 1.2 C "
        "since the 1800s. Using less energy, walking, cycling or taking transit, eating less meat and wasting "
        "less food all help.",
    "school.water_cycle":
        "A few more water-cycle facts: water also soaks into the ground as groundwater, flows over land into "
        "streams as runoff, and can freeze into glaciers that hold it for thousands of years. Snow can even turn "
        "straight into vapor without melting, called sublimation, and the same water has cycled around Earth "
        "for billions of years.",
    "school.life_cycles":
        "A few more life cycles: grasshoppers and dragonflies have incomplete metamorphosis, going from egg to "
        "nymph to adult with no pupa, while ladybugs, bees and beetles change completely like butterflies. Most "
        "mammals are born looking like small adults, and plants cycle too: seed, sprout, adult plant, flower, "
        "then new seeds.",
    "school.ecosystems":
        "A few more ecosystem facts: removing one species can change a whole ecosystem, as wolves did when they "
        "returned to Yellowstone and elk stopped overgrazing the riverbanks. Rainforests hold over half of "
        "the world's plant and animal species, wetlands filter water and soak up floods, and coral reefs shelter "
        "about a quarter of ocean life.",
}
