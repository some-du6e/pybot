"""Light for photos: which light is best outdoors and how to light underwater shots. Harsh noon
light is hobbies.photo.harsh_light (photography.py); room lighting is home.lighting."""

_PHOTO = ["photo", "photos", "photograph", "photographs", "photography", "photographer", "picture", "pictures",
          "pic", "pics", "portrait", "portraits", "camera", "cameras", "shoot", "shooting", "shots", "gopro",
          "selfie", "selfies"]

ENTRIES = [
    # "What's the best type of lighting for outdoor photography?", "What light is best for portraits outside?"
    {"id": "hobbies.photo.best_light",
     "any": ["lighting", "light", "time of day", "time to shoot", "time to take"],
     "also": [_PHOTO,
              ["best", "ideal", "good", "better", "what kind", "what type", "which", "most flattering", "nicest"],
              ["outdoor", "outdoors", "outside", "portrait", "portraits", "landscape", "landscapes", "nature",
               "natural", "daylight", "sun", "sunlight"]],
     "not": ["underwater", "studio", "indoor*", "inside", "flash", "ring light", "softbox*", "harsh", "noon",
             "midday", "squint*", "night", "stars", "milky way", "fireworks", "concert", "lamp", "lamps", "bulb*",
             "room"],
     "answers": ["Soft, low light is the most flattering: the golden hour, roughly the first and last hour of "
                 "sunlight, gives warm color and long, gentle shadows, and a bright overcast day works like a giant "
                 "softbox for portraits. In strong midday sun, move people into open shade, like the shady side of a "
                 "building, and keep the sun behind or beside them rather than in their eyes."]},
    # "Underwater lighting can be tricky, any tips?", "Why do my underwater photos look blue?"
    {"id": "hobbies.photo.underwater_light",
     "any": ["underwater"],
     "also": [["light", "lighting", "lights", "flash", "strobe", "strobes", "dark", "color", "colors", "colour",
               "colours", "blue", "green", "murky", "cloudy", "blurry", "backscatter"],
              _PHOTO + ["video", "videos", "filming", "snorkel", "snorkeling", "snorkelling", "scuba", "dive",
                        "diving"]],
     "not": ["pool light*", "pool lamp*", "led strip*", "aquarium", "tank", "welding"],
     "answers": ["Water soaks up light and color fast, reds first within a few meters, so shoot near the surface on "
                 "a sunny day between about 10 a.m. and 2 p.m. and get as close to your subject as you can. Deeper "
                 "down, an external strobe or video light brings the color back: angle it out to the sides rather "
                 "than straight ahead so it doesn't light up floating particles as backscatter."]},
]
