"""Water, heating and cooling, plumbing, safety and outdoor systems by aspect, for
pybot/modules/home_things.py (task #80).

Cells: care, problems, lifespan, clean, leak. Leave a cell out when a knowledge entry already answers it:
HVAC care and lifespans (hvac.py), water heater problems and faucet drips (plumbing.py), smoke alarm
replacement (safety.py), toilet clogs and running toilets (plumbing.py), garage door care.
"""

THINGS = [
    {"id": "water_heater", "names": ["water heater", "hot water heater", "hot water tank", "tankless water heater",
                                     "tankless heater", "hot water cylinder"],
     "care": "Drain a few gallons from the valve at the bottom once a year to flush out sediment, test the pressure "
             "relief valve by lifting its lever briefly, and keep the thermostat at about 120 F (49 C). Every three to "
             "five years have the anode rod checked, since replacing it before it's eaten away can add years to the "
             "tank; a tankless heater needs descaling once a year instead.",
     "lifespan": "A tank water heater usually lasts about 8 to 12 years, and a tankless one 20 years or more. Rusty "
                 "hot water, rumbling, or water pooling around the base of an older tank are signs to replace it before "
                 "it fails.",
     "clean": "Flush it once a year: turn off the power or set the gas to pilot, close the cold water inlet, attach a "
              "garden hose to the drain valve at the bottom and run it to a drain, then open a hot tap and the valve "
              "and let it run until the water is clear. Close the valve, refill with the hot tap open until water "
              "flows, and only then turn the heat back on.",
     "leak": "A drip from the pressure relief valve or a pipe fitting on top is usually fixable, but water pooling "
             "under the tank usually means the tank has rusted through and needs replacing. Turn off the power or gas "
             "and the cold water valve on top, and put a bucket or towels down until a plumber can look at it.",
     "buy": "Choose by fuel and household: a gas tank heater is cheapest to run where you have gas, a heat pump "
            "water heater is the most efficient electric option, and tankless never runs out but costs more to "
            "install. Size a tank by people (about 40 gallons for 2 to 3, 50 for 3 to 4, 60 to 80 for 5 or "
            "more), and compare the first-hour rating, the warranty length and the Energy Star label."},
    {"id": "furnace", "names": ["furnace", "gas furnace", "oil furnace", "boiler"],
     "not": ["boiler room", "boiler plate", "boilerplate", "boiler suit"],
     "problems": "If the furnace won't come on, check that the thermostat is set to heat and has fresh batteries, the "
                 "switch near the furnace is on, the breaker hasn't tripped and the filter isn't clogged, since a "
                 "blocked filter can make it overheat and shut off. Short cycling, a yellow burner flame, a pilot that "
                 "won't stay lit, or odd smells and noises are jobs for a technician.",
     "clean": "You don't clean the inside of a furnace yourself: change or wash the air filter every one to three "
              "months, vacuum dust around the unit and the return vents, and keep the area around it clear. Leave the "
              "burners, flame sensor and blower to a yearly professional tune-up, ideally in early fall.",
     "buy": "Have a contractor size it with a load calculation (Manual J), since an oversized furnace "
            "short-cycles and wears out sooner. Look at the AFUE efficiency rating, 95 percent or more for a "
            "high-efficiency gas furnace, and a two-stage or variable-speed blower for quieter, more even heat. "
            "Get at least three quotes and compare warranties, because installation quality matters as much as "
            "the brand."},
    {"id": "ac", "names": ["air conditioner", "air conditioning", "ac unit", "air conditioning unit", "central air",
                           "window ac", "window air conditioner", "portable ac", "portable air conditioner",
                           "mini split", "ac system", "air con", "aircon"],
     "problems": "If the air conditioner isn't cooling, check that the thermostat is on cool and set below room "
                 "temperature, the filter isn't clogged and the outdoor unit's breaker hasn't tripped, then hose dust "
                 "off the outdoor coils. Ice on the lines, water leaking inside, or an outdoor unit that buzzes but "
                 "won't start usually means low refrigerant, a clogged drain line or a failed capacitor, which need a "
                 "technician.",
     "clean": "Turn off the power, change or clean the filter, then clear leaves around the outdoor unit and rinse its "
              "fins from the inside out with a garden hose (no pressure washer). Pour a cup of vinegar into the "
              "condensate drain line every few months to stop clogs, and leave the indoor coil to a yearly service.",
     "buy": "Size it to the space first, roughly 20 BTU per square foot: about 5,000 to 6,000 BTU for a small "
            "bedroom and 10,000 to 12,000 for a big living room, since an oversized unit cools unevenly and "
            "leaves the air clammy. Then pick the type (window, portable, ductless mini-split or central) and "
            "compare the efficiency rating, the noise level and the Energy Star label."},
    {"id": "heat_pump", "names": ["heat pump", "air source heat pump", "ductless heat pump"],
     "problems": "If a heat pump isn't heating or cooling, check the thermostat mode, the air filter and the breaker "
                 "first, and clear snow, ice or leaves from around the outdoor unit. In winter it's normal for it to "
                 "frost over briefly and steam during a defrost cycle; frost that never clears, a unit that runs "
                 "nonstop, or loud grinding or buzzing needs a technician.",
     "clean": "Clean or replace the indoor filter every one to three months, keep about two feet (60 cm) around the "
              "outdoor unit clear of plants, leaves and snow, and gently hose its coil from the inside out once or "
              "twice a year with the power off. A ductless mini-split's indoor filters slide out and can be rinsed in "
              "the sink every few weeks.",
     "buy": "Get a contractor to size it with a load calculation, and in a cold climate choose a cold-climate "
            "model rated to heat well below freezing. Compare the efficiency ratings (SEER2 for cooling, HSPF2 "
            "for heating), favor variable-speed or inverter models for steadier comfort, and look into ductless "
            "mini-splits if your home has no ducts. Check for tax credits and utility rebates, which can be "
            "large."},
    {"id": "ceiling_fan", "names": ["ceiling fan"],
     "care": "Dust the blades every few weeks (a pillowcase slipped over each blade catches the dust), tighten the "
             "blade and bracket screws once or twice a year, and switch the direction each season: counterclockwise "
             "in summer for a breeze, clockwise on low in winter to push warm air down. A wobble usually just needs "
             "the blades balanced with a cheap balancing kit.",
     "problems": "A wobbling or clicking ceiling fan usually has loose screws on the blades, brackets or canopy, or "
                 "blades out of balance, which a balancing kit fixes. Humming often comes from a dimmer switch that "
                 "isn't made for fans, and if it won't turn on, check the wall switch, the pull chain, the remote's "
                 "batteries and the breaker; slow on every speed usually means a failing capacitor.",
     "lifespan": "A ceiling fan usually lasts about 10 to 15 years, and a well-made one that's dusted and tightened "
                 "regularly often goes past 20. Replace it if the motor hums or overheats, it runs slowly on every "
                 "speed even after a new capacitor, or it wobbles however you balance it.",
     "buy": "Size it to the room: about 36 to 44 inches for a small room up to 144 square feet, 50 to 54 inches "
            "for most bedrooms and living rooms, and 56 inches or more for large spaces. The blades should hang "
            "8 to 9 feet above the floor (use a flush mount for low ceilings), a DC motor runs quieter and more "
            "efficiently, and porches need a damp- or wet-rated fan."},
    {"id": "dehumidifier", "names": ["dehumidifier", "basement dehumidifier"],
     "care": "Empty the bucket daily or set it to drain through a hose, and wash the bucket with mild soap every week "
             "or two so mold doesn't grow. Rinse the air filter every couple of weeks, keep the unit at least a foot "
             "from walls, and set it to about 45 to 50 percent humidity; in a room below 65 F (18 C), use a model "
             "with auto-defrost.",
     "problems": "If a dehumidifier runs but collects no water, the room may already be dry, the filter may be "
                 "clogged, or the coils may be iced up because the room is below about 65 F (18 C). If it won't turn "
                 "on, reseat the bucket, since its float switch stops the unit when it thinks the bucket is full; one "
                 "that blows warm air without pulling water usually has a refrigerant or compressor fault.",
     "lifespan": "A dehumidifier usually lasts about 5 to 10 years, longer if you keep the filter and coils clean and "
                 "don't run it in a cold basement without auto-defrost.",
     "clean": "Unplug it, empty the bucket and wash it with warm soapy water, with a little vinegar for any slime or "
              "musty smell. Rinse the filter and let it dry, then vacuum dust off the coils and grilles with a soft "
              "brush; doing this every couple of weeks keeps it efficient and odor-free.",
     "buy": "Size it to the space and the damp: a 20 to 35 pint unit suits a damp room, and a wet basement "
            "usually needs about 50 pints. Look for a built-in humidistat, a hose outlet or pump so you don't "
            "have to empty the bucket, auto-restart after power cuts and, for a cool basement, low-temperature "
            "operation with auto-defrost."},
    {"id": "air_purifier", "names": ["air purifier", "air cleaner", "hepa purifier", "hepa air purifier"],
     "care": "Rinse or vacuum the pre-filter every month, replace the true HEPA filter every 6 to 12 months and any "
             "carbon filter every 3 to 6 months, or when the indicator light says so. Keep it a foot or two from "
             "walls and furniture so air can flow, and run it all the time on low or auto rather than in short "
             "bursts.",
     "problems": "An air purifier that isn't clearing the air usually has a clogged filter, is too small for the room "
                 "(compare its CADR with your room size) or is boxed in by furniture. A loud rattle can be a filter "
                 "that isn't seated, a new filter's plastic wrap left on makes it weak and smelly, and a filter light "
                 "that stays on after a change needs its reset button held.",
     "clean": "Unplug it, wipe the outside and the intake and outlet grilles with a damp cloth, and vacuum or rinse "
              "the washable pre-filter, letting it dry completely. True HEPA filters can't be washed, so vacuum the "
              "surface gently or replace it, and wipe the air quality sensor's lens with a cotton swab.",
     "lifespan": "An air purifier itself usually lasts about 5 to 10 years with regular filter changes, since "
                 "the fan motor is the only part that really wears. The filters are what you replace: true HEPA "
                 "every 6 to 12 months and carbon every 3 to 6.",
     "buy": "Choose one with a true HEPA filter, which traps 99.97 percent of fine particles, plus a carbon "
            "filter if you want to cut smells or smoke. Size it by CADR: the clean air delivery rate should be "
            "at least two-thirds of the room's square footage. Check the noise on low and the yearly cost of "
            "replacement filters, and skip ozone generators and ionizer-only models."},
    {"id": "water_softener", "names": ["water softener", "water softening system"],
     "care": "Keep the brine tank about half full of salt, checking it monthly, and use clean pellet or crystal salt "
             "rather than rock salt to avoid mushy build-up. Break up any hard salt crust with a broom handle, clean "
             "out the brine tank once a year, and add a resin cleaner every few months if your water has iron.",
     "problems": "If your water feels hard again, check the salt level and look for a salt bridge, a hard crust above "
                 "the water in the brine tank, and break it up with a broom handle. Make sure the bypass valve is off "
                 "and the regeneration schedule is set right; a softener that uses no salt or overflows usually has a "
                 "clogged injector or a faulty control valve.",
     "lifespan": "A water softener usually lasts about 10 to 15 years, and a well-kept one often reaches 20. The resin "
                 "wears out first, especially with chlorine or iron in the water, and replacing the resin adds years "
                 "for much less than a new unit.",
     "buy": "Test your water hardness first with a cheap kit or your water report: above about 7 grains per "
            "gallon a softener is worth it. Size it by hardness times the gallons you use a day, and pick a "
            "metered (demand-initiated) model that regenerates only when needed, saving salt and water. "
            "Salt-free conditioners stop scale but don't actually soften the water."},
    {"id": "smoke_alarm", "names": ["smoke detector", "smoke alarm", "smoke detectors", "smoke alarms"],
     "care": "Press the test button on every smoke alarm once a month, change the batteries once a year or when it "
             "chirps (unless it has a sealed 10-year battery), and vacuum the vents with a soft brush every six "
             "months. Replace each alarm 10 years after the date on the back, and have one in every bedroom, outside "
             "each sleeping area and on every level.",
     "problems": "A smoke alarm that chirps every minute or so needs a new battery, and if it keeps chirping after "
                 "that, it's probably past its 10-year life. False alarms usually come from cooking smoke, shower "
                 "steam or dust inside it, so vacuum the vents or move it at least 10 feet (3 m) from the kitchen and "
                 "bathroom.",
     "clean": "Vacuum the vents with a soft brush attachment every six months, or blow the dust out with a can of "
              "compressed air, then press the test button. Wipe the cover with a barely damp cloth, never spray "
              "cleaner or paint on it, and replace it if it's more than 10 years old.",
     "buy": "Get UL-listed alarms that are interconnected, so when one sounds they all do; wireless "
            "interconnected ones need no new wiring. Dual-sensor alarms (ionization and photoelectric) catch "
            "both fast-flaming and smoldering fires, a sealed 10-year battery saves yearly battery changes, and "
            "combination smoke and carbon monoxide alarms are a good choice if you have gas appliances."},
    {"id": "toilet", "names": ["toilet", "toilets"],
     "not": ["toilet train", "toilet training", "toilet trained", "potty", "toilet paper", "public toilet",
             "public toilets", "toilet humor"],
     "care": "Clean the bowl weekly, and once a year lift the tank lid to check the flapper and fill valve, since a "
             "warped flapper quietly wastes water. Skip tablets that sit in the tank (bleach ones eat the rubber "
             "parts), flush only toilet paper, and fix a running or rocking toilet promptly before it wastes water "
             "or rots the floor.",
     "problems": "The usual toilet problems are running nonstop (a worn flapper or a chain that's too short or "
                 "tangled), clogs (a flange plunger fixes most, or a toilet auger), a weak flush (clogged rim holes or "
                 "a low tank water level) and water at the base (a failed wax ring). Most are cheap DIY fixes with a "
                 "new flapper, fill valve or wax ring.",
     "lifespan": "The porcelain can last 50 years or more, but the flapper, fill valve and seals wear out every 5 to "
                 "10 years and are cheap to replace. Replace the whole toilet if the bowl or tank is cracked, it clogs "
                 "constantly, or it's an old 3.5-gallon model, since a new 1.28-gallon one saves a lot of water.",
     "leak": "Water around the base usually means the wax ring under the toilet has failed, especially if the toilet "
             "rocks: it has to be lifted and reset on a new wax ring, a cheap part and a manageable DIY job. First "
             "rule out condensation or a drip from the supply line or tank bolts, which you can fix by tightening "
             "the connection or replacing the washers.",
     "buy": "Measure the rough-in first, the distance from the wall to the center of the floor bolts (usually "
            "12 inches), so the new toilet fits. Then choose comfort height (about 17 to 19 inches) if anyone "
            "has bad knees, an elongated bowl for comfort or a round one for a small bathroom, and a WaterSense "
            "model using 1.28 gallons or less per flush; a high MaP score means it clears well."},
    {"id": "faucet", "names": ["faucet", "kitchen faucet", "bathroom faucet", "mixer tap", "shower faucet"],
     "problems": "A dripping faucet usually needs a new washer, O-ring or cartridge, a weak or sputtering stream "
                 "usually means a clogged aerator (unscrew it and soak it in vinegar), and a leak around the handle "
                 "or base means worn O-rings. Turn off the valves under the sink before taking it apart, and bring the "
                 "old part to the hardware store to match it.",
     "lifespan": "A good faucet usually lasts about 15 to 20 years, and the cartridge or washers inside can be "
                 "replaced for a few dollars when it starts dripping. Replace the whole faucet if the body is "
                 "corroded, it leaks from the base, or parts are no longer available.",
     "clean": "Wipe faucets with a soft cloth and warm soapy water, and for hard water spots wrap the faucet in a "
              "vinegar-soaked cloth for 15 to 30 minutes, then rinse and buff dry. Soak the aerator in vinegar now "
              "and then to clear mineral build-up, and skip abrasive scrubbers on brushed or matte finishes."},
    {"id": "garage_door", "names": ["garage door", "garage door opener", "garage doors"],
     "problems": "If a garage door won't close, the safety sensors near the floor are usually dirty or out of line, "
                 "so wipe them and adjust them until both lights are steady. If it won't open, check the opener's "
                 "power, the remote's batteries and that the manual release isn't pulled; leave broken springs or "
                 "cables to a pro, since they're under dangerous tension.",
     "lifespan": "A garage door opener usually lasts about 10 to 15 years, and the door itself 15 to 30 years "
                 "depending on the material. The springs wear out first, typically after about 10,000 cycles or "
                 "7 to 10 years, and replacing them is a job for a pro."},
    {"id": "generator", "names": ["generator", "portable generator", "standby generator", "home generator",
                                  "whole house generator", "backup generator"],
     "not": ["random", "password", "name generator", "code", "python", "function", "image generator", "ai", "qr",
             "online", "website", "word generator", "idea generator", "text generator", "van de graaff"],
     "care": "Run a portable generator for 20 to 30 minutes every month or two so it's ready, change the oil after the "
             "first few hours and then every 50 to 100 hours, and add stabilizer to the fuel or run it dry before "
             "storing it. A standby generator tests itself weekly but still needs a yearly service; always run a "
             "portable one outdoors, at least 20 feet (6 m) from doors and windows.",
     "problems": "If a generator won't start, check the fuel first (old gas is the usual culprit), then the choke, "
                 "the oil level (many shut off when it's low), the fuel valve and the spark plug. If it runs but gives "
                 "no power, reset the breaker on the generator, and one that surges usually has a carburetor gummed up "
                 "by stale fuel.",
     "lifespan": "A portable generator usually lasts about 1,000 to 2,000 running hours, which is often 10 to "
                 "15 years of occasional use, and a standby generator 20 to 30 years or about 10,000 to 30,000 "
                 "hours with yearly servicing. Fresh fuel and regular oil changes are what make the difference.",
     "buy": "Add up the watts of what you need in an outage (fridge, furnace fan, sump pump, lights) plus about "
            "20 percent: 3,000 to 5,000 watts covers the essentials and 7,500 or more can run a well pump or "
            "central air. An inverter generator is quieter and safe for electronics, dual-fuel runs on gas or "
            "propane, and a standby generator starts by itself; budget for a transfer switch installed by an "
            "electrician."},
    {"id": "septic", "names": ["septic tank", "septic system", "septic"],
     "care": "Have the tank pumped and inspected every three to five years, spread out laundry and other heavy water "
             "use, and flush only toilet paper: no wipes, grease, paint or harsh chemicals. Keep cars off the drain "
             "field, and plant only grass over it so roots don't clog the pipes.",
     "problems": "Signs of septic trouble are slow drains all over the house, gurgling pipes, sewage smells, soggy "
                 "ground or extra-green grass over the drain field, and backups into the lowest drains. Cut back on "
                 "water and call a septic service, since a tank overdue for pumping is the usual cause and a failed "
                 "drain field is very expensive.",
     "lifespan": "A concrete septic tank usually lasts about 40 years or more, plastic and fiberglass tanks "
                 "around 30 to 40, and the drain field about 20 to 30 years. Pumping every three to five years "
                 "and keeping grease, wipes and chemicals out of it is what makes it last."},
    {"id": "pool", "names": ["pool", "swimming pool", "above ground pool", "inground pool", "in ground pool",
                             "backyard pool"],
     "not": ["pool table", "pool cue", "car pool", "carpool", "pool party", "gene pool", "pool noodle", "office pool",
             "betting pool", "playing pool", "pool hall", "shoot pool", "billiards", "hotel pool", "public pool",
             "lap pool", "pool shark", "motor pool", "talent pool", "swimming lessons", "pool at the gym"],
     "care": "Test the water two or three times a week, keeping free chlorine at about 1 to 3 ppm and pH around 7.4 to "
             "7.6. Skim leaves and empty the skimmer baskets often, brush and vacuum weekly, run the pump about 8 "
             "hours a day, clean or backwash the filter when its pressure is 8 to 10 psi above normal, and shock the "
             "pool after heavy use or storms.",
     "problems": "Green or cloudy water usually means low chlorine or poor filtration, so test and balance the water, "
                 "shock it and run the filter around the clock until it clears. A pump that loses prime often has a "
                 "low water level or an air leak at the lid, and stinging eyes or a strong chlorine smell actually "
                 "mean too little free chlorine, not too much.",
     "clean": "Skim the surface and empty the skimmer and pump baskets, then brush the walls, steps and waterline and "
              "vacuum the floor. Clean or backwash the filter, check the chlorine and pH, and shock it if the water "
              "looks dull; doing this weekly keeps algae away."},
    {"id": "hot_tub", "names": ["hot tub", "jacuzzi", "outdoor spa"],
     "not": ["hot tub time machine"],
     "care": "Test the water two or three times a week, keeping the sanitizer (chlorine or bromine at 3 to 5 ppm) and "
             "pH (7.4 to 7.6) in range, and shock it weekly. Rinse the filter every couple of weeks and deep-clean it "
             "monthly, keep the cover on when you're not using it, and drain, clean and refill the tub every three "
             "to four months.",
     "problems": "Cloudy or foamy hot tub water usually means low sanitizer, a dirty filter or soap and lotion "
                 "residue, so clean the filter, shock it and balance the pH. If it isn't heating, check the breaker, "
                 "the water level and the filter, since a clogged one trips the flow sensor; error codes on the "
                 "panel point to the specific part.",
     "clean": "Every three to four months, run a line flush product through the jets, drain the tub, wipe the shell "
              "with a non-foaming spa cleaner and soak the filter in filter cleaner before refilling. In between, "
              "wipe the waterline, rinse the filter every couple of weeks and clean the cover with mild soap.",
     "lifespan": "A well-made hot tub usually lasts about 10 to 20 years, and cheaper inflatable or "
                 "plug-and-play models closer to 5. Keeping the water balanced, the cover on and the filter "
                 "clean protects the heater, pumps and shell, which are the parts that fail.",
     "buy": "Decide first between a plug-and-play or inflatable tub, which runs on a normal outlet and costs "
            "less, and a hardwired acrylic tub, which heats faster and lasts 15 to 20 years. Then look for good "
            "insulation and a thick locking cover, which keep running costs down, enough seats for your "
            "household and an easy filter system, and make sure the deck or patio can take its weight when "
            "full."},
    {"id": "sprinklers", "names": ["sprinkler system", "irrigation system", "lawn sprinklers", "sprinkler heads"],
     "care": "Each spring, turn the water on slowly, run every zone and look for broken or tilted heads, clogged "
             "nozzles and leaks, and aim the heads at the lawn rather than the driveway. Adjust the controller's "
             "schedule with the seasons, water early in the morning, and before the first frost have the lines blown "
             "out so they don't crack.",
     "problems": "Low pressure in one zone often means a broken head or a leak in that line, so look for soggy spots or "
                 "geysers. A zone that won't turn on usually has a bad valve solenoid or a wiring fault, one that "
                 "won't shut off has debris in its valve, and dry patches mean a clogged or misaligned head."},
    {"id": "electrical", "names": ["electrical system", "electrical panel", "electric panel", "breaker panel",
                                   "breaker box", "fuse box", "circuit breaker panel", "electrical wiring",
                                   "house wiring", "home wiring", "wiring", "electrics", "electricals"],
     "not": ["car", "cars", "truck", "boat", "rv", "guitar", "amp", "brain", "nervous system"],
     "care": "Find your breaker panel and label every breaker, then look it over every six months or so for scorch "
             "marks, rust, a buzzing sound or a breaker that feels warm or trips often. Press the test and reset "
             "buttons on the GFCI outlets in the kitchen, bathrooms, garage and outdoors once a month, don't run "
             "extension cords as permanent wiring or overload outlets, and have a licensed electrician inspect an "
             "older home's wiring every 5 to 10 years.",
     "problems": "Warning signs worth calling an electrician about are breakers that trip often, flickering or "
                 "dimming lights, outlets or switch plates that feel warm, spark or buzz, a burning smell, and "
                 "two-prong outlets or aluminum wiring in an older home. A single dead outlet is often just a tripped "
                 "GFCI elsewhere on the circuit, so press reset on the GFCI outlets nearby first.",
     "lifespan": "Copper wiring usually lasts 50 to 70 years and a breaker panel about 25 to 40, while old fuse boxes "
                 "and panels from brands like Federal Pacific or Zinsco should be replaced sooner. If your home is "
                 "over 40 years old, an inspection by a licensed electrician will tell you whether it needs "
                 "updating."},
]
