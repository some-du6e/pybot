"""Helping wildlife and what is being done to protect it (task #906).

Two kinds of ask, often as the second message after "Why are coral reefs dying?" or "Why are
pandas endangered?": what an ordinary person can do to help, and what is being done to protect
the animal, with where things stand. Each entry holds both halves and leads with the one the ask
wants ("How can I help them?" / "What is being done to protect them?"), for coral reefs, bees,
monarchs, wild birds, sea turtles, pandas, tigers, elephants, rhinos, whales, polar bears, bald
eagles, mountain gorillas and koalas; endangered species in general get the efforts answer
(school.animals.endangered_help keeps the family tips).

Each entry pairs a subject with the ask, so the contextual re-match of a follow-up
(memory/followup.py: earlier message + "What can I do to help?") finds it, and asks about how the
animal itself helps or protects ("How do bees help flowers?", "How do elephants protect their
calves?") stay out. "Why should we save them?" is the importance entries' (not_qtypes "why")."""

# What a person can do: "What can I do to help?", "How can we help them?", "Is there a way to
# help?". No bare "help": "How do bees help flowers?" is about the animal.
_DO = ["can i help", "can we help", "can people help", "can kids help", "can children help",
       "can students help", "can families help", "can my family help", "could i help", "could we help",
       "do i help", "do we help", "to help", "help save", "help protect", "help out", "help bring",
       "can i do", "can we do", "can kids do", "can people do", "can families do", "can my family do",
       "could i do", "could we do", "anything i can do", "anything we can do", "something i can do",
       "do my part", "do our part", "make a difference", "i want to help", "want to help", "like to help",
       "can i save", "can we save", "can people save", "to save", "save them", "saving them",
       "protect them", "to protect", "can we protect", "can i protect", "protecting them", "support them",
       "get involved"]
# What is being done: efforts, laws, recovery and where things stand.
_DONE = ["being done", "been done", "is done", "people doing", "humans doing", "scientists doing",
         "governments doing", "government doing", "countries doing", "zoos doing", "anyone doing",
         "anything being", "conservation", "conservationists", "effort", "efforts", "programs",
         "program", "projects", "protected", "protecting", "protection", "law", "laws", "ban", "bans",
         "banned", "illegal", "recover", "recovered", "recovering", "recovery", "comeback", "make a comeback",
         "made a comeback", "making a comeback", "come back from", "came back from", "coming back from",
         "how did they come back", "how did they recover", "bounce back", "bounced back", "saved", "be saved",
         "reintroduc*", "brought back", "bring them back", "bringing them back",
         "still endangered", "no longer endangered", "not endangered", "off the list", "delisted",
         "how many are left", "how many left", "are left", "left in the wild", "still left", "stop poach*",
         "anti poaching", "poaching"]
# The animal helping or protecting itself, or its body at work, is another question.
_SELF = ["protect their", "protect themselves", "protect itself", "protect its", "protects their", "protects its",
         "protecting their", "protecting its", "defend*", "use their", "uses their", "use its", "uses its", "trunk*",
         "adapt*", "camouflage", "blend in", "stay warm", "keep warm", "breathe", "find food", "find mates",
         "help flowers", "help plants", "help the ecosystem", "help the environment", "help the planet",
         # things shaped like the animal, and schoolwork about it
         "costume*", "halloween", "tattoo*", "plush*", "stuffed", "toy", "toys", "onesie*", "draw", "drawing",
         "cartoon*", "crochet*", "knit*", "cake", "essay*", "poster*", "presentation*", "book report",
         "birthday", "party", "parties", "theme", "themed", "gift", "gifts", "a present", "presents", "nursery",
         "bedroom", "decorat*", "mural", "craft", "crafts", "obsessed", "learn more", "learn about", "fun facts",
         "school project", "science project", "homework",
         # one animal in trouble, or a pet after wildlife, is a rescue or pet question
         "my dog", "my cat", "our dog", "our cat", "my puppy", "my kitten", "chase*", "chasing", "caught a",
         "caught an", "found a", "found an", "injured", "wounded", "on the road", "in the road",
         # keeping one, and the body protecting itself
         "pet", "pets", "own a", "owning a", "as a pet", "fur", "feathers", "blubber", "from the cold", "from cold",
         "predator*", "conserve energy", "save energy"]
# Kinds of ask these answers skip: "Why should we save the bees?" wants why they matter.
_NOT_WHY = ["why"]
# An ask clause with one of these wants what the person can do, so that half leads.
_PERSONAL = (" can i ", " can we ", " could i ", " could we ", " should i ", " should we ", " do i ", " do we ",
             " i do ", " we do ", " my part ", " our part ", " i help ", " we help ", " kids ", " children ",
             " my family ", " make a difference ", " want to help ", " like to help ", " get involved ",
             " how to help ", " ways to help ", " way to help ", " anything i ", " something i ",
             " people help ", " students ")


def _personal(turn):
    ask = " %s " % (turn.focus or turn.text or "").replace("?", " ").replace(".", " ").lower()
    return any(p in ask for p in _PERSONAL)


def _both(you, done):
    """An answer that leads with what you can do on a personal ask, else with what is being done."""
    def answer(turn, ctx):
        return you + " " + done if _personal(turn) else done + " " + you
    return answer


def _named(names):
    """Asks that name the animal: "save the pandas", "protecting coral reefs", "help bees"."""
    return ["%s %s%s" % (verb, the, n) for n in names for verb in ("save", "saving", "protect", "protecting",
                                                                  "help", "helping")
            for the in ("", "the ")]


# Words that point back at the animal from an ask that names its own subject: "Are there laws
# protecting them?". An ask about something else ("Are there laws about drones in the park?" after a
# safari turn that named elephants) needs the animal itself, so a context-only mention never fires.
# An ask about one side of the animal's survival ("What is being done to stop poaching?") counts too.
_BACK = ["them", "they", "their", "species", "this species", "these animals", "this animal", "poach*", "hunting",
         "hunted", "whaling", "ivory", "horn", "horns", "fins", "finning", "extinct*", "extinction", "endangered",
         "threatened", "conservation", "habitat", "habitats", "population", "populations", "numbers",
         "how many are left", "how many left", "left in the wild", "still left"]


# Names are mostly plural where people often meet one animal in trouble ("I found a bee / frog /
# turtle. How can I help it?" reads "help the turtle" once coref resolves "it", out of the reach of
# "found a"): asks about saving a species say "bees", "frogs", "sea turtles".


def _entry(id_, names, extra, not_, you, done, weight=0.1):
    return {"id": id_, "any": names, "also": [_DO + _DONE + _named(names) + extra], "not": _SELF + not_,
            "focus": [names + _BACK], "answers": [_both(you, done)], "ask": "", "not_qtypes": _NOT_WHY,
            "weight": weight}


_HELP = [
    _entry("school.help.coral_reefs", ["coral", "corals", "coral reef*", "reef", "reefs", "great barrier reef"], [],
           ["aquarium", "fish tank", "tank", "reef tank", "color", "colour", "paint*", "dress", "lipstick", "nail*",
            "makeup", "decor*", "wedding", "outfit", "coral springs", "coral gables"],
           "To help coral reefs, cut your carbon footprint, since warming seas cause the bleaching that kills them, "
           "and at the beach wear reef-safe sunscreen without oxybenzone and never touch, stand on or buy coral.",
           "Scientists grow coral in underwater nurseries and replant damaged reefs, breed corals that cope with "
           "heat, and marine parks limit fishing and anchoring."),
    _entry("school.help.bees",
           ["bees", "honeybee*", "honey bees", "bumblebee*", "bumble bees", "pollinator*", "wild bees",
            "native bees", "bee population*", "bee colonies"], [],
           ["sting", "stings", "stung", "allergic", "get rid", "nest in my", "hive in my", "in my wall", "in my attic",
            "swarm", "spelling bee", "queen bee", "bee movie", "busy bee", "save honey", "store honey",
            "make honey", "honey for winter"],
           "To help bees, plant flowers they love, like lavender, clover, sunflowers and asters, so something blooms "
           "from spring to fall, skip pesticides, and leave some bare soil and unmown grass, since most wild bees "
           "nest in the ground.",
           "The EU banned the three main neonicotinoid pesticides outdoors in 2018, and farmers and towns plant "
           "wildflower strips and mow less."),
    _entry("school.help.monarchs", ["monarch", "monarchs", "monarch butterfl*", "butterfly", "butterflies"],
           [],
           ["king", "queen", "throne", "royal*", "kingdom", "reign*", "crown", "butterfly stroke", "swim*",
            "butterfly knife", "butterfly effect", "social butterfly", "butterflies in my stomach", "butterfly pea",
            "butterfly clip*", "butterfly kiss*", "money", "budget*", "app"],
           "Plant milkweed, the only plant monarch caterpillars eat, plus late-summer flowers like asters, goldenrod "
           "and zinnias to fuel their migration, and skip pesticides.",
           "Losing milkweed is the main reason monarchs have dropped about 80 percent since the 1990s, so people "
           "are replanting it along roads and farms, and Mexico protects the forests where they spend the winter."),
    _entry("school.help.birds", ["birds", "songbirds", "migratory birds", "wild birds", "backyard birds",
                                 "bird population*", "bird species"],
           [],
           ["pet bird", "my bird", "parrot*", "budgie*", "cockatiel*", "canary", "cage", "chicken*", "hen", "hens",
            "duck*", "baby bird", "injured", "hurt", "fell out", "early bird", "angry birds", "turkey",
            "bird flu", "flappy", "stunned", "hit my window", "hit the window", "hit our window", "fledgling*",
            "found a", "nest fell", "away", "get rid", "scare*", "deter*", "repel*", "pigeon*", "pest", "pests",
            "poop*", "dropping*", "attract*", "feeder*", "bird watch*", "birdwatch*", "birding", "birder*",
            "see more", "spot", "spotting", "identify*", "binocular*", "photograph*", "noise", "noisy", "chirp*"],
           "To help birds, keep your cat indoors, since pet cats kill billions of birds a year in the US alone, put "
           "decals or dot patterns on big windows, and plant native shrubs for berries, insects and shelter.",
           "Cities like New York now require bird-safe glass on new buildings, and Lights Out programs dim "
           "skyscrapers during migration."),
    _entry("school.help.sea_turtles",
           ["sea turtle", "sea turtles", "turtles", "loggerhead*", "leatherback*", "hawksbill*"],
           [],
           ["pet", "pets", "tank", "aquarium", "ninja", "toy*", "feed*", "my turtle*", "tortoise*", "shell rot",
            "snapping turtle*", "box turtle*", "red eared", "python", "module", "library", "code", "coding",
            "programming", "graphics", "script", "my program", "turtle dove*", "mutant", "tmnt", "slider*"],
           "To help sea turtles, use fewer plastic bags, balloons and straws, which they mistake for jellyfish, and "
           "on nesting beaches fill in holes, flatten sandcastles and keep lights off the sand, since hatchlings "
           "crawl toward light.",
           "Shrimp nets now have turtle escape hatches and volunteers guard nests, which has helped green turtles "
           "recover in places like Florida."),
]

_EFFORTS = [
    _entry("school.conservation.pandas", ["panda", "pandas", "giant panda*"], [],
           ["red panda*", "panda express", "kung fu", "python", "dataframe*", "library", "code", "coding", "csv"],
           "From home, support groups that protect their forests, like WWF, which lets you symbolically adopt a "
           "panda.",
           "Pandas are recovering, and in 2016 they were moved from endangered to vulnerable: China banned logging "
           "in their forests, set up 67 reserves and in 2021 joined many into Giant Panda National Park, and "
           "breeding centers raised hundreds of cubs, so the wild count rose to about 1,860."),
    _entry("school.conservation.tigers", ["tiger", "tigers"], [],
           ["tiger woods", "tiger balm", "tiger king", "tiger mom", "tiger parent*", "tiger shark*", "tiger lily",
            "tiger prawn*", "shrimp", "detroit", "lsu", "auburn", "clemson", "eye of the tiger", "golf"],
           "You can help by never buying tiger products, choosing certified sustainable palm oil, since plantations "
           "clear tiger forests, and supporting groups like WWF or Panthera.",
           "Wild tigers are recovering, to roughly 3,700 to 5,500: India's Project Tiger, begun in 1973, runs more "
           "than 50 reserves, the 13 tiger countries pledged in 2010 to double their tigers, and anti-poaching "
           "patrols and forest corridors keep them safer."),
    _entry("school.conservation.elephants", ["elephant", "elephants"], ["ivory"],
           ["elephant in the room", "white elephant", "elephant ear*", "elephant toothpaste", "elephant seal*",
            "elephant shrew*", "plant", "pothos"],
           "You can help by never buying ivory and supporting groups like Save the Elephants or the Sheldrick "
           "Trust, which lets you foster an orphaned elephant.",
           "The worldwide ivory trade ban of 1989 was the big step, and China closed its ivory market in 2017. "
           "Rangers with GPS collars, drones and sniffer dogs fight poaching, and Kenyan farmers use beehive fences, "
           "since elephants avoid bees."),
    _entry("school.conservation.rhinos", ["rhino", "rhinos", "rhinoceros", "rhinoceroses"], ["horn", "horns"],
           ["beetle*", "rhinoplasty", "rhinovirus", "rhino 3d", "software"],
           "You can help by supporting groups like Save the Rhino, which pay for rangers and tracker dogs.",
           "Armed rangers guard rhinos day and night, some parks saw off their horns so poachers have nothing to "
           "take, and horn trading has been banned since 1977. Southern white rhinos grew from under 100 around "
           "1900 to about 17,000, though only two northern white rhinos are left."),
    _entry("school.conservation.whales",
           ["whale", "whales", "humpback*", "blue whale*", "right whale*", "orca", "orcas", "killer whale*"],
           ["hunted", "hunting", "whaling"],
           ["whale shark*", "crypto", "bitcoin", "casino", "gambl*", "whale watching tour*", "whale watching trip*",
            "the whale movie", "sing*", "song*"],
           "You can help by using less plastic, choosing seafood with the blue MSC label, and watching whales only "
           "with tours that keep their distance.",
           "A worldwide ban on commercial whaling took effect in 1986, and humpbacks have recovered to around "
           "80,000. Now ships slow down near whales and fishers test ropeless traps to protect North Atlantic "
           "right whales, with fewer than 400 left."),
    _entry("school.conservation.polar_bears", ["polar bear", "polar bears"], ["hunted", "hunting"],
           ["zoo", "movie", "toy", "stuffed", "plush", "costume", "polar bear plunge", "polar plunge", "cartoon"],
           "The biggest help is cutting carbon emissions, since melting sea ice is their main threat, and you can "
           "support Polar Bears International.",
           "In 1973 the five polar bear countries signed a treaty limiting hunting, which let numbers recover to "
           "about 26,000, and the US listed them as threatened in 2008. Arctic towns like Churchill run bear "
           "patrols to keep bears and people apart."),
    _entry("school.conservation.bald_eagles", ["bald eagle", "bald eagles"], [],
           ["philadelphia", "football", "nfl", "band", "hotel california", "eagle scout*", "golf"],
           "Today you can help by using lead-free ammunition and fishing tackle, since eagles still die from lead "
           "poisoning, and by keeping well away from nests.",
           "Bald eagles recovered so well that they came off the endangered list in 2007, and there are now over "
           "300,000. The turnaround came after the US banned DDT in 1972, the pesticide that had thinned their "
           "eggshells until only about 417 nesting pairs were left in 1963, and protected eagles and their nests "
           "by law."),
    _entry("school.conservation.gorillas", ["gorilla", "gorillas", "mountain gorilla*"], [],
           ["gorilla glue", "gorilla tape", "gorilla glass", "gorillaz", "800 pound", "gorilla suit", "costume"],
           "You can help by recycling old phones, since mining for their metals clears gorilla forest in Congo, and "
           "supporting the Dian Fossey Gorilla Fund.",
           "Mountain gorillas are still endangered, but they're a success story: from about 250 in the Virunga "
           "mountains in 1981 they now number over 1,000, thanks to ranger patrols, vets who treat snared "
           "gorillas, and trekking permits that pay for protection and give villages a share."),
    _entry("school.conservation.orangutans", ["orangutan", "orangutans", "orang utan*"], [], [],
           "You can help by buying products made with certified sustainable palm oil (the RSPO label) and "
           "supporting groups like the Borneo Orangutan Survival Foundation, which lets you adopt an orphan.",
           "Rescue centers in Borneo and Sumatra raise orphaned orangutans and release them into protected "
           "forest, parks like Gunung Leuser guard their habitat, and Indonesia has permanently banned new "
           "permits to clear its primary forest."),
    _entry("school.conservation.koalas", ["koala", "koalas"], [],
           ["toy", "plush", "stuffed", "costume", "mattress"],
           "If you live near koalas, drive slowly at night and keep dogs in after dark; anyone can donate to koala "
           "hospitals.",
           "Australia listed koalas as endangered in Queensland, New South Wales and the ACT in 2022 and funds "
           "habitat protection and eucalyptus planting. Wildlife hospitals treat koalas hurt by cars, dogs and "
           "bushfires, and scientists are testing a chlamydia vaccine."),
]

# More species and habitats (task #937), same helpers: the "you can help" half, then the
# "what is being done" half with where things stand.
_MORE = [
    _entry("school.conservation.sharks",
           ["shark", "sharks", "great white*", "hammerhead*", "whale shark*", "tiger shark*"], ["fin", "fins", "finning"],
           ["loan shark*", "card shark*", "pool shark*", "shark tank", "shark week", "baby shark", "san jose", "hockey",
            "nhl", "jumped the shark", "vacuum", "ninja", "attack*", "bite*", "bitten", "swimmer*", "surfer*",
            "shark net*", "aquarium", "tank"],
           "You can help by never eating shark fin soup or buying shark cartilage pills, choosing seafood with the "
           "blue MSC label, and supporting groups like Oceana or the Shark Trust.",
           "Over a third of shark and ray species are now threatened, mostly by overfishing, so many countries ban "
           "cutting off fins at sea, the US banned buying and selling fins in 2022, and that year dozens more "
           "shark species came under CITES trade limits. Palau made the first shark sanctuary in 2009."),
    _entry("school.conservation.wolves",
           ["wolf", "wolves", "gray wolf", "gray wolves", "grey wolf", "grey wolves", "red wolf", "red wolves"], [],
           ["werewolf", "werewolves", "wolf spider*", "wolfdog*", "wolf dog*", "wall street", "teen wolf", "lone wolf",
            "cry wolf", "wolf whistle", "big bad wolf", "timberwolves", "dog", "dogs", "husky", "huskies"],
           "You can help by supporting groups like Defenders of Wildlife, which help ranchers use guard dogs, range "
           "riders and flagged fencing instead of guns, so fewer wolves are shot over livestock.",
           "Gray wolves were trapped and poisoned almost out of the lower 48 states by the 1960s, then protected "
           "under the Endangered Species Act in the 1970s, and in 1995 and 1996, 31 wolves from Canada were "
           "released in Yellowstone. More than 6,000 now live in the lower 48, though whether they still need "
           "federal protection is debated."),
    _entry("school.conservation.lions", ["lion", "lions", "african lion*", "asiatic lion*"], [],
           ["sea lion*", "lion king", "mountain lion*", "lionfish", "lion fish", "lion dance", "detroit", "nfl",
            "football", "lions mane", "mane", "lion tamarin*", "narnia", "wardrobe", "cowardly", "rugby", "costume"],
           "You can help by choosing safari companies that support local conservancies, never paying to pet cubs or "
           "walk with lions, since many end up in canned hunts, and supporting groups like Panthera or Lion "
           "Guardians.",
           "African lions are vulnerable, with about 20,000 to 25,000 left after their numbers fell by roughly 40 "
           "percent in two decades. In Kenya, Lion Guardians hires young Maasai warriors to track lions and warn "
           "herders, predator-proof corrals stop the livestock losses that lead to revenge killings, and in India "
           "the Gir Forest's Asiatic lions grew from a few dozen around 1900 to about 670 in 2020."),
    _entry("school.conservation.cheetahs", ["cheetah", "cheetahs"], [],
           ["cheeto*", "cheetah girls", "print", "pattern", "leopard print", "costume"],
           "You can help by never buying cheetah cubs or skins, since cubs are smuggled as pets, and supporting the "
           "Cheetah Conservation Fund.",
           "Only about 7,000 adult cheetahs are left, and most live outside protected parks, on farmland. Since "
           "1994 the Cheetah Conservation Fund in Namibia has given farmers hundreds of Anatolian shepherd guard "
           "dogs that scare cheetahs away from livestock, so farmers stop shooting them, and in 2022 India brought "
           "cheetahs from Namibia and South Africa to Kuno National Park, 70 years after they died out there."),
    _entry("school.conservation.snow_leopards", ["snow leopard", "snow leopards"], [],
           ["mac", "macos", "os x", "osx", "apple", "print", "costume"],
           "You can help by supporting the Snow Leopard Trust or WWF, never buying big cat fur or bones, and buying "
           "the wool crafts herders make through the Trust's conservation programs.",
           "Snow leopards were moved from endangered to vulnerable in 2017, with roughly 4,000 to 6,500 left across "
           "12 countries. Herders get help building predator-proof corrals and livestock insurance, so they don't "
           "kill cats that take their animals, camera traps track the population, and in 2013 all 12 countries "
           "agreed a plan to protect 20 key landscapes."),
    _entry("school.conservation.chimpanzees",
           ["chimp", "chimps", "chimpanzee", "chimpanzees", "bonobo", "bonobos", "great ape", "great apes"], [],
           ["costume", "movie", "film"],
           "You can help by recycling old phones, since mining for their metals clears ape forest, buying "
           "FSC-certified wood and paper and products with sustainable palm oil, and supporting the Jane Goodall "
           "Institute.",
           "Chimpanzees are endangered, with roughly 170,000 to 300,000 left in Africa. Parks like Gombe in "
           "Tanzania, where Jane Goodall began studying them in 1960, protect their forests, rangers clear snares "
           "and fight the bushmeat trade, and sanctuaries like Tchimpounga in Congo raise orphans whose mothers "
           "were killed."),
    _entry("school.conservation.giraffes", ["giraffe", "giraffes"], [], ["sophie", "costume"],
           "You can help by supporting the Giraffe Conservation Foundation, never buying giraffe skin, bone or hair "
           "products, and choosing safari operators that back local conservation.",
           "Giraffes fell by about 40 percent between 1985 and 2015, which experts called a silent extinction, and "
           "were listed as vulnerable in 2016. Conservationists now move giraffes to safe parks to start new herds, "
           "anti-poaching patrols protect them, and numbers have climbed back to about 117,000."),
    _entry("school.conservation.manatees", ["manatee", "manatees", "sea cow", "sea cows"], [], [],
           "Follow the slow-speed signs in manatee zones, wear polarized sunglasses to spot them, never feed them or "
           "give them water, and use less lawn fertilizer, since runoff feeds the algae that kill their seagrass. "
           "Report hurt ones to wildlife officials.",
           "Florida manatees grew from about 1,300 in 1991 to roughly 8,000 thanks to slow-speed boat zones, "
           "warm-water sanctuaries like Crystal River and rescue centers, and in 2017 they went from endangered "
           "to threatened. When pollution killed their seagrass and more than 1,000 died in 2021, most of them "
           "starved, so wildlife officials even fed them lettuce."),
    _entry("school.conservation.penguins",
           ["penguin", "penguins", "emperor penguin*", "african penguin*", "king penguin*"], [],
           ["linux", "pittsburgh", "nhl", "hockey", "batman", "book", "books", "random house", "publisher*",
            "club penguin", "madagascar", "march of the penguins", "costume"],
           "You can help by cutting your carbon footprint, since warming seas and melting ice shrink their food "
           "supply, choosing sustainable seafood, using less plastic, and supporting groups like SANCCOB, which "
           "rescues oiled penguins.",
           "In 2016 Antarctic nations created a huge marine park in the Ross Sea and they cap krill fishing, the US "
           "listed emperor penguins as threatened in 2022, and South Africa limits fishing near African penguin "
           "colonies, puts out nest boxes and cleans oiled birds, since that species is down to under 10,000 "
           "breeding pairs and is now critically endangered."),
    _entry("school.conservation.frogs",
           ["frogs", "toads", "amphibian", "amphibians", "salamanders", "frog population*", "frog species"], [],
           ["pet frog*", "my frog", "tank", "terrarium", "kermit", "frog legs", "in my throat", "leapfrog", "leap frog",
            "frogger", "dissect*", "kiss*", "prince", "cane toad*", "invasive", "get rid", "away", "noise", "noisy",
            "croak*", "in my pool", "pool"],
           "You can help by building a small wildlife pond with no fish, skipping pesticides and weedkillers, never "
           "moving frogs or tadpoles between ponds or releasing pet ones, and joining a frog count like FrogWatch "
           "USA.",
           "About 41 percent of amphibian species are threatened, more than any other group of vertebrates, and the "
           "chytrid fungus has wiped out around 90 species. Zoos in the Amphibian Ark program keep backup colonies "
           "of species like Panama's golden frog, scientists test fungus-fighting skin bacteria, and people "
           "restore wetlands and ponds."),
    _entry("school.conservation.bats", ["bats", "fruit bats", "brown bats", "bat species", "bat colon*", "bat populat*"],
           ["white nose"],
           ["baseball", "softball", "cricket", "little league", "aluminum", "wood bats", "wooden", "metal",
            "composite", "bbcor", "league", "swing*", "hitting", "batting", "brand*", "batman", "in my house",
            "in my attic", "in the attic", "in my home", "get rid", "away", "rabies", "bite*", "bitten", "vampire*",
            "dracula", "halloween"],
           "You can help by putting up a bat house, planting flowers that open at night to draw moths, skipping "
           "pesticides, leaving dead trees standing where it's safe, and staying out of caves where bats "
           "hibernate, since waking them burns their winter fat.",
           "White-nose syndrome, a fungus first found in New York in 2006, has killed millions of hibernating bats "
           "in North America, so many caves close in winter and cavers must clean their gear, scientists are "
           "testing vaccines and treatments, and some wind farms pause their turbines on low-wind nights, when "
           "most bats are hit."),
    _entry("school.help.rainforests",
           ["rainforest", "rainforests", "rain forest", "rain forests", "amazon rainforest", "the amazon",
            "deforestation", "tropical forest*"], ["cut down", "cutting down", "clearing", "logging"],
           ["prime", "order*", "package*", "delivery", "shipping", "alexa", "kindle", "aws", "seller*", "stock*",
            "job", "cafe", "restaurant", "terrarium", "vivarium", "tank", "decor*", "theme*", "party", "costume",
            "shower*", "bathroom", "trip", "tour", "tours", "visit*", "cruise*"],
           "You can help by eating less beef, since cattle ranching drives most clearing in the Amazon, buying "
           "FSC-certified wood and paper and products with sustainable palm oil, and choosing Rainforest Alliance "
           "coffee and chocolate.",
           "Satellites now spot clearing almost as it happens, and with that, new reserves, fines and the 2006 soy "
           "moratorium, Brazil cut Amazon deforestation by about 80 percent between 2004 and 2012. Indigenous "
           "lands, about a fifth of the Brazilian Amazon, lose far less forest than the land around them."),
    _entry("school.help.glaciers",
           ["glacier", "glaciers", "ice sheet", "ice sheets", "ice caps", "polar ice", "arctic ice", "melting ice"],
           ["about it", "stop it", "stop them", "slow it", "slow it down", "stop the melting", "stop melting",
            "slow the melting"],
           ["national park", "hike", "hiking", "visit*", "trip", "tour", "tours", "glacier bay", "cruise*", "kayak*",
            "water bottle", "mint", "gum", "aws", "amazon", "storage", "backup*", "archive"],
           "The biggest help is cutting the carbon that warms the planet: drive and fly less, switch to an electric "
           "car or heat pump when you can, save energy at home, eat less red meat, and back leaders who support "
           "clean energy.",
           "Under the 2015 Paris Agreement nearly every country pledged to keep warming well below 2 degrees "
           "Celsius, and solar and wind are now the cheapest new power in most places. Switzerland even wraps part "
           "of the Rhone Glacier in white blankets each summer to slow the melt, and villages in Ladakh build ice "
           "stupas, cone-shaped artificial glaciers, to store water."),
    _entry("school.help.wetlands",
           ["wetland", "wetlands", "marsh", "marshes", "swamp", "swamps", "peatland*", "mangrove*", "estuary",
            "estuaries"], ["preserve", "preserving", "restore", "restoring"],
           ["swamped", "swamp cooler*", "drain the swamp", "politic*", "shrek", "busy", "work", "email*", "inbox"],
           "You can help by using less fertilizer and pesticide, since runoff ends up in wetlands, never dumping "
           "anything down storm drains, planting native plants, and joining a local cleanup or restoration day.",
           "About 35 percent of the world's wetlands were lost between 1970 and 2015, so under the 1971 Ramsar "
           "treaty countries protect more than 2,400 key wetlands, and in the US builders who fill in a wetland "
           "usually must restore or create one elsewhere. Groups also restore marshes and replant mangroves, which shield "
           "coasts from storms."),
]

# Why one species is in trouble, led by where it stands, so "Are tigers endangered?" is answered
# too. "What is being done" and "How can I help" asks go to the entries above (higher weight).
_DECLINE = ["endangered", "extinct", "extinction", "going extinct", "threatened", "vulnerable", "in danger",
            "dying out", "die out", "declin*", "disappear*", "at risk", "so rare", "so few", "few left",
            "almost disappeared", "in trouble", "what threatens", "threats", "biggest threat*", "what is killing",
            "why are there so few", "numbers dropping", "shrinking"]


def _why(id_, names, not_, text, extra=()):
    return {"id": id_, "any": names, "also": [_DECLINE + list(extra)], "not": _SELF + not_, "answers": [text],
            "ask": "", "weight": 0.05}


_WHY = [
    _why("school.conservation.pandas_why", ["panda", "pandas", "giant panda*"],
         ["red panda*", "panda express", "kung fu", "python", "dataframe*", "library", "code", "coding", "csv"],
         "Giant pandas became endangered mostly through habitat loss: farms, roads and logging broke China's "
         "mountain bamboo forests into small patches, cutting pandas off from food and from each other. They "
         "also breed slowly, with one cub every two years or so. Their numbers are rising now, and since 2016 "
         "they've been listed as vulnerable instead of endangered."),
    _why("school.conservation.tigers_why", ["tiger", "tigers"],
         ["tiger woods", "tiger balm", "tiger king", "tiger mom", "tiger parent*", "tiger shark*", "tiger lily",
          "tiger prawn*", "shrimp", "detroit", "lsu", "auburn", "clemson", "eye of the tiger", "golf"],
         "Tigers are endangered mainly because of poaching and habitat loss. They're killed for their skins and "
         "for bones used in traditional medicine, Asia's forests have been cleared for farms and palm oil, and "
         "the deer and wild pigs they hunt have been hunted out too. Wild tigers fell from about 100,000 in 1900 "
         "to around 3,200 in 2010, though they're slowly recovering."),
    _why("school.conservation.elephants_why", ["elephant", "elephants"],
         ["elephant in the room", "white elephant", "elephant ear*", "elephant toothpaste", "elephant seal*",
          "elephant shrew*", "plant", "pothos"],
         "Elephants are endangered mainly because of poaching for ivory, which killed about 100,000 African "
         "elephants between 2010 and 2012 alone, and because farms and towns keep taking their land, which also "
         "brings them into deadly conflict with farmers. They breed slowly, too: a calf every four or five years "
         "after a 22-month pregnancy."),
    _why("school.conservation.rhinos_why", ["rhino", "rhinos", "rhinoceros", "rhinoceroses"],
         ["beetle*", "rhinoplasty", "rhinovirus", "rhino 3d", "software"],
         "Three of the five rhino species are critically endangered, mainly because poachers kill them for their "
         "horns, which sell for huge sums in parts of Asia as a status symbol or supposed medicine, even though "
         "horn is just keratin, like fingernails. Black rhinos fell by about 98 percent between 1960 and 1995, "
         "and habitat loss and slow breeding make it hard to recover.", ["poached", "hunted", "killed"]),
    _why("school.conservation.gorillas_why", ["gorilla", "gorillas", "mountain gorilla*", "lowland gorilla*"],
         ["gorilla glue", "gorilla tape", "gorilla glass", "gorillaz", "800 pound", "gorilla suit"],
         "Gorillas are endangered because their forests are being lost to logging, farming and mining, and "
         "they're hunted for bushmeat or caught in snares set for other animals. Diseases like Ebola have killed "
         "thousands, and a female has a baby only about every four years, so numbers recover slowly."),
    _why("school.conservation.koalas_why", ["koala", "koalas"], ["toy", "plush", "stuffed", "mattress"],
         "Koalas are listed as endangered in Queensland, New South Wales and the ACT, mainly because land "
         "clearing for farms and housing destroys the eucalyptus forests they live and feed in, leaving them "
         "crossing roads where cars and dogs kill thousands a year. Droughts, the 2019 to 2020 bushfires and "
         "chlamydia, a disease that leaves many unable to breed, hit them hard too.", ["bushfire*"]),
    _why("school.conservation.orangutans_why", ["orangutan", "orangutans", "orang utan*"], [],
         "Orangutans are critically endangered because their rainforests in Borneo and Sumatra are being cut down "
         "for palm oil plantations, logging and mining, and fires set to clear land burn even more. Some are "
         "killed or captured for the pet trade, and a mother has one baby only every six to eight years, the "
         "slowest of any mammal, so their numbers can't bounce back quickly."),
    _why("school.conservation.whales_why",
         ["whale", "whales", "humpback*", "blue whale*", "right whale*", "orca", "orcas", "killer whale*"],
         ["whale shark*", "crypto", "bitcoin", "casino", "gambl*", "sing*", "song*"],
         "Commercial whaling killed nearly 3 million whales in the 20th century, which is why blue, fin and right "
         "whales are still endangered. Today the biggest threats are ships hitting them, tangling in fishing "
         "rope, underwater noise that drowns out their calls, and warming seas that move the krill and fish they "
         "eat."),
    _why("school.conservation.bald_eagles_why", ["bald eagle", "bald eagles"],
         ["philadelphia", "football", "nfl", "band", "hotel california", "eagle scout*", "golf"],
         "Bald eagles became endangered mainly because of the pesticide DDT: sprayed widely after World War II, "
         "it built up in the fish they eat and made their eggshells so thin they broke under the parents. "
         "Hunting and lost nesting trees added to it, and by 1963 only about 417 nesting pairs were left in the "
         "lower 48 states.", ["ddt", "pesticide*"]),
    _why("school.animals.birds_declining",
         ["bird", "birds", "songbird*", "wild birds", "migratory bird*", "bird population*", "bird species"],
         ["pet bird", "my bird", "parrot*", "budgie*", "cockatiel*", "canary", "cage", "chicken*", "hen", "hens",
          "duck*", "baby bird", "injured", "hurt", "early bird", "angry birds", "turkey", "bird flu", "flu",
          "feeder*", "my yard", "my backyard", "my garden", "dead bird", "found a", "window", "dinosaur*"],
         "North America has lost about 3 billion birds since 1970, more than a quarter of them, and Europe has "
         "lost hundreds of millions. The main cause is habitat loss as grasslands, wetlands and forests become "
         "farms and suburbs; pesticides that wipe out the insects birds eat, outdoor cats, window strikes and "
         "climate change add to it.", ["dying", "fewer birds", "less birds", "where have all", "vanishing"]),
    _why("school.animals.monarchs_declining", ["monarch", "monarchs", "monarch butterfl*"],
         ["king", "queen", "throne", "royal*", "kingdom", "reign*", "crown", "money", "budget*", "app", "life cycle",
          "lifespan", "how long"],
         "Mostly because milkweed, the only plant their caterpillars eat, has been wiped out across farm country "
         "by weedkillers and by new roads and housing. Logging and storms in the Mexican mountain forests where "
         "eastern monarchs spend the winter, pesticides and hotter, drier summers add to it, and their winter "
         "numbers have fallen about 80 percent since the 1990s.", ["dying", "fewer", "where have all", "vanishing"]),
]

_GENERAL = [
    {"id": "school.conservation.endangered_efforts",
     "any": ["endangered", "extinction", "going extinct", "threatened species", "rare species", "rare animals",
             "wildlife"],
     "also": [["being done", "been done", "people doing", "scientists doing", "governments doing",
               "government doing", "countries doing", "zoos doing", "conservation effort*", "efforts", "programs",
               "laws", "law", "protected", "protection", "how are they protected", "how do people protect",
               "how are people", "success stor*", "saved from extinction", "brought back"]],
     "not": _SELF + ["injured", "hurt", "found a", "baby bird", "orphan*", "rehab*", "my dog", "my cat", "career",
                     "job", "volunteer abroad", "language*", "dinosaur*", "photograph*"],
     "focus": [["endangered", "extinct*", "threatened", "rare species", "rare animals", "wildlife", "animals"]
               + _BACK],
     "answers": ["Countries protect habitats as national parks and reserves, which now cover about 17 percent of "
                 "the world's land, and laws like the US Endangered Species Act and the CITES treaty ban hunting "
                 "and trading endangered animals. Zoo breeding programs have brought back the California condor, "
                 "the Arabian oryx and the black-footed ferret, and rangers patrol against poachers."],
     # below the species rows (0.1), so "Are chimps endangered?" + "What is being done?" names the chimps
     "ask": "", "not_qtypes": _NOT_WHY, "weight": 0.09},
    # "How can we protect ecosystems?" (wildlife near home is school.eco.local_wildlife).
    {"id": "school.help.ecosystems",
     "any": ["ecosystem", "ecosystems", "biodiversity", "habitat", "habitats", "natural habitats", "animal habitats",
             "protect nature", "help nature", "save nature", "protecting nature"],
     "also": [_DO + ["protect", "protecting", "preserve", "preserving", "conserve", "conserving", "restore",
                     "restoring", "keep them healthy"]],
     "not": _SELF + ["aquarium", "terrarium", "fish tank", "tank", "game", "minecraft", "app", "software", "business",
                     "startup", "marketing", "apple", "google", "android", "iphone", "phone", "smart home", "coral*",
                     "reef*", "rainforest*", "bee", "bees", "my pet", "hamster", "reptile*", "enclosure"],
     "answers": ["We protect ecosystems by keeping habitats whole and clean: cut pollution and waste, save water and "
                 "energy, and plant native species instead of invasive ones. Parks and reserves protect them on a "
                 "big scale, and at home a pesticide-free garden with native plants and a little water gives "
                 "insects, birds and frogs a place to live."],
     "ask": "", "not_qtypes": _NOT_WHY, "weight": 0.1},
]

ENTRIES = _HELP + _EFFORTS + _MORE + _WHY + _GENERAL
