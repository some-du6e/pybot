"""Outdoor things to do near the user: kayaking and other water sports, fishing spots, and
guided or walking tours. Parks, trails, beaches and picnic spots are places.outdoors."""

_ADVICE = [r"what should (?:i|we) (?:ask|bring|expect|consider|know|look for|wear|pack|say|check)",
           r"what (?:do|does|should) (?:i|we) need to (?:know|bring|ask)", r"should (?:i|we) (?:\w+ ){0,6}or",
           r"how (?:do|can|should) (?:i|we) (?:choose|pick|prepare|get ready|tell|know)", r"what are the rules",
           r"is it (?:safe|ok|okay|worth it|a good idea|normal)", r"what to (?:expect|bring|look for|ask)"]

NEEDS = [
    {"id": "places.water",
     "any": [r"kayak\w*", r"canoe\w*", r"paddle ?board\w*", r"stand up paddle\w*", r"rafting", r"white ?water", r"jet ?ski\w*",
             r"boat (?:rentals?|rides?|tours?)", r"(?:rent|hire) (?:a )?(?:boat|kayak|canoe|paddleboard|paddle board)",
             r"snorkel\w*", r"scuba(?: diving)?", r"swimming holes?", r"(?:places?|spots?|somewhere) to (?:swim|paddle) outdoors"],
     "not": _ADVICE + [r"wind\w*", r"forecast", r"weather"],
     "answers": [
         "Google Maps, TripAdvisor or your state parks website list lakes, rivers and outfitters near you that rent "
         "kayaks, canoes and paddleboards by the hour, often with a quick lesson. Go on a calm morning, wear a life "
         "jacket, and check the wind forecast first.",
     ]},
    {"id": "places.fishing",
     "any": [r"fishing (?:spots?|holes?|places?|areas?|piers?|lakes?|ponds?|charters?|guides?|trips?)",
             r"places? to (?:go )?fish(?:ing)?", r"(?:where|somewhere) (?:to|can i|could i|can we) (?:go )?fish(?:ing)?",
             r"(?:go|going) fishing", r"fishing licen[cs]es?"],
     "not": _ADVICE + [r"fishing report", r"fish (?:biting|bite)", r"fishing conditions"],
     "answers": [
         "Your state's fish and wildlife agency website lists public fishing spots, stocking reports and license "
         "rules, and the Fishbrain app shows what people are catching nearby. Most freshwater fishing needs a "
         "license, which you can buy online in minutes.",
     ]},
    {"id": "events.tours",
     "any": [r"(?:walking|food|bus|boat|bike|ghost|history|historical|city|guided|brewery|wine|segway|architecture|art"
             r"|sightseeing|trolley|kayak|tasting) tours?", r"tours? of (?:the )?(?:city|town|downtown|area|neighbou?rhood)",
             r"tour guides?", r"sightseeing"],
     "not": _ADVICE + [r"tour dates?", r"on tour", r"touring", r"tour de france", r"world tour", r"concert"],
     "answers": [
         "GetYourGuide, Viator and TripAdvisor list walking, food and boat tours near you with reviews, and many "
         "cities run free walking tours where you tip the guide at the end. Your city's tourism website lists "
         "official and seasonal tours too.",
     ]},
]
