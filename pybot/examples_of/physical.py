"""Examples for physical science, earth and space concepts."""

EXAMPLES = [
    {"id": "chem.element", "any": ["element", "elements", "chemical element*"],
     "not": ["story", "stories", "design", "art", "plot", "surprise", "game", "music", "fiction", "novel"],
     "examples": [
         ("oxygen", "Oxygen is a good example: it's a gas that makes up about a fifth of the air, we need it to "
                    "breathe, and its symbol on the periodic table is O."),
         ("gold", "Gold is an element too: a soft, shiny metal with the symbol Au that never rusts, which is why "
                  "ancient gold coins still gleam."),
         ("carbon", "carbon"), ("iron", "iron"), ("helium", "helium")]},
    {"id": "chem.compound", "any": ["compound", "compounds", "chemical compound*"],
     "examples": [
         ("water", "Water is a classic example: each molecule is two hydrogen atoms joined to one oxygen atom, "
                   "which is why its formula is H2O."),
         ("table salt", "Table salt is another: sodium and chlorine bonded together as sodium chloride (NaCl), even "
                        "though sodium alone is a reactive metal and chlorine a poisonous gas."),
         ("carbon dioxide", "carbon dioxide"), ("sugar", "sugar")]},
    {"id": "chem.mixture", "any": ["mixture", "mixtures"],
     "examples": [
         ("trail mix", "Trail mix is an easy example: the nuts, raisins and chocolate stay what they are, and you "
                       "can pick them apart again."),
         ("salt water", "Salt water is a mixture too: the salt dissolves, but boiling the water away leaves the salt "
                        "behind."),
         ("air", "air"), ("a salad", "a salad")]},
    {"id": "chem.solution", "any": ["solution", "solutions"],
     "not": ["solution to", "solutions to", "solution for", "solutions for", "problem*", "climate", "conflict*", "issue*"],
     "examples": [
         ("salt water", "Salt water is a classic example: the salt dissolves evenly into the water, so every sip "
                        "tastes the same and you can't see the grains."),
         ("tea with sugar", "Tea with sugar stirred in is one you use every day: the sugar dissolves completely "
                            "in the hot water."),
         ("soda", "soda, which is carbon dioxide dissolved in water"), ("vinegar", "vinegar")]},
    {"id": "chem.reaction", "any": ["chemical reaction*", "chemical change*", "reaction", "reactions"],
     "not": ["allergic", "allerg*", "emotional", "people", "skin", "body", "reaction to", "reactions to", "chain reaction*", "nuclear"],
     "examples": [
         ("burning", "Burning wood is a classic example: the wood reacts with oxygen and turns into ash, smoke, "
                     "carbon dioxide and water vapor while giving off heat and light."),
         ("rust", "Rusting is another: iron slowly reacts with oxygen and water to form reddish-brown iron oxide, "
                  "a new substance."),
         ("baking soda and vinegar", "baking soda and vinegar fizzing"), ("baking a cake", "baking a cake")]},
    {"id": "chem.physical_change", "any": ["physical change*"],
     "examples": [
         ("melting ice", "Melting ice is a good example: the water changes from solid to liquid but is still "
                         "water, and freezing it turns it back."),
         ("cutting paper", "Cutting paper is another: the pieces are smaller, but they are still paper."),
         ("dissolving sugar", "dissolving sugar in water"), ("boiling water", "boiling water")]},
    {"id": "physics.friction", "any": ["friction"],
     "examples": [
         ("shoes", "Your shoes gripping the ground are a good example: friction between the soles and the floor "
                   "keeps you from slipping, which is why icy sidewalks are so hard to walk on."),
         ("brakes", "Bike and car brakes use friction too: pads press on the wheel or disc and turn the motion "
                    "into heat until you stop."),
         ("rubbing your hands", "rubbing your hands together to warm them"), ("striking a match", "striking a match")]},
    {"id": "physics.gravity", "any": ["gravity", "gravitational"],
     "examples": [
         ("an apple falling", "An apple falling from a tree is the classic example: Earth's gravity pulls it "
                              "straight down to the ground."),
         ("the moon", "The Moon orbiting Earth is another: gravity keeps pulling it toward us while its speed "
                      "carries it around, and the Moon's pull on the oceans causes the tides."),
         ("a ball", "a ball you throw curving back down")]},
    {"id": "physics.third_law", "any": ["third law", "newton's third", "newtons third", "action and reaction",
                                        "equal and opposite"],
     "examples": [
         ("a rocket", "A rocket launch is a great example: the engines push hot gas down hard, and the gas pushes "
                      "the rocket up just as hard."),
         ("swimming", "Swimming is another: you push the water backward with your arms and legs, and the water "
                      "pushes you forward."),
         ("jumping off a boat", "jumping from a small boat, which pushes the boat back")]},
    {"id": "physics.first_law", "any": ["first law", "newton's first", "newtons first", "inertia"],
     "not": ["thermodynamic*", "motion picture*"],
     "examples": [
         ("a car stopping", "When a car brakes suddenly, your body keeps moving forward until the seatbelt stops "
                            "it: that's inertia, Newton's first law."),
         ("a tablecloth trick", "The tablecloth trick is another: pull the cloth fast and the dishes stay put "
                                "because they tend to keep doing what they were doing, sitting still."),
         ("a soccer ball", "a soccer ball that stays put until someone kicks it")]},
    {"id": "physics.second_law", "any": ["second law", "newton's second", "newtons second"],
     "not": ["thermodynamic*"],
     "examples": [
         ("a shopping cart", "Pushing a shopping cart is a good example: the same push makes an empty cart speed "
                             "up much faster than a full one, because more mass means less acceleration."),
         ("kicking a ball", "Kicking a ball harder makes it accelerate faster: more force, more acceleration.")]},
    {"id": "physics.potential_energy", "any": ["potential energy"],
     "examples": [
         ("a stretched rubber band", "A stretched rubber band is a good example: it stores energy that turns into "
                                     "motion the moment you let go."),
         ("a book on a shelf", "A book on a high shelf has potential energy too, from its height, and it turns "
                               "into motion if the book falls."),
         ("water behind a dam", "water held behind a dam")]},
    {"id": "physics.kinetic_energy", "any": ["kinetic energy"],
     "examples": [
         ("a rolling ball", "A ball rolling across the floor is a simple example: anything moving has kinetic "
                            "energy, and the faster it goes, the more it has."),
         ("wind", "Wind is another: moving air carries enough kinetic energy to spin wind turbines."),
         ("a moving car", "a moving car")]},
    {"id": "physics.energy_change", "any": ["energy transformation*", "energy conversion*", "energy transfer*",
                                            "energy change*", "forms of energy", "form of energy"],
     "examples": [
         ("a toaster", "A toaster is a good example: it turns electrical energy into heat that browns the bread."),
         ("a flashlight", "A flashlight is another: the battery's chemical energy becomes electrical energy, then "
                          "light and a little heat."),
         ("solar panels", "solar panels turning sunlight into electricity")]},
    {"id": "physics.renewable", "any": ["renewable energy", "renewable resource*", "renewable source*"],
     "examples": [
         ("solar power", "Solar power is a good example: panels turn sunlight into electricity, and the Sun won't "
                         "run out for billions of years."),
         ("wind power", "Wind power is another: turbines turn moving air into electricity."),
         ("hydropower", "hydropower"), ("geothermal energy", "geothermal energy")]},
    {"id": "physics.nonrenewable", "any": ["nonrenewable", "non renewable", "fossil fuel*"],
     "examples": [
         ("coal", "Coal is a classic example: it formed from plants buried for millions of years, so once we burn "
                  "it, it's gone."),
         ("oil", "Oil is another, and gasoline is made from it."),
         ("natural gas", "natural gas")]},
    {"id": "physics.conductor", "any": ["conductor", "conductors", "conductive"],
     "not": ["orchestra*", "train", "trains", "music*", "band", "bus"],
     "examples": [
         ("copper", "Copper is a classic example: electricity flows through it so easily that most household "
                    "wires are made of it."),
         ("aluminum", "Aluminum conducts well too, which is why it's used in power lines and pots."),
         ("silver", "silver")]},
    {"id": "physics.insulator", "any": ["insulator", "insulators"],
     "examples": [
         ("rubber", "Rubber is a good example: electricity can't pass through it easily, so wires are coated in "
                    "rubber or plastic to keep you safe."),
         ("plastic", "Plastic is another, as is the foam in a cooler, which slows heat from getting in."),
         ("wood", "wood"), ("glass", "glass")]},
    {"id": "physics.static", "any": ["static electricity", "static charge*"],
     "examples": [
         ("a balloon", "Rubbing a balloon on your hair is the classic example: electrons move onto the balloon, so "
                       "it sticks to the wall and makes your hair stand up."),
         ("a doorknob shock", "The little shock from a doorknob after walking on carpet is another."),
         ("lightning", "lightning")]},
    {"id": "physics.magnet", "any": ["magnet", "magnets", "magnetism", "magnetic"],
     "examples": [
         ("a compass", "A compass is a good example: its needle is a small magnet that lines up with Earth's "
                       "magnetic field and points north."),
         ("fridge magnets", "Fridge magnets are the everyday one: they stick because the fridge door contains iron."),
         ("speakers", "the magnets inside speakers and electric motors")]},
    {"id": "physics.lever", "any": ["lever", "levers"],
     "examples": [
         ("a seesaw", "A seesaw is a classic lever: the bar rests on a pivot in the middle, so a push down on one "
                      "end lifts the other."),
         ("a crowbar", "A crowbar is another: a small push on the long end gives a big force at the short end to "
                       "lift something heavy."),
         ("scissors", "scissors"), ("a bottle opener", "a bottle opener")]},
    {"id": "physics.pulley", "any": ["pulley", "pulleys"],
     "examples": [
         ("a flagpole", "A flagpole is a good example: pulling the rope down at the bottom raises the flag to the "
                        "top."),
         ("window blinds", "Window blinds use a pulley too, and cranes use several to lift huge loads."),
         ("a well", "a bucket in a well")]},
    {"id": "physics.wheel_axle", "any": ["wheel and axle"],
     "examples": [
         ("a doorknob", "A doorknob is a good example: turning the big knob easily turns the thin rod inside that "
                        "works the latch."),
         ("a bicycle", "A bicycle wheel is another."), ("a steering wheel", "a steering wheel")]},
    {"id": "physics.inclined_plane", "any": ["inclined plane*", "ramp", "ramps"],
     "examples": [
         ("a ramp", "A wheelchair ramp is a good example: going up a long gentle slope takes less force than "
                    "lifting straight up."),
         ("a slide", "A playground slide is another."), ("a staircase", "a staircase")]},
    {"id": "physics.wedge", "any": ["wedge", "wedges"],
     "examples": [
         ("an axe", "An axe is a good example: its thin edge turns a downward swing into a force that splits wood "
                    "apart."),
         ("a knife", "A knife is another, and so is a doorstop."), ("a doorstop", "a doorstop")]},
    {"id": "physics.screw", "any": ["screw", "screws"],
     "examples": [
         ("a jar lid", "A jar lid is a good example: its threads are an inclined plane wrapped around, so turning "
                       "it pulls it tight."),
         ("a light bulb", "A light bulb's base is another."), ("a corkscrew", "a corkscrew")]},
    {"id": "physics.simple_machine", "any": ["simple machine*"],
     "examples": [
         ("a seesaw", "A seesaw is a good example: it's a lever, a bar resting on a pivot, so pushing one end "
                      "down lifts the other."),
         ("a ramp", "A ramp is another: an inclined plane that lets you roll something up instead of lifting it."),
         ("a pulley", "a pulley on a flagpole"), ("a doorknob", "a doorknob, which is a wheel and axle")]},
    {"id": "light.transparent", "any": ["transparent", "see through"],
     "examples": [
         ("glass", "Window glass is the classic example: light passes straight through it, so you can see clearly "
                   "to the other side."),
         ("clear plastic", "Clear plastic, like a water bottle, is another, and so is clean water."),
         ("air", "air")]},
    {"id": "light.translucent", "any": ["translucent"],
     "examples": [
         ("frosted glass", "Frosted glass is a good example: it lets light through but scatters it, so you only "
                           "see blurry shapes."),
         ("wax paper", "Wax paper is another, and so is a lampshade."), ("tissue paper", "tissue paper")]},
    {"id": "light.opaque", "any": ["opaque"],
     "examples": [
         ("wood", "A wooden door is a good example: no light gets through it, so it casts a solid shadow."),
         ("metal", "Metal and brick are opaque too."), ("cardboard", "cardboard")]},
    {"id": "light.refraction", "any": ["refraction", "refract*"],
     "examples": [
         ("a straw in water", "A straw in a glass of water is the classic example: it looks bent at the surface "
                              "because light changes speed and direction as it passes from water into air."),
         ("a rainbow", "A rainbow is another: raindrops bend sunlight and split it into colors."),
         ("glasses", "eyeglass lenses")]},
    {"id": "light.reflection", "any": ["reflection", "reflect*"],
     "not": ["self", "journal*", "personal", "reflect on", "reflection on", "values", "culture", "society"],
     "examples": [
         ("a mirror", "A mirror is the classic example: light bounces off its smooth surface, so you see your "
                      "image."),
         ("a still lake", "A still lake reflecting the mountains around it is another."),
         ("the moon", "the Moon, which shines by reflecting sunlight")]},
    {"id": "sound.vibration", "any": ["vibration*", "sound wave*", "vibrate*"],
     "examples": [
         ("a guitar string", "A plucked guitar string is a good example: it vibrates back and forth, shaking the "
                             "air into sound waves you hear."),
         ("a drum", "A drum is another: hit the skin and it vibrates."),
         ("your vocal cords", "your vocal cords when you talk")]},
    {"id": "matter.states", "any": ["states of matter", "state of matter", "solid liquid", "solids liquids"],
     "examples": [
         ("water", "Water is the best example because it comes in all three: solid ice, liquid water and gas as "
                   "steam."),
         ("a rock", "A rock is a solid, juice is a liquid, and the air you breathe is a gas.")]},
    {"id": "matter.solid", "any": ["solid", "solids"],
     "not": ["plan", "plans", "color*", "colour*", "advice", "food*", "baby", "babies", "argument*", "reason*", "investment*"],
     "examples": [
         ("ice", "An ice cube is a good example: a solid keeps its own shape and size, whatever container it's in."),
         ("a rock", "A rock and a wooden block are solids too."), ("a book", "a book")]},
    {"id": "matter.liquid", "any": ["liquid", "liquids"],
     "not": ["diet", "asset*", "eyeliner", "soap"],
     "examples": [
         ("water", "Water is the classic example: a liquid flows and takes the shape of its container but keeps "
                   "the same volume."),
         ("milk", "Milk, juice and honey are liquids too."), ("oil", "cooking oil")]},
    {"id": "matter.gas", "any": ["gas", "gases"],
     "not": ["greenhouse", "station*", "price*", "mileage", "car", "cars", "stove*", "bloat*", "stomach", "noble"],
     "examples": [
         ("air", "The air around you is a good example: a gas spreads out to fill any space it's in."),
         ("steam", "Steam from a kettle is another, and so is the helium in a balloon."),
         ("helium", "helium")]},
    {"id": "water.condensation", "any": ["condensation", "condense*"],
     "examples": [
         ("a cold glass", "Water droplets on a cold glass of lemonade are a good example: water vapor in the air "
                          "cools on the glass and turns back into liquid."),
         ("a foggy mirror", "A bathroom mirror fogging up after a shower is another, and so is morning dew."),
         ("dew", "dew on the grass")]},
    {"id": "water.evaporation", "any": ["evaporation", "evaporate*"],
     "examples": [
         ("a puddle drying", "A puddle drying up after the rain is a good example: the Sun's heat turns the water "
                             "into vapor that rises into the air."),
         ("wet clothes", "Wet clothes drying on a line are another."), ("sweat", "sweat drying on your skin")]},
    {"id": "water.precipitation", "any": ["precipitation"],
     "examples": [
         ("rain", "Rain is the most common example: water droplets in clouds grow heavy enough to fall."),
         ("snow", "Snow, sleet and hail are precipitation too."), ("hail", "hail")]},
    {"id": "earth.weathering", "any": ["weathering"],
     "examples": [
         ("frost wedging", "Frost wedging is a good example: water seeps into a crack in a rock, freezes and "
                           "expands, and over many winters splits the rock apart."),
         ("tree roots", "Tree roots growing into cracks and slowly prying rocks open is another."),
         ("acid rain", "acid rain dissolving limestone and old statues")]},
    {"id": "earth.erosion", "any": ["erosion", "erode*"],
     "examples": [
         ("the grand canyon", "The Grand Canyon is a famous example: the Colorado River carried rock away for "
                              "millions of years and carved it over a mile deep."),
         ("beaches", "Waves wearing away a beach or cliff are another."),
         ("sand dunes", "wind shaping sand dunes")]},
    {"id": "earth.sedimentary", "any": ["sedimentary"],
     "examples": [
         ("limestone", "Limestone is a classic example: it forms from shells and skeletons of sea creatures that "
                       "pile up on the seafloor and harden over millions of years."),
         ("sandstone", "Sandstone is another: grains of sand buried, squeezed and cemented together."),
         ("conglomerate", "Conglomerate is a fun one to spot: rounded pebbles cemented together like natural "
                          "concrete, often in old riverbeds."),
         ("coal", "Coal is sedimentary too: plants from ancient swamps buried and pressed for millions of years."),
         ("shale", "shale"), ("chalk", "chalk, made of tiny sea shells")]},
    {"id": "earth.igneous", "any": ["igneous"],
     "examples": [
         ("granite", "Granite is a good example: it forms when magma cools slowly deep underground, which gives it "
                     "big visible crystals."),
         ("basalt", "Basalt is another: lava that cooled quickly at the surface."),
         ("obsidian", "obsidian"), ("pumice", "pumice")]},
    {"id": "earth.metamorphic", "any": ["metamorphic"],
     "examples": [
         ("marble", "Marble is a good example: it's limestone changed by heat and pressure deep underground."),
         ("slate", "Slate is another: shale squeezed into hard, flat layers."), ("quartzite", "quartzite")]},
    {"id": "earth.mineral", "any": ["mineral", "minerals"],
     "not": ["food*", "diet", "vitamin*", "eat*", "nutrient*", "body", "supplement*", "water"],
     "examples": [
         ("quartz", "Quartz is a good example: a hard, glassy mineral found in sand and granite."),
         ("halite", "Halite, the mineral we eat as rock salt, is another."), ("calcite", "calcite")]},
    {"id": "earth.fossil", "any": ["fossil", "fossils"],
     "examples": [
         ("dinosaur bones", "Dinosaur bones are the famous example: minerals slowly replaced the bone, turning it "
                            "to stone over millions of years."),
         ("insects in amber", "An insect trapped in amber, hardened tree resin, is another."),
         ("footprints", "dinosaur footprints left in mud that turned to rock")]},
    {"id": "earth.landform", "any": ["landform", "landforms"],
     "examples": [
         ("a mountain", "A mountain is a good example, like Mount Everest, the highest on Earth."),
         ("a valley", "A valley is another, a low area between hills."),
         ("a plateau", "a plateau"), ("a peninsula", "a peninsula such as Florida")]},
    {"id": "space.constellation", "any": ["constellation", "constellations"],
     "examples": [
         ("the big dipper", "The Big Dipper is a great one to start with: seven bright stars shaped like a ladle, "
                            "part of Ursa Major, and its two end stars point to the North Star."),
         ("orion", "Orion is another: its belt is a short, straight line of three bright stars, easy to find on "
                   "winter evenings."),
         ("cassiopeia", "Cassiopeia, a W shape of five stars")]},
    {"id": "space.satellite", "any": ["satellite", "satellites"],
     "examples": [
         ("the moon", "The Moon is the best-known example: Earth's natural satellite."),
         ("the international space station", "The International Space Station is an artificial one, and so are "
                                             "GPS satellites."),
         ("gps satellites", "GPS satellites")]},
    {"id": "space.dwarf_planet", "any": ["dwarf planet*"],
     "examples": [
         ("pluto", "Pluto is the famous example: it was called a planet until 2006, when astronomers reclassified "
                   "it because it hasn't cleared its orbit of other objects."),
         ("ceres", "Ceres, in the asteroid belt, is another."), ("eris", "Eris")]},
]
