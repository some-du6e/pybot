"""Techniques for hobbies: "How do I mix colors?", "How do I take portraits?", "Any tips for
drawing faces?" (format in __init__.py). `hobby` lists the HOBBIES ids a technique belongs to;
`alone` rows name their hobby by themselves ("read sheet music", "cast on")."""

_PHOTO = ["photography"]

SKILLS = [
    {"id": "painting.mix_colors", "hobby": ["painting", "watercolor", "creative"], "alone": True,
     "names": ["mix colors", "mixing colors", "mix colours", "mixing colours", "color mixing", "colour mixing",
               "mix paint", "mixing paint", "mix paints", "mixing paints", "make brown", "make skin tones",
               "skin tones"],
     "text": "Start with the three primaries plus white: red and yellow make orange, yellow and blue make green, and blue "
             "and red make purple. Add a color's complement (red to green, blue to orange) to dull it, add dark to "
             "light a little at a time, and make a color chart to learn what your paints do."},
    {"id": "painting.blending", "hobby": ["painting"], "alone": True,
     "names": ["blend acrylics", "blending acrylics", "blend acrylic paint", "blending acrylic paint",
               "blend paint", "blending paint"],
     "text": "Work fast while the paint is wet: lay two colors side by side and brush back and forth where they meet "
             "with a clean, slightly damp brush. A slow-drying medium or a mist of water buys you time, and dry "
             "brushing over a dry layer gives soft transitions too."},
    {"id": "painting.skies", "hobby": ["painting", "watercolor"], "alone": True,
     "names": ["paint a sky", "paint skies", "painting skies", "paint clouds", "painting clouds", "paint a sunset",
               "painting a sunset", "paint sunsets"],
     "text": "Paint the sky first, darker at the top and lighter toward the horizon, blending while the paint is wet. "
             "For clouds, dab or swirl white with a dry, soft brush or a sponge, add a touch of gray or purple to "
             "the undersides, and keep the edges soft. Sunsets go from yellow near the horizon to orange, pink and "
             "blue above."},
    {"id": "drawing.faces", "hobby": ["drawing", "painting", "creative"], "alone": True,
     "names": ["draw faces", "drawing faces", "draw a face", "draw people", "drawing people", "draw portraits",
               "drawing portraits", "draw a portrait"],
     "text": "Start with an oval for the head, a line down the middle and a line halfway down for the eyes, which sit "
             "one eye-width apart. The bottom of the nose is about halfway from the eyes to the chin, the mouth a "
             "third of the way from nose to chin, and the ears line up from brow to nose. Practice from photos, then "
             "from life."},
    {"id": "drawing.hands", "hobby": ["drawing"], "alone": True,
     "names": ["draw hands", "drawing hands", "draw a hand"],
     "text": "Draw the palm as a simple box and each finger as three cylinders, and notice that the knuckles form a "
             "curve, not a straight line. Use your own hand as a model in different poses and do lots of quick "
             "two-minute sketches."},
    {"id": "drawing.perspective", "hobby": ["drawing", "painting"], "alone": False,
     "names": ["perspective", "one point perspective", "two point perspective", "vanishing point"],
     "text": "Start with one-point perspective: draw a horizon line and one vanishing point, and make every line "
             "going away from you meet at that point, like a road or a hallway. Two-point perspective uses two points "
             "on the horizon for the corners of buildings. Draw boxes in perspective until it feels natural."},
    {"id": "drawing.shading", "hobby": ["drawing"], "alone": False,
     "names": ["shading", "shade", "shadows", "light and shadow"],
     "text": "Decide where the light comes from, then build values from light to dark in layers: hatching, "
             "cross-hatching or smooth tones blended with a tissue or stump. A shaded sphere shows the key zones, "
             "highlight, midtone, core shadow, reflected light and cast shadow; use a soft 4B or 6B for the darks."},
    {"id": "photo.portraits", "hobby": _PHOTO,
     "names": ["portrait", "portraits", "photos of people", "pictures of people", "family photos", "photos of my family",
               "pictures of my family", "photograph people"],
     "text": "Use soft light, like a window or open shade, place your subject a few steps in front of the background, "
             "and focus on the nearest eye. Portrait mode on a phone, or a 50 mm lens at f/1.8 to f/2.8, blurs the "
             "background, and chatting with your subject gets natural expressions."},
    {"id": "photo.night", "hobby": _PHOTO,
     "names": ["at night", "night photography", "night photos", "night sky", "the stars", "the milky way",
               "low light", "in the dark", "fireworks", "city lights", "the moon"],
     "text": "Keep the camera still: use a tripod or rest it on something steady, and turn on Night mode on a phone. On "
             "a camera, try a wide aperture like f/2.8, a shutter speed of 1 to 15 seconds and ISO 800 to 3200, with a "
             "2-second timer so pressing the button doesn't shake the shot."},
    {"id": "photo.landscapes", "hobby": _PHOTO,
     "names": ["landscape", "landscapes", "landscape photography", "scenery", "mountains", "nature photos",
               "nature photography"],
     "text": "Shoot in the golden hour after sunrise or before sunset, use a small aperture like f/8 to f/11 so "
             "everything is sharp, and include something in the foreground, like rocks or flowers, for depth. Keep "
             "the horizon level and on a third line, and use a tripod when the light is low."},
    {"id": "photo.sunsets", "hobby": _PHOTO,
     "names": ["sunset", "sunsets", "sunrise", "sunrises", "golden hour"],
     "text": "Arrive 20 minutes early and stay 20 minutes after the sun sets, when the sky often glows most. Tap to "
             "expose for the bright sky so the colors don't wash out, put the horizon on a third line, and add a "
             "silhouette, like a tree or a person, for interest."},
    {"id": "photo.wildlife", "hobby": _PHOTO,
     "names": ["wildlife", "birds", "bird photography", "wild animals", "animals"],
     "text": "Use your longest zoom or a telephoto lens (200 to 600 mm), a fast shutter speed of 1/1000 s or more, and "
             "continuous autofocus. Learn your subject's habits, go out early in the morning, keep still and low, "
             "and focus on the eyes."},
    {"id": "photo.pets", "hobby": _PHOTO,
     "names": ["my dog", "my cat", "my pets", "my pet", "pet photos", "pet photography", "dogs", "cats", "my puppy"],
     "text": "Get down to your pet's eye level, use soft window light or shade, and a fast shutter speed (burst mode on "
             "a phone) to catch movement. Hold a treat or squeaky toy just above the lens for eye contact, and focus "
             "on the eyes."},
    {"id": "photo.kids", "hobby": _PHOTO,
     "names": ["my kids", "my children", "my baby", "my son", "my daughter", "kids", "children", "toddlers"],
     "text": "Get down to their eye level, use soft natural light by a window or outdoors in shade, and photograph "
             "them playing rather than posing. Burst mode or a fast shutter speed of about 1/500 s catches movement, "
             "and patience gets the real smiles."},
    {"id": "photo.food", "hobby": _PHOTO,
     "names": ["food", "food photography", "food photos", "my dishes", "my cooking"],
     "text": "Shoot near a window with soft side light, never with the flash, and turn off overhead lights. Shoot flat "
             "dishes from straight above and tall ones like burgers from the side, keep the background simple, and "
             "add a garnish, a napkin or a hand for life."},
    {"id": "photo.macro", "hobby": _PHOTO,
     "names": ["macro", "macro photography", "close ups", "close up", "flowers", "insects", "small things"],
     "text": "Get close with a macro lens, your phone's macro mode or a clip-on macro lens, and keep the camera very "
             "still. Use soft, even light, focus carefully on one key detail like an eye or stamen, and use a "
             "smaller aperture like f/8 or more to get more in focus."},
    {"id": "photo.street", "hobby": _PHOTO,
     "names": ["street photography", "street photos", "strangers", "candid photos", "candid shots"],
     "text": "Carry a small camera or your phone everywhere, look for interesting light, shadows and backgrounds, and "
             "wait for someone to walk into the scene. A wide lens around 28 to 35 mm, a fast shutter speed and "
             "being friendly if someone notices you make it easier."},
    {"id": "photo.action", "hobby": _PHOTO,
     "names": ["sports photography", "action shots", "moving subjects", "motion", "fast action", "sports photos"],
     "text": "Use a fast shutter speed of 1/1000 s or more to freeze action, continuous autofocus and burst mode, and "
             "follow your subject as you shoot. For motion blur, pan with the subject at around 1/30 to 1/60 s."},
    {"id": "music.read_music", "hobby": ["instrument", "singing", "songwriting"], "alone": True,
     "names": ["read music", "reading music", "read sheet music", "reading sheet music", "music notation",
               "read notes", "sight read", "sight reading"],
     "text": "Start with the treble clef: the lines are E, G, B, D, F ('Every Good Boy Does Fine') and the spaces spell "
             "F, A, C, E. Learn note values (whole, half, quarter and eighth notes), count the beats aloud, and "
             "practice a few minutes daily with free lessons on musictheory.net or an app like Note Rush."},
    {"id": "music.jam", "hobby": ["instrument", "singing", "songwriting", "music_making"], "alone": True,
     "names": ["people to play with", "play with others", "playing with others", "play with other people",
               "find a band", "join a band", "start a band", "other musicians", "jam with", "jam session",
               "jam sessions", "musicians to play with"],
     "text": "Look for open mic nights and jam sessions at local bars and music shops, community bands, orchestras and "
             "choirs, and music groups on Meetup. Music teachers and stores often know of ensembles looking for "
             "players, and sites like BandMix help you find musicians to play with."},
    {"id": "music.tune", "hobby": ["instrument", "songwriting"], "alone": True,
     "names": ["tune my guitar", "tune a guitar", "tuning a guitar", "tune my ukulele", "tune a ukulele",
               "tuning my guitar", "tune the guitar"],
     "text": "Use a clip-on tuner or a free app like GuitarTuna: pluck each string and turn its peg slowly until the "
             "needle centers. Standard guitar tuning from the thickest string is E, A, D, G, B, E, and a ukulele is "
             "G, C, E, A."},
    {"id": "knitting.cast_on", "hobby": ["knitting"], "alone": True,
     "names": ["cast on", "casting on"],
     "text": "The long-tail cast-on is the go-to for beginners: leave a tail about three times your project's width, "
             "make a slip knot on the needle, then loop the yarn over your thumb and index finger to scoop stitches "
             "on. If that feels fiddly, the knitted cast-on, made like knit stitches, is easier to learn first."},
    {"id": "knitting.mistakes", "hobby": ["knitting"], "alone": False,
     "names": ["dropped stitch", "dropped a stitch", "drop a stitch", "fix a mistake", "fix mistakes", "made a mistake",
               "fix my mistakes"],
     "text": "Catch a dropped stitch with a crochet hook: insert it into the loose loop from the front and pull each "
             "horizontal 'ladder' bar through, one row at a time, back up to the needle. For a mistake a few "
             "stitches back, tink, knit backwards, undoing one stitch at a time."},
    {"id": "knitting.patterns", "hobby": ["knitting", "crochet"], "alone": False,
     "names": ["read a pattern", "reading patterns", "read patterns", "read a knitting pattern", "abbreviations",
               "read a crochet pattern", "follow a pattern", "following a pattern"],
     "text": "Read the whole pattern first and check the gauge, yarn weight and needle or hook size. Look up the "
             "abbreviations: k is knit, p is purl, k2tog is knit two together, sc is single crochet, dc is double "
             "crochet and sts means stitches. Work one row at a time and mark your place with a sticky note."},
    {"id": "crochet.magic_ring", "hobby": ["crochet"], "alone": True,
     "names": ["magic ring", "magic circle"],
     "text": "Wrap the yarn around two fingers so it crosses in an X, insert the hook under both strands, pull up a "
             "loop and chain one, then work your stitches into the ring and pull the tail to close it tight. It "
             "gives amigurumi and hats a hole-free center."},
    {"id": "pottery.centering", "hobby": ["pottery"], "alone": True,
     "names": ["center clay", "centering clay", "center the clay", "centering the clay", "centering on the wheel"],
     "text": "Wedge the clay first, slap it onto the middle of the wheel and wet your hands. Run the wheel fast, brace "
             "your elbows against your legs, and press inward and down with both hands, coning the clay up and down "
             "two or three times until it spins without wobbling."},
]
