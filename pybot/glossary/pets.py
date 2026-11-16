"""Pet terms: popular dog and cat breeds, small pets, and pet health and care."""

TERMS = [
    # dog breeds
    {"term": "labrador retriever", "aka": ["labrador", "lab dog", "labrador dog"],
     "def": "The Labrador Retriever is one of the world's most popular dog breeds: friendly, gentle, eager to please "
            "and great with kids. Labs come in black, yellow and chocolate, need plenty of exercise and love to swim "
            "and fetch."},
    {"term": "golden retriever",
     "def": "The Golden Retriever is a friendly, intelligent, medium-large dog with a golden coat, bred in Scotland to "
            "retrieve birds for hunters. Goldens are famously gentle family dogs and need daily exercise and regular "
            "brushing."},
    {"term": "german shepherd", "aka": ["german shepherd dog", "alsatian"],
     "def": "The German Shepherd is a large, intelligent, loyal working dog often used by police and as service dogs. "
            "It needs lots of exercise, training and mental stimulation, and sheds heavily."},
    {"term": "french bulldog", "aka": ["frenchie"],
     "def": "The French Bulldog is a small, muscular dog with bat-like ears and a flat face, playful and affectionate. "
            "Frenchies need little exercise and suit apartments, but their short snouts make them sensitive to heat."},
    {"term": "poodle",
     "def": "The Poodle is a smart, active breed with a curly, low-shedding coat, in standard, miniature and toy sizes. "
            "Poodles are easy to train and a common choice for people with allergies, but need grooming every few "
            "weeks."},
    {"term": "beagle",
     "def": "The Beagle is a small, merry hound with a great sense of smell, bred to hunt rabbits. Beagles are friendly "
            "and good with kids but can be noisy and will follow their nose, so keep them on a leash."},
    {"term": "goldendoodle", "aka": ["golden doodle"],
     "def": "A Goldendoodle is a cross between a Golden Retriever and a Poodle: friendly, smart and often low-shedding. "
            "Size depends on the poodle parent, and their curly coats need regular grooming."},
    {"term": "labradoodle",
     "def": "A Labradoodle is a cross between a Labrador Retriever and a Poodle, first bred in Australia as an allergy-"
            "friendly guide dog. They're energetic, friendly and smart."},
    {"term": "husky", "aka": ["siberian husky"],
     "def": "The Siberian Husky is a medium-sized sled dog with a thick double coat and often striking blue eyes. "
            "Huskies are friendly but very energetic and independent, need lots of exercise and are known escape "
            "artists."},
    {"term": "corgi", "aka": ["pembroke welsh corgi", "welsh corgi"],
     "def": "The Corgi is a short-legged herding dog from Wales, smart, alert and affectionate, famous as Queen "
            "Elizabeth II's favorite breed. Corgis are active for their size and shed a lot."},
    {"term": "chihuahua",
     "def": "The Chihuahua is the smallest dog breed, usually under 3 kg, from Mexico. Chihuahuas are lively, loyal and "
            "often bond closely with one person, and they get cold easily."},
    {"term": "dachshund", "aka": ["wiener dog", "sausage dog"],
     "def": "The Dachshund is a long-bodied, short-legged hound from Germany, bred to hunt badgers, which is where the "
            "name comes from. They're brave and playful; keep them at a healthy weight to protect their backs."},
    {"term": "border collie",
     "def": "The Border Collie is a medium-sized herding dog often called the smartest breed. Border Collies need lots "
            "of exercise and mental challenges, like agility, or they get bored and destructive."},
    {"term": "pug",
     "def": "The Pug is a small, wrinkly-faced, curly-tailed companion dog from China, charming and affectionate. Like "
            "other flat-faced breeds, pugs can struggle with heat and breathing."},
    {"term": "shih tzu",
     "def": "The Shih Tzu is a small, affectionate lap dog from Tibet and China with a long, silky coat that needs daily "
            "brushing or a short puppy cut."},
    {"term": "mixed breed", "aka": ["mutt", "mixed breed dog", "mongrel"],
     "def": "A mixed-breed dog, or mutt, has parents of different breeds. Mixed breeds are often healthier than "
            "purebreds thanks to greater genetic diversity, and shelters are full of wonderful ones."},
    # cat breeds
    {"term": "maine coon",
     "def": "The Maine Coon is one of the largest domestic cat breeds, with a shaggy coat, tufted ears and a bushy "
            "tail. They're gentle giants, friendly and dog-like, often called the gentle giants of the cat world."},
    {"term": "siamese cat", "aka": ["siamese cats"],
     "def": "The Siamese is a sleek, talkative cat breed from Thailand with blue eyes and a pale coat with darker "
            "points on the face, ears, paws and tail. Siamese are very social and vocal."},
    {"term": "persian cat", "aka": ["persian cats"],
     "def": "The Persian is a calm, gentle cat breed with a long, luxurious coat and a flat face. Persians need daily "
            "brushing and prefer quiet homes."},
    {"term": "ragdoll", "aka": ["ragdoll cat"],
     "def": "The Ragdoll is a large, affectionate cat breed with blue eyes and a semi-long coat, named because many go "
            "limp when picked up. They're relaxed, people-loving indoor cats."},
    {"term": "sphynx", "aka": ["sphynx cat", "hairless cat"],
     "def": "The Sphynx is a hairless cat breed with wrinkled skin, big ears and a very affectionate personality. It "
            "needs weekly baths to remove skin oils and protection from cold and sun."},
    {"term": "bengal cat", "aka": ["bengal cats"],
     "def": "The Bengal is an energetic cat breed with a leopard-like spotted coat, originally bred from crosses with "
            "the wild Asian leopard cat. Bengals are playful, smart and often love water."},
    {"term": "tabby", "aka": ["tabby cat"],
     "def": "A tabby isn't a breed but a coat pattern: stripes, swirls or spots, usually with an M-shaped marking on "
            "the forehead. Orange tabbies are mostly male."},
    # small pets and other animals
    {"term": "guinea pig",
     "def": "A guinea pig is a gentle, chatty small rodent from South America that lives about 5 to 7 years. They're "
            "social, so keep at least two, and they need fresh hay, vegetables and vitamin C every day."},
    {"term": "hamster",
     "def": "A hamster is a small, nocturnal rodent that lives about 2 to 3 years. Syrian hamsters must live alone, "
            "and they need a large cage, a solid exercise wheel and deep bedding for burrowing."},
    {"term": "ferret",
     "def": "A ferret is a playful, curious, long-bodied pet related to weasels. Ferrets sleep up to 18 hours a day, "
            "need several hours of play outside the cage and eat a meat-based diet."},
    {"term": "bearded dragon",
     "def": "A bearded dragon is a calm, friendly lizard from Australia, popular as a beginner reptile pet. It needs a "
            "warm basking spot, UVB lighting and a diet of insects and leafy greens, and lives 10 to 15 years."},
    {"term": "leopard gecko",
     "def": "A leopard gecko is a small, docile spotted lizard that's one of the easiest reptiles to keep. It eats live "
            "insects, needs a warm hide and lives 15 to 20 years."},
    {"term": "axolotl",
     "def": "An axolotl is a Mexican salamander that keeps its frilly gills and stays aquatic its whole life. It can "
            "regrow lost limbs and even parts of its heart, and as a pet it needs cool, clean water."},
    {"term": "betta fish", "aka": ["betta", "siamese fighting fish"],
     "def": "A betta, or Siamese fighting fish, is a colorful fish with flowing fins. Males must live alone, and they "
            "do best in a heated, filtered tank of at least 20 liters (5 gallons), not a small bowl."},
    {"term": "budgie", "aka": ["budgerigar", "parakeet"],
     "def": "A budgie (budgerigar or parakeet) is a small, colorful, chatty parrot from Australia that can learn to "
            "talk and lives 5 to 10 years. Budgies are social, so they're happiest in pairs."},
    {"term": "cockatiel",
     "def": "A cockatiel is a small, crested parrot from Australia with orange cheek patches, friendly and great at "
            "whistling tunes. It lives about 15 to 20 years."},
    # pet health and care
    {"term": "kennel cough",
     "def": "Kennel cough is a contagious respiratory infection in dogs that causes a honking cough, spread where dogs "
            "gather, like kennels and dog parks. It's usually mild and clears in a few weeks, and a vaccine helps "
            "prevent it."},
    {"term": "parvovirus", "aka": ["parvo"],
     "def": "Parvovirus (parvo) is a highly contagious and often deadly virus in dogs, especially unvaccinated "
            "puppies, causing vomiting and bloody diarrhea. The puppy vaccine series protects against it."},
    {"term": "rabies",
     "def": "Rabies is a deadly virus spread through the bite of an infected animal, like a raccoon, bat, fox or "
            "unvaccinated dog. Vaccinating pets is required in many places, and anyone bitten should see a doctor "
            "right away."},
    {"term": "deworming", "aka": ["dewormer", "worming"],
     "def": "Deworming is giving a pet medicine to kill intestinal worms like roundworms and tapeworms. Puppies and "
            "kittens are dewormed every few weeks, and adults usually every few months, as your vet advises."},
    {"term": "pet insurance",
     "def": "Pet insurance helps pay vet bills for accidents and illnesses in exchange for a monthly premium. Plans "
            "differ in deductibles, coverage and exclusions, and it's cheapest to start when your pet is young."},
    {"term": "separation anxiety",
     "sense": ["dog", "dogs", "puppy", "cat", "pet", "pets", "alone", "leave", "leaving", "barking", "home",
               "child", "baby", "toddler"],
     "def": "Separation anxiety is distress when left alone, which in dogs can mean barking, chewing, pacing or "
            "accidents. Practice short departures, leave a food puzzle toy, and keep goodbyes and hellos calm."},
    {"term": "socialization", "aka": ["socialisation", "puppy socialization"],
     "sense": ["puppy", "puppies", "dog", "dogs", "kitten", "kittens", "pet", "pets", "people", "train"],
     "def": "Socialization is gently exposing a puppy or kitten to new people, animals, sounds and places, ideally "
            "between about 3 and 14 weeks old for puppies, so it grows into a confident, friendly adult."},
    {"term": "dog grooming", "aka": ["pet grooming", "grooming"],
     "sense": ["dog", "dogs", "cat", "cats", "pet", "pets", "puppy", "fur", "coat", "nails", "bath"],
     "def": "Grooming is keeping a pet's coat, nails, ears and teeth clean and healthy: regular brushing, baths as "
            "needed, nail trims every few weeks and teeth brushing. Long-haired breeds may need a professional groomer "
            "every 4 to 8 weeks."},
    {"term": "leash training", "aka": ["loose leash walking", "leash pulling"],
     "def": "Leash training teaches a dog to walk calmly beside you without pulling. Stop when the leash goes tight, "
            "reward the dog when it's at your side, and keep early sessions short."},
    {"term": "dog park",
     "def": "A dog park is a fenced public area where dogs can run and play off-leash. Go when it's quieter at first, "
            "watch body language, and make sure your dog is vaccinated and comes when called."},
    {"term": "pet sitter", "aka": ["pet sitting", "dog sitter", "cat sitter"],
     "def": "A pet sitter cares for your pet while you're away, either visiting your home or staying over, feeding, "
            "walking and keeping them company, so pets stay in familiar surroundings."},
    {"term": "doggy daycare", "aka": ["dog daycare", "doggie daycare"],
     "def": "Doggy daycare is a supervised place where dogs spend the day playing with other dogs while their owners "
            "work, a good option for social, energetic dogs who hate being home alone."},
    {"term": "senior pet", "aka": ["senior dog", "senior cat", "older pet"],
     "def": "Dogs and cats are usually considered seniors from about age 7 (earlier for large dogs). Twice-yearly vet "
            "checkups, softer food if teeth are sore, and gentle exercise help keep them comfortable."},
]
