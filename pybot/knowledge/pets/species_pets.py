"""The generic pet row for the pet species table (pybot/modules/pet_species.py; no ENTRIES, so the
knowledge module skips this file): "pet" with no species named ("How often should I take my pet
to the vet?"). It answers only when no other species is in the message, and for any species but
dogs it also answers the asks in the module's ANY_PET set (choosing a vet, sitters, microchips,
insurance, fostering, pet-proofing, groomers, moving, and the adoption asks, which dogs borrow too).
A "" cell leaves the ask to the lists in pybot/knowledge/lists/family_pets.py and the fallback rows,
which answer the common dev shapes well (benefits, breeds, toys, food, grooming products, "which
pet?" with no constraint). The catch-all "adopt" cell stays "": one process cell for every
adoption ask lost on val (2026-11-17), so each adoption ask has its own cell instead."""

SPECIES = [
    {"id": "pet",
     "names": ["pet", "pets", "furry friend", "furry friends", "fur baby", "fur babies", "furbaby", "animal companion",
               "family pet"],
     "not": ["teacher's pet", "pet rock", "pet rocks"],
     "cost": ("A cat costs roughly $1,000 to $1,500 a year and a dog about $1,500 to $3,000 or more depending on size, "
              "covering food, routine vet care and vaccines, flea and worm prevention, toys and grooming. The first year "
              "costs more with adoption fees, spaying or neutering, a microchip and supplies."),
     "vacation": ("The main options are a pet sitter who visits or stays in your home (the least stressful for cats and "
                  "anxious pets), a trusted friend, or a boarding kennel or vet clinic. Book early for holidays, check "
                  "reviews, and leave food, medications, the vet's number and a written routine."),
     "left_alone": ("Most adult cats handle a workday alone fine, but dogs shouldn't go more than about 4 to 6 hours "
                    "without a walk or a midday visit. Leave fresh water, a puzzle feeder or a few rotated toys and a "
                    "comfy spot with a view, and use a dog walker or daycare for long days."),
     "sitter": ("Look for a sitter with good reviews or references, pet first-aid training and insurance, and do a "
                "meet-and-greet first to see how they handle your pet. Agree on visit times and costs, and leave a "
                "written routine with feeding amounts, medications, the vet's number and an emergency contact."),
     "moving": ("Keep your pet's routine as steady as you can: pack their things last, unpack them first, and keep them "
                "in a quiet room or with a friend on moving day so they can't slip out. Update the microchip and ID tag "
                "with your new address, and let them explore the new home a room at a time."),
     "vet": ("Most adult dogs and cats need a check-up once a year, and seniors (about 7 for dogs and 10 for cats) "
             "every six months. Puppies and kittens visit every 3 to 4 weeks for vaccines until about 16 weeks; the "
             "core vaccines are rabies plus a combination shot (DHPP for dogs, FVRCP for cats)."),
     "vet_choose": ("Ask friends, neighbors or local pet groups for recommendations, then check reviews and visit: a good "
                    "clinic is clean, explains things without rushing, gives clear prices and has after-hours emergency "
                    "cover. AAHA accreditation or a Fear Free certified vet is a plus, and exotic pets need a vet who "
                    "treats their species."),
     "groomer": ("Look for a groomer with strong reviews who will show you the grooming area, asks about your pet's "
                 "health and temperament, and never sedates or leaves pets unattended under a dryer. Ask what's included "
                 "(bath, haircut, nails, ears), the price, and how long your pet will be there."),
     "microchip": ("Yes, a microchip is worth it: a rice-sized chip goes under the skin in a quick, inexpensive procedure "
                   "(about $25 to $75) and lasts for life. Vets and shelters scan lost pets for it, so register the chip "
                   "and keep your contact details up to date; it isn't a GPS tracker."),
     "insurance": ("Pet insurance is worth it if a surprise $2,000 to $5,000 vet bill would be hard to cover. "
                   "Accident-and-illness plans from companies like Trupanion, Healthy Paws, Lemonade or Nationwide "
                   "usually cost about $15 to $40 a month for cats and $30 to $70 for dogs, and enrolling young keeps "
                   "more conditions covered."),
     "fleas": ("Constant scratching is most often fleas, so check the coat for fleas or black specks near the tail, and "
               "treat every pet in the home with a vet-recommended preventive like NexGard for dogs or Revolution for "
               "cats. Allergies to food or pollen, dry skin and mites are the other usual causes, so see your vet if it "
               "lasts or the skin looks red, scabby or bald."),
     "sad": ("Pets can seem down after a change like a move, a new baby or pet, losing a companion or less time with "
             "you, but low energy, hiding or eating less can also mean pain or illness, so check with your vet if it "
             "lasts more than a day or two. Keep their routine steady, and add short daily play sessions, walks or "
             "puzzle feeders and extra time together."),
     "foster": ("Fostering means caring for a shelter or rescue animal in your home until it's adopted, usually for a few "
                "weeks to a few months. The rescue typically covers food, vet care and supplies, while you provide a safe "
                "space, basic training and updates, and it's a great way to see if a pet fits your life."),
     "proofing": ("Before a new pet comes home, tuck away cords, cleaning products, medicines and small objects, secure "
                  "trash cans, and check your houseplants, since lilies, sago palms and pothos are toxic. Set up a quiet "
                  "room with a bed, water, food and a litter box or potty spot, and block gaps behind appliances."),
     "aging": ("Older pets do best with shorter, gentler exercise, a soft orthopedic bed, ramps or steps to favorite "
               "spots, and food made for seniors. Book vet checks every six months with blood work, since arthritis, "
               "kidney disease and dental problems are common and easier to manage when caught early."),
     "treats": ("Healthy treats for dogs include carrot sticks, green beans, apple slices without seeds, blueberries and "
                "plain cooked chicken, and cats love freeze-dried chicken or fish. Keep treats under 10% of daily "
                "calories, and never give grapes, raisins, onions, chocolate or anything with xylitol."),
     "apartment": ("Cats are one of the best apartment pets, along with small or calm dogs like Cavaliers, Shih Tzus, "
                   "French Bulldogs or retired greyhounds, and small pets like rabbits, guinea pigs, budgies or fish. "
                   "Check your lease for pet rules first, and pick an adult animal whose energy level you know."),
     "allergies": ("If you have allergies, consider low-shedding dogs like poodles, bichons and schnauzers, cats like the "
                   "Siberian or Devon Rex, or pets without fur or dander, such as fish, turtles or lizards. No pet is "
                   "truly hypoallergenic, so spend time with the animal first, and use a HEPA filter and keep pets out "
                   "of the bedroom."),
     "happy": ("A happy pet eats and plays normally, has a relaxed body and seeks you out: in dogs, a loose, wagging tail "
               "and soft eyes; in cats, slow blinks, purring, kneading and a tail held high. New hiding, changes in "
               "appetite or destructive habits can mean stress or pain, so check with your vet."),
     "exercise": ("Most dogs need 30 minutes to 2 hours of activity a day depending on breed and age, and cats about 20 "
                  "to 30 minutes of active play. Indoors, try fetch down a hallway, tug-of-war, hide-and-seek with treats "
                  "and puzzle feeders, or wand toys and a cat tree for cats."),
     # Which pet, for whom: the module refines "What pet should I get?" by who it is for.
     "kids": ("Guinea pigs are one of the best first pets for kids: gentle, chatty, awake in the day and rarely bite. "
              "A betta fish suits little ones, and a calm adult cat or a patient dog like a Labrador or golden "
              "retriever suits families ready for more care. Under about age 8, an adult should do most of the care."),
     "seniors": ("Good pets for older people are adult cats, small calm dogs like a Cavalier King Charles Spaniel or Shih "
                 "Tzu, older shelter dogs, budgies or canaries, and fish. A grown animal is usually best, since it's "
                 "calmer, already trained and its personality is known, and it needs far less exercise than a puppy."),
     "busy": ("With long days or lots of travel, a cat is the classic choice: independent, litter-trained and fine alone "
              "through a workday, and two cats keep each other company. Fish, leopard geckos and other reptiles need "
              "even less daily attention. A dog can work too, but plan on a midday walker or doggy daycare."),
     "budget": ("Fish like a betta are the cheapest pets to keep: after a $50 to $100 tank setup, food costs a few dollars "
                "a month. Hamsters, gerbils, rats and budgies run a few hundred dollars a year, guinea pigs and rabbits "
                "more because of hay, fresh veggies and vet care, and cats and dogs about $1,000 to $3,000 a year."),
     "first_time": ("Good first pets are guinea pigs, budgies, a betta fish or an adult cat: they forgive beginner "
                    "mistakes and need no training. If you want a dog, an adult rescue with a calm, known temperament or "
                    "an easygoing breed like a Cavalier King Charles Spaniel is much easier than a puppy."),
     "consider": ("Think about time, space and money first: dogs need walks, training and company every day, cats are "
                  "more independent, and a pet costs about $1,000 to $3,000 a year plus emergencies. Check that your "
                  "lease allows pets and nobody at home is allergic, and remember cats and dogs live 10 to 20 years."),
     "ready": ("You're likely ready if you have time every day for feeding, play and, for a dog, walks; room in your "
               "budget for $1,000 to $3,000 a year plus emergencies; a home and landlord that allow pets; and a plan "
               "for trips. Pets live 10 to 20 years, so picture where you'll be by then. Fostering first is a great test."),
     # Adoption asks, one cell each; "adopt" (any other adoption ask) stays "".
     "adopt_fee": ("Shelter adoption fees usually run about $50 to $150 for a cat and $100 to $300 for a dog, more for "
                   "puppies, kittens and breed rescues, and senior pets are often discounted. The fee normally covers "
                   "spaying or neutering, first vaccines, a microchip and a vet check, worth several hundred dollars."),
     "adopt_where": ("Start with your local animal shelter, humane society or SPCA, and try breed-specific rescues if you "
                     "want a particular breed. Petfinder and Adopt-a-Pet list adoptable animals from shelters and rescues "
                     "near you, and many pet stores like PetSmart and Petco host adoption events with local rescues."),
     "adopt_questions": ("Ask about the animal's history and why it was given up, how it does with kids, other pets and "
                         "strangers, its energy level and any health or behavior issues. Also ask what vet care and "
                         "vaccines it has had, what the fee includes, whether your family or dog can meet it first, and "
                         "what the return policy is."),
     "adopt_process": ("Most shelters have you fill out an application and meet the animal, often with your family or "
                       "current dog, and some check references or do a home visit. Once you're approved, you pay the fee, "
                       "which usually covers spaying or neutering, vaccines and a microchip, and take your pet home."),
     "benefits": "", "breeds": "", "toys": "", "food": "", "feeding": "", "grooming": "",
     "good_pet": "", "illness": "", "health": "", "vet_visit": "", "introduce": "", "naming": "", "travel": "",
     "training": "", "weight": "", "supplies": "", "temperature": "", "cleaning": "", "nails": "", "bathing": "",
     "teeth": "", "toxic": "", "not_eating": "", "vomiting": "", "litter": "", "scratching": "",
     "sleep": "", "noise": "", "chewing": "", "companionship": "", "lifespan": "", "milk": "", "rental": "",
     "keep_happy": "", "choosing": "", "adopt": ""},
]
