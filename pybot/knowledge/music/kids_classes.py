"""Music classes and lessons for children: "What music classes are good for my kids?", "Are there music
programs for toddlers?". With "my kids" in the message these reached the family topic tip. When to start
lessons and which instrument is easiest are the music lesson entries'."""

ENTRIES = [
    {"id": "music.kids_classes.options",
     "any": ["music class*", "music lesson*", "music program*", "music school*", "music camp*", "music course*",
             "music activit*"],
     "also": [["kid", "kids", "child", "children", "toddler*", "son", "daughter", "my boy", "my girl",
               "preschool*", "teen", "teens", "year old", "little ones", "grandkid*", "grandchild*"]],
     "not": ["adult*", "myself", "for me", "senior*", "start lessons", "what age", "how old", "too young",
             "too old", "cost*", "price*", "how much"],
     "answers": ["Popular music classes for kids are piano or keyboard, guitar or ukulele, violin, drums and "
                 "singing or choir, taught one-on-one or in small groups. For under-fives, play-based group "
                 "classes like Music Together or Kindermusik build rhythm and listening, and from about 5 to 7 "
                 "kids can start real lessons, with a Suzuki teacher, a local music school, the school band or "
                 "online lessons."],
     "ask": "How old are your kids?"},
]
