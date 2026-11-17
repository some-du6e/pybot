"""Cause texts for how things are made and why things happen in science, food, history and money:
"how is glass made", "how do bees make honey", "what causes inflation", "what caused the Dust Bowl".

Leave out names a knowledge entry already explains well (rust, static electricity, bread rising,
diamonds, crystals, soil, World War I and II, traffic jams).
"""

CAUSES = [
    {"term": "glass",
     "cause": "Glass is made by melting sand, which is mostly silica, with soda ash and limestone in a furnace at "
              "about 1,500 C (2,700 F). The glowing liquid is blown, pressed or floated on a bath of molten tin to "
              "make flat windows, and as it cools it hardens without forming crystals, which is why it's clear."},
    {"term": "paper",
     "cause": "Paper is made from wood: logs are chipped and cooked or ground into a wet pulp of tiny plant fibers, "
              "which is cleaned and often bleached. The pulp is spread thin on a moving screen so the water drains "
              "away, then pressed between rollers and dried on heated drums into giant rolls; recycled paper is "
              "pulped and reused the same way."},
    {"term": "plastic", "aka": ["plastics"],
     "cause": "Most plastic is made from oil and natural gas. Refineries break them into small molecules like "
              "ethylene and propylene, which are linked into long chains called polymers; the result is formed into "
              "pellets that factories melt and mold into bottles, bags, toys and pipes."},
    {"term": "steel",
     "cause": "Steel is iron with a little carbon, usually under 2%. Iron ore is first melted with coke in a blast "
              "furnace, then oxygen is blown through the molten iron to burn off most of the extra carbon; today "
              "much steel is also made by melting scrap metal in electric arc furnaces."},
    {"term": "chocolate",
     "cause": "Chocolate starts as seeds from cacao pods, which are fermented for about a week, dried in the sun, "
              "roasted and cracked into nibs. The nibs are ground into a thick paste, mixed with sugar, cocoa "
              "butter and, for milk chocolate, milk powder, then stirred smooth and tempered so it sets glossy "
              "and snaps."},
    {"term": "cheese",
     "cause": "Cheese is made by curdling milk: cheesemakers add starter bacteria and an enzyme called rennet, which "
              "makes the milk proteins clump into soft curds and leave behind liquid whey. The curds are cut, "
              "drained, salted and pressed into shape, and most cheeses are then aged for weeks or years to build "
              "flavor."},
    {"term": "honey",
     "cause": "Bees make honey from flower nectar. Worker bees sip the nectar into a special honey stomach where "
              "enzymes start breaking down its sugars, then pass it to bees back at the hive, who put it in wax "
              "cells and fan it with their wings until most of the water evaporates; then they cap the cells with "
              "wax."},
    {"term": "salt",
     "cause": "Salt comes from seawater and from rock salt, the dried-up remains of ancient seas; the oceans are "
              "salty because rivers have carried minerals washed out of rocks into them for millions of years. Sea "
              "salt is made by letting seawater evaporate in shallow sunny ponds, and rock salt is mined from "
              "underground."},
    {"term": "sugar",
     "cause": "Most sugar is made from sugarcane or sugar beets. The cane is crushed, or the beets sliced and soaked, "
              "to get a sweet juice that's cleaned and boiled down into a thick syrup until sugar crystals form; "
              "spinning off the brown molasses leaves white sugar."},
    {"term": "maple syrup",
     "cause": "Maple syrup is made from the sap of sugar maple trees, collected in early spring when freezing nights "
              "and warm days get the sap flowing. Farmers tap a small hole in the trunk, collect the clear, watery "
              "sap and boil it until most of the water evaporates; it takes about 40 liters of sap to make 1 liter "
              "of syrup."},
    {"term": "butter",
     "cause": "Butter is made by churning cream, beating or shaking it until the tiny fat droplets bump together and "
              "clump into a solid mass. The leftover liquid, buttermilk, is drained off, and the butter is rinsed, "
              "pressed and often salted; it takes about 20 liters of milk to make 1 kilogram of butter."},
    {"term": "silk",
     "cause": "Silk is made by silkworms, the caterpillars of the silk moth, which spin a cocoon from a single thread "
              "up to about 900 meters long. The cocoons are soaked or steamed, the fine threads unwound and twisted "
              "together into yarn and woven into cloth; China kept the method secret for thousands of years."},
    {"term": "pencil",
     "cause": "Pencils are made by mixing powdered graphite with clay and water, pressing it into thin rods and "
              "baking them in a kiln; more clay makes a harder lead. The rods are laid in grooves cut into a slat of "
              "cedar, a second slat is glued on top, and the sandwich is cut into pencils, painted and fitted with "
              "an eraser."},
    {"term": "crayon",
     "cause": "Crayons are made by melting paraffin wax, mixing in colored pigment and pouring the hot liquid into "
              "molds with rows of crayon-shaped holes. After a few minutes of cooling they harden, get pushed out, "
              "checked for chips and wrapped in their paper labels."},
    {"term": "soap",
     "cause": "Soap is made by mixing fats or oils, like olive oil or coconut oil, with a strong alkali called lye. "
              "A chemical reaction, saponification, turns them into soap and glycerin, and the mix is poured into "
              "molds and left for a few weeks to harden, with scents and colors added along the way."},
    {"term": "pearl",
     "cause": "A pearl forms when a tiny irritant, usually a parasite or a bit of debris rather than the famous "
              "grain of sand, gets inside an oyster or mussel. The animal coats it with layer after layer of nacre, "
              "the shiny material that lines its shell; cultured pearls are made by putting a bead inside on "
              "purpose."},
    {"term": "coal",
     "cause": "Coal formed from plants in ancient swamp forests, about 300 million years ago, that sank into the mud "
              "before they could rot. Layers of sediment buried them deeper, and heat and pressure slowly squeezed "
              "out the water and gases, turning the plant matter first into peat and then into coal."},
    {"term": "crude oil", "aka": ["petroleum", "oil"],
     "cause": "Oil formed from tiny sea creatures and algae, mostly plankton, that died millions of years ago and "
              "settled on the seafloor. Buried under layers of mud and rock, they were heated and squeezed for "
              "millions of years until they turned into crude oil and natural gas, which is why it's called a "
              "fossil fuel."},
    {"term": "fossil fuel",
     "cause": "Coal, oil and natural gas formed from the remains of plants and tiny sea creatures buried hundreds of "
              "millions of years ago. Heat and pressure deep underground slowly turned that buried life into "
              "carbon-rich fuels, which is why they're called fossil fuels and why they can't be replaced once we "
              "burn them."},
    {"term": "mold",
     "cause": "Mold grows from tiny spores that float everywhere in the air and sprout wherever they land on "
              "something damp. Moisture is the key, so leaks, steamy bathrooms without a fan, condensation on cold "
              "walls and humid air let it spread; on food it grows fastest on bread, fruit and cheese kept somewhere "
              "warm."},
    {"term": "fermentation",
     "cause": "Fermentation is caused by microbes like yeast and bacteria feeding on the sugars in food when there's "
              "little or no oxygen. They turn the sugar into alcohol, carbon dioxide or acids, which is how grape "
              "juice becomes wine, milk becomes yogurt, cabbage becomes sauerkraut and bread dough rises."},
    {"term": "caramelization",
     "cause": "Caramelization happens when sugar is heated to about 160 C (320 F) or more, so its molecules break "
              "apart and recombine into hundreds of new compounds. Those give caramel its rich brown color and "
              "nutty, slightly bitter flavor, and the same thing browns onions and roasted carrots as their natural "
              "sugars cook."},
    {"term": "echo",
     "cause": "An echo happens when sound waves hit a hard surface like a cliff, a canyon wall or an empty gym and "
              "bounce back to your ears. You hear it as a separate sound only if the surface is at least about 17 "
              "meters away, so the reflection arrives a tenth of a second or more after the original."},
    {"term": "friction",
     "cause": "Friction is caused by the tiny bumps and ridges on every surface, even ones that feel smooth, catching "
              "on each other as they slide, plus the pull between molecules where the surfaces touch. Rougher "
              "surfaces and objects pressing together harder make more friction, which is why a heavy box is harder "
              "to slide than a light one."},
    {"term": "sonic boom",
     "cause": "A sonic boom happens when a plane or bullet goes faster than sound, about 1,235 km/h (767 mph) at sea "
              "level. It outruns its own sound waves, which pile up into one cone-shaped shock wave trailing behind "
              "it, and when that cone sweeps over you on the ground you hear a loud bang, like thunder."},
    {"term": "mirage",
     "cause": "A mirage happens when hot ground heats the air just above it, so light from the sky passing through "
              "that hot layer bends back up toward your eyes. Your brain assumes light travels in straight lines, "
              "so you see a shimmering image of the sky on the road or sand, which looks just like a puddle of "
              "water."},
    {"term": "inflation",
     "cause": "Inflation happens when prices rise across the economy, usually because people and businesses want to "
              "buy more than the economy can produce, or because costs like energy, wages and raw materials go up. "
              "Cheap, plentiful borrowing pushes spending and prices up too, which is why central banks raise "
              "interest rates to cool it."},
    {"term": "recession",
     "cause": "A recession happens when spending across an economy drops, so businesses sell less, cut jobs and spend "
              "less themselves, and the slump spreads. Common triggers are financial crashes like the 2008 housing "
              "bust, sudden shocks like an oil price spike or a pandemic, and sharp interest rate rises to fight "
              "inflation."},
    {"term": "unemployment",
     "cause": "Unemployment rises mainly when the economy slows and businesses cut jobs because they're selling "
              "less, as in a recession. Some is always there as people move between jobs, and some comes from "
              "changes like new technology or factories moving abroad, when workers' skills no longer match the "
              "jobs on offer."},
    {"term": "black death", "aka": ["the black death", "bubonic plague", "the plague", "black plague"],
     "no_plural": True,
     "cause": "The Black Death was caused by the bacterium Yersinia pestis, spread mainly by fleas living on black "
              "rats and then from person to person through coughing. It traveled from Asia along trade routes and "
              "on ships, and between 1347 and 1351 it killed perhaps a third to half of Europe's people."},
    {"term": "dust bowl", "aka": ["the dust bowl"], "no_plural": True,
     "cause": "The Dust Bowl of the 1930s was caused by a long drought on top of years of plowing that had ripped up "
              "the deep-rooted prairie grasses of the southern Great Plains. With nothing holding the dry topsoil "
              "down, strong winds blew it away in huge black dust storms, ruining farms and driving thousands of "
              "families west."},
    {"term": "cold war",
     "cause": "The Cold War grew out of deep distrust between the United States and the Soviet Union after World War "
              "II. They had opposite systems, democracy and capitalism against communism, and each feared the other "
              "would spread its system, especially once the Soviets took control of Eastern Europe; nuclear weapons "
              "kept them from fighting each other directly."},
    {"term": "industrial revolution",
     "cause": "The Industrial Revolution began in Britain in the late 1700s because several things came together: "
              "plenty of coal and iron, inventions like James Watt's steam engine and spinning machines, money from "
              "trade to invest, and better farming that freed people to move to cities and work in factories."},
]
