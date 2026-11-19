"""Phone-only photography: which genres and subjects work without a dedicated camera. Phone versus camera
comparisons are pybot/knowledge/technology/devices/cameras.py's. Also blurry photos and what a prime lens
is."""

ENTRIES = [
    {"id": "hobbies.photo.phone_genres",
     "any": ["only have my phone", "only have a phone", "only a phone", "just a phone", "just my phone", "only my phone",
             "phone only", "with my phone", "with a phone", "on my phone", "on a phone", "smartphone", "iphone",
             "phone camera", "phone photography", "mobile photography", "iphone photography", "without a camera",
             "without a fancy camera", "without a real camera", "no camera", "do not have a camera",
             "do not own a camera", "without buying a camera", "without lenses", "without gear",
             "phone", "phones", "my phone", "smartphones", "iphones", "android", "pixel"],
     "also": [["genre", "genres", "kind of photography", "kinds of photography", "type of photography",
               "types of photography", "style of photography", "styles of photography", "what to shoot",
               "what to photograph", "what can i shoot", "what can i photograph", "what should i shoot",
               "what should i photograph", "subjects", "kinds of photos", "types of photos", "kind of photos",
               "type of photos", "photography ideas", "photo ideas", "work well", "work best", "good for",
               "best for", "suited", "suit"],
              ["photo*", "picture*", "pics", "shoot", "shooting", "camera*", "snap*", "images"]],
     "not": ["selfie stick", "tripod", "settings", "edit*", "app", "apps", "storage", "backup", "print*", "sell*",
             "upgrade", "which phone", "what phone", "best phone", "buy", "which smartphone", "best smartphone",
             "what smartphone", "which iphone", "best iphone", "new phone"],
     "answers": ["Anything that's about seeing more than gear suits a phone: street scenes, food, architecture, "
                 "landscapes and everyday details. Portrait mode handles people and pets, night mode covers city "
                 "lights, and a cheap clip-on macro lens opens up flowers and insects. Phones struggle with distant "
                 "wildlife and fast sports, so save those for a camera later."],
     "ask": "",
     "weight": 0.1},
    {"id": "hobbies.photo.blurry",
     "any": ["blurry", "blurred", "not sharp", "out of focus", "soft focus", "fuzzy", "shaky", "camera shake",
             "motion blur", "sharper", "less blurry", "sharp photos", "sharp pictures", "sharp shots"],
     "also": [["photo", "photos", "picture", "pictures", "pics", "shots", "photograph*", "images", "camera",
               "phone camera", "selfies"]],
     "not": ["vision", "eye", "eyes", "glasses", "contacts", "screen", "monitor", "tv", "video call*", "zoom call*",
             "webcam", "printer", "print*", "background blur", "blur the background", "blurry background",
             "bokeh", "on purpose", "intentional*", "headache*", "dizzy", "migraine*", "blurred background",
             "background blurred", "blur faces", "blur out"],
     "answers": ["Most blur comes from shake or a slow shutter: hold the camera with both hands and elbows tucked in, "
                 "or brace against something, and use a shutter speed of at least 1/125 second for people and 1/500 "
                 "for moving subjects. Tap to focus on your subject (or use single-point autofocus), wipe the lens, "
                 "and in low light add light or use a tripod rather than zooming in digitally."],
     "ask": ""},
    {"id": "hobbies.photo.prime_lens",
     "any": ["prime lens", "prime lenses", "a prime", "primes", "prime vs zoom", "prime or zoom", "zoom or prime",
             "fixed lens", "fixed focal length"],
     "also": [["what is", "what are", "what does", "what's", "mean", "means", "meaning", "explain", "difference",
               "why", "should i", "worth", "better", "vs", "or"],
              ["lens", "lenses", "camera", "cameras", "photo", "photos", "photography", "zoom", "focal", "mm",
               "portrait*", "canon", "nikon", "sony", "fuji*", "dslr", "mirrorless"]],
     "not": ["amazon prime", "prime video", "prime day", "prime number*", "prime minister", "prime rib", "optimus",
             "primer", "membership", "prime example", "prime time", "in my prime", "prime of",
             "prime location", "subprime"],
     "answers": ["A prime lens has one fixed focal length, like 35 mm or 50 mm, so you zoom with your feet instead of a "
                 "ring. In exchange it's usually sharper, lighter and cheaper than a zoom, with a wider aperture such "
                 "as f/1.8 that lets in more light and blurs the background nicely. A 50 mm f/1.8 is the classic "
                 "first prime."],
     "ask": ""},
]
