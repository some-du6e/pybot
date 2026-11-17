"""Small mammal rows for the pet species table (pybot/modules/pet_species.py; no ENTRIES, so the
knowledge module skips this file): rabbits, guinea pigs, hamsters, gerbils, rats, mice, ferrets,
chinchillas and hedgehogs. Format in the module's docstring."""

SPECIES = [
    {"id": "rabbit",
     "names": ["rabbit", "rabbits", "bunny", "bunnies", "holland lop", "holland lops", "mini lop", "mini lops",
               "netherland dwarf", "lionhead", "lionheads", "flemish giant", "mini rex", "dwarf rabbit", "house rabbit"],
     "not": ["rabbit hole", "rabbit holes", "jack rabbit", "jackrabbit", "wild rabbit", "wild rabbits", "rabbit stew",
             "rabbit meat", "rabbit ears", "peter rabbit", "white rabbit", "rabbits in my garden", "rabbits in the garden",
             "rabbits in my yard", "rabbits in the yard", "rabbits eating my", "keep rabbits out", "bunny hop",
             "bunny hill", "bunny slope", "bunny slopes", "easter bunny", "snow bunny", "gym bunny", "bunny ears",
             "dust bunny", "dust bunnies", "energizer bunny", "bugs bunny", "playboy bunny"],
     "overview": ("Rabbits do best indoors in a large pen with several hours of daily run time, unlimited hay, a litter "
                  "box and a rabbit friend, since they're very social. Get them spayed or neutered, bunny-proof your "
                  "cords, and find a rabbit-savvy vet; with good care they live 8 to 12 years."),
     "food": ("About 80% of a rabbit's diet should be unlimited grass hay like timothy or orchard grass, plus a packed "
              "cup of leafy greens such as romaine, cilantro and parsley per 2 pounds of body weight each day, and a "
              "small portion of plain timothy pellets. Keep fruit and carrots as small treats."),
     "feeding": ("Give unlimited hay all day, about one packed cup of leafy greens per 2 pounds of body weight split "
                 "into two servings, and roughly a quarter cup of timothy pellets per 5 pounds for an adult. Treats "
                 "like fruit or carrot should be a tablespoon or two a day at most."),
     "treats": ("Good rabbit treats are small pieces of apple (no seeds), banana, berries, carrot or bell pepper, about "
                "one or two tablespoons a day in total, while romaine, cilantro and parsley are everyday greens. Never "
                "give chocolate, avocado, onion, iceberg lettuce, bread or sugary snacks."),
     "toxic": ("Never give rabbits chocolate, avocado, onions, garlic, leeks, rhubarb, potato or tomato leaves, or raw "
               "beans, and skip iceberg lettuce, bread and sugary snacks. Dangerous plants include lilies, foxglove, "
               "ivy, lily of the valley and yew, so bunny-proof before free-roam time."),
     "grooming": ("Brush a short-haired rabbit once a week and a long-haired one like an Angora or Lionhead every day, "
                  "and brush all rabbits daily during their spring and fall molts, since they can't vomit up swallowed "
                  "fur. Trim nails every 4 to 6 weeks."),
     "bathing": ("Don't bathe a rabbit: getting soaked can send them into shock or chills, and they keep themselves "
                 "clean. Spot-clean a dirty patch with a damp cloth, and if her bottom is often messy, see a vet, since "
                 "it usually points to a diet, weight or dental problem."),
     "nails": ("Trim a rabbit's nails every 4 to 6 weeks: wrap her in a towel or sit her securely on your lap, and clip "
               "just the tip, staying clear of the pink quick (use a flashlight on dark nails). If she struggles, a vet "
               "or groomer can do it in a minute."),
     "exercise": ("Rabbits need at least 3 to 4 hours a day outside their enclosure in a bunny-proofed room or pen, "
                  "ideally morning and evening when they're most active. Tunnels, cardboard boxes and a dig box keep "
                  "them moving, and a happy rabbit runs laps and does twisting jumps called binkies."),
     "toys": ("Rabbits love to chew, dig and hide: give them apple or willow sticks, untreated wicker balls, cardboard "
              "boxes and tubes stuffed with hay, tunnels and a dig box of shredded paper. Rotate toys weekly so they "
              "stay interesting."),
     "chewing": ("Chewing is instinct for rabbits, since their teeth never stop growing, so give them plenty of legal "
                 "chews: hay, apple or willow sticks, cardboard and untreated wicker. Cover cords with plastic tubing, "
                 "block off baseboards and furniture legs, and keep houseplants out of reach."),
     "housing": ("A rabbit needs far more room than most store hutches offer: an indoor pen of at least 8 square feet, "
                 "tall enough to stand up in, plus space to run for several hours a day. Add a litter box with hay, a "
                 "hidey house, a heavy water bowl and soft flooring, since wire floors hurt their feet."),
     "cleaning": ("Spot-clean the litter box every day or two and change it fully once or twice a week, using "
                  "paper-based or wood pellet litter, never clumping cat litter or cedar or pine shavings. Wipe the pen "
                  "and wash the bowls weekly; a 50-50 mix of white vinegar and water lifts urine stains."),
     "litter": ("Rabbits litter train easily, especially once spayed or neutered: put a large litter box with paper-based "
                "litter in the corner they already use, pile fresh hay at one end since they eat and poop at the same "
                "time, and move stray droppings into the box. Most catch on within a couple of weeks."),
     "training": ("Let your rabbit come to you: sit on the floor, offer a treat, and stroke her forehead and cheeks "
                  "rather than picking her up, which many rabbits dislike. When you must lift her, support her chest and "
                  "hindquarters so she can't kick, and never lift a rabbit by the ears."),
     "companionship": ("Rabbits are very social and usually happiest in a bonded pair, most often a neutered male and a "
                       "spayed female. Introduce new rabbits slowly on neutral ground, since they can fight, and a single "
                       "rabbit needs several hours of your company every day."),
     "illness": ("Signs a rabbit is unwell include eating less, small or no droppings, sitting hunched, grinding her "
                 "teeth, a runny nose or eyes, a head tilt or a dirty bottom. Rabbits hide illness, so call a "
                 "rabbit-savvy vet the same day if she stops eating or pooping."),
     "not_eating": ("A rabbit that stops eating or pooping for 12 hours or more needs a vet the same day, since it often "
                    "means GI stasis, a gut slowdown that can turn fatal quickly. While you wait, offer fresh hay, wet "
                    "greens and water, and don't wait to see if it passes."),
     "health": ("Common rabbit health problems are GI stasis, overgrown teeth, snuffles (a respiratory infection), ear "
                "mites, flystrike in warm weather and uterine cancer in unspayed females. Unlimited hay, spaying or "
                "neutering and a yearly check-up with a rabbit-savvy vet prevent most of them."),
     "teeth": ("A rabbit's teeth grow all its life, and unlimited hay is what wears them down, so hay should be most of "
               "the diet. Drooling, dropping food, a wet chin or eating less can mean overgrown teeth or molar spurs, "
               "which a rabbit-savvy vet needs to check."),
     "fleas": ("Rabbits can get fleas, ear mites and fur mites, and some common products are deadly to them, including "
               "Frontline (fipronil) and flea collars. Ask a rabbit-savvy vet for a safe treatment such as Revolution "
               "or Advantage, and treat any dogs and cats in the home too."),
     "spay": ("Spay or neuter rabbits at about 4 to 6 months, with a rabbit-savvy vet. Spaying prevents uterine "
              "cancer, which is very common in unspayed females by age 4 or 5, and fixed rabbits of both sexes are "
              "calmer, easier to litter train and can live with a bonded partner. Expect a few quiet days of recovery, "
              "and make sure he's eating and pooping within 12 hours."),
     "vet": ("Rabbits need a yearly check-up with an exotics or rabbit-savvy vet, and twice a year once they're seniors. "
             "Where available, vaccinate against RHDV2 and myxomatosis, and spay or neuter at around 4 to 6 months, "
             "which prevents uterine cancer and makes litter training much easier."),
     "lifespan": ("Pet rabbits usually live 8 to 12 years, and small breeds often outlive giant ones. Living indoors, "
                  "eating mostly hay, being spayed or neutered and regular vet checks all help them reach the top of "
                  "that range."),
     "cost": ("Budget roughly $1,000 to $1,500 a year for a rabbit: hay, greens and pellets run about $50 to $80 a month, "
              "plus litter, chew toys and a yearly vet visit. The first year costs more with spaying or neutering, a "
              "pen and supplies."),
     "kids": ("Rabbits suit older kids, about 8 and up, better than toddlers: they're fragile, many dislike being "
              "picked up, and they can scratch or kick when held. They make a lovely family pet if an adult does the "
              "main care and kids learn to sit on the floor and let the rabbit come to them."),
     "apartment": ("Rabbits suit apartments well: they're quiet, litter train easily and can live in an indoor pen with "
                   "daily free-roam time. Bunny-proof cords and baseboards, and give them a corner of at least 8 square "
                   "feet plus room to run."),
     "good_pet": ("Rabbits make great pets for patient owners: they're affectionate, quiet and litter trainable, but they "
                  "need more care than people expect, with daily hay and greens, hours of exercise, a big pen and a "
                  "rabbit-savvy vet. They live 8 to 12 years and are happiest in pairs."),
     "temperature": ("Rabbits handle cold better than heat: keep them between about 55 and 75°F (13 to 24°C), and watch "
                     "for heatstroke above 80°F (27°C), with panting, a wet nose or floppiness. In summer, offer a "
                     "frozen water bottle or a ceramic tile to lie on and keep them out of direct sun."),
     "sleep": ("Rabbits are most active at dawn and dusk and nap through the day and the middle of the night, often "
               "with their eyes open. A rabbit that flops onto its side to sleep is relaxed and feels safe."),
     "left_alone": ("Don't leave a rabbit alone for more than about 24 hours: she needs fresh hay, greens and water every "
                    "day, and a rabbit that stops eating needs help fast. For a trip, have a sitter visit once or twice "
                    "a day, or board her with a rabbit-savvy vet or rescue."),
     "breeds": ("Popular pet rabbit breeds are the Holland Lop and Mini Lop (floppy-eared and friendly), the Netherland "
                "Dwarf (tiny and lively), the Mini Rex (velvety and calm), the Lionhead (fluffy mane, needs brushing) "
                "and the Flemish Giant (big and gentle). Rescues have lots of friendly mixes too."),
     "supplies": ("For a rabbit you need a large pen or enclosure, a litter box with paper-based litter, unlimited timothy "
                  "hay with a hay rack, timothy pellets, a heavy water bowl, a hidey house, chew toys and nail "
                  "clippers. Line up a rabbit-savvy vet before you bring her home."),
     "noise": ("Rabbits are mostly quiet, so sounds mean something: soft tooth purring is contentment, honking and "
               "circling is excitement, and a hard thump of the back foot is alarm. Loud teeth grinding or screaming "
               "signals pain or terror and needs a vet's attention.")},

    {"id": "guinea_pig",
     "names": ["guinea pig", "guinea pigs", "cavy", "cavies"],
     "not": ["be a guinea pig", "be the guinea pig", "being a guinea pig", "being the guinea pig", "like a guinea pig",
             "as a guinea pig", "as guinea pigs", "human guinea pig", "human guinea pigs", "like guinea pigs"],
     "overview": ("Guinea pigs need a friend of their own kind, a cage of at least 7.5 square feet, unlimited hay, fresh "
                  "veggies every day and a daily source of vitamin C, since they can't make their own. Give them floor "
                  "time and hideys, and expect 5 to 8 years of chatty company."),
     "food": ("A guinea pig's diet is unlimited timothy hay, about a cup of fresh veggies a day (bell pepper, romaine, "
              "cilantro, parsley), and a small portion of plain guinea pig pellets. They can't make vitamin C, so bell "
              "pepper or a vitamin C-fortified pellet every day prevents scurvy."),
     "feeding": ("Give each guinea pig unlimited hay, about one cup of fresh veggies a day split into two servings, and "
                 "roughly an eighth of a cup of plain pellets. Fruit is a treat a couple of times a week, and fresh water "
                 "should always be available."),
     "treats": ("Good guinea pig treats are small pieces of apple, strawberry, blueberries, carrot or orange a few times "
                "a week, while bell pepper, romaine, cilantro and parsley are healthy daily veggies. Never give "
                "chocolate, onion, potato, iceberg lettuce, dairy or sugary snacks."),
     "toxic": ("Never feed guinea pigs chocolate, onions, garlic, chives, avocado, potatoes, rhubarb, mushrooms, dairy or "
               "meat, and skip iceberg lettuce, which has little nutrition. Toxic plants include lilies, foxglove, "
               "ivy and buttercups."),
     "grooming": ("Brush short-haired guinea pigs about once a week and long-haired breeds like Peruvians or Silkies "
                  "daily, trim nails every 3 to 4 weeks, and check boars' grease glands and bottoms. Bathe them only when "
                  "really dirty, since frequent baths dry out their skin."),
     "bathing": ("Guinea pigs rarely need a bath, only if they're very dirty or a vet prescribes one, and more than every "
                 "month or two dries their skin. Use shallow lukewarm water and a small-animal shampoo, keep their head "
                 "dry, and towel them off well in a warm room."),
     "exercise": ("Guinea pigs need about an hour of floor time a day in a safe pen or guinea-pig-proofed room, plus a "
                  "roomy cage to trot around in. Tunnels, hideys and scattered veggies get them exploring, and a happy "
                  "guinea pig will popcorn, jumping straight up."),
     "toys": ("Guinea pigs love hideys, tunnels, fleece forests, cardboard boxes and hay-stuffed toys, and chewing apple "
              "sticks keeps their teeth healthy. They don't use wheels or balls, which can injure their backs."),
     "housing": ("A pair of guinea pigs needs at least 7.5 square feet of cage, and 10.5 is better; a C&C cage of 2x4 "
                 "grids is a popular choice. Use a solid floor with fleece or paper bedding, one hidey per pig, a hay "
                 "rack and water, and keep it indoors away from drafts."),
     "cleaning": ("Spot-clean the cage daily, removing wet bedding and droppings, and do a full bedding change once or "
                  "twice a week. Wash fleece liners and wipe the base with diluted vinegar, which cuts the smell and "
                  "urine scale."),
     "training": ("Scoop a guinea pig with one hand under the chest and the other under the rump, and hold her close "
                  "against you, ideally sitting on the floor in case she wriggles. Bond by hand-feeding veggies and "
                  "talking softly; most learn to wheek when they hear the fridge."),
     "companionship": ("Guinea pigs are herd animals and should never live alone: keep two sows, two boars that grew up "
                       "together, or a neutered boar with one or more sows. Introduce new pigs on neutral ground and "
                       "watch for real fighting."),
     "illness": ("Signs a guinea pig is ill include eating less, weight loss (weigh weekly), sitting hunched with a "
                 "rough coat, crusty eyes, sneezing, wheezing, diarrhea or lethargy. They hide illness, so see an "
                 "exotics vet promptly, and the same day if she stops eating."),
     "not_eating": ("A guinea pig that stops eating needs a vet within 24 hours, since their gut can shut down quickly. "
                    "Check for drooling or dropped food, which can mean dental trouble, and offer fresh hay, water and "
                    "her favorite veggies in the meantime."),
     "health": ("Common guinea pig health problems are respiratory infections, scurvy from too little vitamin C, dental "
                "overgrowth, bladder stones, bumblefoot and skin mites. Daily vitamin C, unlimited hay, clean dry "
                "bedding and weekly weigh-ins prevent most of them."),
     "fleas": ("Constant scratching, hair loss or scabs in guinea pigs usually means mites, lice or a fungal infection. "
               "An exotics vet can confirm it and prescribe a safe treatment such as ivermectin or selamectin; treat "
               "every guinea pig in the cage and wash all the bedding."),
     "vet": ("Guinea pigs don't need vaccines, but they should see an exotics vet for a check-up soon after you get them "
             "and once a year after that. Weigh them weekly at home, since weight loss is often the first sign of "
             "illness."),
     "lifespan": ("Guinea pigs usually live 5 to 8 years, and some reach 10. A diet built on hay with daily vitamin C, a "
                  "companion and a roomy, clean cage help them live long."),
     "cost": ("Expect roughly $600 to $1,000 a year for a pair of guinea pigs: hay, veggies and pellets are the main cost "
              "at about $40 to $70 a month, plus bedding and a yearly vet visit. A proper cage and supplies add $150 "
              "to $300 at the start."),
     "kids": ("Guinea pigs are one of the best small pets for kids: they're gentle, rarely bite, are awake during the "
              "day and love being talked to. Kids should sit on the floor to hold them, and an adult needs to oversee "
              "the daily feeding and weekly cleaning."),
     "good_pet": ("Guinea pigs make great first pets: friendly, chatty and rarely bite, but they need a companion, a big "
                  "cage, daily fresh veggies with vitamin C and weekly cleaning. They live 5 to 8 years, longer than "
                  "most people expect."),
     "temperature": ("Keep guinea pigs between about 65 and 75°F (18 to 24°C), indoors and out of drafts and direct sun. "
                     "They overheat easily above 80°F (27°C), so in hot weather offer a frozen water bottle wrapped in a "
                     "towel and watch for panting or lethargy."),
     "sleep": ("Guinea pigs sleep in short naps of a few minutes throughout the day and night, often with their eyes "
               "open, adding up to about 4 to 6 hours. Hideys help them feel safe enough to rest."),
     "noise": ("Guinea pigs are chatty: a loud wheek means excitement, usually about food, a soft purr means "
               "contentment, and a deep rumble is a boar showing off. Teeth chattering or a high shriek means anger, "
               "fear or pain."),
     "left_alone": ("Guinea pigs need fresh veggies, hay and water every day, so don't leave them alone for more than "
                    "about 24 hours. For a trip, have a sitter visit daily or board them with a small-animal sitter or "
                    "vet."),
     "breeds": ("Popular guinea pig breeds include the American (short, smooth coat and easy care), the Abyssinian (fur "
                "in swirly rosettes), the Teddy (dense, fuzzy coat), and long-haired Peruvians and Silkies, which need "
                "daily brushing. Skinny pigs are nearly hairless and need to be kept warm."),
     "supplies": ("For guinea pigs you need a cage of at least 7.5 square feet, fleece or paper bedding, a hidey per pig, "
                  "a hay rack and plenty of timothy hay, plain pellets, a water bottle or heavy bowl, a food bowl and "
                  "nail clippers.")},

    {"id": "hamster",
     "names": ["hamster", "hamsters", "syrian hamster", "syrian hamsters", "dwarf hamster", "dwarf hamsters",
               "roborovski", "robo hamster", "robo hamsters", "teddy bear hamster", "winter white hamster",
               "chinese hamster", "campbell dwarf"],
     "not": ["on a hamster wheel", "on the hamster wheel", "like a hamster", "hamster wheel of", "hamster wheel at work"],
     "overview": ("Hamsters need a much bigger home than most store cages: at least 450 square inches of floor, 6 inches "
                  "of bedding to burrow in, a solid wheel and a hideout. Syrians must live alone, they're awake mostly "
                  "at night, and they live about 2 to 3 years."),
     "food": ("Feed a quality hamster pellet or lab block mix (Oxbow, Higgins or Mazuri), about a tablespoon or two a "
              "day, plus small pieces of fresh veggies like broccoli, carrot or cucumber. A little cooked egg or a few "
              "mealworms once or twice a week adds protein."),
     "feeding": ("Give an adult Syrian hamster about one to two tablespoons of hamster mix or pellets once a day, in the "
                 "evening when they wake up, plus a thumbnail-sized piece of fresh veggie. Hamsters hoard, so a full "
                 "bowl doesn't mean they aren't eating."),
     "treats": ("Good hamster treats are small bits of carrot, broccoli, cucumber, apple (no seeds), plain cooked egg or "
                "a mealworm, given a few times a week. Avoid citrus, almonds, onion, garlic, raw beans, chocolate and "
                "sugary or salty snacks."),
     "toxic": ("Never give hamsters chocolate, citrus fruit, almonds, onion, garlic, raw beans, raw potato, rhubarb or "
               "apple seeds, and skip sugary, salty or sticky snacks, which can get stuck in their cheek pouches."),
     "grooming": ("Hamsters groom themselves and should never be bathed in water, which can chill them. Give them a "
                  "shallow dish of chinchilla sand (not dust) to roll in, and gently comb long-haired Syrians a few "
                  "times a week; their nails usually wear down on their own."),
     "bathing": ("Don't bathe a hamster in water: they groom themselves, and a wet hamster can get dangerously chilled. "
                 "A shallow dish of chinchilla sand (not dust) lets them clean their fur, and a damp cloth handles any "
                 "sticky spot."),
     "exercise": ("Hamsters run several miles a night, so a solid-surface wheel is essential: 8 to 12 inches across for "
                  "Syrians and at least 6.5 for dwarfs, big enough that their back stays straight. Skip hamster balls; "
                  "scatter-feeding and a safe playpen are better."),
     "toys": ("Hamsters love to dig, chew and hide: give them deep bedding, cardboard tubes and boxes, a multi-chamber "
              "hideout, applewood chews and a sand bath. Scatter their food instead of using a bowl so they can forage."),
     "chewing": ("Hamster teeth grow constantly, so chewing is normal; give them applewood sticks, cardboard and chew "
                 "blocks. Bar chewing usually means the cage is too small or boring, so a bigger enclosure with deep "
                 "bedding often stops it."),
     "housing": ("A hamster needs at least 450 square inches of floor space, and 775 or more is better for Syrians; a "
                 "big bin cage or 40-gallon tank works well. Add 6 or more inches of paper bedding for burrowing, a "
                 "solid wheel, a hideout, a sand bath and chews."),
     "cleaning": ("Spot-clean the pee corner and remove fresh food a few times a week, and do a deeper clean every 2 to 4 "
                  "weeks. Keep some of the old, clean bedding when you do, since a full wipe-out of their scent stresses "
                  "hamsters."),
     "training": ("Tame a hamster slowly: let her settle in for a few days, then offer treats from your palm in the cage "
                  "and let her climb on before you lift her, scooping with both hands. Handle her in the evening when "
                  "she's awake, since sleepy, startled hamsters bite."),
     "companionship": ("Syrian hamsters must live alone: once grown they fight, often badly. Dwarf hamsters sometimes "
                       "live in same-sex pairs raised together, but fights are common, so one hamster per cage is the "
                       "safest choice."),
     "illness": ("Signs a hamster is sick include a wet, dirty tail (wet tail, an emergency), lethargy, not eating, weight "
                 "loss, a hunched posture, discharge from the eyes or nose, lumps or overgrown teeth. Small animals "
                 "decline fast, so see an exotics vet promptly."),
     "not_eating": ("A hamster that stops eating for a day needs an exotics vet, since small animals decline quickly; "
                    "check for overgrown teeth, a wet tail or swollen cheek pouches. Hamsters hoard, so check the stash "
                    "before assuming she isn't eating."),
     "health": ("Common hamster health problems are wet tail (a serious diarrhea), overgrown teeth, abscesses and "
                "impacted cheek pouches, tumors in older hamsters, and respiratory infections from drafts or dusty "
                "bedding. A roomy cage, a steady diet and a quiet spot prevent many of them."),
     "vet": ("Hamsters don't need vaccines, but a check-up with an exotics vet soon after you get one is a good idea, and "
             "a vet visit right away for wet tail, lumps or not eating. Weigh her weekly with a kitchen scale to catch "
             "problems early."),
     "lifespan": ("Hamsters usually live 2 to 3 years: Syrians about 2 to 3, Roborovski dwarfs up to 3 or a bit more. A "
                  "big cage, a good diet and a quiet spot help them reach the top of that range."),
     "cost": ("A hamster is one of the cheaper pets at about $300 to $500 a year for food, bedding and chews, but a "
              "proper setup (a large cage or tank, a solid wheel and hides) costs $150 to $300 up front. Set aside money "
              "for an exotics vet visit too."),
     "kids": ("Hamsters suit older kids, about 8 and up, better than little ones: they're awake mostly at night, fragile, "
              "and nip if they're woken or squeezed. With adult help on cleaning, they're a good first pet for a "
              "careful child."),
     "good_pet": ("Hamsters make good pets if you're happy with a mostly nocturnal animal that's fun to watch and can be "
                  "tamed with patience: they're cheap to feed and fine on their own, but need a big cage, deep bedding "
                  "and a solid wheel. They live 2 to 3 years."),
     "temperature": ("Keep a hamster's room between about 65 and 75°F (18 to 24°C), away from drafts, radiators and direct "
                     "sun. Below about 60°F (15°C) a hamster can go into torpor, looking lifeless; warm her slowly in "
                     "your hands and call a vet."),
     "sleep": ("Hamsters are nocturnal or crepuscular, sleeping most of the day and waking in the evening, and Syrians "
               "are busiest at night. Don't wake her to play, and keep the cage out of your bedroom if the wheel keeps "
               "you up."),
     "noise": ("A noisy hamster at night is normal: they run, dig and chew while you sleep. A silent spinner wheel, a "
               "cage moved out of the bedroom and plenty of deep bedding cut the noise, and bar chewing often means the "
               "cage is too small."),
     "left_alone": ("A healthy adult hamster can be left for up to two or three days with plenty of food and two water "
                    "sources, but for longer trips have someone check on her daily. Never take her travelling just to "
                    "avoid leaving her, since moves stress hamsters."),
     "breeds": ("The main pet hamsters are Syrians (the largest, easiest to handle, must live alone), Roborovski dwarfs "
                "(tiny and fast, better for watching), Campbell's and Winter White dwarfs (small and quick) and Chinese "
                "hamsters. A Syrian is usually the best pick for a first hamster."),
     "supplies": ("For a hamster you need an enclosure of at least 450 square inches, paper bedding, a solid wheel (8 to "
                  "12 inches for a Syrian), a hideout, a sand bath, a water bottle, chews and a quality hamster mix.")},

    {"id": "gerbil",
     "names": ["gerbil", "gerbils"],
     "overview": ("Gerbils are social, so keep a same-sex pair or small group raised together, in a glass tank of at "
                  "least 20 gallons with 6 or more inches of bedding to dig tunnels in. They're active by day, rarely "
                  "bite, barely smell and live about 3 to 4 years."),
     "food": ("Feed a gerbil pellet or mix, about a tablespoon per gerbil a day, plus small pieces of veggies like carrot "
              "or broccoli and the odd sunflower seed or mealworm as a treat. Gerbils are desert animals and drink "
              "little, but always provide fresh water."),
     "housing": ("Gerbils do best in a glass tank of at least 20 gallons for a pair, with 6 to 8 inches of paper bedding "
                 "mixed with hay so they can dig tunnels, plus a solid wheel of 8 inches or more, a sand bath and "
                 "chews. Wire cages let them fling bedding everywhere."),
     "companionship": ("Gerbils are social and shouldn't live alone: keep a same-sex pair or small group, ideally siblings "
                       "or youngsters introduced early. Adults are territorial, so introductions need a split-tank method "
                       "over several days."),
     "lifespan": ("Gerbils usually live 3 to 4 years, sometimes 5. A deep-bedding tank, a companion and a steady diet help "
                  "them live long."),
     "training": ("Gerbils are curious and rarely bite: let them sniff and climb onto your hand with a treat, then scoop "
                  "them gently with both hands. Never pick one up by the tail, which can strip the skin."),
     "kids": ("Gerbils are a good pet for kids: they're awake during the day, curious, rarely bite and hardly smell. They "
              "move fast, so kids should hold them low over a table or the floor."),
     "cleaning": ("Gerbils make little urine and barely smell, so spot-clean weekly and do a full clean every 4 to 6 weeks, "
                  "keeping some old bedding to preserve their tunnels' scent."),
     "illness": ("Signs a gerbil is sick include hunching, a scruffy coat, not eating, weight loss, wet or crusty eyes and "
                 "nose, diarrhea or a head tilt. Seizures can be normal in some gerbils when startled, but call an "
                 "exotics vet for anything new."),
     "good_pet": ("Gerbils are great low-maintenance pets: social, active during the day, cheap to feed and nearly "
                  "odorless. They need a companion and a deep-bedding tank, and they live about 3 to 4 years."),
     "grooming": ("Gerbils groom themselves; give them a dish of chinchilla sand a few times a week for a sand bath, and "
                  "never bathe them in water."),
     "toys": ("Gerbils love to dig and shred: give deep bedding, cardboard tubes and boxes, egg cartons, applewood chews "
              "and a sand bath, plus a solid wheel.")},

    {"id": "rat", "cue": True,
     "anti": ["trap", "traps", "trapped", "poison", "infestation", "infested", "exterminator", "attic", "walls",
              "basement", "garage", "sewer", "pest", "pests"],
     "names": ["rat", "rats", "fancy rat", "fancy rats", "pet rat", "pet rats", "dumbo rat", "dumbo rats"],
     "not": ["rat race", "smell a rat", "pack rat", "gym rat", "mall rat", "lab rat", "lab rats", "rat poison",
             "rat trap", "rat traps", "get rid of rats", "rat problem", "rat infestation", "rats in the", "rats in my",
             "rats in our"],
     "overview": ("Pet rats are smart and affectionate and need at least one rat friend of the same sex, a tall wire cage "
                  "with levels and hammocks, rat lab blocks plus fresh veggies, and an hour of play outside the cage "
                  "every day. They live about 2 to 3 years."),
     "food": ("Feed rat lab blocks such as Oxbow or Mazuri as the staple, plus small daily portions of fresh veggies like "
              "broccoli, peas or kale and a little fruit. Avoid chocolate, raw dry beans, green potato, onion, sugary "
              "junk food, and citrus for males."),
     "housing": ("Rats need a tall wire cage with about 2 cubic feet per rat (a Critter Nation is a popular choice), bar "
                 "spacing of half an inch or less, solid shelves, hammocks, hides and paper or aspen bedding. Avoid pine "
                 "and cedar shavings, which irritate their lungs."),
     "companionship": ("Rats should never live alone: keep a same-sex pair or group, since a lone rat gets lonely and "
                       "bored. Introduce new rats gradually on neutral ground."),
     "lifespan": ("Pet rats usually live 2 to 3 years. Clean bedding without pine or cedar, a good diet and a companion "
                  "help, though respiratory infections and tumors are common in older rats."),
     "illness": ("Signs a rat is unwell include sneezing, noisy breathing, red porphyrin stains around the eyes or nose, "
                 "a hunched posture, a puffed-up coat, lumps or eating less. Respiratory infections are common, so see an "
                 "exotics vet early."),
     "health": ("Common rat health problems are respiratory infections (sneezing, noisy breathing, red stains around the "
                "eyes), mammary tumors in females, bumblefoot and mites. Dust-free bedding and a clean cage help, and "
                "spaying females cuts tumor risk."),
     "training": ("Rats are very trainable: they learn their names, come when called and can learn tricks like spinning "
                  "or fetching with a clicker and tiny treats. Let them climb onto your hand rather than grabbing them, "
                  "and never lift one by the tail."),
     "exercise": ("Rats need at least an hour a day out of the cage in a rat-proofed room or playpen, plus a roomy "
                  "multi-level cage with climbing ropes and hammocks."),
     "toys": ("Rats love hammocks, ropes, tunnels, cardboard boxes, shreddable paper and puzzle toys with treats hidden "
              "inside, and dig boxes of paper or rice. Rotate toys weekly, since they get bored fast."),
     "kids": ("Rats are great pets for kids about 7 and up: gentle, smart, rarely bite and love attention. The hard part "
              "is their 2 to 3 year lifespan, so prepare kids for that."),
     "cleaning": ("Spot-clean daily, change the bedding and wash hammocks weekly, and use paper or aspen bedding rather "
                  "than pine or cedar. Males smell more than females, and a clean cage is the real fix."),
     "good_pet": ("Rats are one of the smartest, most affectionate small pets: they bond, learn tricks and rarely bite. "
                  "They need a same-sex companion, a big cage and daily playtime, and they live only 2 to 3 years."),
     "cost": ("A pair of rats costs about $500 to $900 a year for lab blocks, veggies, bedding and toys, plus a good cage "
              "for $150 to $300. Respiratory infections are common, so budget for exotics vet visits.")},

    {"id": "mouse", "cue": "strong",
     "anti": ["computer", "laptop", "keyboard", "click", "clicking", "wireless", "bluetooth", "usb", "cursor", "scroll",
              "trap", "traps", "poison", "infestation", "pest", "pests", "attic", "walls", "mickey", "gaming"],
     "names": ["pet mouse", "pet mice", "fancy mouse", "fancy mice", "mouse", "mice"],
     "not": ["computer mouse", "wireless mouse", "gaming mouse", "mouse pad", "mouse click", "mouse button",
             "mickey mouse", "mouse trap", "mouse traps", "mousetrap", "cat and mouse", "mice in", "get rid of mice"],
     "overview": ("Pet mice do best in a tank or fine-mesh cage (bar spacing a quarter inch or less) with deep paper "
                  "bedding, a solid wheel and hides, lab blocks plus a little veg, and females in small groups, since "
                  "males usually fight. They live about 1.5 to 2.5 years."),
     "lifespan": ("Pet mice usually live about 1.5 to 2.5 years. A clean, roomy enclosure and the company of other "
                  "females help them thrive."),
     "companionship": ("Female mice are social and happiest in groups of two or more, while males usually fight and are "
                       "often kept alone. Introduce new mice slowly in a clean, neutral tank."),
     "housing": ("Mice need a tank of at least 20 gallons or a cage with bars no wider than a quarter inch, since they "
                 "squeeze through tiny gaps, with deep paper bedding, a solid wheel of 6.5 inches or more, hides and "
                 "climbing toys."),
     "food": ("Feed mouse lab blocks or pellets as the staple, plus small bits of veggies like broccoli or carrot and the "
              "odd seed or mealworm as a treat. Always provide fresh water.")},

    {"id": "ferret",
     "names": ["ferret", "ferrets"],
     "not": ["ferret out", "ferreted out", "ferreting out"],
     "overview": ("Ferrets are playful and need a big multi-level cage, at least 4 hours a day out of it in a "
                  "ferret-proofed room, a high-protein meat-based diet and yearly distemper and rabies shots. They sleep "
                  "14 to 18 hours a day and live about 6 to 10 years; check they're legal where you live."),
     "food": ("Ferrets are strict carnivores: feed a high-protein, high-fat ferret food (or a quality kitten food) with "
              "meat first, and small bits of cooked meat or egg as treats. Skip fruit, veggies, grains, dairy and "
              "sugar, which can lead to insulinoma."),
     "housing": ("A ferret needs a large multi-level cage with solid ramps, hammocks, a sleep sack and a litter box, plus "
                 "at least 4 hours a day outside it in a ferret-proofed room. Block small gaps and remove rubber items, "
                 "which they love to chew and swallow."),
     "sleep": ("Ferrets sleep 14 to 18 hours a day, often so deeply they seem hard to wake, and they're most active "
               "around dawn and dusk. Plenty of sleep is normal as long as they're lively when awake."),
     "cleaning": ("Ferrets have a natural musky smell, and frequent baths make it worse by drying the skin, so bathe "
                  "them once a month at most. Washing their bedding weekly and keeping the litter box clean does more to "
                  "control odor."),
     "bathing": ("Bathe a ferret no more than once a month, with a ferret or kitten shampoo, since frequent baths dry the "
                 "skin and make the musky smell stronger. Weekly bedding washes control odor better."),
     "vet": ("Ferrets need yearly vaccines for canine distemper and rabies and a check-up every year, then twice a year "
             "after about age 3. Adrenal disease and insulinoma are common, so ask about screening for older ferrets."),
     "health": ("Common ferret health problems are adrenal disease (hair loss), insulinoma (low blood sugar), lymphoma "
                "and swallowed objects like rubber or foam that block the gut. A meat-based diet, ferret-proofing and "
                "twice-yearly checks for seniors help."),
     "companionship": ("Ferrets are social and often happiest in pairs or small groups, which keep each other busy. A "
                       "single ferret is fine if it gets several hours of play with you every day."),
     "lifespan": ("Ferrets usually live 6 to 10 years, often around 7 or 8. A meat-based diet, ferret-proofing and "
                  "regular vet checks help."),
     "training": ("Ferrets can be litter trained (put boxes in the corners they back into) and taught not to nip: when "
                  "teeth hit skin, say 'no' and pause the game, then reward gentle play. They also learn their names and "
                  "simple tricks."),
     "kids": ("Ferrets aren't ideal for young kids: they play rough, can nip, and are easily hurt if squeezed or "
              "dropped. They suit older kids and teens with an adult sharing the care."),
     "good_pet": ("Ferrets make fun, playful pets for owners with time: they need hours of daily play, a big cage, "
                  "ferret-proofing and a meat-based diet, and they have a musky smell. They live 6 to 10 years and are "
                  "illegal in some places, including California, Hawaii and New York City."),
     "toys": ("Ferrets love tunnels, ball pits, crinkle bags, hard plastic balls with bells and chasing games. Avoid soft "
              "rubber, foam and latex toys, which they chew up and swallow."),
     "cost": ("Ferrets cost roughly $800 to $1,500 a year for food, litter, vaccines and vet visits, plus $200 to $400 "
              "for a proper cage. Older ferrets often need treatment for adrenal disease or insulinoma, so plan for "
              "vet bills."),
     "grooming": ("Ferrets need their nails trimmed every week or two and their ears cleaned every couple of weeks with "
                  "a pet ear cleaner. Bathe them rarely, since baths increase the musky smell.")},

    {"id": "chinchilla",
     "names": ["chinchilla", "chinchillas"],
     "overview": ("Chinchillas need a tall multi-level cage, chinchilla pellets with unlimited timothy hay, dust baths a few "
                  "times a week (never water) and a room kept below 75°F, since they overheat easily. They're most "
                  "active at night, dislike being held, and live 10 to 20 years."),
     "food": ("Feed chinchillas unlimited timothy hay and about 1 to 2 tablespoons of plain chinchilla pellets a day. "
              "Their gut is sensitive to sugar and fat, so skip raisins, nuts, fruit and seed mixes; a rose hip or a bit "
              "of plain shredded wheat is a safe treat."),
     "grooming": ("Chinchillas clean their dense fur with a dust bath of chinchilla dust two or three times a week, for "
                  "about 10 to 15 minutes. Never bathe one in water, since their fur holds moisture and can grow "
                  "fungus."),
     "bathing": ("Never give a chinchilla a water bath: their fur is so dense it stays damp and can grow fungus. Offer a "
                 "dust bath of chinchilla dust two or three times a week for about 10 to 15 minutes instead."),
     "temperature": ("Chinchillas overheat easily: keep their room between about 60 and 70°F (15 to 21°C) and never above "
                     "75°F (24°C), with low humidity. In summer, use air conditioning and a granite or marble cooling "
                     "slab."),
     "housing": ("Chinchillas need a tall, multi-level cage, at least 3 feet high, with solid wooden ledges, a hideout, a "
                 "hay rack and no plastic, which they chew. Add a solid wheel of 15 inches or more and keep the cage in "
                 "a cool, quiet room."),
     "lifespan": ("Chinchillas live a long time for a rodent, usually 10 to 15 years and sometimes 20. Cool temperatures, "
                  "a hay-based diet and regular dust baths help."),
     "training": ("Chinchillas usually dislike being held: let them come to you during playtime, offer a treat, and scoop "
                  "them with one hand under the chest and the other under the back legs. Never grab their fur, which can "
                  "come out in clumps."),
     "kids": ("Chinchillas aren't ideal for young kids: they're active at night, dislike being held and are fragile. They "
              "suit calm older kids and adults happy to watch them play."),
     "good_pet": ("Chinchillas make great pets for patient owners: clean, almost odorless and fun to watch, but they "
                  "need a cool room, dust baths, a tall cage and nightly playtime, and they can live 10 to 20 years."),
     "teeth": ("Chinchilla teeth grow throughout life, so unlimited hay and wooden chews are essential to wear them down. "
               "Drooling, a wet chin, dropped food or weight loss can mean dental problems, so see an exotics vet."),
     "companionship": ("Chinchillas can live alone if you spend time with them, but many are happier in a same-sex pair "
                       "introduced slowly. Watch the first weeks for fur pulling or chasing.")},

    {"id": "hedgehog",
     "names": ["hedgehog", "hedgehogs", "hedgie", "hedgies", "pygmy hedgehog", "african pygmy hedgehog"],
     "not": ["sonic the hedgehog", "sonic"],
     "overview": ("Pet hedgehogs need a warm room of 72 to 80°F, a large solid-floored cage with a solid wheel and a hide, "
                  "and a diet of hedgehog or low-fat cat food plus insects. They live alone, are active at night, and "
                  "live about 4 to 6 years; they're illegal in some places, so check local laws."),
     "food": ("Feed a quality hedgehog food or low-fat, high-protein dry cat food, about 1 to 2 tablespoons a night, plus "
              "a few mealworms or crickets several times a week. Skip milk, grapes, raisins, avocado and nuts."),
     "milk": ("Don't give hedgehogs milk: they're lactose intolerant and it gives them diarrhea. Fresh water is all they "
              "need."),
     "temperature": ("Keep a hedgehog between about 72 and 80°F (22 to 27°C), using a ceramic heat emitter on a thermostat "
                     "if needed. Below that, they may try to hibernate, which is dangerous for pet hedgehogs: warm a cold, "
                     "sluggish one slowly against your body and call a vet."),
     "housing": ("A hedgehog needs a cage with at least 4 square feet of solid floor, a solid wheel of 10.5 to 12 inches, "
                 "a hide, fleece or paper bedding and a shallow litter tray under the wheel. Keep it in a warm, quiet room."),
     "lifespan": ("Pet hedgehogs usually live 4 to 6 years, and some reach 7 or 8. Keeping them warm, slim and active on "
                  "their wheel helps."),
     "training": ("Handle a hedgehog daily so she gets used to you: scoop her from underneath with both hands, let her "
                  "unroll in your lap, and offer a mealworm. Huffing and raised quills are normal at first and fade as "
                  "she learns your smell."),
     "companionship": ("Hedgehogs are solitary and should live alone: two adults in one cage usually fight."),
     "good_pet": ("Hedgehogs can be rewarding pets for patient adults: they're quiet and odorless, but nocturnal, shy, "
                  "prickly at first and need a warm room. They're illegal in some places, including California, Hawaii "
                  "and New York City, so check local laws."),
     "kids": ("Hedgehogs aren't a great pet for young kids: they're awake at night, prickly when scared and need "
              "patient, gentle handling. Older kids who are happy to go slowly can do well with one.")},
]
