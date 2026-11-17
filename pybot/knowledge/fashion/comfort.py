"""Comfortable clothes for a setting the other entries don't cover: "I'm looking for comfortable
clothes to wear on a hot day / in the cold / while hiking / for a long day of walking / on a road
trip / for school." The answer is picked by the setting named.

Settings with entries of their own stay out: home and lounging (the fabrics fallback and the
loungewear list), work (fashion.style.comfortable_work), exercise (fashion.style.exercise_clothes),
travel and flights (fashion.style.travel_clothes, fashion.occasion.flight), sleep
(fashion.fabric.sleepwear) and pregnancy (fashion.fit.maternity).
"""

from ._shared import has, has_phrase

COMFORT = ["comfortable clothes", "comfy clothes", "comfortable clothing", "comfortable outfit", "comfortable outfits",
           "comfortable to wear", "clothes that are comfortable", "comfortable but stylish", "comfortable and stylish",
           "comfortable things to wear", "comfortable pieces"]

_SETTINGS = [
    (["hot", "heat", "heatwave", "summer", "humid", "humidity", "warm weather", "tropical"],
     "In hot weather, the most comfortable clothes are loose and light in breathable fabrics: linen or cotton shirts "
     "and dresses, airy shorts or wide-leg linen trousers, tank tops, and sandals or canvas sneakers. Light colors "
     "reflect the sun, and moisture-wicking fabric helps if you sweat."),
    (["cold", "freezing", "chilly", "winter", "snow", "snowy", "cold weather"],
     "For cold days, comfort comes from layers: a merino or thermal base layer, a fleece or wool sweater and a warm, "
     "windproof coat, with fleece-lined leggings or joggers, wool socks, and a hat, scarf and gloves. Skip cotton "
     "next to your skin, since it stays damp."),
    (["hiking", "hike", "hikes", "trail", "trails", "camping", "outdoors", "backpacking"],
     "For hiking, wear moisture-wicking layers: a synthetic or merino tee, quick-dry hiking pants, shorts or "
     "leggings, and a fleece plus a light rain jacket you can add or take off. Add merino hiking socks and "
     "broken-in trail shoes or boots, and skip cotton and jeans, which stay wet and chafe."),
    (["walking", "sightseeing", "on my feet", "on your feet", "theme park", "amusement park", "city tour"],
     "For a long day on your feet, wear cushioned sneakers you've already broken in, breathable layers like a "
     "cotton or merino tee with a light jacket or cardigan, and stretchy jeans, chinos or leggings. A crossbody "
     "bag keeps your hands free."),
    (["car ride", "long drive", "drive", "driving", "bus ride", "train ride"],
     "For a long ride, wear soft, stretchy layers: joggers or leggings, a cotton or modal tee, a hoodie or cardigan "
     "for the air conditioning, and slip-on shoes you can kick off. Skip tight waistbands and stiff denim."),
    (["fall", "autumn", "spring", "mild", "in between weather", "transitional weather"],
     "For fall and spring, comfortable layers work best: a soft tee or long-sleeve top, a cardigan, sweatshirt or "
     "light jacket, stretchy jeans or joggers, and sneakers or ankle boots, so you can add or shed a layer as the "
     "day warms up or cools down."),
    (["garden", "gardening", "yard work", "yardwork"],
     "For gardening, wear durable, breathable clothes you don't mind getting dirty: a cotton or quick-dry "
     "long-sleeve shirt and a wide-brim hat against the sun, sturdy jeans or work pants, gardening gloves and "
     "waterproof shoes or garden clogs. Knee pads or a kneeling pad save your knees."),
    (["school", "class", "classes", "college", "campus", "university"],
     "For school, comfortable and put together works best: jeans or joggers, a soft tee or sweatshirt, a hoodie or "
     "cardigan for chilly classrooms, and sneakers you can walk in all day."),
]
_WORDS = [w for words, _ in _SETTINGS for w in words]


def _comfort(turn, ctx):
    for words, answer in _SETTINGS:
        if has(turn, [w for w in words if " " not in w]) or has_phrase(turn, [w for w in words if " " in w]):
            return answer
    return ""


ENTRIES = [
    {"id": "fashion.comfort.setting",
     "any": COMFORT,
     "also": [_WORDS],
     "not": ["home", "house", "lounge", "lounging", "work", "office", "job", "workout*", "work out", "working out",
             "exercis*", "gym", "running", "yoga", "flight", "plane", "airport", "travel*", "trip", "vacation",
             "sleep*", "bed", "pajama*", "pregnan*", "maternity", "baby", "toddler*", "dog", "shoes", "sneakers"],
     "answers": [_comfort]},
]
