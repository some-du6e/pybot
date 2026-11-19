"""Cameras: types, beginner picks, DSLR vs mirrorless, film vs digital, phone vs camera, and the
exposure settings (ISO, aperture, shutter speed). Format: docs/technology.md."""

DEVICES = [
    {"id": "camera",
     "tips": ["Congrats on the new camera! Start in aperture-priority mode (A or Av): you pick the f-number for "
               "more or less background blur and the camera handles the rest. Update the firmware, shoot RAW plus "
               "JPEG if you'll edit, and get a spare battery and a fast SD card. Practise in soft morning or evening "
               "light first."],
     "names": ["camera", "digital camera", "dedicated camera", "real camera", "proper camera",
               "regular camera", "standalone camera", "photo camera", "camera for photography"],
     "not": ["security camera", "doorbell", "webcam", "dashcam", "dash cam", "trail camera"],
     "about": ["A dedicated camera has a much bigger sensor than a phone and real optical zoom or "
               "interchangeable lenses, so you get more detail, cleaner low-light shots, natural background "
               "blur and sharp photos of faraway subjects like wildlife or sports. For everyday snaps a good "
               "phone is plenty; a camera pays off once you want more control and quality."],
     "popular": ["Great beginner cameras are mirrorless models such as the Canon EOS R50, Sony ZV-E10 or a6400, "
                 "Nikon Z50 and Fujifilm X-S20, which all come with a kit zoom lens and easy auto modes. For "
                 "something pocketable, the Sony RX100 and Canon PowerShot G7 X are favorites, and a GoPro is the "
                 "go-to for action and travel video."],
     "choose": ["Decide what you'll shoot and how much you're happy to carry. For most beginners, an entry-level "
                "mirrorless camera with a kit lens, like the Canon EOS R50, Sony a6400 or Nikon Z50, is the sweet "
                "spot. Look for an APS-C sensor, fast autofocus, a flip-out screen if you'll film yourself, and the "
                "lenses that brand offers, since you'll stay with its lens mount."],
     "types": ["The main types are mirrorless cameras (compact bodies with interchangeable lenses, today's "
               "standard), DSLRs with an optical viewfinder, pocket point-and-shoots, action cameras like the "
               "GoPro, instant cameras such as Fujifilm Instax and Polaroid, bridge cameras with long built-in "
               "zooms, and film cameras. For most beginners, a mirrorless camera is the best all-rounder."]},
    {"id": "phone_camera",
     "names": ["phone camera", "smartphone camera", "cell phone camera", "mobile phone camera", "camera phone",
               "iphone camera", "phone's camera", "smartphone's camera"],
     "popular": ["The phones with the best cameras are the iPhone Pro models, Google's Pixel Pro phones (excellent "
                 "night and portrait shots) and Samsung's Galaxy S Ultra, which has the longest zoom. Vivo, Oppo and "
                 "Xiaomi's camera flagships are also superb where they're sold."],
     "about": ["Modern phone cameras use several lenses (wide, ultra-wide and zoom) and heavy computational "
               "processing, such as night mode, HDR and portrait blur, to make small sensors produce great "
               "photos instantly. The iPhone Pro, Google Pixel and Samsung Galaxy S Ultra lines are known for "
               "the best cameras."]},
    {"id": "mirrorless",
     "tips": ["Congrats on the new camera! Start in aperture-priority mode (A or Av), turn on eye-detection "
               "autofocus, and update the firmware. Shoot RAW plus JPEG if you'll edit, and carry a spare battery, "
               "since mirrorless cameras drain them faster than DSLRs. A 50 mm f/1.8 prime is a great cheap second "
               "lens."],
     "names": ["mirrorless", "mirrorless camera", "mirrorless cameras"],
     "about": ["A mirrorless camera is an interchangeable-lens camera without the mirror box of a DSLR: light "
               "goes straight to the sensor and you see the image on an electronic viewfinder or the screen. That "
               "makes it smaller and lighter, better for video, with fast autofocus that tracks faces and eyes. "
               "Popular models include the Sony a6400, Canon EOS R50, Nikon Z50 and Fujifilm X-T30."],
     "popular": ["Popular mirrorless cameras for beginners are the Canon EOS R50, Sony a6400 and ZV-E10, Nikon "
                 "Z50 and Fujifilm X-S20 or X-T30. Step-up and full-frame favorites include the Sony a7 IV, Canon "
                 "EOS R6 and Nikon Z6, all with great autofocus and video."]},
    {"id": "dslr",
     "tips": ["Congrats on the new camera! Start in aperture-priority mode (A or Av) so you control background blur "
               "while the camera sets the rest, and learn the focus points through the viewfinder. Shoot RAW plus "
               "JPEG if you'll edit, and a 50 mm f/1.8 prime is the best cheap second lens."],
     "names": ["dslr", "dslr camera", "digital slr", "slr", "slr camera"],
     "about": ["A DSLR (digital single-lens reflex) is a camera with interchangeable lenses and a mirror that "
               "reflects light into an optical viewfinder, so you see exactly what the lens sees. DSLRs have long "
               "battery life and lots of affordable used lenses, though Canon and Nikon now focus on mirrorless. "
               "Popular models are the Canon EOS Rebel series and the Nikon D3500 and D7500."],
     "popular": ["Popular DSLRs are the Canon EOS Rebel series (such as the Rebel T7) and EOS 90D, and the Nikon "
                 "D3500, D5600 and D7500. They're great value secondhand, but new buyers usually get more for their "
                 "money from a mirrorless camera like the Canon EOS R50 or Sony a6400."]},
    {"id": "compact_camera",
     "names": ["point and shoot", "point and shoot camera", "compact camera", "pocket camera",
               "digital compact", "travel camera", "bridge camera", "travel zoom camera"],
     "about": ["A point-and-shoot or compact camera is a small camera with a built-in zoom lens and automatic "
               "settings: you just frame and press the button. Compared with a phone, the better ones, like the Sony "
               "RX100 or Canon PowerShot G7 X, have bigger sensors and real optical zoom, and bridge cameras such as "
               "the Panasonic FZ series reach far-off wildlife."],
     "popular": ["Favorite compact cameras are the Sony RX100 series and Canon PowerShot G7 X for pocketable "
                 "quality, the Ricoh GR and Fujifilm X100 for street photography, and travel-zoom models like the "
                 "Panasonic Lumix ZS series. For waterproof adventures, the OM System Tough TG-7 is the classic pick."]},
    {"id": "film_camera",
     "names": ["film camera", "analog camera", "analogue camera", "35mm camera", "35 mm camera"],
     "about": ["A film camera exposes a roll of light-sensitive film, usually 24 or 36 shots, which you then "
               "have developed at a lab before you see the photos. People love film for its grain, colour and "
               "slower, more deliberate shooting. Easy starter options are a secondhand Canon AE-1, Pentax K1000 "
               "or Olympus point-and-shoot with Kodak Gold or Portra film."],
     "popular": ["Classic starter film cameras are manual SLRs like the Canon AE-1 Program, Pentax K1000 and "
                 "Nikon FM2, which sell secondhand for about $100 to $250 and take cheap, sharp lenses. For "
                 "point-and-shoot ease, look for an Olympus Stylus or a new Kodak Ektar H35. Buy from a shop that "
                 "tests its cameras, and start with an easy 400-speed colour film like Kodak Ultramax."],
     "choose": ["For a first film camera, pick a sturdy 35mm SLR with a working light meter, such as the Canon "
                "AE-1 Program, Pentax K1000 or Nikon FM2, or an Olympus Stylus point-and-shoot if you just want to "
                "aim and shoot. Buy from a seller that tests the shutter and light seals, budget about $100 to $250, "
                "and load a forgiving 400-speed film like Kodak Ultramax for your first rolls."]},
    {"id": "action_camera",
     "tips": ["Have fun! Update the firmware in the app, use a fast microSD card, and turn on stabilisation. Mount "
               "it on a helmet, chest or handlebar for the most exciting angles, and bring a spare battery, since 4K "
               "video drains them in about an hour."],
     "names": ["action camera", "action cam", "gopro", "go pro", "insta360", "osmo action"],
     "about": ["An action camera is a tiny, tough, waterproof camera that shoots stabilised 4K video from a "
               "helmet, handlebar, chest mount or selfie stick, which makes it ideal for biking, surfing, skiing "
               "and travel. The GoPro Hero is the best known; the DJI Osmo Action and Insta360, including its "
               "360-degree models, are strong alternatives."],
     "popular": ["The GoPro Hero series is the most popular action camera, with excellent stabilisation and "
                 "lots of mounts. The DJI Osmo Action is a close rival with great battery life, and Insta360 makes "
                 "360-degree cameras like the X series that let you choose the framing after you film."]},
    {"id": "instant_camera",
     "names": ["instant camera", "polaroid", "polaroid camera", "instax", "instax camera"],
     "about": ["An instant camera prints a photo seconds after you take it. The Fujifilm Instax Mini is the most "
               "popular and cheapest to run, with credit-card-sized prints; Instax Square and Wide give bigger "
               "photos, and Polaroid's Now and Go models use the classic square Polaroid film."]},
    {"id": "drone",
     "types": ["The main types are camera drones for photos and video (the DJI Mini, Air and Mavic lines), FPV racing "
                "drones flown with goggles, small toy and beginner drones, and large commercial drones for farming, "
                "mapping, deliveries and inspections. Most are quadcopters with four rotors, while fixed-wing drones fly "
                "like planes over long distances."],
     "tips": ["Exciting! Learn the rules first: in the US, take the free FAA TRUST test and register drones over "
               "250 g, fly below 400 feet, keep it in sight, and stay away from airports and crowds. Practise in an "
               "open field in calm weather and set the return-to-home height before your first flight."],
     "names": ["drone", "camera drone", "quadcopter"],
     "not": ["bee", "bees", "military"],
     "about": ["A camera drone is a small remote-controlled quadcopter that films stabilised aerial video and "
               "photos, with GPS that holds it steady and brings it home on low battery. The DJI Mini series is "
               "the favorite starter drone: under 250 g, so in the US recreational pilots don't need to register "
               "it, but always fly below 400 feet, in sight, and away from airports and crowds."],
     "popular": ["The DJI Mini series is the most popular starter drone, light (under 250 g), easy to fly and "
                 "with a great 4K camera; the DJI Air and Mavic models step up in camera quality and wind "
                 "resistance. The DJI Neo and Potensic Atom are cheaper beginner picks. Learn your local rules: "
                 "in the US, fly below 400 feet and keep it in sight."]},
]

PAIRS = [
    # Filming resolution on a camera, ahead of the TV pair (tv.4k_vs_8k) that also lists "camera" and
    # "video", and of camera.digital_vs_film, which reads "film my trip in 4K" as film photography.
    {"id": "camera.4k_vs_1080p",
     "a": ["4k"], "b": ["1080p", "1080", "full hd", "hd"],
     "also": [["@camera", "@mirrorless", "@dslr", "@compact_camera", "@action_camera", "@phone_camera", "@drone",
               "film", "filming", "record", "recording", "shoot", "shooting", "footage", "vlog", "vlogs",
               "vlogging", "video mode"]],
     "not": ["tv", "tvs", "television", "monitor", "monitors", "projector", "netflix", "streaming", "stream",
             "console", "blu ray", "screen", "screens"],
     "answers": ["1080p is still plenty for social media, family videos and most YouTube, and the files are about a "
                 "quarter of the size. Shoot 4K when you want to crop, reframe or stabilize in editing, or watch on a "
                 "big TV: even exported at 1080p, 4K footage looks sharper. It needs a fast card (V30 or better), "
                 "more storage and a computer that can edit it, so many people save 4K for the shots that matter."]},
    {"id": "camera.dslr_vs_mirrorless",
     "a": ["@dslr"], "b": ["@mirrorless"],
     # Reusing DSLR lenses on a new mirrorless body is camera.lens_adapter's ask.
     "not": ["adapter", "adapters", "adaptor", "adaptors", "old lens", "old lenses", "older lenses", "existing lens",
             "existing lenses", "keep my lenses", "keep using", "use my lens", "use my lenses"],
     "answers": ["A DSLR bounces light off a mirror into an optical viewfinder, while a mirrorless camera has no "
                 "mirror and shows the scene on an electronic viewfinder or screen. That makes mirrorless cameras "
                 "smaller and lighter, better for video and quicker to focus on faces and eyes; DSLRs have longer "
                 "battery life and cheap used lenses. Canon, Nikon and Sony now focus on mirrorless, so it's the "
                 "better buy for most people."]},
    {"id": "camera.digital_vs_film",
     "a": ["@film_camera", "film", "analog", "analogue", "35mm"], "b": ["@camera", "digital"],
     "also": [["@camera", "@film_camera", "@dslr", "@mirrorless", "photo", "photos", "photography", "pictures",
               "shoot", "shooting"]],
     # Cost asks go to camera.film_cost.
     "not": ["movie", "movies", "netflix", "director", "tv", "television", "watch", "watches", "clock", "audio",
             "expensive", "cost", "costs", "costly", "cheaper", "price", "prices", "how much", "afford", "pricey"],
     "answers": ["A digital camera records photos on a sensor and memory card, so you see each shot instantly, "
                 "can take thousands for free and edit or share them right away. A film camera exposes a roll of "
                 "film, usually 24 or 36 shots, that has to be developed before you see anything. Film costs more "
                 "per photo, but many people love its grain, colour and slower, more deliberate style."]},
    {"id": "camera.phone_vs_camera",
     "a": ["@phone_camera", "@smartphone"], "b": ["@camera", "@mirrorless", "@dslr"],
     "answers": ["A dedicated camera has a much bigger sensor and interchangeable or optical zoom lenses, so it "
                 "captures more detail, cleaner low-light shots, real background blur and faraway subjects. A "
                 "smartphone camera is tiny and always with you, and it relies on clever processing to make photos "
                 "look great instantly, ready to edit and share. For everyday snaps a phone is plenty; for sports, "
                 "wildlife or serious portraits, a camera wins."]},
    {"id": "camera.iso_vs_aperture",
     "a": ["iso"], "b": ["aperture", "f stop", "f number"],
     "answers": ["ISO sets how sensitive the sensor is to light: a higher number like 3200 brightens dark scenes but "
                 "adds grain. Aperture is the size of the lens opening, written as an f-number: a low number like "
                 "f/1.8 lets in more light and blurs the background, while f/8 or f/11 keeps more of the scene "
                 "sharp. Together with shutter speed, they set how bright your photo is."]},
    {"id": "camera.shutter_vs_aperture",
     "a": ["shutter speed"], "b": ["aperture", "f stop", "f number", "iso"],
     "answers": ["Shutter speed is how long the sensor is exposed: fast speeds like 1/1000 s freeze motion and "
                 "slow ones like 1/30 s blur it. Aperture is how wide the lens opens: f/1.8 lets in lots of light "
                 "and blurs the background, f/11 lets in less and keeps more in focus. ISO then brightens the "
                 "image electronically, at the cost of grain."]},
    {"id": "camera.prime_vs_zoom",
     "a": ["prime lens", "prime"], "b": ["zoom lens", "zoom"],
     "answers": ["A prime lens has one fixed focal length, like 35 mm or 50 mm, so you zoom with your feet, but "
                 "it's usually sharper, lighter and lets in more light (f/1.8 or wider) for low light and blurry "
                 "backgrounds. A zoom lens covers a range such as 24-70 mm, so one lens handles wide shots and "
                 "close-ups, which is handier for travel and events."]},
    {"id": "camera.optical_vs_digital_zoom",
     "a": ["optical zoom", "optical"], "b": ["digital zoom", "digital"],
     "also": [["zoom", "zooming", "zoom lens"]],
     "answers": ["Optical zoom uses the lens itself to magnify the scene, so you keep full detail. Digital zoom just "
                 "crops and enlarges part of the image, so it gets blurrier the further you go. On phones, the 2x, 3x "
                 "or 5x telephoto lenses are optical, and beyond that it's digital, though clever processing helps."]},
    {"id": "camera.compact_vs_interchangeable",
     "a": ["@compact_camera"], "b": ["@dslr", "@mirrorless", "interchangeable lens"],
     "answers": ["A point-and-shoot has a fixed zoom lens and automatic settings in a pocketable body, so it's simple "
                 "and always ready. A mirrorless camera or DSLR has a bigger sensor and interchangeable lenses, which "
                 "means much better low-light shots, background blur and fast action, but it's bulkier and costs "
                 "more once you add lenses. Choose a compact for travel snaps, an interchangeable-lens camera to grow "
                 "into photography."]},
    {"id": "camera.full_frame_vs_crop",
     "a": ["full frame"], "b": ["crop sensor", "aps c", "crop"],
     "answers": ["A full-frame sensor is the size of a 35 mm film frame, so it gathers more light: cleaner photos "
                 "in low light, more background blur and wider dynamic range. A crop (APS-C) sensor is about 1.5 "
                 "times smaller, which makes cameras and lenses lighter and cheaper and gives extra reach for "
                 "wildlife and sports. APS-C is the smart start; full frame suits low-light and portrait lovers."]},
]

_FILM_NOT = ["movie", "movies", "cinema", "netflix", "director", "watch", "watching", "tonight", "theater",
             "theatre", "streaming", "genre", "actor", "actors", "actress", "window film", "plastic film",
             "cling film", "screen protector", "develop", "developed", "developing", "expensive", "cost", "costs",
             "price", "how much"]
_FILM_STOCK = ["For a first roll, an easy 400-speed colour film like Kodak Ultramax 400 is the safe pick: forgiving "
               "in mixed light, cheap and developed by any lab, with Kodak Gold 200 for sunny days and Portra 400 as "
               "the step up for skin tones. For black and white, Ilford HP5 Plus or Kodak Tri-X 400 are the "
               "classics, and they're the easiest film to develop at home later."]

FACETS = [
    # Practical asks first: they name a setting or a camera type ("what shutter speed freezes my kids
    # running around?"), so the broad facets below would answer them with a definition.
    {"id": "camera.freeze_motion",
     "any": ["blurry", "blurred", "blur", "freeze the motion", "freeze motion", "freeze the action", "freeze action",
             "freeze movement", "freeze their motion", "freeze them", "motion blur", "not sharp", "out of focus",
             "sharper"],
     "also": [["kid", "kids", "child", "children", "toddler", "toddlers", "son", "daughter", "baby", "dog", "dogs",
               "puppy", "cat", "pet", "pets", "sport", "sports", "running", "running around", "moving", "move",
               "moves", "action", "bird", "birds", "wildlife", "game", "games", "match", "dancing", "dancers", "cars",
               "racing", "horse", "horses", "playing"],
              ["photo", "photos", "picture", "pictures", "pic", "pics", "shot", "shots", "shutter", "photograph",
               "photographs", "photographing", "snap", "snaps", "@camera", "@phone_camera", "@mirrorless", "@dslr",
               "@compact_camera", "@action_camera"]],
     "not": ["video", "videos", "vision", "eyes", "eyesight", "screen", "app", "background", "bokeh"],
     "answers": ["Use a shutter speed of at least 1/500 s for running kids or pets, and 1/1000 s for sports or "
                 "birds: shutter priority mode (S or Tv) sets the rest, and continuous autofocus (AF-C or AI Servo) "
                 "with burst mode keeps them sharp. Indoors, raise the ISO or open the aperture so the shots aren't "
                 "dark. On a phone, use burst or action mode and shoot near a window or outdoors."]},
    {"id": "camera.stabilization",
     "any": ["image stabilization", "image stabilisation", "stabilization", "stabilisation", "stabilized",
             "stabilised", "ibis", "ois", "optical stabilization", "steadyshot", "vibration reduction"],
     "also": [["@camera", "@phone_camera", "@mirrorless", "@dslr", "@compact_camera", "@action_camera", "lens",
               "lenses", "photo", "photos", "picture", "pictures", "shoot", "shooting", "handheld", "hand held",
               "video", "videos", "footage", "telephoto", "zoom", "low light"]],
     "not": ["mood", "medication", "blood sugar", "economy", "soil", "ladder"],
     "answers": ["Image stabilization cancels out the small shakes of your hands, so you can shoot handheld at "
                 "shutter speeds two to five stops slower without blur. That matters most indoors and at dusk, "
                 "where it means a lower ISO and cleaner, sharper photos, and it makes handheld video far "
                 "smoother. It can't freeze a moving subject, though, so kids and pets still need a fast shutter."]},
    # More owners' asks about one setting or feature: the camera's own answer would only define it.
    {"id": "camera.white_balance",
     "any": ["white balance", "look orange", "looks orange", "looking orange", "come out orange", "comes out orange",
             "coming out orange", "too orange", "orange tint", "orange cast", "look yellow", "looks yellow",
             "looking yellow", "too yellow", "yellow tint", "yellowish", "look blue", "looks blue", "too blue",
             "blue tint", "bluish", "look green", "green tint", "color cast", "colour cast", "colors look off",
             "colours look off", "colors are off", "colours are off", "colors look wrong", "colours look wrong",
             "wrong colors", "wrong colours", "colors look weird", "colours look weird", "warm tint"],
     "also": [["@camera", "@mirrorless", "@dslr", "@compact_camera", "@phone_camera", "photo", "photos", "picture",
               "pictures", "pic", "pics", "shots", "images", "white balance"]],
     "not": ["skin care", "makeup", "tan", "tanner", "tanning", "self tan", "spray tan", "fake tan", "bronzer",
             "foundation", "hair", "teeth", "paint", "walls", "tv", "monitor", "screen"],
     "answers": ["Off colours almost always come from white balance: indoor bulbs turn photos orange and shade or "
                 "cloudy skies turn them blue. Pick the preset that matches the light (the bulb icon indoors, cloudy "
                 "or shade outside), dial in about 3200 K for warm bulbs or 5500 K for daylight, or take a custom "
                 "reading off a sheet of white paper. If you shoot RAW, you can fix it later in one click in "
                 "Lightroom or Snapseed."]},
    {"id": "camera.auto_vs_manual",
     "any": ["auto mode", "automatic mode", "full auto", "on auto", "in auto", "manual mode", "full manual",
             "shoot manual", "shooting manual", "shoot in manual", "shooting in manual", "learn manual",
             "go manual", "use manual", "manual settings", "auto settings", "automatic settings",
             "aperture priority", "shutter priority", "program mode", "mode dial", "camera modes",
             "shooting modes", "shooting mode", "priority mode"],
     "also": [["@camera", "@mirrorless", "@dslr", "@compact_camera", "photo", "photos", "photography", "pictures",
               "shoot", "shooting", "exposure"]],
     "not": ["car", "cars", "drive", "driving", "transmission", "stick shift", "clutch", "washing", "dishwasher"],
     "answers": ["Start in aperture priority (A or Av) rather than full auto or full manual: you choose the f-number "
                 "for more or less background blur and the camera sets the shutter speed, so you learn exposure "
                 "without missing shots. Use shutter priority (S or Tv) for moving subjects, and switch to full "
                 "manual for tricky light like night scenes, fireworks or flash. Auto ISO with a sensible limit "
                 "keeps it easy."]},
    {"id": "camera.weather_sealing",
     "any": ["weather sealed", "weather sealing", "weather seal", "weather seals", "weatherproof", "weather proof",
             "weather resistant", "in the rain", "in rain", "rain", "raining", "rainy", "drizzle", "drizzling", "drizzly",
             "downpour", "pouring", "rainstorm", "wet weather", "bad weather", "in the snow",
             "snowing", "splash proof", "splashproof", "get wet", "gets wet", "got wet"],
     "also": [["@camera", "@mirrorless", "@dslr", "@compact_camera", "lens", "lenses"]],
     "not": ["underwater", "under water", "swim", "swimming", "pool", "dive", "diving", "snorkel*", "surf*",
             "security", "doorbell", "outdoor camera", "ring", "nest", "phone"],
     "answers": ["Weather sealing means rubber gaskets around the buttons, dials and doors that keep out dust, "
                 "drizzle and light rain, so you can keep shooting in a shower, as long as the lens is sealed too. "
                 "It isn't waterproof, though: in steady rain use a rain cover or even a plastic bag, keep the lens "
                 "pointing down when you swap, and wipe the camera dry before you open the battery door."]},
    {"id": "camera.fireworks",
     "any": ["fireworks", "firework", "sparklers", "light trails", "light painting"],
     "also": [["@camera", "@mirrorless", "@dslr", "@compact_camera", "@phone_camera", "photo", "photos", "picture",
               "pictures", "pic", "pics", "shot", "shots", "shoot", "shooting", "photograph", "photographs",
               "photographing", "capture", "settings", "setting", "exposure"]],
     "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "scared", "anxious", "noise", "legal", "law", "laws",
             "safe", "safety", "buy", "sell", "where can i see", "best place"],
     "answers": ["Put the camera on a tripod and go manual: ISO 100, f/8 to f/11 and a shutter speed of 2 to 4 "
                 "seconds, or Bulb mode held open for one or two bursts. Focus manually on the first burst and leave "
                 "it there, turn off the flash and stabilization, and fire with a remote or the 2-second timer so "
                 "nothing shakes. On a phone, brace it on something and try night mode or a long-exposure Live "
                 "Photo."]},
    {"id": "camera.night_sky",
     "any": ["night sky", "the stars", "starry sky", "star photos", "star photography", "milky way",
             "northern lights", "aurora", "auroras", "astrophotography", "astro photography"],
     "also": [["@camera", "@mirrorless", "@dslr", "@compact_camera", "@phone_camera", "photo", "photos", "picture",
               "pictures", "pic", "pics", "shot", "shots", "shoot", "shooting", "photograph", "photographs",
               "photographing", "capture", "settings", "setting", "exposure"]],
     "not": ["telescope", "binoculars", "where can i see", "where to see", "best place", "best places", "forecast",
             "when can i see", "when is the best time", "trip", "travel", "hotel", "rating", "ratings", "reviews"],
     "answers": ["Use a tripod, the widest aperture your lens has (f/2.8 or lower is ideal) and ISO 1600 to 3200, "
                 "with exposures of about 15 to 20 seconds; longer than that and the stars start to trail. Focus "
                 "manually on a bright star using the zoomed-in live view, and fire with the 2-second timer. Get "
                 "away from city lights, and on a recent phone, night mode on a tripod works surprisingly well."]},
    {"id": "camera.as_webcam",
     "any": ["as a webcam", "as webcam", "as a web cam", "into a webcam", "for a webcam", "like a webcam",
             "instead of a webcam", "instead of my webcam", "instead of the webcam", "as a web camera"],
     "also": [["@mirrorless", "@dslr", "@compact_camera", "@action_camera", "camera", "cameras", "canon", "nikon",
               "sony", "fujifilm", "panasonic", "lumix", "gopro"]],
     "not": ["phone", "iphone", "android", "tablet", "ipad"],
     "answers": ["Yes, most recent cameras can: Canon's EOS Webcam Utility, Nikon Webcam Utility, Sony Imaging Edge "
                 "Webcam, Fujifilm X Webcam and GoPro's webcam mode are free, and many newer models work as a plain "
                 "USB webcam just by plugging in. Power it with a dummy battery or USB so it lasts the call and turn "
                 "off auto power-off. For older cameras, a cheap HDMI capture card does the same job."]},
    {"id": "camera.flip_screen",
     "any": ["flip screen", "flip out screen", "flip up screen", "flippy screen", "flip around screen",
             "articulating screen", "vari angle screen", "tilting screen", "tilt screen", "selfie screen",
             "rotating screen", "swivel screen", "screen that flips", "screen flips", "flip around"],
     "also": [["@camera", "@mirrorless", "@dslr", "@compact_camera", "camera", "cameras", "vlog", "vlogs",
               "vlogging", "film myself", "filming myself", "record myself", "recording myself", "selfie",
               "selfies", "youtube", "worth"]],
     "not": ["phone", "iphone", "laptop", "tablet"],
     "answers": ["For filming yourself, yes: a flip-out screen lets you check framing, focus and whether you're still "
                 "in the shot while you talk. A fully articulating screen that swings out to the side is best, since a "
                 "mic on top won't block it. Vlogging cameras like the Sony ZV-E10, Canon PowerShot V10 and DJI Osmo "
                 "Pocket 3 have one; pair it with face-tracking autofocus and a small external mic."]},
    {"id": "camera.vlog_features",
     "any": ["vlog", "vlogs", "vlogging", "vlogger", "film myself", "filming myself", "record myself",
             "recording myself"],
     "also": [["@camera", "@mirrorless", "@dslr", "@compact_camera", "camera", "cameras"],
              ["feature", "features", "look for", "what matters", "matter", "matters", "important", "specs"]],
     "answers": ["For vlogging, look for a flip-out screen so you can see yourself, fast face-tracking autofocus, a "
                 "mic input (clear sound matters more than the picture), good stabilization for walking shots and a "
                 "wide lens around 16 to 20 mm so your face isn't too close at arm's length. The Sony ZV-E10, Canon "
                 "PowerShot V10 and DJI Osmo Pocket 3 are made for it."]},
    # Only an ask about the resolution itself: in "a good 4K action camera" or "is a 4K drone worth it?"
    # 4K just describes the product, which the device's own answer covers.
    {"id": "camera.4k_video",
     "any": ["4k"],
     "also": [["@camera", "@mirrorless", "@dslr", "@compact_camera", "@action_camera", "@phone_camera", "@drone",
               "footage", "filming", "film in", "shoot in", "shooting in", "record in", "recording in",
               "video mode"],
              ["shoot in", "shooting in", "record in", "recording in", "film in", "filming in", "4k mode",
               "4k setting", "4k video", "in 4k", "need 4k", "storage", "file size", "files", "memory card"]],
     "not": ["tv", "tvs", "television", "monitor", "monitors", "projector", "netflix", "streaming", "stream",
             "console", "blu ray", "screen", "screens", "8k"],
     "answers": ["1080p is still plenty for social media, family videos and most YouTube, and the files are about a "
                 "quarter of the size. Shoot 4K when you want to crop, reframe or stabilize in editing, or watch on a "
                 "big TV: even exported at 1080p, 4K footage looks sharper. It needs a fast card (V30 or better), "
                 "more storage and a computer that can edit it, so many people save 4K for the shots that matter."]},
    {"id": "camera.why_film",
     "any": ["prefer film", "prefers film", "preferring film", "still use film", "still uses film", "still shoot film",
             "still shoots film", "still shooting film", "still shoot on film", "still use film cameras",
             "film over digital", "film better than digital", "film instead of digital",
             "why shoot film", "why use film", "why do people shoot film", "point of film", "appeal of film",
             "the film look", "love film photography", "film photography popular", "film photography coming back",
             "film coming back", "film making a comeback", "film is making a comeback", "film so popular"],
     "also": [["@camera", "@film_camera", "@dslr", "@mirrorless", "photo", "photos", "photography", "photographer",
               "photographers", "pictures", "shoot", "shooting", "digital", "35mm", "analog", "analogue", "camera",
               "cameras"]],
     "not": ["movie", "movies", "cinema", "director", "directors", "hollywood", "netflix", "tv", "television",
             "window film", "screen protector"],
     "answers": ["Mostly for the look and the process: film's grain, soft highlights and colours are hard to copy "
                 "exactly, and with only 24 or 36 shots a roll you slow down and think about every frame. Many also "
                 "love holding real negatives and prints, and the surprise of waiting to see them. Digital is cheaper "
                 "and more flexible, which is why lots of photographers happily shoot both."]},
    {"id": "camera.film_comeback",
     "any": ["comeback", "coming back", "come back", "resurgence", "revival", "popular again", "back in style",
             "back in fashion", "trendy", "trend", "so popular", "popular with", "popular among"],
     "also": [["film photography", "film cameras", "film camera", "shooting film", "shoot film", "shooting on film",
               "analog photography", "analogue photography", "35mm", "@film_camera"]],
     "not": ["movie", "movies", "cinema", "director", "directors", "hollywood", "netflix"],
     "answers": ["Yes, film has had a real revival over the past decade, especially among younger photographers: "
                 "Kodak brought back Ektachrome slide film, and new cameras like the Kodak Ektar H35 and Pentax 17 "
                 "have launched. People love the grain, the colours and the slower pace of 24 or 36 shots a roll. "
                 "The catch is cost, about $25 to $40 a roll with developing, and used cameras cost more than "
                 "they did."]},
    {"id": "camera.film_batteries",
     "any": ["battery", "batteries"],
     "also": [["@film_camera", "35mm", "analog", "analogue", "old camera", "vintage camera", "old film camera",
               "film slr"]],
     "answers": ["Many do, but only a small one: most 1970s and 80s SLRs, like the Canon AE-1 or Pentax ME, need a "
                 "button cell such as an LR44 or 4LR44 for the light meter or shutter, and point-and-shoots take a CR2, "
                 "CR123A or AA batteries. Fully mechanical cameras like the Pentax K1000 or Nikon FM2 shoot without "
                 "one, using it only for the meter. The battery door is usually on the base or front."]},
    {"id": "camera.load_film",
     "any": ["load film", "loading film", "load the film", "load a roll", "loading a roll", "load my film",
             "put film in", "put the film in", "putting film in", "rewind the film", "rewinding film",
             "rewind film", "change the film", "film loaded", "film is loaded", "film properly loaded"],
     "also": [["@film_camera", "@camera", "camera", "cameras", "35mm", "roll", "rolls", "film"]],
     "not": ["projector", "movie", "movies", "cinema"],
     "answers": ["Open the back, drop the canister in on the left, pull the film leader across and tuck it into the "
                 "take-up spool, then advance once or twice until the sprocket holes catch the teeth on both edges. "
                 "Close the back and wind and fire until the counter reads 1; if the rewind knob turns as you "
                 "advance, it's loaded. Do it in shade, and rewind fully before you open the back again."]},
    {"id": "camera.transfer_to_phone",
     "any": ["to my phone", "onto my phone", "to my iphone", "to my android", "to the phone", "to phone",
             "to my ipad", "to my tablet"],
     "also": [["@camera", "@mirrorless", "@dslr", "@compact_camera", "@action_camera"],
              ["transfer", "transferring", "move", "moving", "send", "sending", "copy", "copying", "download",
               "downloading", "import", "importing", "share", "sharing", "upload", "uploading", "connect",
               "connecting", "sync", "syncing", "from my camera", "from the camera", "off my camera",
               "off the camera"]],
     "not": ["phone camera", "camera roll", "security camera", "webcam", "settings", "photo editing"],
     "answers": ["Use your camera maker's free app over Wi-Fi or Bluetooth: Canon Camera Connect, Nikon SnapBridge, "
                 "Sony Creators' App or Fujifilm XApp, and many cameras can send each shot as you take it. Without "
                 "the app, an SD card reader for USB-C or Lightning, about $15 to $30, copies photos straight into "
                 "your phone's Photos or Gallery app and is faster for big batches."]},
    {"id": "camera.raw_editing",
     "any": ["raw", "raw files", "raw photos", "raw images", "raw format", "nef", "cr3", "arw", "dng"],
     "also": [["edit", "edits", "editing", "editor", "editors", "software", "program", "programs", "app", "apps",
               "process", "processing", "open", "convert", "lightroom"]],
     "not": ["food", "meat", "chicken", "fish", "egg", "eggs", "milk", "vegan", "diet", "honey", "dough", "eat",
             "eating", "cook", "cooking", "sushi", "vegetables", "denim", "wood", "skin", "throat", "nerve",
             "nerves", "emotion*", "feeling", "deal", "jpeg or", "or jpeg", "vs jpeg", "versus jpeg"],
     "answers": ["Adobe Lightroom is the most popular RAW editor, Capture One is the main paid alternative, and "
                 "darktable and RawTherapee are good free options. Your camera maker's free software (Canon DPP, "
                 "Nikon NX Studio, Sony Imaging Edge) opens the files too, and Lightroom Mobile or Snapseed edit "
                 "RAW on a phone. Start with exposure, white balance and highlights, which RAW lets you push much "
                 "further than a JPEG."]},
    {"id": "camera.film_cost",
     "any": ["expensive", "cost", "costs", "costly", "price", "prices", "how much", "cheap", "cheaper", "afford",
             "pricey", "budget"],
     "also": [["@film_camera", "film photography", "shooting film", "shoot film", "shot on film", "roll of film",
               "rolls of film", "film roll", "film rolls", "35mm film", "35 mm film", "film stock", "developing film",
               "film developing", "film processing", "disposable camera", "disposable cameras"]],
     "not": ["movie", "movies", "cinema", "tickets", "window film", "plastic film", "screen protector"],
     "answers": ["Yes, it adds up: a 36-exposure roll of 35mm film costs about $10 to $20, and developing and "
                 "scanning it another $15 to $25, so each roll runs roughly $25 to $40, while digital photos cost "
                 "nothing once you own the camera. Cheaper stocks like Kodak Gold, or developing black-and-white "
                 "film at home, keep the cost down, and the slower pace makes each frame count."]},
    {"id": "camera.film_developing",
     "any": ["develop", "developed", "developing", "processed", "processing", "scan", "scanned", "scanning",
             "get prints", "printed"],
     "also": [["film", "films", "roll", "rolls", "@film_camera", "negative", "negatives", "disposable camera",
               "disposable cameras", "35mm", "120 film"]],
     "not": ["movie", "movies", "cinema", "film school", "filmmaking", "filmmaker", "screenplay", "script",
             "documentary", "story", "character", "characters", "career", "industry", "x ray", "skin"],
     "answers": ["Local camera shops and photo labs still develop film, usually in a few days, and mail-in labs "
                 "such as The Darkroom, Indie Film Lab or Richard Photo Lab email you high-resolution scans within "
                 "a week or two. Expect about $15 to $25 a roll with scans, and ask for your negatives back so you "
                 "can reprint later. Disposable cameras go through the same process."]},
    {"id": "camera.film_stock",
     "any": ["film stock", "film stocks", "first roll", "color film", "colour film", "black and white film", "portra",
             "kodak gold", "ultramax", "ilford", "tri x", "film speed", "400 film", "200 film", "35mm film",
             "35 mm film", "roll of film", "rolls of film", "film rolls"],
     "also": [["buy", "get", "use", "using", "start", "starting", "first", "best", "good", "recommend", "should",
               "which", "what", "beginner", "beginners", "try", "load"]],
     "not": _FILM_NOT,
     "answers": _FILM_STOCK},
    # "Which film should I buy?" only with a camera or photo word: "what film should I watch" is a movie.
    {"id": "camera.film_stock_ask",
     "any": ["which film", "what film", "kind of film", "kinds of film", "type of film", "types of film",
             "film should i", "film to buy", "film to use", "film to get"],
     "also": [["@film_camera", "@camera", "35mm", "analog", "analogue", "roll", "rolls", "photo", "photos",
               "photography", "shoot", "shooting", "exposures", "lab"]],
     "not": _FILM_NOT,
     "answers": _FILM_STOCK},
    {"id": "camera.disposable",
     "any": ["disposable camera", "disposable cameras", "single use camera", "single use cameras",
             "throwaway camera", "throwaway cameras", "quicksnap", "funsaver"],
     "not": ["develop", "developed", "developing", "expensive", "cost", "costs", "price", "how much"],
     "answers": ["Disposable cameras are still sold, mainly the Fujifilm QuickSnap and Kodak FunSaver, with 27 shots "
                 "for about $15 to $20, plus about $15 to $20 to develop and scan. They're a hit at weddings, parties "
                 "and on trips for candid, nostalgic shots, though photos come out softer and grainier than a "
                 "phone's and indoor shots need the flash. Any photo lab or mail-in lab can develop them."]},
    {"id": "camera.lens_adapter",
     "any": ["lens", "lenses"],
     "also": [["@mirrorless", "mirrorless body"],
              ["@dslr", "adapter", "adapters", "adaptor", "adaptors", "old lens", "old lenses", "older lenses",
               "existing lens", "existing lenses", "keep my lenses", "keep using", "still use", "use my lens",
               "use my lenses", "switching", "switch over"]],
     "not": ["contact lens", "contact lenses", "glasses"],
     "answers": ["Usually, yes, with the maker's adapter: Canon's EF-EOS R adapter and Nikon's FTZ let their DSLR "
                 "lenses work on the mirrorless bodies with full autofocus, and Sony's E-mount takes many other "
                 "lenses through adapters like the Sigma MC-11 or Metabones. Third-party adapters can focus more "
                 "slowly, so check the adapter's compatibility list before you buy."]},
    {"id": "camera.how_it_works",
     "any": ["how does a camera work", "how do cameras work", "how does a digital camera work",
             "how do digital cameras work", "how does a camera take", "how do cameras take", "how does the camera work",
             "how a camera works", "how cameras work", "how does a camera capture", "how do cameras capture"],
     "answers": ["A camera works much like your eye: the lens focuses light from the scene onto a light-sensitive "
                 "surface, while the aperture controls how much light gets in and the shutter controls for how long. "
                 "In a digital camera that surface is a sensor with millions of pixels that turn light into "
                 "electrical signals, saved as a photo; in a film camera, the light causes a chemical change in the "
                 "film."]},
    {"id": "camera.underwater",
     "any": ["underwater", "under water", "snorkel", "snorkeling", "snorkelling", "scuba", "diving", "dive",
             "waterproof camera", "waterproof cameras", "in the water", "in the pool", "surfing"],
     "also": [["@camera", "@action_camera", "@compact_camera", "@phone_camera", "photo", "photos", "pictures",
               "video", "videos", "footage"]],
     # how to light the shot is hobbies.photo.underwater_light
     "not": ["lighting", "strobe", "strobes", "backscatter"],
     "answers": ["For underwater photos, a waterproof action camera like a GoPro Hero (waterproof to 10 m without a "
                 "case) or a rugged compact such as the OM System Tough TG-7 (15 m) is the easiest choice, and a dive "
                 "housing takes either deeper. On a budget, a waterproof phone pouch works for snorkelling. Shoot in "
                 "shallow water with the sun behind you and get close to your subject for the best colours."]},
    {"id": "camera.wildlife",
     "any": ["wildlife", "birds", "bird photography", "birding", "safari", "sports photography", "sport photography",
             "zoo", "animals far away"],
     "also": [["@camera", "@mirrorless", "@dslr", "@compact_camera", "lens", "lenses", "zoom"]],
     "intent": ["popular", "choose", "types"],
     "answers": ["For wildlife and sports you need reach and fast autofocus: a mirrorless body like the Canon EOS R7, "
                 "Sony a6700 or Nikon Z50 with a telephoto zoom of at least 300 mm, such as a 100-400 mm or 150-600 "
                 "mm. On a budget, a superzoom bridge camera like the Nikon Coolpix P950 or Panasonic Lumix FZ80 gets "
                 "you close without changing lenses."]},
    # Photographing kids' games or other fast sport, ahead of camera.kids (a camera for a child to use).
    {"id": "camera.action_features",
     "any": ["soccer", "football", "basketball", "baseball", "softball", "hockey", "volleyball", "rugby", "lacrosse",
             "sports", "sport", "fast action", "action shots", "action photos", "fast moving", "moving subjects",
             "track meet", "swim meet", "races", "game", "games", "match", "matches", "tournament", "tournaments"],
     "also": [["@camera", "@mirrorless", "@dslr", "@compact_camera", "lens", "lenses"],
              ["feature", "features", "spec", "specs", "look for", "matter", "matters", "important", "need",
               "buy", "get", "shopping", "choose", "recommend", "best", "good", "which", "settings", "setting"]],
     "not": ["game camera", "game cameras", "trail", "hunting", "video game", "video games", "gaming", "stream",
             "streaming", "webcam", "security", "dash", "doorbell", "tv", "television"],
     "answers": ["For kids' games and other fast action, the features that matter are fast continuous autofocus "
                 "with subject tracking (AF-C or AI Servo), a burst rate of 10 or more frames a second and a "
                 "telephoto zoom of 200 to 300 mm to fill the frame from the sidelines. Shoot in shutter priority at "
                 "1/1000 s with auto ISO. A mirrorless body like the Canon EOS R10 or R7, Sony a6700 or Nikon Z50 II "
                 "with a 70-300 mm lens covers it well."]},
    {"id": "camera.kids",
     "any": ["kid", "kids", "child", "children", "son", "daughter", "year old", "toddler", "grandkids", "teen",
             "teenager"],
     "also": [["@camera", "@instant_camera", "@compact_camera", "@action_camera"]],
     "intent": ["popular", "choose"],
     "answers": ["For young kids, a tough, simple camera works best: the VTech KidiZoom and myFirst Camera are "
                 "drop-proof and cheap, and a Fujifilm Instax Mini is a hit because photos print instantly. Older "
                 "kids and teens enjoy a waterproof rugged compact or a GoPro for adventures, or a hand-me-down phone "
                 "used only as a camera."]},
    {"id": "camera.iso",
     "any": ["iso"],
     "also": [["@camera", "@mirrorless", "@dslr", "@phone_camera", "photo", "photos", "photography", "picture",
               "pictures", "setting", "settings", "exposure", "grainy", "noise", "shoot", "shooting"]],
     "answers": ["ISO is how sensitive your camera's sensor is to light. Low values like 100 or 200 give the "
                 "cleanest images in daylight; raising it to 1600 or 3200 lets you shoot in dim light without a "
                 "flash, but the photo gets grainier. Keep ISO as low as the light allows, or use Auto ISO with a "
                 "maximum you're happy with."]},
    {"id": "camera.aperture",
     "any": ["aperture", "f stop", "f number"],
     "also": [["@camera", "@mirrorless", "@dslr", "@phone_camera", "lens", "lenses", "photo", "photos",
               "photography", "picture", "pictures", "setting", "settings", "background", "blur", "blurry",
               "depth of field", "portrait", "portraits", "what is", "what does", "mean"]],
     "answers": ["Aperture is the opening in the lens that lets light in, written as an f-number. A small number "
                 "like f/1.8 means a wide opening: more light and a blurry background, great for portraits. A "
                 "larger number like f/8 or f/11 means a narrow opening and more of the scene in focus, which "
                 "suits landscapes and group shots."]},
    {"id": "camera.shutter_speed",
     "any": ["shutter speed", "shutter speeds", "exposure time", "long exposure", "motion blur"],
     "answers": ["Shutter speed is how long the shutter stays open to let light reach the sensor. Fast speeds "
                 "like 1/1000 s freeze motion such as sports or a running dog, while slow speeds like 1/30 s or "
                 "longer let in more light and blur movement, which is how you get silky waterfalls or light "
                 "trails. Use a tripod for anything slower than about 1/60 s."]},
    {"id": "camera.exposure_settings",
     "any": ["exposure triangle", "manual mode", "camera settings", "camera setting", "settings on my camera",
             "settings on a camera", "manual settings", "shoot in manual"],
     "answers": ["Exposure comes down to three settings: aperture (how wide the lens opens, which also controls "
                 "background blur), shutter speed (how long light comes in, which freezes or blurs motion) and ISO "
                 "(how sensitive the sensor is; higher is brighter but grainier). A good way to learn is aperture "
                 "priority mode (A or Av): you pick the f-number and the camera sets the rest."]},
    {"id": "camera.exposure",
     "any": ["exposure", "overexposed", "underexposed", "over exposed", "under exposed", "exposure compensation"],
     "also": [["@camera", "@mirrorless", "@dslr", "@phone_camera", "photo", "photos", "photography", "picture",
               "pictures", "shot", "shots", "image", "images", "too dark", "too bright"]],
     "not": ["sun exposure", "exposure therapy", "radiation", "media exposure", "exposure to"],
     "answers": ["Exposure is how much light reaches the camera's sensor, which decides how bright or dark a photo "
                 "is. It's set by three things: aperture (how wide the lens opens), shutter speed (how long light "
                 "comes in) and ISO (how sensitive the sensor is). Too much light gives a washed-out, overexposed "
                 "photo; too little, a dark, underexposed one."]},
    {"id": "camera.travel_photos",
     "any": ["travel photography", "travel photos", "travel pictures", "vacation photos", "vacation pictures",
             "holiday photos", "holiday pictures", "trip photos", "photos on my trip", "photos on the trip",
             "photos during my trip", "photos while traveling", "photos while travelling", "photos and videos",
             "pictures and videos", "photos of my trip", "photography on my trip"],
     "also": [["trip", "travel", "traveling", "travelling", "vacation", "holiday", "visit", "visiting", "journey"],
              ["tips", "tip", "advice", "suggestions", "how can i", "how do i", "how to", "ideas", "best way",
               "help", "want to take", "make sure", "improve"]],
     "not": ["print", "printing", "album", "storage", "back up my", "share", "organize", "organise"],
     "answers": ["Shoot in the golden hour after sunrise and before sunset, and visit famous spots early to beat the "
                 "crowds. Mix wide shots with people, food and small details so the set tells a story, and use your "
                 "phone's grid and panorama modes for big scenes. Pack a spare battery or power bank, back up photos "
                 "each night, and keep video clips short and steady."]},
    {"id": "camera.photo_basics",
     "any": ["taking a photo", "taking photos", "taking a picture", "taking pictures", "take a photo",
             "take a good photo", "take good photos", "take a picture", "taking a good photo", "photography",
             "photographer", "photographs", "good photo", "a great photo", "composition"],
     "also": [["most important", "important thing", "key thing", "consider", "basics", "basic", "fundamentals",
               "rules", "secret", "what makes", "beginner tips", "tips for beginners",
               "first thing", "main thing", "focus on", "pay attention"]],
     "not": ["job", "career", "business", "wedding photographer", "hire", "hiring", "license", "school photos"],
     "answers": ["The most important thing is light: shoot in soft light, like early morning, late afternoon or open "
                 "shade, and notice where it falls on your subject. Next is composition: keep the frame simple, put "
                 "the subject a third of the way in using the grid, and fill the frame by getting closer. Finally, "
                 "make sure the subject is sharp: tap to focus and hold steady."]},
    {"id": "camera.photo_tips",
     "any": ["better photos", "better pictures", "better photographs", "better shots", "good photos",
             "good pictures", "great photos", "great pictures", "nicer photos", "nicer pictures", "nice photos",
             "nice pictures", "photography tips", "photo tips", "improve my photos", "improve my pictures",
             "improve my photography", "take photos of", "take pictures of", "photograph my", "photos of my",
             "pictures of my"],
     "not": ["passport photo", "print", "printing", "frame", "album", "edit", "editing", "delete", "storage",
             "back up", "backup", "send", "share", "transfer", "organize", "organise", "flash", "natural light",
             # product photos for a listing are shopping.sell.photos
             "to sell", "sell online", "etsy", "ebay", "depop", "poshmark", "vinted", "mercari", "product photo",
             "product photos"],
     "answers": ["Clean the lens, then use soft natural light, like near a window or in the hour after sunrise or "
                 "before sunset, with the sun behind you or to the side. Turn on the grid to put your subject on a "
                 "third rather than dead centre, get closer instead of zooming, and for kids or pets, crouch to their "
                 "eye level and use burst mode to catch the moment."]},
    {"id": "camera.megapixels",
     "any": ["megapixel", "megapixels", "mp", "resolution"],
     "also": [["@camera", "@mirrorless", "@dslr", "@phone_camera", "@smartphone", "photo", "photos", "print",
               "prints"]],
     "not": ["screen", "monitor", "tv", "television", "display", "video"],
     "answers": ["Megapixels measure resolution, how many millions of pixels make up a photo, but past about 12 to "
                 "24 MP they matter far less than sensor size, the lens and processing. 12 MP is plenty for social "
                 "media and prints up to about A4 (8 by 10 inches); 24 MP or more helps if you crop a lot or print "
                 "large."]},
    {"id": "camera.lens_choice",
     "any": ["lens", "lenses"],
     "also": [["@camera", "@mirrorless", "@dslr", "photo", "photos", "photography", "portrait", "portraits",
               "wildlife", "kit lens"]],
     "intent": ["popular", "choose"],
     "not": ["contact lens", "contact lenses", "glasses"],
     "answers": ["For a first lens beyond the kit zoom, get a 50 mm f/1.8 prime, the \"nifty fifty\": cheap, sharp, "
                 "and great for portraits with blurry backgrounds and for low light. Add a telephoto zoom such as "
                 "70-300 mm for sports and wildlife, or a wide-angle like 10-18 mm for landscapes and travel."]},
    {"id": "camera.video_creator_gear",
     "any": ["youtube", "youtuber", "vlog", "vlogs", "vlogging", "vlogger", "content creator", "content creation",
             "video creator", "making videos", "make videos", "filming videos", "film videos", "record videos",
             "recording videos", "tiktok videos", "twitch", "live stream", "livestream", "streaming setup"],
     "also": [["equipment", "gear", "setup", "set up", "what do i need", "do i need", "need to buy", "need to get",
               "camera", "cameras", "microphone", "microphones", "mic", "mics", "lighting", "lights", "tripod",
               "kit"]],
     "answers": ["You only need three things to start: a camera (your smartphone shooting in 4K is fine at "
                 "first), a microphone, since clear sound matters more than video (a clip-on lavalier or a USB mic "
                 "like a Rode or Shure), and good light, such as a window or a ring light or softbox. Add a tripod "
                 "or an overhead phone mount, plus free editing software like DaVinci Resolve or CapCut."]},
    {"id": "camera.podcast_gear",
     "any": ["podcast", "podcasts", "podcasting"],
     "also": [["equipment", "gear", "setup", "set up", "what do i need", "do i need", "need to buy", "microphone",
               "microphones", "mic", "mics", "start", "starting"]],
     # Listening, not making: "I'm new to podcasts. Where do I start?" (pybot/knowledge/entertainment/reading.py).
     "not": ["listen*", "new to podcasts", "into podcasts", "recommend*", "suggest*"],
     "answers": ["For a podcast you need a decent microphone (a USB mic like the Samson Q2U, Blue Yeti or Shure "
                 "MV7 plugs straight into a computer), closed-back headphones to hear yourself, a quiet room with "
                 "soft furnishings to cut echo, and free recording software such as Audacity or GarageBand. A pop "
                 "filter and a mic arm are cheap, worthwhile extras."]},
]
