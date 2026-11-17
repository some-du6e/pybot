"""Getting around under your own power or close to it: bicycles, e-bikes, e-scooters, walking.
Exercise asks with no travel in them ("Is cycling good cardio?") belong to the fitness entries."""

_FITNESS = [r"exercise|workout|work out|calories|lose weight|weight loss|fitness|cardio|muscles?|toned|gym|training plan"
            r"|endurance|hiit|spin class\w*|indoor|hobby|hobbies"]
_COMMUTE = [r"to work|to school|to class|to the office|to campus|commut\w*|errands|around (town|the city)|get around|getting around"
            r"|instead of (driving|the car|the bus|the train)|in traffic|bike lanes?|on the road"]

MODES = [
    {"id": "bicycle",
     "etiquette": "Ride with traffic, pass other cyclists and walkers on the left with a ring of your bell or a quick 'on "
                  "your left', and give pedestrians priority on shared paths. Signal turns, don't block crosswalks at red "
                  "lights, and lock your bike where it won't block sidewalks or doors.",
     "pets": "Small dogs can ride in a secure front basket or a rear carrier made for pets, and bigger dogs in a dog bike "
             "trailer; get them used to it slowly, and use a harness, never a collar, to clip them in. Running a dog "
             "alongside the bike is only for fit, well-trained dogs on quiet paths, with a proper bike leash.",
     "incentives": "Many employers and governments encourage cycling: the UK's Cycle to Work scheme saves about 25 to 40% "
                   "on a bike through salary sacrifice, many employers offer secure bike parking, showers or cash "
                   "stipends, and some US states and cities run rebates for e-bikes. Ask your HR team what your workplace "
                   "offers.",
     "keywords": ["bike", "bikes", "bicycle", "bicycles", "bicycling", "cycling", "biking", "cyclist", "cyclists", "cycle",
                  "citi"],
     "names": [r"bikes?", r"bicycl\w*", r"cycling", r"biking", r"cyclists?",
               r"(i|we|to|and|or|you|they) cycl(e|ed) (to|into|around|home|in|on|across|along|up|down|every|each|daily|more|safely)", r"(by|on a|ride a|riding a) cycle",
               r"citi ?bikes?"],
     "not": [r"(exercise|stationary|spin|spinning|indoor|air|assault|peloton|recumbent exercise) (bike|bikes|cycling|cycle)",
             r"peloton", r"mountain bik\w*", r"bmx", r"tour de france", r"(cycling|bike) (race|races|racing|team|teams|shorts"
             r"|jersey|jerseys|class|classes)", r"bike (rack|racks) (for|on) (my|the|a) car", r"(water|dirt) bikes?",
             r"(water|life|menstrual|sleep|wash|business|carbon|nitrogen|rock|moon|lunar|news|product|economic|vicious) cycles?"],
     "unless": _FITNESS, "unless_ok": _COMMUTE,
     "carried": True,
     "safety": "Cycling is reasonably safe, and the health benefits far outweigh the risks. Wear a helmet, use bright front "
               "and rear lights day and night, ride with traffic in a straight line about a car door's width from parked "
               "cars, signal your turns, and stay out of trucks' blind spots at junctions. Quiet streets and bike lanes "
               "make the biggest difference.",
     "pros_cons": "Pros: cycling is cheap, healthy and, for trips under about 5 miles (8 km), often the fastest way across "
                  "a city, with no traffic jams or parking to pay for. Cons: the weather, arriving sweaty, the risk of "
                  "theft, and riding in heavy traffic where there are no bike lanes.",
     "downsides": "The main downsides of cycling are the weather, arriving sweaty (so you want somewhere to change), the "
                  "risk of theft, and riding in heavy traffic where there are no bike lanes. Hills and heavy loads are "
                  "hard work too, though an e-bike or panniers help.",
     "first_time": "Plan a route on quiet streets and bike lanes using the cycling layer in Google Maps, and try it on a "
                   "weekend first. Check your tires, brakes and chain, fit front and rear lights, carry a lock, a pump "
                   "and a spare tube, and use a rack or pannier instead of a heavy backpack. Start with a couple of days "
                   "a week.",
     "tips": "Ride predictably in a straight line, signal your turns and make eye contact with drivers at junctions, and "
             "keep your lights on even in daytime. Pump your tires to the pressure printed on the sidewall, lock the frame "
             "and back wheel with a U-lock, and keep a rain jacket in your bag.",
     "cost": "A decent new commuter or hybrid bike costs about $400 to $1,000, and a good used one $150 to $400. Budget "
             "about $100 to $200 a year for tune-ups, tires and brake pads, plus around $100 for a helmet, lights and a "
             "good lock.",
     "gear": "The essentials are a helmet, a white front light and a red rear light, a solid U-lock, a bell, and a small "
             "pump and spare tube. For commuting, fenders and a rear rack with panniers keep you and your things clean "
             "and dry, and a bright or reflective jacket helps drivers see you.",
     "security": "Use a solid U-lock or D-lock through the frame and back wheel to a fixed bike rack, and add a cable for "
                 "the front wheel if it's quick-release. Lock up in busy, well-lit spots, take lights and bags with you, "
                 "register the serial number (on Bike Index, for example), and bring the bike inside overnight.",
     "storage": "Keep a bike indoors or in a dry garage or shed, off the floor on a wall hook or vertical stand if space is "
                "tight; turning the handlebars sideways slims it for a hallway. Before a winter break, clean it, lube the "
                "chain so nothing rusts, and top the tires up every month or so.",
     "weather": "Cycling in the rain is fine with fenders, a waterproof jacket and pants, and bright lights. Brake earlier "
                "and more gently, since wet brakes take longer to bite, take corners slowly, and avoid painted lines, "
                "metal covers and wet leaves. In snow or ice, wider or studded tires at lower pressure help a lot.",
     "kids": "Babies can ride in a child bike seat or trailer once they can sit up well and wear a helmet, usually from "
             "about 12 months. Most kids learn to ride on their own between 4 and 6, and starting on a balance bike from "
             "about age 2 makes it much easier, with no training wheels needed.",
     "rules": "In most places cyclists follow the same traffic laws as drivers: ride with traffic, stop at red lights and "
              "stop signs, and use a white front light and red rear light at night. Sidewalk riding is allowed in some "
              "cities and banned in others (often downtown), and many US states require helmets for riders under 16 or "
              "18, while Australia requires them at every age.",
     "eco": "Cycling is about the greenest way to travel: even counting the bike's manufacture and the extra food you eat, "
            "it emits around 21 g of CO2 per km, versus roughly 270 g for a car. Swapping short car trips for the bike is "
            "one of the easiest climate wins.",
     "learn": "Adults can learn to ride in a few sessions: lower the saddle so both feet touch the ground, take the pedals "
              "off and scoot along to practice balancing, then refit the pedals and push off on a gentle grassy slope. "
              "Look ahead, not down, and practice braking gently before you ride anywhere busy.",
     "history": "The first bicycle was Karl Drais's pedal-less 'running machine' of 1817, which riders pushed along with "
                "their feet. Pedals on the front wheel arrived in the 1860s, and John Kemp Starley's chain-driven 'safety "
                "bicycle' of 1885, with two equal wheels, set the design we still ride today.",
     "records": {
         "fastest": "The fastest speed ever ridden on a bicycle is 296 km/h (183.9 mph), by Denise Mueller-Korenek in 2018, "
                    "pedaling in the slipstream of a car. Without help, the record is 144 km/h (89.6 mph) in a streamlined "
                    "recumbent, while Tour de France riders average about 40 km/h (25 mph)."}},

    {"id": "e_bike",
     "incentives": "Many US states and cities offer e-bike rebates, often a few hundred dollars and more for lower-income "
                   "buyers (Colorado, Denver and California have run popular programs), and in the UK the Cycle to Work "
                   "scheme covers e-bikes, saving about 25 to 40% through salary sacrifice. Check your state energy "
                   "office, city or utility for current programs.",
     "maintenance": "An e-bike needs regular bike care plus some battery care: keep the tires pumped, clean and lube the "
                    "chain every couple of weeks of riding, and check the brake pads often, since the extra weight and "
                    "speed wear them faster. Get a shop tune-up about once a year, and never pressure-wash the motor or "
                    "battery.",
     "keywords": ["ebike", "ebikes", "electric", "pedelec", "pedelecs", "pedal"],
     "names": [r"e ?bikes?", r"e bicycles?", r"electric (bike|bikes|bicycle|bicycles)", r"pedal assist\w*", r"pedelecs?"],
     "not": [r"(exercise|stationary|spin|peloton) (e bike|bike)"],
     "carried": True,
     "benefits": "An e-bike flattens hills and headwinds, so you arrive without sweating, ride farther (often 20 to 50 "
                 "miles per charge) and keep up with traffic more easily. You still get exercise, it costs pennies to "
                 "charge, and it can replace a lot of car trips for commuting and errands.",
     "worth": "For most commuters, yes: if your ride is 3 to 15 miles or hilly, an e-bike can replace a lot of car or "
              "transit trips and pay for itself within a year or two in gas, parking or fares. A reliable one costs about "
              "$1,000 to $3,000, and a charge costs a few cents.",
     "cost": "Decent e-bikes cost about $1,000 to $3,000, with budget models under $1,000 and premium mid-drive bikes "
             "$3,000 to $6,000. A full charge costs only a few cents, but plan on a new battery ($400 to $800) after about "
             "3 to 5 years, and a good lock, since e-bikes are theft targets.",
     "rules": "In the US, most states use three e-bike classes: Class 1 (pedal assist up to 20 mph), Class 2 (throttle up "
              "to 20 mph) and Class 3 (pedal assist up to 28 mph, often 16 and older with a helmet), and none needs a "
              "license or registration. In the UK and EU, e-bikes are limited to 250 W and 25 km/h (15.5 mph) of assist; "
              "faster ones count as mopeds.",
     "safety": "E-bikes are about as safe as regular bikes, but they're heavier and faster, so brake earlier, take corners "
               "slower, and remember that drivers often misjudge your speed. Wear a helmet and use lights, and for battery "
               "safety charge with the original charger, away from exits, and never use a damaged battery.",
     "range": "Most e-bikes go about 20 to 60 miles (30 to 100 km) on a charge, depending on the battery size, assist "
              "level, hills, wind and your weight. Riding in eco mode stretches it, and a full charge usually takes 3 to 6 "
              "hours.",
     "charging": "A full e-bike charge usually takes 3 to 6 hours from a regular outlet. Use the original charger, charge "
                 "on a hard surface away from anything flammable and away from exits, and unplug it when it's full rather "
                 "than leaving it overnight; never charge a damaged or swollen battery.",
     "battery": "An e-bike battery usually lasts 3 to 5 years, or about 500 to 1,000 full charges, before it holds "
                "noticeably less, and each charge typically gives 20 to 60 miles. A replacement costs about $400 to $800; "
                "to make yours last, keep it between about 20 and 80% day to day and store it half charged somewhere cool.",
     "insurance": "Most places don't require insurance for a standard e-bike (in the US, Class 1 to 3 bikes need no "
                  "license, registration or insurance), but it's worth covering an expensive one against theft and "
                  "accidents, either on your home or renters policy or with specialist bike insurance.",
     "downsides": "E-bikes are pricey ($1,000 to $3,000 for a good one), heavy at 20 to 30 kg (45 to 65 lb) if you have to "
                  "carry one upstairs, and popular with thieves. The battery needs replacing every few years, and some "
                  "trails and paths restrict them.",
     "first_time": "Start in the lowest assist level in a quiet spot to get used to the push, and pedal smoothly rather "
                   "than stamping on the pedals. Brake earlier than on a regular bike since it's heavier and faster, shift "
                   "gears as usual, and charge after rides so you start each one with a full battery.",
     "weather": "Most e-bikes handle rain and winter fine, since they're built to be water-resistant: avoid deep puddles "
                "and pressure washers, and dry the bike after wet rides. In the cold, store and charge the battery "
                "indoors, expect less range, and fit wider or studded tires for snow and ice.",
     "speed": "In the US, e-bikes assist up to 20 mph (Class 1 and 2) or 28 mph (Class 3), and in the UK and EU up to "
              "25 km/h (15.5 mph); you can pedal faster, but the motor stops helping. Speed pedelecs that assist up to "
              "45 km/h are treated as mopeds in Europe.",
     "eco": "E-bikes are one of the greenest ways to get around: per mile they produce a tiny fraction of a car's CO2, and "
            "their small batteries need far less material than an electric car's. The big savings come from the car trips "
            "they replace.",
     "how_it_works": "An e-bike has a battery, a motor in the wheel hub or between the pedals, and a sensor that adds power "
                     "as you pedal; some also have a throttle. You pick an assist level, and the motor helps up to a set "
                     "speed, usually 20 mph in the US or 25 km/h in Europe.",
     "security": "E-bikes are a top target for thieves, so use a heavy U-lock through the frame and back wheel plus a chain "
                 "or cable for the front, lock up to something solid in a busy, well-lit spot, and take the battery and "
                 "display with you. A hidden GPS tracker and insurance are worth it for an expensive bike.",
     "storage": "Store an e-bike somewhere dry, and look after the battery: if you won't ride for a few weeks, leave it "
                "about 40 to 70% charged, keep it indoors away from freezing cold and heat, and top it up every month or "
                "two. Clean and lube the chain before a long break.",
     "kids": "Many US states set a minimum age of 16 for Class 3 e-bikes, and helmets are often required for young riders, "
             "while Class 1 e-bikes are usually fine for teens. For kids, pick a smaller, lower-powered model and make "
             "sure they ride a regular bike confidently first."},

    {"id": "e_scooter",
     "etiquette": "Ride in bike lanes or on the road where allowed, not on sidewalks, give pedestrians plenty of room, and "
                  "slow down in crowds. When you're done, park a shared scooter upright at a rack or the curb edge, never "
                  "blocking a sidewalk, ramp or doorway, and ride solo, since scooters are built for one.",
     "maintenance": "Check the tire pressure weekly (or look for damage on solid tires), test both brakes before you ride, "
                    "and tighten the folding latch and stem bolts if anything wobbles. Wipe it down instead of hosing it, "
                    "keep it out of heavy rain, and charge it regularly rather than running the battery flat.",
     "keywords": ["scooter", "scooters", "escooter", "escooters", "electric", "lime", "bird"],
     "names": [r"e ?scooters?", r"electric (kick )?scooters?", r"(lime|bird|voi|tier|dott|spin) scooters?",
               r"scooter ?shar(e|ing)", r"(shared|rental|rented) scooters?", r"scooters?"],
     "not": [r"mobility scooters?", r"(?<!electric )(kick|kids|kid|toddler|children s|childrens|razor|3 wheel|three wheel|knee) scooters?",
             r"scooter (for|to) (my|a) (kid|son|daughter|child|toddler)"],
     "carried": True,
     "safety": "E-scooters are reasonably safe if you ride carefully, but they cause more injuries per trip than bikes, "
               "mostly head injuries and broken bones from falls when the small wheels hit potholes, curbs or wet patches. "
               "Wear a helmet, ride in bike lanes, keep both hands on the bars, slow down on rough or wet ground, and "
               "never ride after drinking.",
     "gear": "Wear a helmet every ride: head injuries are the most common serious e-scooter injury, and many places, "
             "including California, require one for riders under 18. Add front and rear lights for dusk, closed shoes, "
             "gloves for grip, and bright or reflective clothing so drivers see you.",
     "rules": "It depends on where you live: most US cities allow e-scooters in bike lanes and on streets but not on "
              "sidewalks, cap speeds around 15 to 20 mph, and set a minimum age of 16 or 18 for rentals. In the UK, "
              "private e-scooters are only legal on private land, while rental scooters are allowed in trial areas, so "
              "check your city's website.",
     "cost": "A good commuter e-scooter costs about $300 to $1,000, with popular picks like Segway Ninebot and Xiaomi in "
             "the middle, and charging costs pennies. Shared scooters like Lime and Bird usually charge about $1 to "
             "unlock plus 30 to 50 cents a minute, so a 10-minute ride is roughly $4 to $6.",
     "benefits": "E-scooters are cheap, quick and fun for trips of 1 to 5 miles: no sweat, no parking hassle, and many fold "
                 "up so you can carry them onto a train or under a desk. They cost pennies to charge and produce no "
                 "exhaust.",
     "downsides": "E-scooters' small wheels handle potholes, curbs and wet roads poorly, so falls are common, and range is "
                  "limited to roughly 10 to 25 miles. Rules restrict where you can ride, they're awkward with bags, and "
                  "they're easy to steal.",
     "first_time": "Start in an empty parking lot: stand with one foot in front of the other, kick off, then press the "
                   "throttle gently. Brake early using both brakes, keep your knees slightly bent over bumps, look ahead "
                   "rather than down, and practice turning and stopping before riding in traffic. Always wear a helmet.",
     "weather": "Avoid riding an e-scooter in heavy rain: most are only splash-resistant, water can damage the electrics, "
                "and wet roads, painted lines and metal covers get slippery for small wheels. In light rain, slow down, "
                "brake early and gently, and dry the scooter off afterwards.",
     "speed": "Most e-scooters top out around 15 to 20 mph (25 to 32 km/h); shared scooters are usually capped at about "
              "15 mph and slower in busy areas, and much of Europe limits them to 20 to 25 km/h. Performance models go "
              "much faster but are rarely street-legal.",
     "range": "Most commuter e-scooters go about 10 to 25 miles (15 to 40 km) on a charge, and long-range models 40 miles "
              "or more. Cold weather, hills, a heavier rider and full-speed riding all cut that, so count on about "
              "two-thirds of the advertised range.",
     "kids": "Most shared e-scooters require riders to be 16 or 18 with a license or ID, and many places set a minimum age "
             "for private ones too. For younger kids, choose a kids' e-scooter with a low top speed, around 10 mph, and "
             "make sure they always wear a helmet.",
     "charging": "Most e-scooters take 4 to 8 hours to charge fully from a regular outlet. Use the original charger, "
                 "charge on a hard surface away from anything flammable, and unplug it once it's full rather than leaving "
                 "it charging unattended overnight.",
     "battery": "An e-scooter battery usually lasts 2 to 4 years, or about 300 to 800 full charges, and each charge "
                "typically gives 10 to 25 miles. To make it last, avoid running it flat, charge with the original "
                "charger, and store it half charged and indoors when it's cold.",
     "security": "Lock your e-scooter to something solid with a U-lock or heavy chain through the frame, not just the "
                 "folding stem, and bring it inside when you can. Many scooter apps let you lock the motor and track it by "
                 "GPS, and noting the serial number helps if it's stolen.",
     "eco": "E-scooters produce no exhaust and use very little electricity, so replacing car trips with them cuts "
            "emissions a lot. Early shared scooters were less green because they wore out fast and were collected by vans, "
            "but sturdier models with swappable batteries have improved that."},

    {"id": "walking",
     "keywords": ["walk", "walking", "foot", "pedestrian", "pedestrians", "walkable"],
     "names": [r"walk(ing|s)? (to|from) (work|school|class|classes|the office|my office|the station|the bus stop|campus|uni"
               r"|university)", r"walk(ing)? (commute|commuting)", r"walking (route|routes)", r"on foot", r"walk instead"],
     "weather": "For walking in the rain, a waterproof jacket with a hood beats an umbrella in the wind, and waterproof "
                "shoes with good grip make a big difference. In snow and ice, take short, flat-footed steps, stick to "
                "cleared paths, and add slip-on ice cleats to your shoes.",
     "gear": "Comfortable, supportive shoes matter most (you can change into work shoes at the office), plus a light "
             "backpack instead of a shoulder bag, a rain jacket, and something bright or reflective for dark mornings and "
             "evenings."},
]
