"""How long to wait once a storm passes (task #977), asked on its own or after storm safety advice
("A storm is rolling in. Should I stay off the porch?" -> "How long should we wait after it passes?")."""

ENTRIES = [
    {"id": "weather.thunder.wait_after",
     "any": ["thunder", "thunderstorm*", "lightning", "storm", "storms"],
     "also": [["how long should i wait", "how long do i wait", "how long do you wait", "how long to wait",
               "how long should we wait", "how long until", "how long before", "how soon", "wait after",
               "after the last", "safe to go", "go back out*", "plug it back", "plug them back", "plug things back",
               "plug everything back", "back in"]],
     "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "baby", "toddler"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Give it a full 30 minutes from the last rumble you hear before heading out again or reconnecting "
                 "your electronics, because lightning can reach 10 miles (16 km) beyond a storm. Each new rumble "
                 "restarts the clock."]},
]
