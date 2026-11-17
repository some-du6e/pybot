"""Community helpers: the jobs school lessons ask about ("what does a firefighter do?", "what is
the job of a mail carrier?"). `use` answers "what does X do", so it leads with the work itself.
Office and specialist jobs live in jobs.py."""

TERMS = [
    {"term": "firefighter", "aka": ["fireman", "firemen", "fire fighter"],
     "def": "A firefighter is a trained emergency worker who puts out fires and rescues people and animals from "
            "danger.",
     "use": "Firefighters put out fires, rescue people from burning buildings and car crashes, give first aid, and "
            "teach fire safety. They work from fire stations, ready day and night with fire engines, hoses and "
            "breathing gear."},
    {"term": "police officer", "aka": ["policeman", "policewoman", "police officers", "cop", "cops"],
     "def": "A police officer is a member of the police whose job is to keep people safe and make sure laws are "
            "followed.",
     "use": "Police officers keep communities safe: they patrol neighborhoods, respond to emergencies and 911 calls, "
            "direct traffic, investigate crimes and arrest people who break the law, and help anyone who is lost or "
            "in trouble."},
    {"term": "mail carrier", "aka": ["mailman", "mail man", "postman", "postal worker", "letter carrier",
                                     "mail carriers", "mailwoman"],
     "def": "A mail carrier is a postal worker who delivers letters and packages to homes and businesses.",
     "use": "A mail carrier collects letters and packages from the post office, sorts them into delivery order and "
            "brings them to homes and businesses on a set route, on foot or by mail truck, picking up outgoing mail "
            "on the way."},
    {"term": "doctor", "aka": ["physician", "doctors"],
     "sense": ["job", "jobs", "work", "community", "helper", "helpers", "do", "does", "role", "school", "learning"],
     "def": "A doctor is a medical professional trained to keep people healthy and to find out what's wrong when "
            "they're sick or hurt.",
     "use": "Doctors examine patients, figure out what's making them sick, prescribe medicine and treatments, give "
            "checkups and vaccines, and some perform surgery. They work in clinics, hospitals and doctor's offices."},
    {"term": "nurse", "aka": ["nurses"],
     "sense": ["job", "jobs", "work", "community", "helper", "helpers", "do", "does", "role", "school", "learning",
               "hospital"],
     "def": "A nurse is a trained health worker who cares for patients in hospitals, clinics, schools and homes.",
     "use": "Nurses care for patients: they check temperature and blood pressure, give medicine and shots, clean "
            "and dress wounds, comfort patients and families, and work closely with doctors to plan treatment."},
    {"term": "dentist",
     "def": "A dentist is a doctor who takes care of teeth and gums.",
     "use": "Dentists check and clean teeth, fill cavities, fix broken teeth, take X-rays and teach people how to "
            "brush and floss; most people should see one every six months."},
    {"term": "teacher",
     "sense": ["job", "jobs", "work", "community", "helper", "helpers", "do", "does", "role", "class", "classroom",
               "school"],
     "def": "A teacher is a person whose job is to help students learn, usually in a school.",
     "use": "Teachers plan and teach lessons, explain new ideas, give and mark homework and tests, help students who "
            "are struggling, and keep the classroom a safe, welcoming place to learn."},
    {"term": "principal", "aka": ["head teacher", "headteacher", "headmaster", "headmistress"],
     "sense": ["school", "job", "do", "does", "role", "teachers", "students"],
     "def": "A principal is the leader of a school, in charge of its teachers, staff and students.",
     "use": "A principal runs the school: they lead and support the teachers, set rules and schedules, handle the "
            "budget, deal with discipline, keep everyone safe and talk with parents."},
    {"term": "veterinarian", "aka": ["vet", "vets", "animal doctor"],
     "sense": ["job", "do", "does", "role", "animal", "animals", "pet", "pets", "doctor", "community", "school",
               "become", "work"],
     "def": "A veterinarian, or vet, is a doctor for animals.",
     "use": "Vets examine and treat sick or injured animals, give vaccines and checkups, perform surgery like spaying "
            "and neutering, and advise owners on food and care, for pets, farm animals and zoo animals."},
    {"term": "farmer",
     "def": "A farmer is a person who grows crops or raises animals for food and other products.",
     "use": "Farmers grow crops like wheat, corn, fruit and vegetables and raise animals like cows, chickens and "
            "pigs, producing much of the food we eat as well as materials like cotton and wool."},
    {"term": "pilot",
     "sense": ["plane", "planes", "airplane", "aircraft", "fly", "flying", "job", "do", "does", "role", "airline",
               "become"],
     "def": "A pilot is a trained person who flies an airplane or helicopter.",
     "use": "Pilots fly aircraft: they plan the route, check the weather and the plane before takeoff, take off, "
            "navigate and land, and talk with air traffic control to keep everyone on board safe."},
    {"term": "judge",
     "sense": ["court", "courtroom", "law", "laws", "trial", "job", "do", "does", "role", "jury", "lawyer"],
     "def": "A judge is an official who is in charge of a court of law.",
     "use": "A judge runs trials in a courtroom, makes sure both sides are treated fairly, explains the law to the "
            "jury, decides cases and hands out sentences to people found guilty."},
    {"term": "lawyer", "aka": ["attorney"],
     "sense": ["job", "do", "does", "role", "court", "law", "become", "school", "community"],
     "def": "A lawyer is a person trained in the law who advises people and represents them in legal matters.",
     "use": "Lawyers give people legal advice, write contracts and wills, and speak for their clients in court, "
            "either defending someone accused of a crime or arguing a case for them."},
    {"term": "chef", "aka": ["cook"],
     "sense": ["job", "do", "does", "role", "restaurant", "kitchen", "become", "community"],
     "def": "A chef is a professional cook who prepares food, usually in a restaurant or hotel kitchen.",
     "use": "Chefs plan menus, cook and plate meals, order ingredients, keep the kitchen clean and safe, and in "
            "bigger kitchens lead a team of cooks."},
    {"term": "baker",
     "def": "A baker is a person who makes bread, cakes and pastries, often in a bakery.",
     "use": "Bakers mix dough and batter, shape and bake bread, rolls, cakes, cookies and pastries, often starting "
            "very early in the morning so everything is fresh when the bakery opens."},
    {"term": "mechanic", "aka": ["auto mechanic", "car mechanic"],
     "def": "A mechanic is a skilled worker who fixes and maintains cars and other machines.",
     "use": "Mechanics inspect, repair and service cars, trucks and other engines: they change oil and tires, fix "
            "brakes, find out what's making a strange noise and replace worn-out parts."},
    {"term": "carpenter",
     "def": "A carpenter is a skilled worker who builds and repairs things made of wood.",
     "use": "Carpenters build and fix wooden things like house frames, roofs, floors, stairs, doors, cabinets and "
            "furniture, using saws, hammers, drills and measuring tools."},
    {"term": "garbage collector", "aka": ["garbage man", "garbage men", "trash collector", "sanitation worker",
                                          "sanitation workers", "bin man", "binman", "waste collector",
                                          "garbage collectors", "trash collectors"],
     "def": "A garbage collector is a sanitation worker who picks up trash and recycling from homes and businesses.",
     "use": "Garbage collectors pick up trash, recycling and yard waste on a regular schedule, empty it into their "
            "truck and take it to landfills, recycling centers or compost sites, keeping streets clean and "
            "healthy."},
    {"term": "crossing guard", "aka": ["lollipop lady", "lollipop man"],
     "def": "A crossing guard is a person who helps children cross busy streets safely near a school.",
     "use": "A crossing guard stands at busy crossings before and after school, stops traffic with a stop sign and "
            "helps children and families cross the street safely."},
    {"term": "scientist", "aka": ["scientists"],
     "sense": ["job", "do", "does", "role", "work", "become", "community", "school", "lab"],
     "def": "A scientist is a person who studies the natural world by asking questions, doing experiments and "
            "collecting evidence.",
     "use": "Scientists ask questions about how things work, test ideas with experiments and observations, record "
            "and analyze data, and share what they find so others can check it, leading to new medicines, inventions "
            "and discoveries."},
    {"term": "engineer", "aka": ["engineers"],
     "sense": ["job", "do", "does", "role", "work", "become", "community", "school"],
     "def": "An engineer is a person who uses science and math to design and build things that solve problems.",
     "use": "Engineers design, build and test things like bridges, roads, buildings, cars, machines, computers and "
            "medical devices, making sure they're safe, work well and don't cost too much."},
    {"term": "construction worker", "aka": ["builder", "builders", "construction workers"],
     "def": "A construction worker is a person who builds and repairs buildings, roads and bridges.",
     "use": "Construction workers build houses, schools, roads and bridges: they prepare sites, pour concrete, put "
            "up frames and walls, operate heavy machines and follow strict safety rules on site."},
    {"term": "bus driver", "aka": ["school bus driver", "bus drivers"],
     "def": "A bus driver is a person who drives a bus to carry passengers along a set route.",
     "use": "Bus drivers carry passengers safely along a set route and timetable, helping people board, collecting "
            "fares or checking passes, and on a school bus making sure children get on and off safely."},
    {"term": "pharmacist", "aka": ["druggist"],
     "sense": ["medicine", "medicines", "pharmacy", "prescription", "drug", "drugs", "job", "do", "does", "role",
               "community"],
     "def": "A pharmacist is a health professional who prepares and gives out medicines at a pharmacy.",
     "use": "Pharmacists fill prescriptions from doctors, check that medicines are safe to take together, explain "
            "how and when to take them, and give advice on common illnesses and over-the-counter medicines."},
    {"term": "park ranger", "aka": ["forest ranger", "ranger"],
     "sense": ["park", "parks", "forest", "national park", "job", "do", "does", "role", "wildlife", "nature"],
     "def": "A park ranger is a person who looks after a park, forest or nature reserve and the people who visit it.",
     "use": "Park rangers protect wildlife and natural areas, keep trails and campsites safe, lead nature walks and "
            "talks, help lost or injured visitors and make sure park rules are followed."},
    {"term": "lifeguard",
     "def": "A lifeguard is a trained swimmer who watches over people at a pool or beach to keep them safe.",
     "use": "Lifeguards watch swimmers at pools and beaches, enforce safety rules, rescue anyone in trouble in the "
            "water and give first aid or CPR until help arrives."},
    {"term": "zookeeper", "aka": ["zoo keeper"],
     "def": "A zookeeper is a person who looks after the animals at a zoo.",
     "use": "Zookeepers feed the animals, clean their enclosures, watch for signs of illness, keep them active with "
            "toys and puzzles, and teach visitors about the animals and how to protect them."},
    {"term": "cashier",
     "def": "A cashier is a store worker who rings up what customers buy and takes their payment.",
     "use": "Cashiers scan or ring up items, take cash or card payments, give change and receipts, bag purchases and "
            "help customers with questions or returns."},
]
