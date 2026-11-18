"""Local services near the user: pet care, childcare and camps, the library, community gardens,
repairs, passport photos, jobs, coworking, urgent care, the DMV, post offices, ATMs, EV
chargers, shelters, thrift shops and places to stay.

Each need says where to find the place and one tip for choosing or using it. Never name a
local business or a price that only the user's town could know.
"""

_HOURS = [r"open", r"opening", r"hours", r"closed", r"closing"]

# A "local" in the message makes it live, but an advice ask about the place ("What should I bring
# to my local shelter?", "Should I use a local groomer or do it myself?") wants the advice, which
# other modules give; these needs only answer where-is-one asks.
_ADVICE = [r"what should (?:i|we) (?:ask|bring|expect|consider|know|look for|wear|pack|say|check)",
           r"what (?:do|does|should) (?:i|we) need to (?:know|bring|ask)", r"should (?:i|we) (?:\w+ ){0,6}or",
           r"how (?:do|can|should) (?:i|we) (?:choose|pick|prepare|get ready|tell|know)", r"what are the rules",
           r"is it (?:safe|ok|okay|worth it|a good idea|normal)", r"what to (?:expect|bring|look for|ask)"]

NEEDS = [
    # pets
    # Dog-friendly parks and trails are outdoor spots for the dog, so they beat places.pet_friendly's
    # cafes and hotels (a longer match wins).
    {"id": "places.dog_park",
     "any": [r"dog parks?", r"off ?leash (?:areas?|parks?|beaches?|trails?|spots?|places?)", r"dog beach(?:es)?",
             r"dog runs?", r"places? to (?:take|walk|run|exercise) (?:my|our|the) (?:dog|puppy|dogs)",
             r"(?:dog|pet|puppy) friendly (?:parks?|trails?|hikes?|hiking(?: trails?| spots?)?|beach(?:es)?|walks?"
             r"|walking (?:trails?|paths?|routes?))(?: and (?:parks?|trails?|hikes?|beach(?:es)?|walks?))?",
             r"(?:parks?|trails?|hikes?|hiking trails?|walks?) (?:for|with) (?:my |our |a |the )?(?:dogs?|puppy"
             r"|puppies|pets?)\b"],
     "not": _ADVICE + _HOURS,
     "answers": [
         "Google Maps and the BringFido app show dog parks and dog-friendly trails near you with reviews, AllTrails "
         "lets you filter hikes by 'dog friendly', and your city's parks department lists its off-leash areas and "
         "leash rules. Most dog parks ask for current vaccinations; look for a small-dog area if yours is little.",
     ]},
    {"id": "places.pet_friendly",
     "any": [r"(?:dog|pet|puppy) friendly(?: \w+)?", r"(?:allow|allows|welcome|accept) (?:dogs|pets)",
             r"places? (?:i|we) can (?:take|bring) (?:my|our|the) (?:dog|puppy|pet|dogs)",
             r"(?:take|bring) (?:my|our|the) (?:dog|puppy|dogs) (?:to|into)"],
     "not": _ADVICE + [r"apartments?", r"rentals?", r"housing", r"plants?", r"flowers?", r"houseplants?", r"foods?", r"treats?"],
     "answers": [
         "BringFido and Google Maps reviews show dog-friendly cafes, restaurants, hotels and trails near you, and "
         "many places with a patio welcome dogs outside. Call ahead, since rules change, and bring water and a "
         "short leash.",
     ]},
    {"id": "places.pet_training",
     "any": [r"(?:puppy|dog|obedience|agility|pet) (?:training )?(?:classes?|schools?|courses?|lessons?|trainers?|training)",
             r"(?:dog|puppy) trainers?", r"trainers? for (?:my|our|a) (?:dog|puppy)", r"puppy kindergarten",
             r"puppy socialization"],
     "not": _ADVICE,
     "answers": [
         "Look for a trainer who uses reward-based methods, ideally certified by the CCPDT, and ask your vet or "
         "check Google reviews; pet stores like PetSmart and Petco also run group puppy classes. Puppies do best "
         "starting a class once their first vaccines are done.",
     ]},
    {"id": "places.pet_care",
     "any": [r"(?:dog |cat |pet )?groomers?", r"(?:dog|cat|pet) grooming", r"(?:pet|dog|cat|house) sitters?",
             r"(?:pet|dog|cat) sitting", r"dog walkers?", r"dog walking services?", r"(?:dog|pet|doggy|doggie) (?:day ?cares?|hotels?|boarding)",
             r"kennels?", r"boarding (?:kennels?|facilities|facility|places?)", r"(?:board|kennel) my (?:dog|cat|pet)",
             r"cattery", r"catteries"],
     "not": _ADVICE,
     "answers": [
         "Your vet and neighbors are the best source for a trusted groomer, sitter or kennel, and Rover or Wag list "
         "sitters and walkers near you with reviews. Book a short trial or meet-and-greet first, and pick a place "
         "that asks for your pet's vaccination records.",
     ]},
    {"id": "places.vet_emergency",
     "any": [r"emergency vets?", r"emergency (?:vet|animal|pet|veterinary) (?:clinics?|hospitals?|services?)",
             r"(?:24|twenty four) hours? (?:vets?|animal hospitals?|veterinar\w*|emergency vets?)",
             r"(?:after hours|overnight|late night|weekend) (?:vets?|veterinar\w*|animal hospitals?)",
             r"(?:animal|pet) (?:er|emergency rooms?)", r"vets? (?:open|that is open|that are open) (?:now|right now|tonight|late|24)"],
     "score": 0.9,
     "answers": [
         "Search 'emergency vet' or '24-hour animal hospital' in Google Maps to find the nearest one open now, and "
         "call on the way so they can get ready for you. Your regular vet's after-hours message usually names the "
         "emergency clinic they work with.",
     ]},
    {"id": "places.shelter",
     "any": [r"(?:animal|dog|cat|pet|puppy|kitten) shelters?", r"(?:dog|cat|pet|animal) rescues?", r"humane society", r"spca",
             r"shelters?", r"rescues?",
             r"(?:adopt|adopting) (?:a |an )?(?:dog|cat|puppy|kitten|pet)(?: \w+){0,3} (?:near|in|around|from)"],
     "not": _ADVICE + [r"homeless", r"shelters? for (?:people|families|women|men)", r"storm shelters?", r"tornado shelters?",
                       r"bus shelters?", r"fallout shelters?", r"bomb shelters?", r"tax shelters?", r"mountain rescue",
                       r"rescue (?:team|teams|services?|breathing|inhaler|remedy)", r"lifeguards?", r"coast guard"],
     "answers": [
         "Petfinder and Adopt-a-Pet list adoptable pets from shelters and rescues near you, and your local shelter's "
         "website shows who's there now. Meet a pet more than once if you can, and ask the staff about its energy "
         "level and how it does with kids or other pets.",
     ]},
    # family and community
    {"id": "places.childcare",
     "any": [r"day ?cares?", r"child ?care(?: cent(?:er|re)s?| providers?| options?)?", r"preschools?", r"pre schools?",
             r"nursery schools?", r"pre ?k(?: programs?)?", r"babysitters?", r"baby sitters?", r"babysitting",
             r"nann(?:y|ies)", r"au pairs?", r"after ?school (?:programs?|care|clubs?|activities)"],
     "not": _ADVICE + [r"dog", r"doggy", r"doggie", r"pet", r"plant nursery"],
     "answers": [
         "In the US, your state's child care licensing site, linked from childcare.gov, lists licensed providers "
         "near you with inspection reports, and Care.com or local parent groups help with sitters and nannies. "
         "Visit in person and ask about staff-to-child ratios and staff turnover.",
     ]},
    {"id": "places.camps",
     "any": [r"(?:summer|day|holiday|winter|spring break|sports|soccer|science|art|music|coding|horse|sleepaway|overnight) camps?",
             r"camps? for (?:kids|children|my (?:son|daughter|kids|children)|teens)", r"kids'? camps?", r"camps?"],
     "not": _ADVICE + [r"boot ?camps?", r"camping", r"campsites?", r"campgrounds?"],
     "answers": [
         "Your city's parks department, the Y, local schools and museums run affordable day camps, and the "
         "American Camp Association's Find a Camp lists accredited camps by area and interest. Popular camps "
         "fill up by spring, so sign up early and ask about sibling discounts.",
     ]},
    {"id": "places.library",
     "any": [r"librar(?:y|ies)", r"library branch(?:es)?", r"story ?times?"],
     "not": _ADVICE + _HOURS + [r"code librar(?:y|ies)", r"python", r"javascript", r"photo library", r"music library",
                      r"seed librar(?:y|ies)", r"tool librar(?:y|ies)"],
     "answers": [
         "Your library's website lists its branches with hours, and free events like story time, classes and book "
         "clubs. A free library card also gets you e-books and audiobooks through the Libby app, and many "
         "libraries lend museum passes, tools and Wi-Fi hotspots too.",
     ]},
    {"id": "places.community_garden",
     "any": [r"community gardens?", r"allotments?", r"garden plots?", r"plots? to (?:garden|grow)", r"(?:shared|neighborhood|urban) gardens?"],
     "not": _ADVICE,
     "answers": [
         "Your city's parks department website or a Google Maps search for 'community garden' shows the ones near "
         "you, and many churches, schools and libraries run smaller ones. Plots often have a waitlist and a small "
         "yearly fee, so sign up in winter, before the growing season.",
     ]},
    # repairs and errands
    {"id": "places.repair_tech",
     "any": [r"(?:phone|iphone|android|samsung|screen|cell phone|laptop|computer|pc|mac|macbook|tablet|ipad|console|tv)"
             r" (?:repairs?|repair shops?|repair places?|fixed|fix|replacement|replaced)",
             r"(?:fix|repair|replace) (?:my|a|the) (?:cracked |broken )?(?:phone|iphone|screen|laptop|computer|tablet|ipad|console|tv)(?: screen)?",
             r"cracked screen", r"broken screen", r"genius bar", r"geek squad",
             r"(?:phone|iphone|screen|laptop|computer|tablet|ipad|tv)(?: screen)? (?:is |just |got )?(?:cracked|broken|smashed|shattered|died|stopped working)"],
     "not": _ADVICE + [r"myself", r"diy", r"how (?:do|can) i (?:fix|repair)", r"at home"],
     "answers": [
         "The maker's own repair service, like Apple or Samsung, or an authorized shop such as uBreakiFix uses "
         "genuine parts and keeps your warranty, and Google reviews help you compare local shops. Ask for a quote "
         "first, and back up your data before you hand the device in.",
     ]},
    {"id": "places.repair_other",
     "any": [r"(?:shoe|boot|watch|jewelry|jewellery|zipper|clock|furniture|appliance|vacuum) (?:repairs?|repair shops?|fixed|fix)",
             r"cobblers?", r"tailors?", r"seamstress(?:es)?", r"alterations?", r"(?:get|have) (?:my |a |the )?(?:pants|jeans|dress|suit|jacket|trousers|shoes) (?:hemmed|altered|taken in|fixed|repaired)",
             r"dry cleaners?", r"shoe shine"],
     "not": _ADVICE + [r"myself", r"diy", r"how (?:do|can) i (?:fix|repair|hem|alter)", r"at home"],
     "answers": [
         "A local cobbler, tailor or repair shop usually costs far less than buying new, and Google Maps or Yelp "
         "reviews show the good ones near you, often with photos of their work. Ask for a quote and how long it "
         "will take before you leave the item.",
     ]},
    {"id": "places.passport_photo",
     "any": [r"passport (?:photos?|pictures?|pics?)", r"visa (?:photos?|pictures?)", r"id photos?", r"(?:photo|picture) for (?:my|a) passport"],
     "not": _ADVICE,
     "answers": [
         "In the US, CVS, Walgreens, the UPS Store and many post offices take passport photos in a few minutes, "
         "and they know the rules: a plain white background, a neutral face and no glasses. Call ahead to check "
         "the photo machine is working.",
     ]},
    {"id": "places.dmv",
     "any": [r"dmvs?", r"department of motor vehicles", r"motor vehicle (?:offices?|departments?|agenc(?:y|ies))",
             r"(?:driver'?s|drivers) license (?:offices?|centers?|bureaus?)", r"license (?:offices?|bureaus?)", r"bmv", r"mvd"],
     "not": _ADVICE + _HOURS,
     "answers": [
         "Your state DMV's website lists offices near you, and most let you book an appointment or renew a license "
         "or registration online, which skips the line. Check the list of documents to bring first, since a "
         "missing proof of address is the usual reason people get turned away.",
     ]},
    {"id": "places.post_office",
     "any": [r"post offices?", r"ups stores?", r"fedex (?:stores?|offices?|locations?)", r"(?:usps|ups|fedex|dhl) (?:locations?|drop ?offs?|drop off points?)",
             r"drop off (?:a |my )?(?:package|parcel)", r"mail (?:a |my )?(?:package|parcel|letter)", r"shipping (?:stores?|centers?)"],
     "not": _ADVICE + _HOURS + [r"track\w*", r"where is my", r"lost"],
     "answers": [
         "USPS, UPS and FedEx each have a location finder on their website with hours and drop-off points, and many "
         "pharmacies and grocery stores have drop boxes or lockers. If the label is prepaid, a drop box saves you "
         "waiting in line.",
     ]},
    {"id": "places.atm",
     "any": [r"atms?", r"cash machines?", r"cash points?", r"(?:bank|banks|bank branch(?:es)?) (?:near|nearby|around|close)",
             r"(?:nearest|closest) (?:bank|branch)", r"(?:withdraw|get) (?:some )?cash"],
     "not": _ADVICE + _HOURS,
     "answers": [
         "Your bank's app or website has an ATM and branch locator that shows fee-free machines near you, and "
         "networks like Allpoint or MoneyPass give free withdrawals in many stores if your bank belongs to one. "
         "Machines in bars and gas stations often charge the highest fees.",
     ]},
    {"id": "places.ev_charging",
     "any": [r"(?:ev|electric (?:car|vehicle)|tesla) (?:chargers?|charging(?: stations?| points?| spots?)?|superchargers?)",
             r"charging (?:stations?|points?|spots?)", r"superchargers?", r"(?:charge|plug in) my (?:car|ev|tesla)"],
     "not": _ADVICE,
     "answers": [
         "PlugShare, Google Maps or your car's own app shows charging stations near you, with live availability "
         "and plug types. DC fast chargers take most EVs to 80% in about 20 to 40 minutes, while a Level 2 "
         "charger adds roughly 20 to 30 miles of range an hour.",
     ]},
    {"id": "places.secondhand",
     "any": [r"thrift (?:stores?|shops?)", r"thrifting", r"second ?hand (?:stores?|shops?|clothes|furniture)",
             r"consignment (?:stores?|shops?)", r"vintage (?:stores?|shops?|clothing)", r"charity shops?", r"goodwill",
             r"(?:garage|yard|estate|rummage) sales?", r"antique (?:stores?|shops?|malls?)"],
     "not": _ADVICE + _HOURS,
     "answers": [
         "Google Maps shows thrift, consignment and vintage shops near you, and charity stores like Goodwill restock "
         "every day, so weekday mornings get the best picks. For garage and estate sales, check Facebook "
         "Marketplace, Craigslist or EstateSales.net.",
     ]},
    {"id": "places.hotels",
     "any": [r"hotels?", r"motels?", r"hostels?", r"inns?", r"b&bs?", r"bed and breakfasts?", r"places? to stay",
             r"somewhere to stay", r"where (?:to|can i|should i|could i) stay", r"accommodations?", r"lodging"],
     "not": _ADVICE + [r"hotel (?:jobs?|management|industry)", r"dog hotels?", r"pet hotels?", r"hotel rooms? (?:clean|cleaning)",
             r"(?:get|getting|go|going|way|ride|taxi|cab|uber|lyft|shuttle|bus|train|transfer)s? (?:back )?to (?:my|the|our) "
             r"(?:hotel|motel|hostel|inn|accommodation)"],
     "answers": [
         "Google Hotels, Booking.com or Expedia show what's available near you tonight on a map, with prices and "
         "recent reviews. Filter by free cancellation, and for a last-minute stay, calling the hotel directly can "
         "get a better rate than the apps.",
     ]},
    # work
    {"id": "places.jobs",
     "any": [r"job (?:openings?|listings?|postings?|opportunit(?:y|ies)|vacanc(?:y|ies))", r"jobs?",
             r"(?:who|anyone|companies|places|stores|restaurants|businesses) (?:is |are )?hiring", r"hiring",
             r"(?:part|full) time (?:work|jobs?|positions?)", r"(?:summer|seasonal|weekend|evening|night) (?:jobs?|work)",
             r"work (?:opportunit(?:y|ies)|near me)", r"internships?"],
     "not": _ADVICE + [r"job fairs?", r"career fairs?", r"hiring fairs?", r"blow jobs?", r"paint jobs?", r"nose jobs?"],
     "answers": [
         "Indeed, LinkedIn and Glassdoor let you search jobs near you and set alerts for new openings, and many "
         "local shops and restaurants post jobs only on their own website or in the window. Applying in the first "
         "few days after a job is posted gives you the best chance.",
     ]},
    {"id": "places.coworking",
     "any": [r"co ?working(?: spaces?| offices?| places?| desks?)?", r"shared (?:offices?|workspaces?|office spaces?)",
             r"hot desks?", r"hot desking", r"(?:day|desk) pass(?:es)?", r"places? to work (?:from|remotely|on my laptop|outside the house)",
             r"(?:quiet )?(?:places?|spots?|somewhere) to (?:work|study) (?:from|remotely|on my laptop|outside|in peace|quietly)"],
     "not": _ADVICE,
     "answers": [
         "Google Maps and Coworker.com show coworking spaces near you with prices, and chains like WeWork and Regus "
         "sell day passes. Many offer a free trial day, and your library or a quiet cafe works for a few hours "
         "for free.",
     ]},
    # health
    {"id": "places.urgent_care",
     "any": [r"urgent care(?: cent(?:er|re)s?| clinics?)?", r"walk ?in (?:clinics?|cent(?:er|re)s?)", r"minute ?clinics?",
             r"(?:nearest|closest) (?:er|emergency room|hospital|a and e|a&e)", r"(?:er|emergency rooms?|hospitals?) (?:near|nearby|close)"],
     "not": _ADVICE + [r"wait", r"waits", r"how busy", r"how long"],
     "answers": [
         "Google Maps shows the nearest urgent care centers and hospital ERs with hours, and many urgent care "
         "clinics let you check in online so you can wait at home. For chest pain, trouble breathing or signs of "
         "a stroke, call 911 or go straight to the ER.",
     ]},
]
