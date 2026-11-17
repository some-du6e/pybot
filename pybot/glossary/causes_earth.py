"""Cause texts for earth, weather and space: "what causes X", "why do X happen", "how do X form".

Each row attaches a `cause` to the glossary entry with that name, or makes a cause-only entry
(see modules/glossary.py). Leave out names a knowledge entry already explains well (tides,
thunder, lightning, hurricanes, tornadoes, rain, snow, clouds, fog, dew, volcanoes, caves,
mountains, fossils, canyons, seasons, day and night, eclipses, moon phases, northern lights).
"""

CAUSES = [
    {"term": "earthquake", "aka": ["quake"],
     "cause": "Earthquakes are caused by tectonic plates, the giant slabs of Earth's crust, getting stuck as they "
              "grind past each other. Stress builds up for years until the rock suddenly slips along a fault and "
              "sends shock waves through the ground, which is why most quakes strike along plate edges like the "
              "Pacific Ring of Fire."},
    {"term": "tsunami", "aka": ["tidal wave"],
     "cause": "Most tsunamis are caused by big undersea earthquakes that jolt the seafloor up or down and shove the "
              "whole column of water above it. Underwater landslides and volcanic eruptions can do it too. The waves "
              "cross the open ocean as fast as a jet plane and pile up into walls of water when they reach shallow "
              "coasts."},
    {"term": "hail", "aka": ["hailstone", "hailstorm"],
     "cause": "Hail forms inside strong thunderstorms, where powerful updrafts carry raindrops high into freezing "
              "air. The frozen pellets get tossed up and down, adding a layer of ice on each trip, until they're too "
              "heavy for the updraft to hold and fall; slice a big hailstone and you'll see rings like an onion."},
    {"term": "frost",
     "cause": "Frost forms on clear, calm nights when grass, roofs and car windows lose heat to the open sky and "
              "drop below freezing. Water vapor in the air touching them turns straight into ice crystals without "
              "becoming liquid first, which leaves feathery white patterns by morning."},
    {"term": "flood", "aka": ["flooding", "flash flood"],
     "cause": "Floods happen when more water arrives than the ground and rivers can carry away: days of heavy rain, "
              "a sudden downpour, fast-melting snow or a storm surge pushing the sea inland. Cities flood more "
              "easily because rain runs off pavement instead of soaking in, and a burst dam or levee can flood an "
              "area in minutes."},
    {"term": "monsoon",
     "cause": "Monsoons are caused by land and sea heating up at different speeds. In summer, land like India gets "
              "much hotter than the ocean, so hot air rises over it and pulls in moist ocean winds that drop months "
              "of heavy rain; in winter the pattern flips and dry winds blow from the land out to sea."},
    {"term": "avalanche",
     "cause": "Avalanches happen when a slab of snow on a steep slope, usually 30 to 45 degrees, breaks away from a "
              "weaker layer beneath it. Heavy fresh snow, wind piling snow up, a sudden warm spell or the weight of "
              "a skier can set one off, and most avalanches that catch people are triggered by the people "
              "themselves."},
    {"term": "landslide", "aka": ["mudslide", "rockslide", "mudslides", "rockslides"],
     "cause": "Landslides happen when gravity pulls soil and rock down a slope that can no longer hold together. "
              "Heavy rain is the most common trigger, because water soaks the ground, adds weight and makes it "
              "slippery; earthquakes, wildfires that burn away roots, and digging into hillsides for roads or "
              "houses also set them off."},
    {"term": "sinkhole",
     "cause": "Sinkholes form when water slowly dissolves soft rock like limestone underground and hollows out a "
              "cavity beneath the soil. When the roof of that space gets too thin, the ground above collapses, "
              "sometimes overnight; Florida gets many for this reason, and leaking pipes or heavy rain after a "
              "drought can trigger them."},
    {"term": "geyser",
     "cause": "A geyser erupts because groundwater seeps down into rock heated by magma and gets trapped in narrow "
              "underground channels. Deep down it's under so much pressure that it heats past boiling without "
              "turning to steam, until it suddenly flashes into steam and blasts the water above it into the air, "
              "the way Old Faithful does about every 90 minutes."},
    {"term": "glacier",
     "cause": "Glaciers form where more snow falls each winter than melts each summer, near the poles and high in "
              "mountains. Year after year the snow piles up and its own weight squeezes it into dense ice, and once "
              "it's a few dozen meters thick it starts to flow slowly downhill under gravity."},
    {"term": "ice age",
     "cause": "Ice ages are mainly caused by slow, regular wobbles in Earth's orbit and tilt, called Milankovitch "
              "cycles, which change how much summer sunlight reaches the far north. When summers are too cool to "
              "melt the winter snow, ice sheets grow and reflect more sunlight, and lower carbon dioxide in the air "
              "deepens the cold."},
    {"term": "wave", "aka": ["ocean wave", "sea wave"],
     "cause": "Most ocean waves are made by wind blowing across the water and pushing the surface into ripples that "
              "grow into swells. The stronger the wind, the longer it blows and the more open water it crosses, the "
              "bigger the waves; they break when they reach shallow water near the shore and the bottom slows them "
              "down."},
    {"term": "ocean current",
     "cause": "Ocean currents are driven by steady winds pushing the surface water and by differences in "
              "temperature and saltiness: cold, salty water is heavier, so it sinks near the poles and creeps along "
              "the deep seafloor. Earth's spin bends the currents into giant loops, and warm ones like the Gulf "
              "Stream carry heat that keeps places like Britain mild."},
    {"term": "rip current", "aka": ["riptide", "rip tide", "riptides", "rip tides"],
     "cause": "A rip current forms when waves push water up onto a beach and it rushes back out to sea through a low "
              "spot, like a gap in a sandbar or a channel beside a pier. That narrow flow can move faster than an "
              "Olympic swimmer; if one catches you, swim parallel to the shore until you're out of it, then head "
              "back in."},
    {"term": "el nino",
     "cause": "El Niño starts when the trade winds that usually blow west across the tropical Pacific weaken, so "
              "the warm surface water piled up near Asia sloshes back east toward South America. That shifts where "
              "storms form and changes weather around the world, often bringing floods to Peru and drought to "
              "Australia, and it comes back every 2 to 7 years."},
    {"term": "heat wave", "aka": ["heatwave"],
     "cause": "Heat waves usually happen when a big high-pressure system parks over a region for days. The sinking "
              "air under it warms as it's squeezed, keeps clouds and cooling breezes away and traps heat near the "
              "ground like a lid, so each day starts hotter than the last; climate change is making them more "
              "frequent and intense."},
    {"term": "blizzard",
     "cause": "A blizzard needs cold air, plenty of moisture and strong winds at the same time. It usually forms when "
              "a powerful storm pulls freezing air into moist air, and the big pressure difference whips up winds of "
              "56 km/h (35 mph) or more that blow snow sideways and cut visibility to almost nothing for hours."},
    {"term": "wildfire", "aka": ["forest fire", "bushfire", "brush fire"],
     "cause": "Most wildfires are started by people: unattended campfires, tossed cigarettes, sparks from machines "
              "or power lines, and arson. Lightning causes most of the rest. Hot, dry, windy weather and grass and "
              "trees dried out by drought let a single spark spread into a huge fire."},
    {"term": "smog",
     "cause": "Smog forms when exhaust from cars, factories and power plants reacts with sunlight on warm, still "
              "days. The fumes cook into ground-level ozone and tiny particles that hang over a city as a brownish "
              "haze, and it's worst in valleys like Los Angeles, where the surrounding hills trap the air."},
    {"term": "greenhouse effect",
     "cause": "The greenhouse effect happens because gases like carbon dioxide, water vapor and methane let sunlight "
              "through to warm the ground but absorb the heat Earth gives off and send some of it back down. Without "
              "it Earth would average about -18 C instead of 15 C; burning coal, oil and gas adds more of these "
              "gases, which is warming the planet."},
    {"term": "deforestation",
     "cause": "Most deforestation is caused by clearing land for farming, especially cattle pasture, soybeans and "
              "palm oil plantations. Logging for timber and paper, mining, new roads and growing towns add to it, and "
              "in places like the Amazon, forest is often burned to make way for fields."},
    {"term": "extinction",
     "cause": "Today species go extinct mainly because they lose their habitat to farms, logging and cities. "
              "Hunting and poaching, pollution, invasive species, diseases and climate change wipe out others. Long "
              "ago, huge events like the asteroid that ended the dinosaurs 66 million years ago caused mass "
              "extinctions."},
    {"term": "erosion",
     "cause": "Erosion is caused by moving water, wind, ice and gravity carrying soil and broken rock away. Rivers "
              "and rain wash dirt downhill, waves wear away coastlines, wind blows sand across deserts and glaciers "
              "grind out valleys; people speed it up by clearing trees and plowing, which leaves soil bare."},
    {"term": "weathering",
     "cause": "Weathering is caused by water, ice, heat, plants and chemicals slowly breaking rock apart where it "
              "sits. Water that freezes in cracks expands and splits the rock, tree roots pry it open, and "
              "slightly acidic rain dissolves minerals, which is how limestone gets eaten away."},
    {"term": "thunderstorm",
     "cause": "Thunderstorms form when warm, moist air near the ground rises fast, often on hot afternoons or along "
              "a cold front. As it climbs it cools and its water vapor condenses into a towering cumulonimbus "
              "cloud, and ice and water colliding inside build up the electric charges that make lightning and "
              "thunder."},
    {"term": "desert",
     "cause": "Most deserts form where dry, sinking air keeps clouds away, like the belts about 30 degrees north and "
              "south of the equator where the Sahara and the Australian outback lie. Others sit in the rain shadow "
              "behind tall mountains that wring the moisture out of the wind, or so far inland that ocean air never "
              "reaches them, like the Gobi."},
    {"term": "river",
     "cause": "Rivers form when rain and melting snow run downhill and gather in the lowest paths across the land. "
              "Small streams fed by springs, rain and glaciers join into bigger ones, and over thousands of years "
              "the flowing water carves a deeper channel and valley on its way to a lake or the sea."},
    {"term": "lake",
     "cause": "A lake forms wherever water collects in a low basin faster than it can drain away. Many were gouged "
              "out by glaciers during the last ice age, like the Great Lakes; others fill old volcanic craters or "
              "cracks where Earth's crust is pulling apart, and some sit behind dams built by landslides, beavers "
              "or people."},
    {"term": "island",
     "cause": "Islands form in a few main ways. Many are the tops of undersea volcanoes that grew until they broke "
              "the surface, like Hawaii and Iceland; others are pieces of a continent cut off when sea levels rose, "
              "like Great Britain, and in warm seas coral reefs build up into low islands and atolls."},
    {"term": "sand dune", "aka": ["dune"],
     "cause": "Sand dunes form when wind blows loose sand along the ground until it hits an obstacle, like a rock or "
              "a bush, and drops some behind it. The pile grows as more sand collects, with a gentle slope facing "
              "the wind and a steep side where sand slides down, and whole dunes slowly creep across deserts and "
              "beaches."},
    {"term": "stalactite", "aka": ["stalagmite"],
     "cause": "Stalactites grow drip by drip in limestone caves. Rainwater seeping through the rock carries "
              "dissolved calcite, and each drop hanging from the ceiling leaves a tiny ring of mineral behind; they "
              "grow only about a centimeter a century, and the matching spikes that build up from the floor where "
              "the drops land are stalagmites."},
    {"term": "coral reef",
     "cause": "Coral reefs are built by tiny animals called coral polyps that live in huge colonies in warm, shallow, "
              "sunny seas. Each polyp builds a hard limestone cup around itself, and new generations grow on the "
              "skeletons of old ones, so the reef rises a few centimeters a year at most; big reefs like the Great "
              "Barrier Reef took thousands of years."},
    {"term": "meteor", "aka": ["shooting star"],
     "cause": "A shooting star isn't a star at all: it's a meteor, a bit of space rock or dust, often no bigger than "
              "a grain of sand, hitting Earth's atmosphere at tens of kilometers a second. The air in front of it "
              "gets squeezed and heated so much that the speck glows and burns up in a streak of light about 100 km "
              "up."},
    {"term": "meteor shower",
     "cause": "Meteor showers happen when Earth passes through the trail of dust and grit a comet left along its "
              "orbit. Those bits burn up in our atmosphere as dozens of shooting stars an hour, and since Earth "
              "crosses the same trails every year, showers like the Perseids in August come back on the same "
              "dates."},
    {"term": "black hole",
     "cause": "Most black holes form when a giant star, at least about 20 times heavier than the Sun, runs out of "
              "fuel and its core collapses under its own gravity during a supernova explosion. The core is crushed "
              "so small and dense that nothing, not even light, can escape; the supermassive ones at galaxy centers "
              "grew by swallowing gas and merging."},
    {"term": "sunspot",
     "cause": "Sunspots are caused by the Sun's tangled magnetic field. Where strong magnetic loops poke through the "
              "surface they hold back some of the heat rising from inside, so those patches are about 1,500 C "
              "cooler than their surroundings and look dark; their number rises and falls on an 11-year cycle."},
    {"term": "crater",
     "cause": "Most craters are scars from asteroids and comets that slammed into a planet or moon at tens of "
              "kilometers a second, blasting out a round bowl far wider than the rock itself. The Moon is covered "
              "in them because it has no air, rain or moving plates to wear them away; volcanoes also leave "
              "craters at their tops."},
    {"term": "moon",
     "cause": "Most scientists think the Moon formed about 4.5 billion years ago when a planet roughly the size of "
              "Mars, nicknamed Theia, slammed into the young Earth. The crash blasted a huge cloud of molten rock "
              "into orbit, and it soon pulled together into the Moon."},
    {"term": "earth", "aka": ["planet earth"],
     "cause": "Earth formed about 4.5 billion years ago from the disk of gas and dust left spinning around the "
              "newborn Sun. Bits of rock and metal clumped into bigger and bigger chunks that crashed and merged, "
              "and the heat of all those collisions melted the young planet, so heavy iron sank to form its core."},
    {"term": "planet",
     "cause": "Planets form in the flat disk of gas and dust that circles a newborn star. Dust grains stick together "
              "into pebbles, boulders and then mountain-sized chunks whose gravity pulls in more; close to the Sun "
              "only rock and metal survived the heat, making rocky planets like Earth, while farther out ice and "
              "gas built giants like Jupiter."},
    {"term": "solar system",
     "cause": "The solar system formed about 4.6 billion years ago from a huge, slowly spinning cloud of gas and dust "
              "that collapsed under its own gravity. Most of the material fell to the center and became the Sun, "
              "and the rest flattened into a disk where dust and ice clumped together into the planets, moons and "
              "asteroids."},
    {"term": "universe",
     "cause": "Scientists think the universe began about 13.8 billion years ago in the Big Bang, when everything was "
              "packed into an incredibly hot, dense state that suddenly started expanding. As it spread out and "
              "cooled, the first atoms formed, then gravity pulled gas into stars and galaxies, and it's still "
              "expanding today."},
    {"term": "humidity",
     "cause": "Humidity comes from water evaporating out of oceans, lakes, rivers, plants and wet ground into the "
              "air. Warm air can hold far more water vapor than cold air, so summer days near the coast or after "
              "rain feel muggy and sticky, while cold winter air, especially once it's heated indoors, feels dry."},
    {"term": "sleet", "aka": ["freezing rain"],
     "cause": "Sleet forms when snow falls through a layer of warm air and melts into raindrops, then passes through "
              "a cold layer near the ground and refreezes into little ice pellets before landing. If that cold "
              "layer is too thin to refreeze them, the drops land as freezing rain and turn into a glaze of ice on "
              "contact."},
    {"term": "ocean acidification",
     "cause": "Ocean acidification happens because the sea absorbs about a quarter of the carbon dioxide people "
              "release by burning coal, oil and gas. The CO2 reacts with seawater to form carbonic acid, which "
              "lowers the ocean's pH and makes it harder for corals, oysters, clams and some plankton to build "
              "their shells and skeletons."},
]
