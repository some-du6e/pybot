"""Everyday community asks beyond definitions: planning and promoting local events, how parades get organized,
town meetings, getting involved in local government, what community
centers and senior services offer, celebrating diversity, rural and small-town life, neighborhood
watch groups and noise complaints (#847).

These asks often name a place cue ("in my neighborhood", "local parades"), which used to make them
live asks answered with a where-to-look pointer; understanding/live.py now treats how-it-works and
what-kinds asks as general, so these entries answer them. Definitions (what is a community garden,
a town hall, an HOA) are glossary terms."""

_LISTINGS = ["near me", "nearby", "this weekend", "tonight", "today", "tomorrow", "this week", "upcoming", "happening",
             "find out about", "where can i find", "where to find", "find events", "find local", "find a"]
_WORK = ["work event*", "office", "coworker*", "company", "employee*", "team building", "workplace", "my boss"]

ENTRIES = [
    {"id": "community.events.block_party",
     "any": ["block party", "block parties", "street party", "street parties", "neighborhood party",
             "neighbourhood party", "neighborhood potluck", "neighborhood cookout", "neighborhood barbecue"],
     "also": [["plan*", "organi*", "throw*", "host*", "need", "start", "set up", "how do", "how can", "how to", "tips",
               "permit*", "put on", "first"]],
     "not": ["wear", "outfit", "rain", "birthday", "wedding"] + _WORK,
     "answers": ["Start with the permit: most cities need a block-party or street-closure application three to six "
                 "weeks ahead, often with signatures from neighbors on the block. Then pick a date with a rain plan, "
                 "split the jobs among a few neighbors (potluck food, tables, music, games for kids), and put a flyer "
                 "in every mailbox about two weeks out."]},
    {"id": "community.events.ideas_to_host",
     "any": ["community event*", "neighborhood event*", "neighbourhood event*", "town event*", "bring people together",
             "bring the community together", "bring our community together", "bring neighbors together",
             "bring the neighborhood together", "bring our neighborhood together", "bring the town together"],
     "also": [["idea*", "host", "hosting", "organi*", "plan*", "could", "fun", "what are some", "suggest*", "start"]],
     "not": _LISTINGS + _WORK + ["promote", "promoting", "advertis*", "wedding", "volunteer*"],
     "answers": ["Crowd-pleasers that work almost anywhere: a block party or potluck, an outdoor movie night in the "
                 "park, a farmers or craft market, a community clean-up or garden day, a fun run, a holiday parade or "
                 "tree lighting, and a trivia or game night at the library. Free, family-friendly events with food "
                 "draw the biggest crowds."]},
    {"id": "community.events.kinds",
     "any": ["events", "event", "festivals", "celebrations"],
     "also": [["community", "communities", "town", "towns", "local", "neighborhood", "neighborhoods", "village",
               "villages", "city", "cities"],
              ["kind*", "type*", "sort*", "common", "usually", "typical*", "examples", "what are some"]],
     "not": _LISTINGS + _WORK + ["promote", "promoting", "advertis*", "host", "hosting", "plan*", "organi*", "free",
                                 "cost", "costs", "price*", "how much", "ticket*", "what time", "when do", "when does",
                                 "how long", "safe"],
     "answers": ["Most communities hold farmers markets, parades and holiday celebrations, summer concerts and movies in "
                 "the park, fairs and festivals, charity runs and fundraisers, library programs, and clean-up or "
                 "volunteer days. Many towns add seasonal events too, like fall harvest festivals and winter tree "
                 "lightings."]},
    {"id": "community.events.why_they_matter",
     "any": ["community events", "local events", "local festivals", "community festivals", "town festivals",
             "community gatherings", "neighborhood events", "town events", "community celebrations"],
     "also": [["why", "important", "importance", "benefit*", "matter", "good for", "point of"]],
     "not": _WORK,
     "answers": ["Community events bring neighbors who might never meet into the same place, which builds friendships, "
                 "trust and a sense of belonging. They also support local businesses and artists, raise money for good "
                 "causes, keep local traditions alive, and give kids and older people a free, safe way to get out and "
                 "connect."]},
    {"id": "community.events.promote",
     "any": ["promote", "promoting", "advertise", "advertising", "publicize", "publicise", "get the word out",
             "getting the word out", "spread the word", "spreading the word", "get people to come",
             "get more people to come", "attract people", "draw a crowd", "boost attendance"],
     "also": [["community event*", "local event*", "fundraiser*", "festival", "fair", "market", "block party",
               "town event*", "neighborhood event*", "charity event*", "school event*", "library event*", "event"]],
     "not": ["my business", "my product", "my shop", "my store", "my brand", "my band", "my music", "my book",
             "my channel", "my youtube", "instagram account", "sales", "healthy", "health", "safety", "inclusion",
             "inclusive", "diversity", "kindness", "recycling", "sustainab*", "job", "career"],
     "answers": ["List it on Facebook Events, Nextdoor and Eventbrite, and ask your town, library and local news site "
                 "to add it to their community calendars. Put bright flyers in coffee shops, libraries and schools, ask "
                 "local businesses and groups to share it, and post reminders a week before and the day before."]},
    {"id": "community.events.parade_organizing",
     "any": ["parade", "parades"],
     "also": [["organi*", "plan*", "put on", "run", "start", "permit*", "who decides", "who runs", "who plans",
               "how do"]],
     "not": ["watch", "watching", "tonight", "today", "route", "when is", "what time", "where is", "where can",
             "wear", "rain", "macy*", "rose parade", "pride", "float", "costume", "my kid", "my son", "my daughter",
             "marching in", "march in", "in the parade", "mardi gras"],
     "answers": ["A local parade is usually run by the city's events or parks department or a volunteer committee, "
                 "often with a civic group like the Chamber of Commerce or Rotary. Organizers apply for a city permit "
                 "months ahead, plan the route and street closures with police, sign up floats, bands and marching "
                 "groups, arrange insurance and volunteers, and pay for it with sponsors and entry fees."]},

    {"id": "community.government.town_meeting",
     "any": ["town hall meeting", "town hall meetings", "town meeting", "town meetings", "city council meeting",
             "city council meetings", "council meeting", "council meetings", "public hearing", "public hearings",
             "school board meeting", "school board meetings"],
     "also": [["what happens", "what is", "what are", "how do", "how does", "work", "go to", "going to", "attend*",
               "speak", "expect", "can i", "anyone", "first time"]],
     "not": ["wear", "outfit", "minutes template", "work meeting", "zoom"],
     "answers": ["At a town hall or council meeting, local officials discuss and vote on things like the budget, zoning, "
                 "roads and new local rules, and there's usually a public comment period where anyone can speak for two "
                 "or three minutes. Meetings are open to the public, the agenda is posted on the city's website a few "
                 "days ahead, and you often sign up at the door to speak."]},
    {"id": "community.government.get_involved",
     "any": ["local government", "local politics", "city government", "town government", "city council",
             "town council", "county government", "city hall", "local issues", "local elections", "civic life",
             "local decisions"],
     "also": [["get involved", "involved", "participate", "participating", "have a say", "have my say",
               "make my voice heard", "voice heard", "influence", "make a difference", "engaged", "civic"]],
     "not": ["volunteer*", "school project", "kids", "children", "church"],
     "answers": ["Start by going to a city council or school board meeting (agendas are on your city's website) and "
                 "speaking during public comment on issues you care about. You can also email your council member, "
                 "vote in local elections, join a neighborhood association, or apply for a city advisory board or "
                 "commission, many of which need residents."]},
    {"id": "community.government.local_elections",
     "any": ["local officials", "local elections", "mayor", "mayors", "city council members", "council members",
             "council member", "city council", "school board", "county commissioners", "local leaders", "city officials"],
     "also": [["elected", "elect", "chosen", "picked", "voted", "become", "run for", "running for", "term", "terms",
               "how long do"]],
     "not": ["president", "governor", "senator*", "congress", "student council", "class president", "prime minister"],
     "answers": ["Mayors, city council members and school board members are elected by voters who live in that city or "
                 "district, usually for two- or four-year terms. Local elections are often held in odd-numbered years or "
                 "alongside primaries, and many are nonpartisan. To run, you typically file paperwork with the city "
                 "clerk and gather a set number of signatures from local voters."]},
    {"id": "community.government.city_vs_county",
     "any": ["county government", "county", "counties", "the county"],
     "also": [["city council", "city government", "city", "cities", "town", "towns", "municipal"],
              ["difference", "different", "vs", "versus", "compare", "compared", "which does what", "who does what"]],
     "not": ["country", "countries"],
     "answers": ["A city council governs just the city: it passes local laws and the city budget and runs services like "
                 "police, parks, water and trash pickup inside city limits. County government covers a bigger area, "
                 "including cities and the land between them, and usually handles courts and jails, property records "
                 "and taxes, elections, public health and roads outside cities."]},

    {"id": "community.services.community_center",
     "any": ["community center", "community centers", "community centre", "community centres", "rec center",
             "rec centers", "recreation center", "recreation centers", "civic center"],
     "also": [["offer", "offers", "services", "provide", "programs", "activities", "what do", "what does", "what can",
               "used for", "go there"]],
     "not": ["near me", "find", "hours", "open today", "open on", "membership cost", "how much"],
     "answers": ["Community centers usually offer a gym, fitness classes and sometimes a pool, classes like art, dance, "
                 "cooking and languages, after-school programs and summer camps for kids, and senior programs and "
                 "lunches. Many also host free events, tutoring, health screenings and support groups, and rent out "
                 "rooms for parties and meetings, often at low cost for residents."]},
    {"id": "community.services.seniors",
     "any": ["seniors", "senior citizens", "elderly people", "the elderly", "older adults", "older people",
             "retirees", "elderly residents"],
     "also": [["community services", "local services", "community programs", "local programs", "services for",
               "programs for", "help for", "help can", "support for", "resources for", "help available",
               "services available"]],
     "not": ["discount*", "travel", "phone", "computer", "exercise", "fitness", "gift*"],
     "answers": ["Most areas offer Meals on Wheels and senior lunch programs, free or cheap rides to appointments and "
                 "shopping, senior centers with classes and social events, in-home help with chores and personal care, "
                 "caregiver support, and free counseling on Medicare and benefits. Your local Area Agency on Aging, "
                 "reached through 211 or eldercare.acl.gov, connects people to all of them."]},
    {"id": "community.services.library_events",
     "any": ["library", "libraries"],
     "also": [["events", "programs", "activities", "classes", "workshops", "host", "hold", "put on"],
              ["kind*", "type*", "what", "usually", "typically", "sort*"]],
     "not": ["near me", "nearby", "this weekend", "today", "tonight", "hours", "open", "code", "python", "software",
             "javascript", "npm", "import", "alexandria", "history", "ancient", "burn*", "congress", "led to"],
     "answers": ["Most public libraries host storytimes for babies and young kids, book clubs, author talks, and free "
                 "classes on computers, job hunting and languages. Many also run teen game nights, craft and maker "
                 "workshops, English conversation groups, summer reading challenges and free tax help in the spring, "
                 "all free to attend."]},

    {"id": "community.diversity.celebrate",
     "any": ["diversity", "different cultures", "cultural diversity", "multicultural", "many cultures",
             "other cultures", "different backgrounds"],
     "also": [["celebrate", "celebrating", "honor", "embrace", "promote", "ways to", "ideas", "activities", "events"],
              ["community", "communities", "neighborhood", "town", "city", "neighbors", "library"]],
     "not": _WORK + ["school", "classroom", "students", "teacher*", "kids", "children", "biodiversity", "species"],
     "answers": ["Host a cultural potluck or festival where families share food, music and traditions, and invite "
                 "neighbors to each other's holidays. Libraries and community centers can run heritage months, "
                 "language exchanges and storytimes in different languages, and shopping at local businesses run by "
                 "immigrant families helps too. Asking people about their traditions, and really listening, is the "
                 "simplest start."]},
    {"id": "community.diversity.why_good",
     "any": ["diversity", "diverse community", "diverse communities", "diverse neighborhood", "diverse neighborhoods",
             "different cultures", "cultural diversity", "multicultural"],
     "also": [["why", "good", "benefit*", "important", "matter", "advantages", "positive"],
              ["community", "communities", "neighborhood", "neighborhoods", "town", "city", "society", "country"]],
     "not": _WORK + ["biodiversity", "species", "ecosystem", "garden", "plants", "portfolio", "invest*", "gut"],
     "answers": ["A diverse community brings together different ideas, skills and experiences, which helps solve "
                 "problems and brings new businesses, food, music and festivals. Growing up around many cultures also "
                 "teaches kids empathy and how to get along with all kinds of people, and it helps newcomers feel "
                 "welcome."]},
    {"id": "community.diversity.school_welcome",
     "any": ["different cultures", "other cultures", "different backgrounds", "new to the country", "immigrant students",
             "immigrant kids", "immigrant children", "english learners", "refugee students", "refugee kids",
             "refugee children", "diverse students"],
     "also": [["school", "schools", "teacher*", "class", "classroom", "students"],
              ["welcome", "welcomed", "included", "include", "belong", "help", "support", "feel at home"]],
     "answers": ["Schools can pair newcomers with a buddy, learn to say every child's name correctly, and fill classrooms "
                 "with books, flags and art from students' cultures. Celebrating different holidays, offering "
                 "English-learner support and translated notes home, and inviting families to share traditions all "
                 "help kids feel they belong."]},

    {"id": "community.types.rural_pros_cons",
     "any": ["rural area", "rural areas", "the countryside", "rural community", "rural communities",
             "rural town", "small town", "small towns", "rural life", "country life"],
     "also": [["pros and cons", "advantages", "disadvantages", "benefits", "downsides", "good and bad", "pros", "cons",
               "drawbacks", "upsides"]],
     "not": ["vs city", "versus city", "move to", "moving to", "moving from", "move from"],
     "answers": ["The upsides of rural life are space, quiet, cleaner air, cheaper housing, little traffic and close-knit "
                 "neighbors. The downsides are long drives to stores, doctors and jobs, fewer job and school choices, "
                 "slower internet, little or no public transport, and fewer restaurants and things to do."]},
    {"id": "community.types.rural_to_city",
     "any": ["rural areas to cities", "rural areas to the city", "move to cities", "moving to cities", "move to the cities",
             "leave rural areas", "leaving rural areas", "rural to urban", "move from rural", "moving from rural",
             "urbanization", "urbanisation", "leave the countryside", "leaving the countryside", "leave small towns",
             "leaving small towns", "move to the city from"],
     "also": [["why", "reason*", "cause*", "what makes", "how come"]],
     "answers": ["Most people move from rural areas to cities for work: cities have more and better-paid jobs, "
                 "especially as farming needs fewer workers. Cities also offer more colleges, hospitals, shops and "
                 "entertainment, and many young people move for school and stay. This shift is called urbanization, and "
                 "it's why more than half the world now lives in cities."]},
    {"id": "community.types.rural_jobs",
     "any": ["rural communities", "rural community", "rural areas", "rural area", "rural towns", "small towns",
             "the countryside"],
     "also": [["jobs", "work", "careers", "for a living", "occupations", "industries"]],
     "not": ["remote work", "internet", "wifi", "commute"],
     "answers": ["Farming and ranching are the classic rural jobs, along with forestry, fishing and mining. Rural towns "
                 "also need teachers, nurses, truck drivers, mechanics, shop owners and construction workers, and more "
                 "people now work remotely from the countryside."]},
    {"id": "community.types.city_to_small_town",
     "any": ["small town", "smaller town", "a rural area", "the countryside", "a village"],
     "also": [["moving from", "move from", "moved from", "moving to", "move to", "moved to", "relocating"],
              ["city", "big city", "the city"],
              ["expect", "adjust", "like", "prepare", "tips", "know", "different", "adapt"]],
     "answers": ["Expect a slower pace and a tighter community: people say hello, news travels fast and neighbors notice "
                 "newcomers. You'll drive more, since stores and doctors are farther away and public transport is rare, "
                 "and fewer places stay open late. Join local events, clubs or a church early and shop at local "
                 "businesses, and you'll settle in faster."]},

    {"id": "community.neighbors.watch_group",
     "any": ["neighborhood watch", "neighbourhood watch", "block watch", "crime watch"],
     "also": [["start", "starting", "set up", "create", "organi*", "form", "begin", "join"]],
     "answers": ["Talk to a few neighbors, then call your police department's community-relations officer, who can help "
                 "set it up and often comes to the first meeting. Hold a kickoff meeting, share contact details and a "
                 "group chat for reporting suspicious activity, and register with National Neighborhood Watch for signs "
                 "and training. Members watch and report to police; they never confront anyone."]},
    {"id": "community.neighbors.noise_report",
     "any": ["noisy neighbor", "noisy neighbors", "noisy neighbour", "noisy neighbours", "loud neighbor",
             "loud neighbors", "loud neighbour", "loud neighbours", "noise complaint", "noise complaints",
             "neighbors are loud", "neighbor is loud", "neighbors are so loud", "neighbor plays loud music"],
     "also": [["report", "complain", "complaint", "city", "police", "who do i call", "who should i call", "file",
               "landlord", "what can i do", "what should i do"]],
     "not": ["soundproof*", "rug", "rugs", "curtain*", "earplugs", "white noise"],
     "answers": ["Try a friendly word or a note first, since many people don't realize how far sound carries. If it keeps "
                 "happening, keep a log of dates and times and report it to 311 or the police non-emergency number; most "
                 "cities have quiet hours starting around 10 PM. If you rent, tell your landlord too, since noise usually "
                 "breaks the lease rules."]},
]
