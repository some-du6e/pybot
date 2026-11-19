"""Picks among islands, parks, cruise lines, garden plants, pet birds, reptiles and fish, card
games, film series, US states, waterfalls and dinosaurs (task #879): everyday lists people ask
"which one is the biggest / easiest / best for kids?" about."""

_HAWAII = ["hawaii", "hawaiian", "island", "islands"]
_HAWAII_DOMAIN = ["hawaiian island", "hawaiian islands", "islands of hawaii", "islands in hawaii",
                  "island in hawaii", "hawaii islands", "hawaii island"]
_DISNEY = ["disney", "park", "parks", "theme park", "theme parks"]
_DISNEY_DOMAIN = ["disney park", "disney parks", "disney world park", "disney world parks",
                  "parks at disney world", "parks in disney world", "walt disney world"]
_CRUISE = ["cruise", "cruises", "cruising", "ship", "ships", "sailing", "sailings"]
_CRUISE_DOMAIN = ["cruise line", "cruise lines", "cruise company", "cruise companies"]
_GROW = ["grow", "growing", "garden", "gardening", "plant", "planting", "seed", "seeds"]
_BIRD = ["bird", "birds", "pet", "pets"]
_REPTILE = ["reptile", "reptiles", "lizard", "lizards", "pet", "pets"]
_FISH = ["fish", "aquarium", "tank"]
_CARDS = ["card", "cards", "game", "games"]
_STATES = ["state", "states"]
_STATES_DOMAIN = ["us state", "us states", "american state", "american states", "states in the us",
                  "states in america", "state in the us", "u s states", "50 states", "fifty states"]
_FALLS = ["waterfall", "waterfalls", "falls"]
_DINO = ["dinosaur", "dinosaurs"]

PICKS = [
    {"id": "travel.hawaii.oahu", "domain": _HAWAII_DOMAIN,
     "items": ["oahu", "honolulu", "waikiki"], "with": _HAWAII,
     "traits": ["popular", "easiest", "cheapest", "nightlife"],
     "answers": ["Oahu is the most visited island and the easiest for a first trip: Honolulu has the most "
                 "flights, hotels and restaurants, and Waikiki Beach, Pearl Harbor and the North Shore are all "
                 "within an hour."]},
    {"id": "travel.hawaii.big_island", "domain": _HAWAII_DOMAIN,
     "items": ["big island", "hawaii island", "island of hawaii"], "with": _HAWAII,
     "traits": ["biggest", "volcano", "volcanoes", "lava"],
     "answers": ["The Big Island (Hawaii Island) is the biggest, larger than all the other islands combined, "
                 "and it's the one with active volcanoes in Hawaii Volcanoes National Park, black-sand beaches "
                 "and stargazing on Mauna Kea."]},
    {"id": "travel.hawaii.kauai", "domain": _HAWAII_DOMAIN,
     "items": ["kauai"], "with": _HAWAII,
     "traits": ["oldest", "hiking", "hike", "hikes", "quiet", "quietest", "nature", "scenery", "relaxing"],
     "answers": ["Kauai is the oldest of the main islands and the best for nature: the Na Pali Coast, Waimea "
                 "Canyon and the rainforest trails make it the green, quiet choice, with fewer crowds than Oahu "
                 "or Maui."]},
    {"id": "travel.hawaii.maui", "domain": _HAWAII_DOMAIN,
     "items": ["maui"], "with": _HAWAII,
     "traits": ["honeymoon", "romantic", "couples", "beach", "beaches", "whale", "whales"],
     "answers": ["Maui is the favorite for honeymoons and beaches: sunrise at Haleakala, the Road to Hana and "
                 "winter whale watching, with resorts in Wailea and Kaanapali."]},

    {"id": "travel.disney.magic_kingdom", "domain": _DISNEY_DOMAIN,
     "items": ["magic kingdom"], "with": _DISNEY,
     "traits": ["popular", "kids", "children", "toddlers", "classic"],
     "answers": ["Magic Kingdom is the most visited theme park in the world and the classic pick for kids and "
                 "first visits, with Cinderella Castle, the fireworks and rides like Peter Pan's Flight and Space "
                 "Mountain."]},
    {"id": "travel.disney.animal_kingdom", "domain": _DISNEY_DOMAIN,
     "items": ["animal kingdom"], "with": _DISNEY,
     "traits": ["biggest", "animals", "wildlife", "safari"],
     "answers": ["Animal Kingdom is the biggest Disney park, about 580 acres, and the one for animal lovers: "
                 "Kilimanjaro Safaris, Pandora with Flight of Passage, and Expedition Everest."]},
    {"id": "travel.disney.epcot", "domain": _DISNEY_DOMAIN,
     "items": ["epcot"], "with": _DISNEY,
     "traits": ["adults", "grownups", "food", "drinks", "foodies"],
     "answers": ["EPCOT is the favorite for adults: the World Showcase serves food and drinks from 11 countries "
                 "around the lagoon, and its festivals add more through the year."]},

    {"id": "travel.cruise.royal_caribbean", "domain": _CRUISE_DOMAIN,
     "items": ["royal caribbean"], "with": _CRUISE,
     "traits": ["biggest", "family", "families", "kids", "activities"],
     "answers": ["Royal Caribbean has the biggest ships, including Icon of the Seas, the largest cruise ship in "
                 "the world, with water parks, climbing walls and ice rinks that keep families busy."]},
    {"id": "travel.cruise.carnival", "domain": _CRUISE_DOMAIN,
     "items": ["carnival"], "with": _CRUISE,
     "traits": ["cheapest", "popular", "party", "fun"],
     "answers": ["Carnival is usually the cheapest and the most popular, carrying more passengers than any other "
                 "line, with short sailings from many US ports and a casual, fun feel."]},
    {"id": "travel.cruise.disney", "domain": _CRUISE_DOMAIN,
     "items": ["disney cruise", "disney cruise line"], "with": _CRUISE,
     "traits": ["kids", "children", "toddlers", "priciest"],
     "answers": ["Disney Cruise Line is the best for young kids, with characters, great kids' clubs and "
                 "excellent service, though it usually costs the most."]},
    {"id": "travel.cruise.viking", "domain": _CRUISE_DOMAIN,
     "items": ["viking"], "with": _CRUISE,
     "traits": ["adults", "quiet", "quietest", "older", "seniors", "river"],
     "answers": ["Viking is the pick for adults who want a quiet trip: no one under 18, no casinos, and port "
                 "talks and an excursion in each port included, on the oceans and on Europe's rivers."]},

    {"id": "garden.veg.radishes",
     "domain": ["vegetables to grow", "vegetable garden", "vegetable gardens", "grow vegetables",
                "growing vegetables", "veggies to grow", "grow veggies", "vegetables to plant"],
     "items": ["radish", "radishes"], "with": _GROW,
     "traits": ["easiest", "fastest", "kids"],
     "answers": ["Radishes are the easiest and fastest: sow the seeds straight into the ground and pull them in "
                 "about four weeks. Lettuce, zucchini and bush beans are nearly as foolproof."]},
    {"id": "garden.herbs.mint",
     "domain": ["herbs to grow", "herb garden", "herb gardens", "grow herbs", "growing herbs", "herbs indoors",
                "herbs on a windowsill", "herbs to plant"],
     "items": ["mint"], "with": ["herb", "herbs", "grow", "growing", "garden", "pot", "pots", "windowsill"],
     "traits": ["easiest", "fastest", "kids"],
     "answers": ["Mint is the easiest herb to grow and almost impossible to kill, but give it its own pot because "
                 "it spreads everywhere. Chives, parsley and basil are easy too on a sunny windowsill."]},

    {"id": "pets.bird.budgie",
     "domain": ["pet bird", "pet birds", "bird as a pet", "birds as pets", "bird for a pet", "birds for pets"],
     "items": ["budgie", "budgies", "parakeet", "parakeets"], "with": _BIRD,
     "traits": ["easiest", "cheapest", "smallest", "kids", "children"],
     "answers": ["A budgie (parakeet) is the easiest pet bird for beginners: small, cheap, cheerful and happy in "
                 "a modest cage, and it can learn a few words. Keep two if you're out a lot, since they're "
                 "social."]},
    {"id": "pets.bird.african_grey",
     "domain": ["pet bird", "pet birds", "bird as a pet", "birds as pets", "bird for a pet", "birds for pets"],
     "items": ["african grey", "african greys", "african gray"], "with": _BIRD,
     "traits": ["smartest", "smart", "intelligent", "talk", "talking", "talker", "talkers", "speak"],
     "answers": ["The African grey is the smartest and the best talker, with a vocabulary that can reach "
                 "hundreds of words, but it lives 40 to 60 years and needs hours of attention every day."]},
    {"id": "pets.reptile.leopard_gecko",
     "domain": ["pet reptile", "pet reptiles", "reptile as a pet", "reptiles as pets", "pet lizard",
                "pet lizards", "lizard as a pet", "lizards as pets"],
     "items": ["leopard gecko", "leopard geckos"], "with": _REPTILE,
     "traits": ["easiest", "smallest", "cheapest", "kids", "children"],
     "answers": ["A leopard gecko is the easiest reptile to start with: small, docile and easy to handle, happy "
                 "in a 20-gallon tank with a warm spot, and it eats insects a few times a week."]},
    {"id": "pets.reptile.bearded_dragon",
     "domain": ["pet reptile", "pet reptiles", "reptile as a pet", "reptiles as pets", "pet lizard",
                "pet lizards", "lizard as a pet", "lizards as pets"],
     "items": ["bearded dragon", "bearded dragons"], "with": _REPTILE,
     "traits": ["friendliest", "friendly", "social", "cuddly", "handle"],
     "answers": ["A bearded dragon is the friendliest, calm enough to ride on your shoulder, though it needs a "
                 "bigger tank (about 4 by 2 feet) and a UVB light."]},
    {"id": "pets.fish.betta_guppy",
     "domain": ["aquarium fish", "fish for a tank", "fish for an aquarium", "fish for beginners",
                "freshwater fish", "beginner fish", "pet fish", "fish as pets", "fish tank", "fish tanks"],
     "items": ["betta", "bettas", "guppy", "guppies"], "with": _FISH,
     "traits": ["easiest", "kids", "children", "colorful"],
     "answers": ["Bettas and guppies are the easiest for beginners: hardy, colorful and fine in a small heated "
                 "tank (5 gallons for one betta, 10 or more for a few guppies). Let the tank cycle for a few "
                 "weeks before adding fish."]},

    {"id": "games.cards.uno", "domain": ["card game", "card games"],
     "items": ["uno", "go fish"], "with": _CARDS,
     "traits": ["easiest", "kids", "children", "family", "families"],
     "answers": ["Uno is the easiest to pick up, since you only match a color or a number, which makes it great "
                 "for kids and mixed groups; Go Fish is even simpler for little ones."]},
    {"id": "games.cards.poker", "domain": ["card game", "card games"],
     "items": ["poker", "texas hold em", "hold em"], "with": _CARDS,
     "traits": ["popular"],
     "answers": ["Poker, especially Texas Hold'em, is the most popular card game in the world, played everywhere "
                 "from kitchen tables to the World Series of Poker."]},

    {"id": "ent.marvel.endgame",
     "domain": ["marvel movie", "marvel movies", "marvel film", "marvel films", "mcu movie", "mcu movies",
                "avengers movie", "avengers movies"],
     "items": ["endgame"], "with": ["marvel", "avengers", "mcu", "movie", "movies", "film", "films"],
     "traits": ["biggest", "popular", "longest"],
     "answers": ["Avengers: Endgame is the biggest, about $2.8 billion worldwide, the second-highest-grossing "
                 "film ever, and at just over three hours it's also the longest Marvel movie."]},
    {"id": "ent.potter.order_of_the_phoenix",
     "domain": ["harry potter book", "harry potter books", "harry potter series", "harry potter novels"],
     "items": ["order of the phoenix"], "with": ["harry potter", "book", "books", "novel", "novels"],
     "traits": ["longest", "biggest", "thickest", "heaviest"],
     "answers": ["Harry Potter and the Order of the Phoenix is the longest, about 257,000 words (870 pages in "
                 "the US edition), while Philosopher's Stone, the first, is the shortest."]},

    {"id": "geo.states.alaska", "domain": _STATES_DOMAIN,
     "items": ["alaska"], "with": _STATES,
     "traits": ["biggest", "coldest"],
     "answers": ["Alaska is the biggest state by far, about 665,000 square miles (1.7 million km²), more than "
                 "twice the size of Texas, and it's also the coldest."]},
    {"id": "geo.states.rhode_island", "domain": _STATES_DOMAIN,
     "items": ["rhode island"], "with": _STATES,
     "traits": ["smallest"],
     "answers": ["Rhode Island is the smallest state, about 1,214 square miles (3,144 km²), roughly 48 miles "
                 "long and 37 miles wide."]},
    {"id": "geo.states.california", "domain": _STATES_DOMAIN,
     "items": ["california"], "with": _STATES,
     "traits": ["populous", "populated", "people", "population"],
     "answers": ["California has the most people, about 39 million, followed by Texas and Florida."]},

    {"id": "geo.falls.angel", "domain": ["waterfall", "waterfalls"],
     "items": ["angel falls"], "with": _FALLS,
     "traits": ["tallest"],
     "answers": ["Angel Falls in Venezuela is the tallest, dropping 979 m (3,212 ft) in all, with an unbroken "
                 "plunge of 807 m, nearly 20 times the height of Niagara."]},
    {"id": "geo.falls.victoria", "domain": ["waterfall", "waterfalls"],
     "items": ["victoria falls"], "with": _FALLS,
     "traits": ["biggest", "widest", "wide"],
     "answers": ["Victoria Falls on the Zambia-Zimbabwe border is the biggest single curtain of falling water, "
                 "about 1.7 km (1 mile) wide and 108 m (355 ft) tall."]},
    {"id": "geo.falls.niagara", "domain": ["waterfall", "waterfalls"],
     "items": ["niagara"], "with": _FALLS,
     "traits": ["popular", "visited"],
     "answers": ["Niagara Falls is the most visited, with millions of people a year on the US-Canada border, "
                 "and the Maid of the Mist boat ride takes you right up to the spray."]},

    {"id": "school.dino.titanosaur", "domain": _DINO,
     "items": ["argentinosaurus", "titanosaur", "titanosaurs", "patagotitan"], "with": _DINO,
     "traits": ["biggest", "heaviest", "longest"],
     "answers": ["The biggest were the long-necked titanosaurs such as Argentinosaurus, about 35 m (115 ft) long "
                 "and around 70 tonnes, as heavy as ten elephants."]},
    {"id": "school.dino.t_rex", "domain": _DINO,
     "items": ["t rex", "tyrannosaurus", "tyrannosaurus rex"], "with": _DINO,
     "traits": ["popular", "strongest", "scariest", "dangerous"],
     "answers": ["Tyrannosaurus rex is the most famous, and it had the strongest bite of any land animal we "
                 "know, with teeth up to 30 cm (12 in) long counting the root."]},
    {"id": "school.dino.troodon", "domain": _DINO,
     "items": ["troodon"], "with": _DINO,
     "traits": ["smartest", "smart", "intelligent"],
     "answers": ["Troodon is usually called the smartest dinosaur: it had one of the largest brains for its body "
                 "size, close to a modern bird's, and big forward-facing eyes."]},
]
