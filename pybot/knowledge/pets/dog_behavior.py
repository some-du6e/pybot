"""Dog and puppy training and behavior problems: biting, crate crying, chewing, leash pulling,
jumping up, recall, tricks, separation anxiety, socializing, aggression, digging, begging, eating
poop or grass, eating too fast, anxiety. Advice answers end with their own follow-up question, so
modules/follow_up.py does not add the generic pet one. Potty training and barking are left to the
fallback topics (pybot/topics/home_life.py), whose tips already answer them."""

from .words import DOG, NOT_DOG, PUPPY

_POTTY = ["potty", "pee", "pees", "peeing", "poop", "poops", "pooping", "accident", "accidents", "house train*",
          "housetrain*", "toilet*", "housebreak*"]
_TOYS = ["toy", "toys", "chew toy*", "best chew*", "safe chew*", "rawhide*", "bully stick*", "antler*", "bone", "bones"]
# The owner's nerves, not the dog's. Not "i am worried" or "i am afraid": they open most dog worries.
_I_FEEL = ["i am nervous", "i am anxious", "i am stressed", "i am a little nervous", "i feel nervous", "i get nervous",
           "i am so nervous", "makes me nervous", "makes me anxious"]

ENTRIES = [
    {"id": "pets.dogs.puppy_biting",
     "any": ["bite", "bites", "biting", "nip", "nips", "nipping", "mouthing", "mouths", "chomp*", "teething"],
     "also": [PUPPY],
     "not": NOT_DOG + _TOYS,
     "answers": ["Puppy biting is normal play and teething, and most pups grow out of it by about 6 months. When "
                 "teeth touch skin, say 'ouch' calmly and stop playing for 10 to 20 seconds, then hand over a chew toy "
                 "instead. Frozen chews soothe sore gums, and plenty of naps help, since overtired puppies bite more."],
     "ask": "How old is your puppy?"},
    {"id": "pets.dogs.barking",
     "any": ["bark", "barks", "barking", "barked", "yap", "yaps", "yapping", "howl", "howls", "howling"],
     "also": [DOG],
     # "Their dog is barking and they're unmuted" asks how to tell a coworker on a call.
     "not": NOT_DOG + ["bark collar*", "anti bark*", "tree bark", "bark mulch", "mulch", "unmuted"],
     "answers": ["Nonstop barking almost always has a trigger you can work on. Bored dogs need more exercise and "
                 "puzzle toys, dogs barking at the window or passers-by do better with the view blocked and some "
                 "white noise, and attention barking fades fastest if you ignore it and reward the quiet moments. "
                 "Stay calm, since shouting just sounds like joining in."],
     "ask": "When does the barking happen most?"},
    {"id": "pets.dogs.crate_crying",
     "any": ["cry", "cries", "crying", "whine", "whines", "whining", "whimper*", "howl*", "bark", "barks", "barking"],
     "also": [PUPPY, ["crate", "crates", "kennel", "night", "nights", "bedtime", "at bed"]],
     "not": NOT_DOG,
     "answers": ["Put the crate next to your bed for the first couple of weeks so your puppy can hear and smell you, "
                 "with a soft blanket and a chew toy inside. Take them out to pee right before bed, and if they cry in "
                 "the night, keep the toilet trip calm and boring, then straight back in. Wait for a quiet moment "
                 "before opening the door, so crying doesn't become the way out."],
     "ask": "How old is your puppy?"},
    {"id": "pets.dogs.crate_training",
     "any": ["crate", "crates", "crate train*", "kennel train*"],
     "also": [DOG],
     "not": NOT_DOG + _POTTY + ["cry", "cries", "crying", "whin*", "night", "nights", "travel*", "flight*", "car",
                                "what size", "size crate", "big should"],
     "answers": ["Make the crate a happy place first: feed meals in it, toss treats inside and leave the door open. "
                 "Then close the door for a few minutes while you're nearby and build up slowly. Pick one just big "
                 "enough to stand, turn and lie down in, never use it as punishment, and keep daytime stints short, "
                 "since puppies can hold it about one hour per month of age."],
     "ask": "How old is your dog?"},
    {"id": "pets.dogs.chewing",
     "any": ["chew", "chews", "chewing", "chewed", "destroy*", "destructive", "rips up", "tears up", "shred*"],
     "also": [DOG],
     "not": NOT_DOG + _TOYS + ["paw", "paws", "feet", "foot", "tail", "skin", "itch*"],
     "answers": ["Chewing is normal, especially for teething puppies and bored dogs, so give them something better to "
                 "chew: rotate a few sturdy toys, like a Kong stuffed with frozen food. Keep shoes and cords out of "
                 "reach, swap in a toy the moment they grab the wrong thing, and add more exercise, since a tired dog "
                 "chews less."],
     "ask": "Does it happen mostly when they're left alone?"},
    {"id": "pets.dogs.leash_pulling",
     "any": ["pull", "pulls", "pulling", "pulled", "lunge*", "lunging", "drags me", "dragging me", "yanks",
             "walk nicely", "walks nicely", "loose leash", "walk on a leash", "walk on leash", "walk on the leash",
             "leash train*", "leash manners", "heel", "walk by my side", "walk beside me"],
     "also": [DOG, ["leash", "leashes", "lead", "walk", "walks", "walking", "walkies", "harness", "collar"]],
     "not": NOT_DOG + ["tick", "ticks", "pull out", "pulling out"],
     "answers": ["Stop walking the moment the leash goes tight and only move on once it's slack, and reward your dog "
                 "with a treat whenever they're walking by your side. Change direction if they surge ahead. A "
                 "front-clip harness gives you more control while they learn, and a few minutes of sniffing or play "
                 "first takes the edge off."],
     "ask": "How old is your dog?"},
    {"id": "pets.dogs.jumping_up",
     "any": ["jumps on", "jumping on", "jump on", "jumps up", "jumping up", "jump up", "jumps all over"],
     "also": [DOG],
     "not": NOT_DOG + ["couch", "sofa", "bed", "furniture", "counter", "counters", "table", "fence", "car"],
     "answers": ["Dogs jump up to say hello, so make greetings pay off only when all four paws are on the floor: turn "
                 "away and ignore the jump, then greet and treat as soon as they sit. Ask guests to do the same, and "
                 "keep a leash on during visits at first so you can guide them into a sit."],
     "ask": "Is it mostly with guests, or with you too?"},
    {"id": "pets.dogs.recall",
     "any": ["come when called", "come when i call", "come back when", "comes back", "come back to me", "recall",
             "runs away", "runs off", "running off", "run away", "bolts", "ignores me when"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Pick a fresh recall word, say it once in a happy voice, and reward with something amazing, like bits "
                 "of chicken, every time your dog comes, even if they were slow. Practice indoors first, then in the "
                 "yard, then in the park on a long line. Never call them for something they dislike, like a bath, or "
                 "scold them when they arrive."],
     "ask": "Where does your dog ignore you most?"},
    {"id": "pets.dogs.tricks",
     "any": ["trick", "tricks", "new trick*", "fun trick*", "cool trick*", "roll over", "play dead", "high five",
             "shake hands", "give paw"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Once your dog knows sit and down, easy next tricks are shake, spin, high five, play dead and roll "
                 "over. Lure the move with a treat, say 'yes' the instant they do it, and add the cue word only when "
                 "they do it reliably. Keep sessions to about 5 minutes and end on a success."],
     "ask": "Which trick would you like to start with?"},
    {"id": "pets.dogs.basic_commands",
     "any": ["basic command*", "commands", "command", "obedience", "to sit", "to stay", "to lie down", "to heel",
             "leave it", "drop it", "basic training", "start training", "begin training", "training basics",
             "train my dog", "train my puppy", "train a dog", "train a puppy", "training my dog", "training my puppy",
             "training a puppy", "training a dog"],
     "also": [DOG],
     "not": NOT_DOG + _POTTY + ["bark*", "bite", "bites", "biting", "nip*", "crate*", "trick*", "leash", "pull*",
                                "jump*", "trainer*", "class", "classes", "school"],
     "answers": ["Start with sit: hold a treat at your dog's nose, move it up and back until their bottom drops, then "
                 "say 'yes' and reward. Then add down, stay, come and leave it, one at a time. Keep sessions to 5 to "
                 "10 minutes a few times a day, reward within a second or two, and use the same cue word every time. "
                 "Rewards work much faster than punishment."],
     "ask": "How old is your dog?"},
    {"id": "pets.dogs.trainer",
     "any": ["trainer", "trainers", "training class*", "obedience class*", "puppy class*", "obedience school",
             "dog school", "puppy school", "behaviorist", "behaviourist"],
     "also": [DOG],
     "not": NOT_DOG + ["become a", "becoming a", "career", "job", "jobs", "grows up", "work as", "certified as"],
     "answers": ["Look for a trainer who uses rewards rather than shock, prong or choke collars, ideally with a "
                 "credential like CPDT-KA or KPA-CTP, and ask to watch a class first: the dogs should look relaxed and "
                 "owners should get clear explanations. Steer clear of quick-fix promises or talk of dominance. Puppy "
                 "classes can start at about 8 weeks, after the first vaccines."],
     "ask": "What would you like to work on?"},
    {"id": "pets.dogs.separation_anxiety",
     "any": ["separation anxiety", "anxiety", "anxious", "panic*", "stressed", "distress*", "freaks out", "freak out",
             "upset", "lonely", "sad", "misses me", "cries", "crying", "howls", "howling", "destroys", "whines",
             "bark", "barks", "barking"],
     "also": [DOG, ["leave", "leaves", "leaving", "left", "alone", "gone", "go out", "go to work", "at work",
                    "out of the house", "away"]],
     "not": NOT_DOG + ["crate", "night", "nights"],
     "answers": ["Make departures boring: skip long goodbyes, hand over a stuffed Kong or puzzle toy as you leave, and "
                 "practice short absences of a few minutes, building up slowly. A long walk beforehand helps a lot, "
                 "and so does a dog walker on long days. If your dog howls, drools or wrecks things every time, see "
                 "your vet or a certified behaviorist."],
     "ask": "How long is your dog usually alone?"},
    {"id": "pets.dogs.alone_hours",
     "any": ["how long", "how many hours", "hours", "being alone", "be alone", "alone all day", "alone during the day",
             "alone at home", "home alone all day"],
     "also": [DOG, ["alone", "by himself", "by herself", "by itself", "on his own", "on her own", "while i work",
                    "at work", "work all day", "in the crate", "in a crate", "in his crate", "in her crate",
                    "hold it", "hold his bladder", "hold her bladder"]],
     "not": NOT_DOG + ["walk", "walks", "live", "lives"],
     "answers": ["Most adult dogs can manage 4 to 6 hours alone, and 8 at the very most with a long walk before and a "
                 "midday break if you can. Puppies hold their bladder for about one hour per month of age, so a "
                 "3-month-old needs a break every 3 hours. For long workdays, a dog walker or doggy daycare makes a "
                 "big difference."],
     "ask": "How many hours are you usually out?"},
    {"id": "pets.dogs.puppy_walks",
     "any": ["walk", "walks", "walking", "walkies", "go outside", "go outdoors", "go out", "take him out",
             "take her out", "exercise", "how far", "how long"],
     "also": [PUPPY, ["when", "how long", "how far", "how much", "how many", "start", "first", "old enough", "safe",
                      "allowed"]],
     "not": NOT_DOG + _POTTY + ["pull", "pulls", "pulling", "leash", "lead", "lunge*", "alone", "crate", "car"],
     "answers": ["Most vets suggest waiting until about a week after your puppy's last vaccines, at around 14 to 16 "
                 "weeks, before walks in public places; until then, play in your own yard and carry them out to see "
                 "the world. After that, a common rule is about 5 minutes of walking per month of age, up to twice a "
                 "day, plus free play."],
     "ask": "How old is your puppy?"},
    {"id": "pets.dogs.socializing",
     "any": ["socializ*", "socialis*", "puppy class*", "puppy kindergarten", "get used to people",
             "get used to other dogs", "meet new people", "meeting new people", "meet other dogs", "meeting other dogs",
             "used to strangers", "confident"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["The key window is roughly 3 to 14 weeks, so gently introduce your puppy to lots of people, calm "
                 "vaccinated dogs, sounds, surfaces and car rides, pairing each with treats. A puppy class is a great "
                 "start from about 8 weeks, after the first shots. Keep each meeting short and happy, and let them "
                 "retreat if they're scared."],
     "ask": "How old is your puppy?"},
    {"id": "pets.dogs.aggression",
     "any": ["aggress*", "growl*", "snarl*", "snaps at", "snapping", "bit someone", "bit me", "bit my", "bit a",
             "bitten", "attack*", "reactive", "lunges at", "fights", "fighting", "resource guard*", "guards his",
             "guards her", "does not like other dogs", "hates other dogs", "barks at other dogs",
             "barking at other dogs", "barks at strangers", "barking at strangers", "barks at people",
             "barking at people", "lunges and barks", "barks and lunges", "not get along", "does not get along",
             "do not get along", "will not get along", "won't get along", "never gets along",
             "gets into fights"],
     "also": [DOG],
     "not": NOT_DOG + ["cat", "cats", "kitten", "kittens"],
     "answers": ["Growling, snapping or lunging is usually fear or guarding, so first spot the trigger, such as other "
                 "dogs, strangers, food or being touched, and keep enough distance that your dog stays calm. Reward "
                 "calm looks at the trigger and close the gap slowly over weeks. Never punish a growl, since it's a "
                 "warning, and if there has been a bite, see your vet and a certified behaviorist."],
     "ask": "What seems to set it off?"},
    {"id": "pets.dogs.digging",
     "any": ["dig", "digs", "digging", "dug", "holes"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Dogs dig out of boredom, to cool off, or because their breed loves it, like terriers and huskies. "
                 "Give more exercise and chew toys, and set up a digging pit or sandbox with buried toys, praising "
                 "them for using it. Block favorite spots with rocks or chicken wire, and make sure there's shade and "
                 "water on hot days."],
     "ask": "Does it happen when they're left outside alone?"},
    {"id": "pets.dogs.begging",
     "any": ["begs", "begging", "beg", "steals food", "stealing food", "counter surf*", "at the table",
             "at dinner", "table scraps", "while we eat", "when we eat"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": ["Stop all feeding from the table, since even the odd scrap keeps begging going, and ask everyone in "
                 "the house to do the same. During meals, give your dog a stuffed Kong or a chew on their own bed, "
                 "reward them for staying there, and feed their dinner at the same time as yours."],
     "ask": "Does anyone in the family slip them food?"},
    {"id": "pets.dogs.eating_poop",
     "any": ["eats poop", "eating poop", "eat poop", "eats his poop", "eats her poop", "eats feces", "eating feces",
             "coprophagia", "eats cat poop", "eating cat poop", "poop eating", "eats its poop"],
     "also": [DOG],
     "answers": ["Eating poop is common, especially in puppies, and it's usually habit, boredom or curiosity, though "
                 "hunger or a diet problem can play a part. Pick up right after your dog goes, keep the litter box out "
                 "of reach, and teach a solid 'leave it' with a tasty reward. Mention it at the next vet visit to rule "
                 "out parasites."],
     "ask": "How old is your dog?"},
    {"id": "pets.dogs.eating_grass",
     "any": ["eats grass", "eating grass", "eat grass", "grass eating", "chews grass", "eats plants", "eating plants"],
     "also": [DOG],
     "answers": ["Eating grass is very common and usually harmless: many dogs just like it, and some do it when bored "
                 "or with a mildly upset stomach. Make sure the grass isn't treated with pesticides, and offer more "
                 "chew toys and exercise. See your vet if it comes with repeated vomiting, diarrhea or not eating."],
     "ask": "Does your dog throw up afterwards?"},
    {"id": "pets.dogs.eating_fast",
     "any": ["eats too fast", "eating too fast", "eats fast", "eats so fast", "eating so fast", "eats really fast",
             "eat so fast", "eat too fast", "eat fast", "eat really fast", "wolfs", "gulps", "inhales his food", "inhales her food", "slow feeder*", "scarfs"],
     "also": [DOG],
     "answers": ["Eating too fast can cause choking and vomiting, and in deep-chested breeds a dangerous bloat. A "
                 "slow-feeder bowl or puzzle feeder helps, or scatter kibble on a snuffle mat, and splitting the daily "
                 "amount into two or three smaller meals slows things down too. With several pets, feed them apart "
                 "so nobody rushes."],
     "ask": "What kind of bowl does your dog eat from now?"},
    {"id": "pets.dogs.anxiety",
     "any": ["anxiety", "anxious", "nervous", "stressed", "stress", "calm him", "calm her", "calm down", "calming",
             "relax", "skittish", "shy", "timid"],
     "also": [DOG],
     "not": NOT_DOG + _I_FEEL + ["thunder*", "firework*", "storm*", "loud noise*", "vacuum", "vet", "vets",
                                 "veterinarian", "car", "cars"],
     "answers": ["Anxious dogs do best with a predictable routine, daily exercise and sniffing walks, and a quiet den "
                 "they can retreat to. Work out what sets the worry off and build up slowly from a distance with "
                 "treats, and give lick mats or puzzle feeders, which are calming. If it's severe or getting worse, "
                 "your vet can check for pain and talk about medication or a behaviorist."],
     "ask": "What seems to trigger it?"},
]
