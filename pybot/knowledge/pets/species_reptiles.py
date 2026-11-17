"""Reptile and other exotic rows for the pet species table (pybot/modules/pet_species.py; no
ENTRIES, so the knowledge module skips this file): reptiles in general, bearded dragons, leopard
and crested geckos, snakes (corn snakes, ball pythons), aquatic turtles, tortoises, hermit crabs
and axolotls. Format in the module's docstring."""

SPECIES = [
    {"id": "reptile", "cue": True,
     "names": ["reptile", "reptiles", "lizard", "lizards", "pet lizard", "pet lizards", "pet reptile", "pet reptiles"],
     "not": ["lounge lizard"],
     "overview": ("Most pet reptiles need an enclosure with a warm side and a cool side, the right lighting (UVB for most "
                  "lizards), the right humidity for their species, and a diet that matches what they eat in the wild. "
                  "Find a reptile vet, and wash your hands after handling, since reptiles can carry salmonella."),
     "vet": ("Reptiles should see an exotics or reptile vet for a check-up soon after you get them and once a year after "
             "that, including a fecal test for parasites. They don't need vaccines."),
     "housing": ("Reptiles can't make their own heat, so the enclosure needs a gradient: a basking spot at one end, a "
                 "cooler side at the other and a thermometer on each. Most lizards also need UVB light for 10 to 12 hours "
                 "a day, with the bulb replaced every 6 to 12 months."),
     "illness": ("Signs a reptile is sick include not eating for longer than usual, lethargy, sunken eyes, weight loss, "
                 "stuck shed, swollen limbs or jaw, bubbles at the nose or mouth, and abnormal droppings. Check "
                 "temperatures and lighting first, then see a reptile vet."),
     "health": ("Common reptile health problems are metabolic bone disease from too little UVB or calcium, respiratory "
                "infections from cold or damp enclosures, parasites, stuck shed and impaction. Correct heat, lighting "
                "and humidity prevent most of them."),
     "kids": ("Bearded dragons and leopard geckos are the best reptiles for kids: calm, hardy and easy to handle. Children "
              "under 5 shouldn't handle reptiles, and everyone should wash hands afterward because of salmonella."),
     "good_pet": ("Reptiles suit people who enjoy setting up a habitat and don't need a cuddly pet: they're quiet, need no "
                  "walks, and many eat only a few times a week. Bearded dragons, leopard geckos and corn snakes are the "
                  "best beginner choices."),
     "breeds": ("The best beginner reptiles are leopard geckos, bearded dragons, crested geckos, corn snakes and ball "
                "pythons: all hardy, calm and widely available captive-bred."),
     "companionship": ("Most reptiles are solitary and do better housed alone; two in one enclosure often leads to stress, "
                       "fighting, or one keeping the other away from food and heat.")},

    {"id": "bearded_dragon", "parent": "reptile",
     "names": ["bearded dragon", "bearded dragons", "beardie", "beardies", "beardy"],
     "overview": ("Bearded dragons need an enclosure of about 120 gallons (4 by 2 by 2 feet) as adults, a basking spot of "
                  "95 to 110°F, a cool side around 75 to 85°F, a strong UVB tube for 12 hours a day, and a diet of "
                  "insects and greens. They're calm, easy to handle and live 10 to 15 years."),
     "food": ("Young bearded dragons eat mostly insects, about 70 to 80% of the diet, while adults flip to about 80% greens "
              "like collard, mustard and turnip greens, squash and bell pepper. Feed gut-loaded crickets or dubia "
              "roaches dusted with calcium, and never fireflies or wild-caught bugs."),
     "feeding": ("Babies under 6 months eat insects two or three times a day, as many as they take in about 10 minutes; "
                 "juveniles once or twice a day; adults insects two or three times a week plus a fresh salad daily. "
                 "Insects should be no bigger than the space between their eyes."),
     "treats": ("Good bearded dragon treats are small amounts of berries, mango, papaya or melon and the odd waxworm or "
                "superworm, a couple of times a week at most. Avoid avocado, rhubarb, citrus, iceberg lettuce and "
                "wild-caught insects."),
     "toxic": ("Never feed bearded dragons fireflies (they're deadly), avocado, rhubarb, onions or wild-caught insects, "
               "which can carry pesticides and parasites. Limit spinach, kale and beet greens, which bind calcium."),
     "housing": ("An adult bearded dragon needs at least a 120-gallon (4 by 2 by 2 foot) enclosure, a basking spot of 95 "
                 "to 110°F, a cool side of 75 to 85°F, and a T5 UVB tube (10 to 12%) running most of the length, on 12 "
                 "hours a day. Use tile or another solid floor, since loose sand risks impaction."),
     "temperature": ("Give a bearded dragon a basking spot of 95 to 110°F (35 to 43°C), a cool end of 75 to 85°F (24 to "
                     "29°C), and nights of about 65 to 75°F with the lights off. Check with a digital or infrared "
                     "thermometer, and run a strong UVB tube 12 hours a day."),
     "bathing": ("A warm, shallow bath of about 85 to 95°F, no deeper than their elbows, once or twice a week for 10 to 15 "
                 "minutes helps a bearded dragon stay hydrated and shed. Always supervise, and dry them before they go "
                 "back in."),
     "grooming": ("Bearded dragons shed in patches; regular warm baths and good humidity help, and never pull off skin "
                  "that isn't loose. Trim just the very tips of their nails if they get sharp."),
     "illness": ("Signs a bearded dragon is sick include lethargy, not eating outside of brumation, sunken eyes, weight "
                 "loss, a swollen or soft jaw or limbs (metabolic bone disease), runny droppings and discharge from the "
                 "mouth or nose. Check basking temperatures and UVB first, then see a reptile vet."),
     "health": ("Common bearded dragon problems are metabolic bone disease from poor UVB or calcium, impaction from loose "
                "substrate or oversized insects, respiratory infections, parasites and mouth rot. Correct heat, strong "
                "UVB, calcium dusting and a solid floor prevent most of them."),
     "not_eating": ("A bearded dragon that stops eating is often too cold, shedding or heading into brumation, a winter "
                    "slowdown that's common in fall. Check that the basking spot is 95 to 110°F and the UVB tube is under "
                    "a year old, and see a reptile vet if it comes with weight loss or lethargy."),
     "sleep": ("Bearded dragons sleep about 12 hours a night with the lights off, and in fall or winter many brumate, "
               "sleeping for weeks and eating little. Have a vet rule out illness first, then let them rest with fresh "
               "water available."),
     "training": ("Bearded dragons are among the easiest reptiles to handle: scoop from underneath, support the whole "
                  "body including the legs and tail, and keep early sessions short. Most become calm with daily "
                  "handling."),
     "lifespan": "Bearded dragons usually live 10 to 15 years with proper UVB, heat and diet, and some reach 20.",
     "kids": ("Bearded dragons are one of the best reptiles for kids: calm, sturdy, awake during the day and happy to sit "
              "on a lap. An adult needs to manage the heat and UVB setup, and everyone should wash hands after "
              "handling."),
     "good_pet": ("Bearded dragons make great pets, especially for beginners: calm, friendly, active in the day and easy "
                  "to handle. They need a big enclosure, strong UVB, daily greens and live insects, and they live 10 to "
                  "15 years."),
     "cost": ("A proper bearded dragon setup costs about $400 to $800 (enclosure, UVB tube, basking lamp, thermometers and "
              "decor), then roughly $40 to $70 a month for insects, greens and electricity, plus a new UVB tube every 6 "
              "to 12 months."),
     "companionship": ("Bearded dragons should live alone: they're territorial, and two in one enclosure often fight, or "
                       "one keeps the other from basking and eating."),
     "supplies": ("For a bearded dragon you need a 120-gallon enclosure for an adult, a T5 UVB tube, a basking bulb, a "
                  "digital thermometer, a solid substrate like tile, a basking platform, hides, food and water dishes, "
                  "calcium powder and live insects."),
     "cleaning": ("Spot-clean droppings and change the water daily, wipe surfaces weekly with a reptile-safe disinfectant, "
                  "and deep clean the whole enclosure about once a month.")},

    {"id": "leopard_gecko", "parent": "reptile",
     "names": ["leopard gecko", "leopard geckos", "gecko", "geckos", "leo gecko"],
     "overview": ("Leopard geckos need a tank of at least 20 gallons long (40 is better), a warm side of 88 to 92°F from a "
                  "heat mat on a thermostat, a cool side in the 70s, three hides including a humid one, and live insects "
                  "dusted with calcium. They're gentle, most active at night and live 15 to 20 years."),
     "food": ("Leopard geckos eat only live insects: crickets, dubia roaches, mealworms or black soldier fly larvae, "
              "gut-loaded and dusted with calcium plus D3. Juveniles eat daily and adults every 2 or 3 days; waxworms "
              "are a fatty treat only."),
     "feeding": ("Feed juvenile leopard geckos 5 to 7 small insects a day, and adults about 6 to 8 insects every 2 to 3 "
                 "days, roughly two insects per inch of gecko. Insects should be no longer than the space between their "
                 "eyes."),
     "housing": ("A leopard gecko needs at least a 20-gallon long tank, ideally 40 gallons, with a warm side of 88 to 92°F "
                 "from a heat mat on a thermostat, a cool side of about 70 to 77°F, a warm hide, a cool hide, a moist "
                 "hide for shedding, and a solid floor like tile or paper towels."),
     "temperature": ("Aim for a warm-side surface of 88 to 92°F (31 to 33°C), a cool side of about 70 to 77°F, and nights "
                     "no lower than about 65°F. A heat mat under the warm side on a thermostat works best, with low-level "
                     "UVB as a bonus."),
     "illness": ("Signs of a sick leopard gecko include a thinning tail (it stores fat there), not eating, lethargy, stuck "
                 "shed on toes or tail, soft or bent limbs (metabolic bone disease), runny droppings or a swollen belly. "
                 "Check the warm-side temperature, then see a reptile vet."),
     "not_eating": ("Leopard geckos often skip meals while shedding, in cooler months or after a move, and a fat tail means "
                    "they can safely go a while. Check that the warm side is 88 to 92°F, and see a vet if the tail is "
                    "shrinking or it lasts more than a couple of weeks."),
     "grooming": ("Leopard geckos shed every few weeks and eat the old skin, and a moist hide with damp moss helps it come "
                  "off cleanly. Check toes and the tail tip for stuck shed, and soak them in shallow warm water if any "
                  "remains."),
     "training": ("Handle a leopard gecko by scooping it from underneath and letting it walk from hand to hand; never grab "
                  "the tail, which can drop off as a defense and regrows smaller. Wait a week or two after bringing it "
                  "home, then keep sessions short."),
     "lifespan": "Leopard geckos commonly live 15 to 20 years, and some pass 25, so they're a long commitment.",
     "companionship": ("Leopard geckos are solitary and do best alone; never house two males together, since they fight, "
                       "and even females can bully each other."),
     "kids": ("Leopard geckos are a great reptile for kids: small, gentle, rarely bite and easy to care for. They're "
              "active at dusk and night, and everyone should wash hands after handling."),
     "good_pet": ("Leopard geckos are one of the best beginner reptiles: gentle, hardy, quiet and easy to handle, with "
                  "simple heating needs. They eat live insects and live 15 to 20 years."),
     "cost": ("A leopard gecko setup costs about $200 to $400 for the tank, heat mat, thermostat, hides and thermometer, "
              "then about $15 to $30 a month for insects and supplements."),
     "sleep": ("Leopard geckos are most active at dusk and at night and sleep in their hides during the day, so a gecko "
               "that hides all day is normal.")},

    {"id": "crested_gecko", "parent": "reptile",
     "names": ["crested gecko", "crested geckos", "crestie", "cresties"],
     "overview": ("Crested geckos are easy beginner reptiles: at normal room temperature (72 to 78°F) they need no special "
                  "heating, just a tall enclosure of at least 20 gallons with branches and plants, misting for 50 to 80% "
                  "humidity, and a powdered fruit diet like Pangea or Repashy. They live 15 to 20 years."),
     "food": ("Crested geckos eat a complete powdered diet like Pangea or Repashy mixed with water, offered every other "
              "day, plus a few gut-loaded crickets or dubia roaches once a week."),
     "temperature": ("Crested geckos like 72 to 78°F (22 to 26°C) and get stressed above about 82°F, so most homes need "
                     "no heater; mist once or twice a day for 50 to 80% humidity."),
     "housing": ("A crested gecko needs a tall enclosure, at least 20 gallons for one adult and 18 by 18 by 24 inches or "
                 "larger is better, with branches, plants and hides to climb, misted daily for 50 to 80% humidity."),
     "lifespan": "Crested geckos usually live 15 to 20 years."},

    {"id": "snake", "parent": "reptile", "cue": True,
     "anti": ["hike", "hiking", "trail", "venomous", "rattlesnake", "wild"],
     "names": ["snake", "snakes", "pet snake", "pet snakes", "king snake", "king snakes", "kingsnake", "milk snake",
               "milk snakes", "hognose", "hognose snake", "hognose snakes", "boa constrictor", "boa constrictors"],
     "not": ["snake plant", "snake plants", "snakes and ladders", "snake oil", "snake game", "snake eyes",
             "snake in the grass", "snake bite", "snake bites"],
     "overview": ("Pet snakes need an escape-proof enclosure with a locking lid, a warm side and a cool side, a hide on "
                  "each side, a water bowl big enough to soak in, and frozen-thawed rodents sized to their girth. Corn "
                  "snakes and ball pythons are the best beginner snakes."),
     "food": ("Pet snakes eat whole prey, ideally frozen-thawed mice or rats about as wide as the thickest part of the "
              "snake. Young snakes eat every 5 to 7 days and adults every 10 to 14; don't handle for a day or two after "
              "a meal."),
     "housing": ("Snakes need an escape-proof enclosure with a locking lid, since they're escape artists, a warm side and a "
                 "cool side with a thermostat on the heat source, two hides, a water bowl and something to climb or "
                 "burrow in."),
     "grooming": ("Snakes shed their whole skin in one piece every few weeks to months, and their eyes turn cloudy blue "
                  "beforehand. Raise humidity and offer a humid hide during a shed, and soak the snake in lukewarm water "
                  "if pieces get stuck, especially the eye caps."),
     "illness": ("Signs a snake is sick include wheezing or bubbles at the nose or mouth (a respiratory infection), "
                 "refusing food with weight loss, stuck shed, mites (tiny black dots, often around the eyes), swelling or "
                 "bringing up meals. Check temperatures and humidity, then see a reptile vet."),
     "not_eating": ("Snakes often refuse food before a shed, after a move, during breeding season or in winter, and a "
                    "healthy adult can safely skip weeks. Check temperatures, offer food every week or two, and see a vet "
                    "if it's losing weight."),
     "training": ("Handle a snake by supporting its body with both hands and letting it move through your fingers, never "
                  "grabbing the head or tail. Wait 48 hours after a meal, and avoid handling while it's shedding."),
     "companionship": ("Snakes are solitary and should be housed alone: sharing causes stress and competition for heat, "
                       "and some species even eat each other."),
     "lifespan": "Corn snakes live about 15 to 20 years, ball pythons 20 to 30 or more, and king snakes 15 to 20.",
     "kids": ("Corn snakes are a good snake for older kids: calm, a manageable size and easy to handle. Supervise, and "
              "wash hands after handling, since reptiles can carry salmonella."),
     "good_pet": ("Snakes make good pets for people who want a quiet, low-maintenance animal: they eat every week or two, "
                  "don't need daily attention and don't smell. Corn snakes and ball pythons are the best beginner "
                  "snakes."),
     "temperature": ("Most pet snakes need a warm side of about 85 to 90°F and a cool side in the mid 70s, with a "
                     "thermostat on the heat source. Ball pythons like a warm spot of 88 to 92°F and 50 to 60% humidity, "
                     "corn snakes about 85°F and 40 to 50%."),
     "cleaning": ("Spot-clean waste as soon as you see it, change the water every few days or whenever it's soiled, and do "
                  "a full clean with a reptile-safe disinfectant about once a month."),
     "cost": ("A snake setup costs about $200 to $500 for the enclosure, heating, thermostat and hides, then roughly $10 "
              "to $30 a month for frozen rodents and substrate.")},

    {"id": "corn_snake", "parent": "snake",
     "names": ["corn snake", "corn snakes"],
     "overview": ("Corn snakes are the classic beginner snake: docile, hardy and about 4 to 5 feet long as adults. They "
                  "need a secure enclosure of 40 gallons or more (4 by 2 by 2 feet is ideal), a warm side around 85°F, a "
                  "cool side in the low to mid 70s, hides, and a frozen-thawed mouse every 7 to 14 days."),
     "housing": ("An adult corn snake needs at least a 40-gallon enclosure, ideally 4 by 2 by 2 feet, with a locking lid, a "
                 "warm side around 85°F, a cool side in the low to mid 70s, a hide on each side, aspen or topsoil to "
                 "burrow in, and a water bowl."),
     "temperature": ("Corn snakes need a warm spot of about 85 to 88°F (29 to 31°C), a cool side of 70 to 75°F, and "
                     "humidity of about 40 to 50%."),
     "food": ("Corn snakes eat frozen-thawed mice: hatchlings a pinky every 5 to 7 days and adults an adult mouse every 10 "
              "to 14 days, sized to the widest part of the snake."),
     "lifespan": "Corn snakes usually live 15 to 20 years in captivity, sometimes more.",
     "good_pet": ("Corn snakes are one of the best beginner reptiles: calm, rarely bite, and easy to feed and handle. "
                  "They live 15 to 20 years and need a secure, escape-proof enclosure.")},

    {"id": "ball_python", "parent": "snake",
     "names": ["ball python", "ball pythons", "royal python", "royal pythons"],
     "overview": ("Ball pythons are calm, beginner-friendly snakes that grow to 3 to 5 feet and need a 4 by 2 by 2 foot "
                  "enclosure, a warm spot of 88 to 92°F, a cool side around 78°F, 50 to 60% humidity, snug hides, and a "
                  "frozen-thawed rat every week or two. They live 20 to 30 years or more."),
     "temperature": ("Ball pythons need a warm spot of 88 to 92°F (31 to 33°C), a cool side around 76 to 80°F, nights no "
                     "lower than about 75°F, and humidity of 50 to 60%, higher during a shed."),
     "food": ("Ball pythons eat frozen-thawed rodents about as wide as the thickest part of their body: young snakes every "
              "5 to 7 days and adults every 10 to 14 days. They're known for skipping meals, especially in winter."),
     "not_eating": ("Ball pythons are famous for refusing food for weeks or even months, especially in winter, in breeding "
                    "season or before a shed, and healthy adults handle it fine. Check temperatures and humidity, keep "
                    "hides snug, offer food every week or two, and weigh it monthly."),
     "lifespan": "Ball pythons commonly live 20 to 30 years, and some pass 40.",
     "housing": ("An adult ball python needs about a 4 by 2 by 2 foot (120-gallon) enclosure with a secure lid, two snug "
                 "hides, a warm side of 88 to 92°F, a cool side around 78°F, humidity of 50 to 60%, and a water bowl big "
                 "enough to soak in.")},

    {"id": "turtle",
     "names": ["turtle", "turtles", "red eared slider", "red eared sliders", "slider turtle", "slider turtles",
               "painted turtle", "painted turtles", "musk turtle", "musk turtles", "pet turtle", "pet turtles"],
     "not": ["sea turtle", "sea turtles", "turtle neck", "turtle necks", "ninja turtles", "ninja turtle",
             "teenage mutant", "turtle dove", "turtle doves", "turtle beach", "turtle pace", "turtle speed",
             "snapping turtle", "snapping turtles", "box turtle", "box turtles"],
     "overview": ("Aquatic turtles like red-eared sliders need much more space than people expect: about 10 gallons of "
                  "water per inch of shell, a strong filter, a dry basking dock with a heat lamp and UVB light, and water "
                  "around 75 to 80°F. They can live 20 to 40 years."),
     "food": ("Feed aquatic turtles a commercial turtle pellet as the staple plus leafy greens like romaine, dandelion and "
              "water plants, with the occasional insect or feeder fish. Young turtles eat daily and need more protein, "
              "while adults eat every 2 or 3 days and more greens."),
     "feeding": ("Feed young turtles daily and adults every two or three days, roughly as many pellets as would fit in "
                 "their head, ideally in a separate tub to keep the tank cleaner. Offer greens every day."),
     "housing": ("Plan on about 10 gallons of water per inch of shell, so an adult red-eared slider needs 75 to 100 gallons "
                 "or more, plus a canister filter rated for twice the tank's size, a dry basking dock, a basking lamp and "
                 "a UVB tube."),
     "temperature": ("Keep the water around 75 to 80°F (24 to 27°C) with a submersible heater and the basking spot about 90 "
                     "to 95°F, with UVB on for 10 to 12 hours a day."),
     "cleaning": ("Turtles are messy: run a strong filter, change 25 to 50% of the water every week and clean the filter "
                  "monthly. Feeding in a separate tub cuts the waste a lot."),
     "illness": ("Signs a turtle is sick include swollen or closed eyes, swimming lopsided or being unable to dive, "
                 "wheezing or bubbles at the nose, soft or smelly patches on the shell (shell rot), and not basking or "
                 "eating. Check the water temperature and UVB first, then see a reptile vet."),
     "health": ("Common turtle problems are respiratory infections, vitamin A deficiency (swollen eyes), shell rot, "
                "metabolic bone disease from poor UVB, and ear abscesses. Clean, warm water, UVB, a basking spot and a "
                "varied diet prevent most of them."),
     "lifespan": ("Aquatic turtles like red-eared sliders commonly live 20 to 40 years, so a pet turtle can be with a "
                  "family for decades."),
     "kids": ("Turtles aren't ideal for young kids: they carry salmonella, so health agencies advise against them for "
              "children under 5, and they need a big, complex setup. They suit older kids with an adult handling the "
              "care."),
     "good_pet": ("Turtles can be great pets but are more work than people think: a large tank, a strong filter, heat, UVB "
                  "and regular cleaning, for 20 to 40 years. They're better to watch than to handle."),
     "companionship": ("Turtles are solitary and don't need a companion; two in one tank can bite or bully each other, "
                       "especially males, so keeping more than one needs a much bigger tank."),
     "cost": ("An aquatic turtle setup often costs $300 to $600 for a large tank, canister filter, heater, basking dock and "
              "lamps, then about $20 to $40 a month for food, electricity and replacement bulbs."),
     "training": ("Turtles don't enjoy being handled: pick one up by the sides of the shell with both hands and keep it "
                  "low, and wash your hands afterward, since turtles carry salmonella."),
     "sleep": ("Turtles sleep at night, often resting on the bottom or floating near the surface, and many slow down in "
               "winter. Keep the heater and light schedule steady, and don't let a pet turtle brumate without a vet's "
               "advice.")},

    {"id": "tortoise",
     "names": ["tortoise", "tortoises", "sulcata", "sulcatas", "russian tortoise", "russian tortoises", "hermann tortoise",
               "hermann tortoises"],
     "not": ["tortoise and the hare", "tortoise shell", "tortoise shell glasses"],
     "overview": ("Tortoises need a large, dry enclosure (an outdoor pen in warm weather or a big open tortoise table, not "
                  "a glass tank), a basking spot around 95°F with UVB, and a diet of mostly weeds and leafy greens. Many "
                  "species live 50 to 100 years."),
     "food": ("Most pet tortoises, such as Russian, Hermann's and sulcata, are grazers: feed mostly weeds and leafy greens "
              "like dandelion, clover, endive and escarole, plus grass hay for sulcatas, dusted with calcium. Fruit "
              "should be a rare treat or none at all."),
     "housing": ("Tortoises need far more floor space than a glass tank gives: at least 8 square feet for a small species "
                 "like a Russian, an outdoor pen in warm weather, a basking spot around 95°F with UVB, a hide and a "
                 "shallow water dish."),
     "lifespan": ("Tortoises live a very long time: Russian and Hermann's tortoises often 40 to 50 years or more, and "
                  "sulcatas 70 years or longer."),
     "sleep": ("Some tortoises, like Russians and Hermann's, hibernate in winter, but only a healthy tortoise at a good "
               "weight should, after a vet check, kept at a steady 41 to 46°F."),
     "temperature": ("Tortoises need a basking spot of about 95 to 100°F, a cool side in the 70s and UVB for 12 hours a "
                     "day; outdoors in summer, give them shade and a hide."),
     "good_pet": ("Tortoises are rewarding but a lifelong commitment: they can live 50 to 100 years, need lots of space, "
                  "heat and UVB, and eat a diet of greens and weeds."),
     "bathing": ("Soak a tortoise in shallow lukewarm water up to its chin for 15 to 30 minutes once or twice a week, more "
                 "often for hatchlings, to keep it hydrated.")},

    {"id": "hermit_crab",
     "names": ["hermit crab", "hermit crabs"],
     "overview": ("Hermit crabs need company (keep at least two), a glass tank of 10 gallons or more with 6 inches of sand "
                  "and coconut fiber to bury in when they molt, 75 to 85°F with 70 to 80% humidity, both fresh and salt "
                  "water, and spare shells. With good care they live 10 years or more."),
     "lifespan": ("With proper care, hermit crabs can live 10 to 15 years or more; most die early because of small, dry "
                  "tanks."),
     "housing": ("A hermit crab tank needs at least 10 gallons for two small crabs, sand and coconut fiber at least 6 "
                 "inches deep, a heater keeping 75 to 85°F, humidity of 70 to 80%, a fresh and a salt water dish (both "
                 "dechlorinated), things to climb and a few spare shells."),
     "grooming": ("Hermit crabs molt by burying themselves in the substrate for weeks; leave them completely undisturbed, "
                  "since digging one up can kill it."),
     "companionship": "Hermit crabs are social and should be kept in groups of two or more.",
     "food": ("Feed hermit crabs a varied diet: a commercial hermit crab food plus fresh fruit, veggies, unseasoned cooked "
              "meat, fish and egg, with cuttlebone for calcium.")},

    {"id": "axolotl",
     "names": ["axolotl", "axolotls"],
     "overview": ("Axolotls need cool water of 60 to 64°F (16 to 18°C) with no heater, a tank of at least 20 gallons long, "
                  "a gentle filter, and fine sand or a bare bottom, since gravel can be swallowed. Feed earthworms or "
                  "axolotl pellets, and expect them to live 10 to 15 years."),
     "temperature": ("Axolotls need cold water: 60 to 64°F (16 to 18°C) is ideal, and above about 72°F they get stressed "
                     "and sick, so a fan or chiller may be needed in summer."),
     "food": ("Feed adult axolotls earthworms, bloodworms or sinking axolotl pellets two or three times a week, and "
              "juveniles daily."),
     "lifespan": "Axolotls usually live 10 to 15 years in a cool, clean tank.",
     "housing": ("An adult axolotl needs at least a 20-gallon long tank, a gentle filter (they dislike strong flow), fine "
                 "sand or a bare bottom, hides, and water kept at 60 to 64°F.")},
]
