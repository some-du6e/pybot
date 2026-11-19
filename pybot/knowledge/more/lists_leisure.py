"""More texts for examples rows (pybot/knowledge/lists) that list the same kind of picks as a
leisure fallback topic: the row answers "What are some good horror movies?", and an ask for more
after it gets the topic's more text, which names other titles than the row. Format in
__init__.py."""

from .topics_leisure import MORE as _TOPIC_MORE

_SAME = {
    "ent.horror_movies": "ent.horror",
    "ent.comedy_movies": "ent.comedy",
    "ent.scifi_movies": "ent.scifi",
    "ent.action_movies": "ent.action",
    "ent.video_games": "ent.games",
    "hobby.books": "hobbies.reading",
    "weather.rainy_day": "ent.rainy_day",
}

MORE = {row: _TOPIC_MORE[topic] for row, topic in _SAME.items()}
