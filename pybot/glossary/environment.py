"""Environmental science terms: pollution, waste and recycling, resources and conservation,
and sustainability."""

TERMS = [
    # pollution
    {"term": "pollution",
     "def": "Pollution is anything harmful added to the air, water or land, usually by people. Car exhaust and factory "
            "smoke pollute the air, sewage and plastic pollute rivers and oceans, and chemicals and litter pollute the "
            "soil, harming the health of people, animals and plants."},
    {"term": "air pollution",
     "def": "Air pollution is harmful gases and tiny particles in the air, mostly from burning fuel in cars, power "
            "plants and factories, plus wildfire smoke and dust. It can cause asthma and lung disease, and it shows up "
            "as smog over big cities."},
    {"term": "water pollution",
     "def": "Water pollution is when harmful things, like sewage, oil, plastic, factory chemicals and farm fertilizer, "
            "get into rivers, lakes, oceans or groundwater. It makes water unsafe to drink and can kill fish and other "
            "wildlife."},
    {"term": "soil pollution", "aka": ["land pollution", "soil contamination"],
     "def": "Soil (land) pollution is when the ground gets contaminated by chemicals, pesticides, oil, heavy metals or "
            "garbage. It harms plants and the animals and people who eat crops grown there."},
    {"term": "noise pollution",
     "def": "Noise pollution is harmful or annoying levels of sound, from traffic, airplanes, construction and loud "
            "music. It can disturb sleep, raise stress and damage hearing, and it confuses animals that rely on sound."},
    {"term": "light pollution",
     "def": "Light pollution is too much artificial light at night, from streetlights, buildings and signs. It hides "
            "the stars, wastes energy and confuses animals like migrating birds and baby sea turtles."},
    {"term": "plastic pollution",
     "def": "Plastic pollution is plastic waste building up in the environment, especially oceans, where around 10 "
            "million tonnes end up each year. Animals mistake it for food or get tangled in it, and it breaks into "
            "microplastics that last for centuries."},
    {"term": "microplastics", "aka": ["microplastic", "micro plastics"], "no_plural": True,
     "def": "Microplastics are plastic pieces smaller than 5 mm, from broken-down bottles and bags, synthetic clothing "
            "fibers and tire dust. They've been found everywhere from the deep ocean to drinking water and human "
            "blood."},
    {"term": "smog",
     "def": "Smog is a hazy, brownish layer of air pollution over cities, made when car and factory exhaust reacts with "
            "sunlight. The name comes from smoke plus fog, and it makes breathing harder, especially for people with "
            "asthma."},
    {"term": "acid rain",
     "def": "Acid rain is rain made acidic by pollution, mainly sulfur dioxide and nitrogen oxides from burning coal and "
            "gasoline. It damages forests, lakes, fish and even stone buildings and statues."},
    {"term": "oil spill",
     "def": "An oil spill is when oil leaks into the ocean or onto land, usually from a tanker, pipeline or drilling "
            "rig. It coats birds' feathers and animals' fur and poisons wildlife; the 2010 Deepwater Horizon spill in "
            "the Gulf of Mexico was one of the worst."},
    {"term": "pesticide", "aka": ["pesticides"],
     "def": "A pesticide is a chemical used to kill insects, weeds, fungi or other pests that damage crops. They help "
            "farmers grow food, but runoff can harm bees, birds, fish and water supplies."},
    {"term": "eutrophication", "aka": ["algal bloom", "algae bloom"],
     "def": "Eutrophication is when too many nutrients, usually fertilizer or sewage runoff, pour into a lake or coast "
            "and trigger huge algae blooms. When the algae die and rot, they use up the oxygen, leaving dead zones "
            "where fish can't survive."},
    # waste and recycling
    {"term": "recycling",
     "def": "Recycling is collecting used materials like paper, cardboard, glass, metal cans and some plastics and "
            "turning them into new products. It saves energy and raw materials and keeps waste out of landfills; "
            "rinse containers and check your local rules for what's accepted."},
    {"term": "upcycling",
     "def": "Upcycling is turning old or unwanted items into something more useful or valuable instead of throwing them "
            "away, like making a planter from an old boot or a tote bag from a T-shirt."},
    {"term": "reduce reuse recycle", "aka": ["three rs", "3 rs", "the three rs", "reduce reuse and recycle"],
     "no_plural": True,
     "def": "Reduce, reuse, recycle are the three Rs of cutting waste, in order of importance: reduce what you buy and "
            "throw away, reuse things like bags, bottles and jars, and recycle what you can't reuse."},
    {"term": "zero waste",
     "def": "Zero waste is a lifestyle aiming to send as little trash as possible to landfills, by refusing "
            "single-use items, buying in bulk, reusing, composting and recycling. A good start is carrying a reusable "
            "bottle, coffee cup and shopping bag."},
    {"term": "landfill",
     "def": "A landfill is a large site where garbage is buried in layers and covered with soil. Waste breaks down very "
            "slowly there, rotting food gives off methane, a strong greenhouse gas, and a plastic bottle can last "
            "hundreds of years."},
    {"term": "biodegradable",
     "def": "Biodegradable means a material can be broken down naturally by bacteria and fungi into water, carbon "
            "dioxide and nutrients. Food scraps, paper and cotton are biodegradable, while most plastics take "
            "centuries."},
    {"term": "compostable",
     "def": "Compostable means a material breaks down into nutrient-rich compost within a few months under composting "
            "conditions. Many compostable cups and bags need an industrial facility, not a backyard bin."},
    {"term": "single use plastic", "aka": ["single use plastics", "single-use plastic", "single-use plastics"],
     "no_plural": True,
     "def": "Single-use plastics are plastic items used once and thrown away, like straws, shopping bags, water bottles, "
            "takeout containers and cutlery. Swapping them for reusable versions is one of the easiest ways to cut "
            "plastic pollution."},
    {"term": "e waste", "aka": ["e-waste", "electronic waste"],
     "def": "E-waste is discarded electronics like old phones, laptops, TVs and batteries. It contains valuable metals "
            "and toxic ones like lead and mercury, so take it to an electronics recycling drop-off instead of the "
            "trash."},
    {"term": "hazardous waste",
     "def": "Hazardous waste is trash that can harm people or the environment, like batteries, paint, motor oil, "
            "pesticides and cleaning chemicals. Most towns have special drop-off days or sites for it."},
    # resources and conservation
    {"term": "natural resource", "aka": ["natural resources"],
     "def": "A natural resource is something from nature that people use, like water, air, soil, forests, minerals, "
            "oil and sunlight. Renewable ones, like sunlight and wind, replenish themselves, while nonrenewable ones, "
            "like coal and oil, run out."},
    {"term": "renewable resource", "aka": ["renewable resources", "renewable"], "no_plural": True,
     "def": "A renewable resource is one that nature replaces fairly quickly, like sunlight, wind, water, trees and "
            "crops, as long as we don't use it faster than it can recover."},
    {"term": "nonrenewable resource", "aka": ["nonrenewable resources", "non renewable resource",
                                              "non renewable resources", "nonrenewable"],
     "def": "A nonrenewable resource exists in limited amounts and takes millions of years to form, so it runs out "
            "once used up. Coal, oil, natural gas and minerals like copper and uranium are examples."},
    {"term": "conservation",
     "sense": ["nature", "wildlife", "animals", "environment", "environmental", "forests", "water", "energy",
               "habitat", "species", "resources", "protect", "protecting", "planet"],
     "def": "Conservation is protecting and carefully managing nature and natural resources so they last, like setting "
            "up wildlife reserves, saving water and energy, replanting forests and protecting endangered species."},
    {"term": "deforestation",
     "def": "Deforestation is clearing forests on a large scale, mostly for farming, cattle ranching, logging and "
            "building. It destroys habitats, adds carbon dioxide to the air and causes soil erosion; the Amazon "
            "rainforest is a major hotspot."},
    {"term": "reforestation", "aka": ["afforestation", "tree planting"],
     "def": "Reforestation is replanting trees where forests have been cut down or burned. It restores wildlife "
            "habitat, protects soil and pulls carbon dioxide out of the air as the trees grow."},
    {"term": "habitat loss", "aka": ["habitat destruction"],
     "def": "Habitat loss is when the natural home of plants and animals is destroyed or broken up, by farming, cities, "
            "roads, logging or pollution. It's the biggest threat to wildlife worldwide."},
    {"term": "overfishing",
     "def": "Overfishing is catching fish faster than they can reproduce, which shrinks populations and can collapse a "
            "whole fishery, as happened to Atlantic cod off Canada in the 1990s. Catch limits and marine reserves "
            "help stocks recover."},
    {"term": "poaching", "aka": ["wildlife poaching"],
     "sense": ["animals", "wildlife", "elephants", "rhinos", "ivory", "hunting", "illegal", "endangered", "species",
               "tigers"],
     "def": "Poaching is illegally hunting or capturing wild animals, often for ivory, horns, skins or the pet trade. "
            "It has pushed animals like rhinos, elephants and tigers toward extinction."},
    {"term": "national park",
     "def": "A national park is a large natural area protected by the government for its wildlife, landscapes and "
            "history, open to visitors. Yellowstone, created in 1872, was the world's first."},
    {"term": "wildlife sanctuary", "aka": ["wildlife reserve", "nature reserve", "animal sanctuary"],
     "def": "A wildlife sanctuary or reserve is a protected area where animals and their habitats are kept safe from "
            "hunting and development, and sometimes where rescued animals are cared for."},
    {"term": "water conservation", "aka": ["saving water"],
     "def": "Water conservation means using water wisely so there's enough for everyone: fixing leaks, taking shorter "
            "showers, running full dishwasher and laundry loads, and watering gardens early in the morning."},
    {"term": "energy conservation", "aka": ["saving energy", "conserving energy"],
     "def": "Energy conservation is using less energy, like switching off lights and unplugging chargers, using LED "
            "bulbs, adjusting the thermostat a couple of degrees and walking or biking for short trips."},
    # sustainability and climate action
    {"term": "sustainability",
     "def": "Sustainability means meeting our needs today without harming the ability of future generations to meet "
            "theirs: using resources wisely, protecting nature, cutting pollution and treating people fairly."},
    {"term": "sustainable living", "aka": ["eco friendly living", "green living", "living sustainably"],
     "def": "Sustainable living means making daily choices that use fewer resources and create less waste and "
            "pollution, like eating more plants, buying less and secondhand, using reusable items, saving energy and "
            "walking, biking or taking transit."},
    {"term": "eco friendly", "aka": ["eco-friendly", "environmentally friendly"],
     "def": "Eco-friendly describes products and habits that do little or no harm to the environment, like reusable "
            "bags, products made from recycled materials, and cleaning supplies without harsh chemicals."},
    {"term": "carbon neutral", "aka": ["carbon neutrality", "net zero", "net-zero", "net zero emissions"],
     "def": "Carbon neutral, or net zero, means balancing the greenhouse gases you emit with the amount removed from "
            "the air, by cutting emissions as much as possible and offsetting the rest, for example through tree "
            "planting. Many countries aim for net zero by 2050."},
    {"term": "carbon offset", "aka": ["carbon offsets", "carbon offsetting"],
     "def": "A carbon offset is paying for a project that reduces or removes greenhouse gases elsewhere, like planting "
            "trees or capturing landfill methane, to make up for your own emissions, such as from a flight."},
    {"term": "earth day",
     "def": "Earth Day is held every April 22 to raise awareness about protecting the environment. It began in the US "
            "in 1970 and is now marked in nearly 200 countries with cleanups, tree planting and events."},
    {"term": "environmental science",
     "def": "Environmental science studies how the natural world works and how people affect it, combining biology, "
            "chemistry, geology and more to tackle problems like pollution, climate change and habitat loss."},
    {"term": "ecology",
     "def": "Ecology is the branch of biology that studies how living things interact with each other and their "
            "environment, from food webs and habitats to how populations grow and shrink."},
    {"term": "ecological footprint",
     "def": "An ecological footprint measures how much land and water it takes to produce what a person or country "
            "uses and absorb its waste. If everyone lived like the average American, we'd need about five Earths."},
    {"term": "urban heat island", "aka": ["heat island", "heat island effect"],
     "def": "An urban heat island is a city that's noticeably hotter than the countryside around it, because asphalt, "
            "concrete and buildings soak up heat and there are fewer trees. Parks, green roofs and light-colored "
            "surfaces help cool it."},
    {"term": "great pacific garbage patch", "aka": ["pacific garbage patch", "garbage patch", "great pacific trash patch",
                                                   "pacific trash patch", "great garbage patch"],
     "def": "The Great Pacific Garbage Patch is a huge area of the North Pacific, between Hawaii and California, where "
            "swirling currents collect floating plastic. It isn't a solid island but a thin soup of mostly tiny pieces "
            "plus nets and other debris, spread over about 1.6 million square kilometers, roughly three times the size "
            "of France."},
    {"term": "carbon cycle",
     "def": "The carbon cycle is how carbon moves between the air, living things, the oceans and the ground. Plants "
            "take in carbon dioxide for photosynthesis, animals eat them and breathe it back out, and dead things rot "
            "or are buried as fossil fuels; burning those fuels returns ancient carbon to the air faster than plants "
            "and oceans can absorb it."},
    {"term": "nitrogen cycle",
     "def": "The nitrogen cycle is how nitrogen moves between the air, soil and living things. Bacteria in the soil and "
            "in the roots of plants like peas and clover turn nitrogen gas into forms plants can use, animals get it "
            "by eating plants, and decomposers return it to the soil when things die."},
    # kinds of ecosystem
    {"term": "marine ecosystem", "aka": ["ocean ecosystem", "saltwater ecosystem", "sea ecosystem"],
     "def": "A marine ecosystem is a saltwater one: the open ocean, coral reefs, kelp forests, mangroves, salt "
            "marshes and the deep sea. Together they cover about 70% of Earth, and tiny drifting plankton are the "
            "producers that feed everything from fish and sea turtles to whales."},
    {"term": "freshwater ecosystem", "aka": ["fresh water ecosystem"],
     "def": "A freshwater ecosystem is a pond, lake, river, stream or wetland with little or no salt. They hold "
            "only a tiny share of Earth's water but are home to about a tenth of all known species, like frogs, "
            "trout, dragonflies and water lilies."},
    {"term": "terrestrial ecosystem", "aka": ["land ecosystem"],
     "def": "A terrestrial ecosystem is one on land, such as a forest, grassland, desert or tundra. Its climate, "
            "mainly temperature and rainfall, decides which plants grow there, and those plants decide which "
            "animals can live there."},
    {"term": "aquatic ecosystem", "aka": ["water ecosystem"],
     "def": "An aquatic ecosystem is one in water. There are two kinds: freshwater, like ponds, lakes and rivers, "
            "and marine, like oceans and coral reefs. Algae and water plants are the producers, feeding insects, "
            "fish, birds and mammals."},
    {"term": "wildfire", "aka": ["forest fire", "bushfire"],
     "def": "A wildfire is an uncontrolled fire burning through forest, grassland or brush, sparked by lightning or "
            "people and spread by wind and dry vegetation. Hotter, drier summers are making fire seasons longer."},
]
