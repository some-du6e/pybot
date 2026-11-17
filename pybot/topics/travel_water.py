"""Fallback topics for water trips (task #563): snorkeling and its sea life, when no module has a real answer.
Before, "snorkeling" fell into the snoring topic through its "snor*" stem (now a senses.PREFIX_EXCEPTIONS row)."""

TOPICS = [
    {"id": "travel.snorkeling",
     "any": ["snorkel", "snorkels", "snorkeling", "snorkelling", "snorkeler", "snorkelers", "snorkeled"],
     "tip": ("Pick calm, clear mornings, test that your mask seals by breathing in through your nose without the "
             "strap, and wear a rash guard or reef-safe sunscreen. Float rather than stand, so you never touch coral, "
             "and keep a few meters from turtles and other wildlife."),
     "ask": "Where are you heading to snorkel?"},
]
