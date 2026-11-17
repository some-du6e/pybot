"""Word groups shared by the dog entries in this folder (no ENTRIES, so the knowledge module skips
this file). Knowledge phrases match whole words only: "dog" does not match "dogs" or "dog's", so
every form is listed. A trailing * matches any ending ("beagle*" matches beagles, beagle's)."""

PUPPY = ["puppy", "puppies", "puppy's", "pup", "pups", "pup's"]

DOG = PUPPY + [
    "dog", "dogs", "dog's", "doggy", "doggie", "doggo", "pooch", "mutt", "canine",
    "labrador*", "retriever*", "poodle*", "beagle*", "bulldog*", "terrier*", "german shepherd*",
    "australian shepherd*", "husky", "huskies", "husky's", "chihuahua*", "dachshund*", "corgi*", "pug",
    "pugs", "pug's", "rottweiler*", "doberman*", "spaniel*", "greyhound*", "whippet*", "shih tzu*",
    "schnauzer*", "pomeranian*", "yorkie*", "pit bull*", "pitbull*", "great dane*", "collie*",
    "cockapoo*", "labradoodle*", "goldendoodle*", "sheepdog*", "maltese", "havanese", "bichon*",
    "mastiff*", "malamute*", "shiba*", "akita*", "weimaraner*", "vizsla*", "basset*", "bloodhound*",
    "samoyed*", "dalmatian*", "bernese*", "saint bernard*", "boston terrier*", "french bulldog*",
    "frenchie*", "cavapoo*", "maltipoo*",
    # "lab" alone is also a laboratory ("my lab results"), so only phrases that mean the dog.
    "my lab", "our lab", "male lab", "female lab", "black lab", "yellow lab", "chocolate lab", "lab puppy",
    "lab mix", "old lab", "senior lab",
]

CAT = ["cat", "cats", "cat's", "kitten", "kittens", "kitten's", "kitty", "kitties"]

PET = DOG + CAT + ["pet", "pets", "pet's"]

# Phrases where a dog word means something else: food, tiredness, idioms.
NOT_DOG = ["hot dog", "hot dogs", "hotdog*", "corn dog", "corn dogs", "chili dog", "chili dogs",
           "dog tired", "sick as a dog", "dog days", "top dog", "dog eat dog", "puppy love", "puppy fat",
           "raining cats and dogs", "dog eared", "dog ear"]
