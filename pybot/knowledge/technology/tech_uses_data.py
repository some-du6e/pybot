"""How technologies are used, overall and by field, for pybot/modules/tech_uses.py. No ENTRIES, so the
knowledge module skips this file. NAMES and FIELDS are regex alternatives on normalized text, tried in order:
specific technologies before "technology" itself, and "home" last among fields."""

NAMES = [
    ("printing3d", [r"3d print\w*", r"3 d print\w*", r"additive manufacturing"]),
    ("vr", [r"virtual reality", r"vr", r"metaverse"]),
    ("ar", [r"augmented reality", r"mixed reality"]),
    ("iot", [r"internet of things", r"iot", r"connected devices", r"smart sensors"]),
    ("blockchain", [r"blockchains?", r"block chains?", r"distributed ledgers?"]),
    ("drones", [r"drones?", r"uavs?", r"unmanned aerial vehicles?"]),
    ("robots", [r"robots?", r"robotics", r"robotic"]),
    ("wearables", [r"wearables?", r"smartwatch\w*", r"smart watch\w*", r"fitness trackers?", r"smart glasses"]),
    ("gps", [r"gps", r"satellite navigation", r"sat nav"]),
    ("cloud", [r"cloud computing", r"cloud services?", r"the cloud"]),
    ("ai", [r"artificial intelligence", r"ai", r"machine learning", r"deep learning", r"generative ai", r"chatgpt"]),
    ("technology", [r"technology", r"technologies", r"tech"]),
]

FIELDS = [
    ("health", [r"health ?care", r"medicine", r"medical", r"hospitals?", r"doctors?", r"nurs(?:e|es|ing)",
                r"patients?", r"surgery", r"surgeons?", r"clinics?", r"health", r"dentist\w*", r"pharma\w*"]),
    ("agriculture", [r"agricultur\w*", r"farming", r"farms?", r"farmers?", r"crops?", r"livestock"]),
    ("education", [r"education\w*", r"schools?", r"classrooms?", r"teach\w*", r"students?", r"universit(?:y|ies)",
                   r"colleges?", r"learning"]),
    ("manufacturing", [r"manufactur\w*", r"factor(?:y|ies)", r"assembly lines?", r"production lines?",
                       r"industrial", r"warehouses?"]),
    ("finance", [r"finance", r"financial", r"banking", r"banks?", r"insurance", r"accounting", r"stock market",
                 r"payments?"]),
    ("transport", [r"transport\w*", r"logistics", r"shipping", r"deliver(?:y|ies)", r"supply chains?", r"cars?",
                   r"driving", r"aviation", r"airlines?", r"traffic", r"trucks?", r"trucking"]),
    ("construction", [r"construction", r"architecture", r"architects?", r"engineering", r"building sites?",
                      r"infrastructure"]),
    ("sports", [r"sports?", r"athletes?", r"athletics", r"football", r"soccer", r"basketball", r"tennis",
                r"baseball", r"cricket", r"coaches", r"coaching", r"olympics"]),
    ("business", [r"business(?:es)?", r"retail", r"retailers?", r"marketing", r"customer service", r"offices?",
                  r"workplaces?", r"companies", r"e ?commerce", r"human resources"]),
    ("home", [r"homes?", r"households?", r"everyday life", r"daily life", r"our lives", r"day to day"]),
]

# Gadgets whose plain "what is it used for?" is the devices module's purpose answer.
GADGETS = frozenset(["wearables"])

KEYWORDS = ["ai", "artificial", "machine", "deep", "generative", "chatgpt", "vr", "virtual", "metaverse",
            "augmented", "mixed", "iot", "internet", "connected", "smart", "blockchain", "blockchains", "block",
            "distributed", "drone", "drones", "uav", "uavs", "unmanned", "robot", "robots", "robotics", "robotic",
            "wearable", "wearables", "smartwatch", "smartwatches", "fitness", "gps", "satellite", "sat", "cloud",
            "technology", "technologies", "tech", "3d", "additive"]

USES = {
    "ai": {
        "general": "AI is used across most industries: in healthcare to read scans and spot disease early, in banking "
                   "to flag fraud, in shops and streaming to recommend products and shows, in factories to predict "
                   "machine breakdowns, on farms to monitor crops, in cars for driver assistance, and in offices for "
                   "chatbots, customer service and writing help.",
        "health": "In healthcare, AI reads X-rays, mammograms and eye scans to flag problems like cancer early, "
                  "sometimes as accurately as specialists, predicts which patients are at risk of getting sicker, "
                  "speeds up drug discovery (DeepMind's AlphaFold predicts protein structures), and drafts doctors' "
                  "notes from recorded visits so they can spend more time with patients.",
        "education": "In education, AI powers tutoring apps that adapt to each student's level, such as Khan "
                     "Academy's Khanmigo and Duolingo, gives instant feedback on writing and math, helps teachers "
                     "plan lessons, write quizzes and grade faster, and flags students who are falling behind. "
                     "Schools are still setting rules for chatbots and homework.",
        "agriculture": "On farms, AI studies drone and satellite images to spot pests, disease and dry patches early, "
                       "guides robots and smart sprayers that treat only the weeds (John Deere's See & Spray), "
                       "predicts yields and planting times from weather data, and watches livestock health with "
                       "sensors and cameras.",
        "finance": "In finance, AI flags fraudulent card payments in real time, scores loan and credit applications, "
                   "runs a large share of stock trading, powers banking chatbots and robo-advisors like Betterment "
                   "that manage investments, and screens transactions for money laundering.",
        "business": "Businesses use AI for customer-service chatbots, personalized product recommendations and "
                    "marketing, forecasting sales and stock, screening job applications, drafting emails and reports "
                    "with tools like ChatGPT and Microsoft Copilot, and finding trends in data far faster than "
                    "people could.",
        "transport": "In transportation, AI runs driver-assistance features like lane keeping and automatic braking, "
                     "self-driving taxis such as Waymo, navigation apps that predict traffic and reroute you, airline "
                     "pricing and scheduling, and delivery route planning that saves fuel and time.",
        "manufacturing": "In manufacturing, AI predicts when machines will break down so they're fixed first, "
                         "inspects products with cameras to catch defects, guides robots on assembly lines, and "
                         "tunes supply chains and energy use. It's the heart of what's called smart factories, or "
                         "Industry 4.0.",
    },
    "vr": {
        "general": "Beyond gaming, virtual reality is used in education for virtual field trips and science labs, in "
                   "healthcare for surgeon training, pain relief and therapy for phobias and PTSD, for job training "
                   "of pilots, soldiers and factory workers, in real estate and architecture for virtual tours, and "
                   "for remote meetings and social events.",
        "education": "In education, VR takes students on virtual field trips to ancient Rome, the ocean floor or "
                     "inside the human body, lets them run experiments in safe virtual labs such as Labster's, and "
                     "helps them practise skills like public speaking. It makes abstract topics vivid and "
                     "memorable.",
        "health": "In healthcare, VR trains surgeons and nurses on realistic simulations, distracts patients from "
                  "pain during burn care, injections or childbirth, treats phobias, anxiety and PTSD through "
                  "controlled exposure therapy, and turns stroke and injury rehab exercises into games.",
        "business": "Companies use VR mostly for training: Walmart has trained staff for busy holiday shopping days, "
                    "airlines and armed forces run flight and combat simulators, and factories and energy firms "
                    "rehearse dangerous jobs safely. It's also used for virtual meetings, product design reviews and "
                    "property tours.",
    },
    "ar": {
        "general": "Augmented reality overlays digital images on the real world through a phone or glasses. It's "
                   "used to preview furniture in your room (IKEA Place), try on glasses and makeup, show walking "
                   "directions in Google Maps, play games like Pokemon Go, guide factory and repair workers with "
                   "step-by-step instructions, and help surgeons see scans during operations.",
    },
    "wearables": {
        "general": "Wearables show up across industries: in healthcare, smartwatches and patches track patients' heart "
                   "rate, oxygen and glucose remotely; in factories and warehouses, smart glasses show workers "
                   "hands-free instructions and exoskeletons ease lifting; in sports, GPS vests track athletes' "
                   "workload; and in construction and mining, smart helmets and badges detect falls, fatigue and gas.",
        "health": "In healthcare, wearables let doctors monitor patients at home: smartwatches flag irregular heart "
                  "rhythms like atrial fibrillation, continuous glucose monitors like the Dexcom and FreeStyle Libre "
                  "track blood sugar for people with diabetes, and patches and rings record heart rate, oxygen and "
                  "sleep, catching warning signs early.",
        "sports": "In sports, teams strap GPS vests from companies like Catapult on players to track distance, speed "
                  "and workload, use heart-rate straps and Whoop bands to manage recovery and avoid injury, and use "
                  "smart insoles and motion sensors to analyze running and jumping technique.",
        "manufacturing": "In factories, warehouses and construction, workers wear smart glasses like RealWear that "
                         "show instructions and let remote experts see what they see, exoskeletons that take strain "
                         "off backs and shoulders, and smart badges or helmets that detect falls, fatigue and "
                         "dangerous gases. Warehouse staff use wrist scanners to pick orders faster.",
    },
    "drones": {
        "general": "Drones are used for aerial photos and filming, deliveries of parcels and medical supplies "
                   "(Zipline flies blood to clinics in Rwanda and Ghana), crop spraying and monitoring on farms, "
                   "inspecting bridges, power lines and roofs, mapping and surveying, search and rescue, "
                   "firefighting, wildlife counts and military reconnaissance.",
        "agriculture": "On farms, drones map fields with special cameras that reveal stressed or diseased plants "
                       "before they're visible to the eye, spray pesticides and fertilizer precisely, count "
                       "livestock and check irrigation, saving farmers time, chemicals and water.",
        "transport": "For deliveries, companies like Zipline, Wing (owned by Google's parent Alphabet) and Amazon "
                     "Prime Air fly small packages, food and medicines to homes, and Zipline has flown blood and "
                     "vaccines to remote clinics since 2016. Drones also inspect railways and roads and help "
                     "monitor traffic.",
        "construction": "In construction and engineering, drones survey and map sites in minutes, track progress with "
                        "regular aerial photos, measure stockpiles, and inspect roofs, bridges, wind turbines and "
                        "power lines without scaffolding, which makes inspections faster, cheaper and much safer.",
    },
    "printing3d": {
        "general": "3D printing is used for prototypes and custom parts in manufacturing, lightweight parts for planes "
                   "and rockets, medical implants, prosthetic limbs, hearing aids and dental aligners, architectural "
                   "models and even whole houses, plus custom jewelry, shoes, toys and replacement parts at home.",
        "health": "In medicine, 3D printing makes custom prosthetic limbs, nearly all hearing aid shells, the molds "
                  "for clear dental aligners, implants shaped to a patient's skull or hip, and exact models of a "
                  "patient's organs so surgeons can plan tricky operations. Printing living tissue is still "
                  "experimental.",
        "manufacturing": "In manufacturing, 3D printing makes quick prototypes, custom tools and low-volume or complex "
                         "parts that are hard to machine, such as GE's fuel nozzles for jet engines and SpaceX rocket "
                         "engine parts. It cuts waste and lets companies print spare parts on demand instead of "
                         "storing them.",
        "construction": "In construction, huge printers extrude concrete layer by layer to build walls and even whole "
                        "houses in days, as the company ICON has done in Texas and Mexico, and architects print "
                        "detailed scale models of their designs. It can cut labor and waste, though building codes "
                        "are still catching up.",
    },
    "robots": {
        "general": "Robots weld and assemble cars and electronics in factories, move shelves and pack orders in "
                   "warehouses (Amazon uses hundreds of thousands), assist surgeons through systems like the da "
                   "Vinci, milk cows and pick fruit on farms, vacuum and mow lawns at home, and explore space, like "
                   "NASA's Mars rovers.",
        "manufacturing": "In manufacturing, robot arms weld, paint, assemble and pack on car and electronics lines "
                         "around the clock with precision people can't keep up for hours. Collaborative robots "
                         "(cobots) work safely beside people on lighter tasks, and camera-guided robots inspect "
                         "products for defects.",
        "health": "In healthcare, surgical robots like the da Vinci system let surgeons operate through tiny cuts with "
                  "steadier, more precise movements, while other robots deliver medicines and linens around "
                  "hospitals, disinfect rooms with UV light, and help patients relearn walking in rehab.",
        "agriculture": "On farms, robots milk cows automatically (the cows walk in when they're ready), pick "
                       "strawberries and apples, pull or zap weeds without chemicals, and drive tractors on their own "
                       "with GPS, which helps with labor shortages.",
        "home": "At home, robots mostly clean: robot vacuums and mops like Roomba and Roborock, robotic lawn mowers, "
                "pool cleaners and window cleaners. Companion robots for older people are growing too, but a robot "
                "that does all your chores is still a long way off.",
    },
    "blockchain": {
        "general": "Beyond cryptocurrency, blockchain is used to trace food and goods through supply chains (Walmart "
                   "can trace mangoes to the farm in seconds), record property titles and contracts, issue "
                   "tamper-proof digital certificates and IDs, run smart contracts that pay out automatically, and "
                   "settle payments between banks. Many projects are still pilots.",
        "finance": "In finance, blockchain powers cryptocurrencies and stablecoins, speeds up cross-border payments and "
                   "settlement between banks, and supports tokenized bonds and funds that can trade around the "
                   "clock. Smart contracts can pay out automatically when conditions are met, as in some insurance.",
        "transport": "In supply chains and shipping, blockchain gives every partner one shared, tamper-proof record of "
                     "where goods have been, so Walmart can trace a package of mangoes to its farm in seconds "
                     "instead of days, luxury brands can prove items are genuine, and shipping papers move without "
                     "paperwork.",
    },
    "iot": {
        "general": "The Internet of Things connects everyday objects to the internet: smart thermostats, lights, locks "
                   "and doorbells at home, fitness trackers and remote patient monitors in healthcare, soil and "
                   "weather sensors on farms, machine sensors that predict breakdowns in factories, and smart meters, "
                   "traffic lights and parking sensors in cities.",
        "agriculture": "On farms, IoT sensors measure soil moisture, temperature and nutrients so irrigation runs only "
                       "when crops need it, collars track livestock health and location, and weather stations and "
                       "connected tractors feed data into apps that plan planting and spraying.",
        "health": "In healthcare, connected blood pressure cuffs, glucose monitors, heart monitors and smart inhalers "
                  "send readings straight to doctors, so patients can be monitored at home, and hospitals track "
                  "equipment, beds and patient flow with sensors.",
        "manufacturing": "In factories, IoT sensors on machines track vibration, temperature and output so maintenance "
                         "happens before something breaks, connected systems monitor energy use and inventory in "
                         "real time, and tags track parts through the supply chain, often called the Industrial "
                         "Internet of Things.",
    },
    "gps": {
        "general": "GPS is used every day for maps and turn-by-turn directions, ride-hailing and food delivery apps, "
                   "tracking runs and bike rides, finding a lost phone and tagging photos. It also guides planes and "
                   "ships, steers tractors on farms, tracks delivery trucks, helps emergency services find callers, "
                   "and its precise clocks time-stamp bank transactions and phone networks.",
        "agriculture": "On farms, GPS steers tractors automatically in straight lines accurate to a few centimeters, "
                       "maps fields so seed, fertilizer and pesticide go only where needed, records yields across "
                       "each field and tracks livestock, saving fuel, overlap and chemicals.",
    },
    "cloud": {
        "general": "Cloud computing runs much of what you use daily: email like Gmail, file storage like Google Drive "
                   "and iCloud, streaming on Netflix and Spotify, and online apps like Microsoft 365. Businesses rent "
                   "servers from Amazon Web Services, Microsoft Azure and Google Cloud to host websites and apps, "
                   "store data and run AI instead of buying their own hardware.",
        "business": "Businesses use the cloud to host websites and apps, store and back up data, run email and office "
                    "tools like Microsoft 365 or Google Workspace, and use software such as Salesforce or Zoom without "
                    "installing anything. Renting computing from AWS, Azure or Google Cloud lets them scale up or "
                    "down and pay only for what they use.",
    },
    "technology": {
        "education": "In schools, technology shows up as laptops and Chromebooks, interactive whiteboards, platforms "
                     "like Google Classroom for assignments, learning apps such as Khan Academy and Duolingo, video "
                     "calls for remote classes and AI tutors. It lets students learn at their own pace and teachers "
                     "track progress, though screen time and distraction need limits.",
        "health": "In healthcare, technology includes electronic health records, MRI and CT scanners, telehealth video "
                  "visits, wearables and home monitors that send readings to doctors, robotic surgery, AI that reads "
                  "scans, and patient portals and apps for booking visits and refilling prescriptions.",
        "sports": "In sports, technology is used for video replay and VAR to check referees' calls, Hawk-Eye line "
                  "calling in tennis and cricket, goal-line technology in soccer, GPS vests and wearables that track "
                  "athletes' fitness, performance analytics, lighter carbon-fiber gear and faster shoes, and live "
                  "stats and streaming for fans.",
        "agriculture": "Modern farms use GPS-guided tractors, drones and satellite images to monitor crops, soil "
                       "moisture sensors that run irrigation, robots for milking and harvesting, and apps that track "
                       "weather and prices. This precision agriculture grows more food with less water, fertilizer "
                       "and fuel.",
    },
}
