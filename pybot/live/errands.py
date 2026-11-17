"""More local asks: salons and barbers, laundromats and car washes, giving blood, places of
worship, schools, community help (211), homes for rent and home prices, personal trainers, and
mental health support. Each says where to look and gives one tip; never a local name or price."""

_HOURS = [r"open", r"opening", r"hours", r"closed", r"closing"]

# Advice about the place ("What should I ask a new barber?") is not a where-is-one ask.
_ADVICE = [r"what should (?:i|we) (?:ask|bring|expect|consider|know|look for|wear|pack|say|check)",
           r"what (?:do|does|should) (?:i|we) need to (?:know|bring|ask)", r"should (?:i|we) (?:\w+ ){0,6}or",
           r"how (?:do|can|should) (?:i|we) (?:choose|pick|prepare|get ready|tell|know)", r"what are the rules",
           r"is it (?:safe|ok|okay|worth it|a good idea|normal)", r"what to (?:expect|bring|look for|ask)"]

NEEDS = [
    {"id": "places.beauty",
     "any": [r"(?:hair |nail |beauty )?salons?", r"barbers?", r"barber ?shops?", r"hairdressers?", r"hair ?stylists?",
             r"nail (?:bars?|places?|techs?|studios?)", r"(?:day )?spas?", r"massage(?: therapists?| places?| studios?| parlou?rs?)?",
             r"waxing(?: salons?| studios?)?", r"(?:lash|brow) (?:extensions?|studios?|bars?)",
             r"(?:get|getting) (?:a |my )?(?:haircut|hair cut|hair done|nails done|manicure|pedicure|massage|facial)"],
     "not": _ADVICE + _HOURS,
     "answers": [
         "Google Maps or Yelp show salons, barbers and spas near you with ratings and photos of their work, and many "
         "take online bookings through their site or apps like Booksy or Fresha. Photos of recent work tell you more "
         "than the star rating, and first-visit deals are common.",
     ]},
    {"id": "places.laundry",
     "any": [r"laundromats?", r"laundry (?:mats?|services?|places?)", r"wash and fold", r"coin laundr(?:y|ies)"],
     "not": _ADVICE + _HOURS,
     "answers": [
         "Google Maps shows laundromats near you with hours and reviews, and many now offer wash-and-fold by the pound "
         "or pickup and delivery through apps like Poplin. Weekday mornings are usually the least busy, and big "
         "machines make quick work of bedding.",
     ]},
    {"id": "places.car_wash",
     "any": [r"car ?wash(?:es)?", r"(?:car|auto) detail(?:ing|ers?)", r"(?:get|have) (?:my|the) car (?:washed|detailed|cleaned)"],
     "not": _ADVICE + _HOURS + [r"at home", r"myself", r"by hand myself"],
     "answers": [
         "Google Maps shows car washes near you with reviews, and many sell monthly unlimited plans that pay off if "
         "you wash more than twice a month. Touchless washes are gentlest on paint, while a hand wash or a detailer "
         "does the most thorough job.",
     ]},
    {"id": "places.blood",
     "any": [r"(?:donate|give|giving|donating) blood", r"blood (?:drives?|donations?|donation (?:cent(?:er|re)s?|sites?)|banks?|centers?)",
             r"(?:donate|donating) plasma", r"plasma (?:donation|cent(?:er|re)s?)"],
     "answers": [
         "The Red Cross (redcrossblood.org) and local blood centers list blood drives and donation sites near you, "
         "and you can book a time online. Eat a good meal and drink extra water beforehand, and bring an ID.",
     ]},
    {"id": "places.worship",
     "any": [r"churches", r"church", r"mosques?", r"synagogues?", r"temples?", r"places? of worship", r"(?:church|mass|worship) services?",
             r"masses", r"parish(?:es)?", r"congregations?", r"gurdwaras?"],
     "not": _ADVICE + [r"wedding", r"temple run", r"temples? in (?:japan|thailand|kyoto|bangkok|india|egypt|bali|cambodia)"],
     "answers": [
         "Google Maps shows churches, mosques, synagogues and temples near you, and their websites list service times "
         "and any groups for newcomers. Most are glad to have visitors, so arriving a few minutes early and saying "
         "hello is the easiest start.",
     ]},
    {"id": "places.schools",
     "any": [r"(?:good |best |top |public |private |elementary |middle |high |charter |montessori |catholic |primary |secondary )schools?",
             r"school (?:ratings?|districts?|zones?|boundar(?:y|ies))", r"schools? for (?:my|our) (?:kids?|children|son|daughter)"],
     "not": _ADVICE + [r"closed", r"closing", r"closings?", r"cancel\w*", r"delay\w*", r"snow", r"high school (?:teams?|sports|football|basketball|games?)"],
     "answers": [
         "GreatSchools and your state's education department website show the schools near you with ratings and test "
         "results, and your district's site has the boundary map. Visiting, and talking to parents at pickup, tells "
         "you more than any rating.",
     ]},
    {"id": "places.community_help",
     "any": [r"(?:community|social|senior|housing|legal|financial|family|food) (?:services?|programs?|assistance|resources?)",
             r"food pantr(?:y|ies)", r"(?:help|assistance) (?:with|paying) (?:rent|bills|food|groceries|utilities)",
             r"senior cent(?:er|re)s?", r"community cent(?:er|re)s?", r"(?:free|cheap|low cost) (?:clinics?|legal help|tax help)",
             r"food banks?", r"(?:programs?|services?|activities|help|resources?|support) for (?:seniors|older adults|the elderly"
             r"|retirees|low income families|families|veterans|immigrants|refugees|single parents)"],
     # Volunteering at a food bank is places.volunteer.
     "not": _ADVICE + [r"volunteer\w*"],
     "answers": [
         "Calling or texting 211, or searching 211.org, connects you with local help for food, housing, bills and "
         "senior or family programs, and your city or county website lists community centers and services near you.",
     ]},
    {"id": "places.housing",
     "any": [r"apartments?(?: for rent)?", r"(?:places?|homes?|houses?|rooms?|condos?|flats?|townhouses?) (?:for rent|to rent)",
             r"(?:apartment|house|home|room|condo|flat|townhouse) rentals?", r"(?:rent|renting) (?:a |an )?(?:apartment|flat|house|room|place|condo)",
             r"roommates?", r"(?:new )?places? to live", r"somewhere to live"],
     "not": _ADVICE + [r"vacation rentals?", r"airbnb", r"for (?:a|the|our) (?:trip|vacation|holiday|weekend)"],
     "answers": [
         "Zillow, Apartments.com and local Facebook groups list rentals near you with photos and prices, and you can "
         "set alerts for new listings. See a place in person before you pay anything, and never wire a deposit to "
         "someone you haven't met, since rental scams are common.",
     ]},
    {"id": "places.home_prices",
     "any": [r"(?:home|house|housing|property|condo) (?:prices?|values?|market|costs?)", r"real estate (?:market|prices?)",
             r"(?:homes?|houses?) (?:selling for|going for|worth)", r"(?:cost|price) of (?:a )?(?:home|house|housing)",
             r"(?:average |typical )?rents?(?: prices?)? (?:like|in|around|near|for)", r"rent prices?", r"average rent"],
     "answers": [
         "Zillow, Redfin and Realtor.com show recent sale prices, rents and trends for your area, and a local agent can "
         "pull comparable sales for a specific street. Prices move month to month, so compare what similar places "
         "actually sold or rented for recently, not the asking prices.",
     ]},
    # health and fitness
    {"id": "places.trainer",
     "any": [r"personal trainers?", r"fitness (?:trainers?|coaches?)", r"personal training(?: studios?| sessions?)?", r"strength coach(?:es)?"],
     "not": _ADVICE + [r"apps?", r"online"],
     "answers": [
         "Your gym's front desk can match you with a trainer, and a certification like NASM, ACE or ACSM is a good "
         "sign. Many offer a free or cheap first session, so try one before you buy a package, and ask how they'd "
         "plan around your goals.",
     ]},
    {"id": "places.mental_health",
     "any": [r"mental health (?:resources?|services?|support|help|clinics?|cent(?:er|re)s?|professionals?|providers?)",
             r"counsel(?:l)?ors?", r"counsel(?:l)?ing(?: services?| cent(?:er|re)s?)?", r"support groups?",
             r"grief (?:support|groups?|counsel\w*)", r"(?:aa|na|al anon|alcoholics anonymous|narcotics anonymous) (?:meetings?|groups?)",
             r"crisis (?:lines?|cent(?:er|re)s?|services?|support)", r"psychiatrists?", r"psychologists?"],
     "answers": [
         "Your doctor or insurer can refer you to local therapists, Psychology Today's directory lists therapists and "
         "support groups near you, and NAMI runs free support groups in many areas. If you ever feel unsafe, call or "
         "text 988 in the US any time.",
     ]},
]
