"""Photography as a hobby, beyond the camera and technique rows: printing photos (where, paper, size,
home printers), light (golden hour, harsh midday sun, flash or natural light), RAW files and selling
photos. Camera, lens and settings asks are pybot/knowledge/technology/devices/cameras.py's; how to
shoot a subject is skills.py's."""

_PHOTO = ["photo", "photos", "photograph*", "picture*", "pics", "shoot", "shooting", "shots", "camera", "cameras",
          "portrait*", "prints", "printing", "print"]

ENTRIES = [
    {"id": "hobbies.photo.print_where",
     "any": ["print my photos", "print photos", "printing photos", "printing my photos", "get my photos printed",
             "get photos printed", "photos printed", "pictures printed", "print my pictures", "print pictures",
             "printing pictures", "photo printing", "print my photographs", "prints made", "get prints",
             "order prints", "ordering prints", "print service*", "printing service*", "photo lab*", "photo prints",
             "develop my photos", "photos developed"],
     "not": ["passport photo*", "printer ink", "3d print*", "t shirt*", "mug*", "at home", "home printer*",
             "photo printer*", "paper", "resolution", "dpi", "ppi", "size", "sizes", "how big", "how large", "film"],
     "answers": ["For everyday prints, Walgreens, CVS and Walmart print same-day from your phone for well under a dollar "
                 "a print. Online labs like Mpix, Nations Photo Lab and Bay Photo give better color and paper for "
                 "enlargements and framing, and Shutterfly or Snapfish are handy for photo books and gifts. A local "
                 "camera shop's lab is great when you want to check big prints in person."]},
    {"id": "hobbies.photo.print_paper",
     "any": ["photo paper", "printing paper", "paper for printing", "paper for photos", "paper for prints",
             "glossy or matte", "matte or glossy", "glossy", "matte", "luster", "lustre", "paper finish",
             "type of paper", "kind of paper", "best paper", "which paper", "what paper"],
     "also": [["print*", "photo*", "picture*"]],
     "not": ["wallpaper", "paint", "paints", "painting", "lipstick", "makeup", "nail*", "screen protector*", "walls",
             "drawing", "watercolor*", "sketch*", "origami", "wrapping"],
     "answers": ["Luster (also sold as semi-gloss or pearl) is the best all-round photo paper: rich color like glossy, "
                 "with less glare and fewer fingerprints. Glossy makes colors pop in small prints and albums, matte "
                 "suits black-and-white, portraits and anything framed behind glass, and cotton fine-art papers are "
                 "lovely for gallery prints. At home, use your printer brand's own paper."]},
    {"id": "hobbies.photo.print_size",
     "any": ["resolution", "dpi", "ppi", "pixels per inch", "how big can i print", "how large can i print",
             "print size*", "size to print", "print large", "print big", "large prints", "big prints", "enlarge*",
             "blow up", "megapixels do i need"],
     "also": [["print*", "poster*", "canvas", "frame", "framing"]],
     "not": ["screen", "monitor", "tv", "scan*", "3d print*", "printer ink"],
     "answers": ["Aim for about 300 pixels per inch for sharp prints: a 4x6 needs 1200 x 1800 pixels, an 8x10 needs "
                 "2400 x 3000 and a 16x20 about 4800 x 6000, though big prints seen from across a room look fine at 150 "
                 "to 200. A 12-megapixel phone or camera prints a sharp 8x10 or a little larger, so export at full "
                 "size in sRGB."]},
    {"id": "hobbies.photo.print_home",
     "any": ["photo printer*", "print at home", "printing at home", "print photos at home", "print my photos at home",
             "print pictures at home", "print my pictures at home", "photos at home", "pictures at home", "home printer*",
             "printer for photos", "printer for printing photos", "printer for pictures", "printer to print photos"],
     "not": ["3d print*", "office", "documents", "school", "ink cartridge*", "jammed", "jam", "not working",
             "offline", "wifi", "connect"],
     "answers": ["For lab-quality prints at home, inkjets with extra photo inks like the Canon PIXMA PRO-200 or Epson "
                 "SureColor P700 print up to 13x19 inches, an Epson EcoTank photo model such as the ET-8550 keeps ink "
                 "costs low, and a small dye-sub printer like the Canon SELPHY makes tough 4x6 prints. Unless you print "
                 "a lot, a lab is still cheaper per print."]},
    {"id": "hobbies.photo.golden_hour",
     "any": ["golden hour", "blue hour", "magic hour"],
     "not": ["today", "tonight", "tomorrow", "this evening", "this morning", "in my city", "where i live",
             "near me", "movie", "film", "song", "album", "book", "cocktail*", "bar", "happy hour", "baby", "birth",
             "newborn", "trauma", "emergency", "stroke", "heart attack", "hospital"],
     "answers": ["The golden hour is roughly the first hour after sunrise and the last hour before sunset, when the low "
                 "sun gives soft, warm, golden light and long, gentle shadows. It flatters faces and landscapes, which "
                 "is why photographers plan around it; the blue hour, just before sunrise and after sunset, gives cool, "
                 "even twilight for city lights and moody scenes."]},
    {"id": "hobbies.photo.harsh_light",
     "any": ["harsh light", "harsh sun", "harsh sunlight", "midday sun", "midday light", "bright sun", "bright sunlight",
             "direct sun", "direct sunlight", "harsh shadows", "squinting", "overexposed", "blown out", "too bright",
             "at noon", "middle of the day"],
     "also": [_PHOTO],
     "not": ["skin", "sunscreen", "sunburn", "plant*", "garden*", "eyes hurt", "headache", "screen", "phone screen"],
     "answers": ["Midday sun gives hard shadows under eyes and noses and makes people squint. Move your subject into open "
                 "shade, like the shady side of a building or under a tree, or turn them so the sun is behind them and "
                 "brighten their face with fill flash or a white reflector. Underexposing a little keeps the sky from "
                 "blowing out, and the golden hour avoids the problem entirely."]},
    {"id": "hobbies.photo.flash_natural",
     "any": ["flash", "natural light", "window light", "artificial light", "indoor lighting", "lighting indoors",
             "light indoors", "studio light*", "ring light*", "softbox*", "reflector*"],
     "also": [_PHOTO],
     "not": ["flash drive*", "flash card*", "flashcard*", "flashlight*", "flash flood*", "flash sale*", "hot flash*",
             "flashing", "video call*", "zoom", "webcam", "makeup", "plant*", "garden*", "sleep", "bedroom",
             "headlight*", "bulb*", "lamp*", "room decor"],
     "answers": ["Natural light is the easiest and most flattering: put your subject near a big window, facing it or at "
                 "an angle, and switch off the overhead lights. Use flash to freeze action or fill shadows outdoors, but "
                 "bounce it off a ceiling or wall or soften it with a diffuser, since direct flash looks flat and harsh. "
                 "A white foam board makes a cheap reflector."]},
    {"id": "hobbies.photo.raw",
     "any": ["raw", "raw files", "raw format", "raw or jpeg", "jpeg or raw", "raw vs jpeg", "raw versus jpeg",
             "raw and jpeg", "shoot in raw", "shooting raw", "shooting in raw"],
     "also": [_PHOTO + ["lightroom", "editing", "edit", "jpeg", "jpg"]],
     "not": ["raw food", "raw meat", "raw chicken", "raw egg*", "raw fish", "eat*", "skin", "throat", "cookie dough",
             "milk", "honey", "vegan", "diet", "dog", "dogs", "cat", "cats", "raw deal", "materials", "emotion*"],
     "answers": ["Shoot RAW if you like to edit: RAW files keep far more detail in bright and dark areas and let you fix "
                 "white balance and exposure afterward, while JPEGs are smaller, ready to share and fine for snapshots. "
                 "Many photographers shoot RAW plus JPEG, and Lightroom or free editors like Darktable and RawTherapee "
                 "open RAW files."]},
    {"id": "hobbies.photo.sell",
     "any": ["sell my photos", "selling my photos", "sell photos", "selling photos", "sell my pictures",
             "sell my photography", "make money with photography", "make money from photography",
             "make money with my photos", "make money from my photos", "money from my photos", "earn money with my photos",
             "stock photo*", "stock photography", "photography side hustle", "paid for my photos", "get paid for photos"],
     "not": ["copyright infringement", "someone stole", "stolen", "lawyer"],
     "answers": ["Yes, a few ways: stock sites like Adobe Stock, Shutterstock and Alamy pay per download, though usually "
                 "cents to a few dollars, so volume matters. Prints of your best work sell on Etsy, at craft fairs and "
                 "in local cafes, and the steadiest money comes from paid shoots such as portraits, events, products "
                 "and real estate. A simple online portfolio helps people find you."]},
]
