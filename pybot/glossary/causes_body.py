"""Cause texts for the body: "what causes X", "why do we get X", "why do we X" ("why do we yawn?").

Verb names ("yawn", "blush", "burp") let "why do we yawn" and "what makes us blush" find their row.
Leave out names a knowledge or sleep module already explains well (sneezing, sweat, fever, headaches,
cramps, cavities, bad breath, nosebleeds, dreams, nightmares, snoring, motion sickness).
"""

CAUSES = [
    {"term": "hiccups", "aka": ["hiccup", "hiccough", "hiccoughs", "the hiccups"], "no_plural": True,
     "cause": "Hiccups happen when your diaphragm, the dome-shaped muscle under your lungs, suddenly spasms and "
              "makes you gulp in air; your vocal cords snap shut a split second later, which makes the hic sound. "
              "Common triggers are eating or drinking too fast, fizzy drinks, a very full stomach, spicy food and "
              "sudden excitement."},
    {"term": "yawning", "aka": ["yawn", "yawns"], "no_plural": True,
     "cause": "Nobody knows for sure why we yawn, but a leading idea is that it cools the brain: the big stretch and "
              "deep breath pull in cooler air and boost blood flow to the head. We yawn most when we're tired, bored "
              "or just waking up, and it's contagious, so even seeing someone else yawn can set you off."},
    {"term": "goosebumps", "aka": ["goose bumps", "goosebump", "goose bump", "goose pimples", "goose flesh",
                                   "goosepimples"], "no_plural": True,
     "cause": "Goosebumps happen when tiny muscles at the base of each hair tighten, pulling the hairs upright and "
              "raising little bumps on your skin. It's a reflex left over from our furrier ancestors, whose fluffed-"
              "up fur trapped warm air and made them look bigger, so cold, fear and even moving music still trigger "
              "it."},
    {"term": "brain freeze", "aka": ["ice cream headache", "brain freezes", "ice cream headaches"], "no_plural": True,
     "cause": "Brain freeze happens when something very cold, like ice cream or a slushie, hits the roof of your "
              "mouth. The blood vessels there quickly narrow and then widen again, and nearby nerves send a pain "
              "signal your brain feels in your forehead; it passes in under a minute, faster if you press your "
              "tongue to the roof of your mouth."},
    {"term": "common cold", "aka": ["a cold", "colds", "head cold", "chest cold"],
     "cause": "Colds are caused by viruses, most often rhinoviruses, that spread through droplets from coughs and "
              "sneezes and on hands and surfaces that then touch your nose or eyes. They're more common in winter "
              "mainly because people crowd together indoors and the viruses survive better in cold, dry air; being "
              "chilly by itself doesn't give you a cold."},
    {"term": "asthma",
     "cause": "Asthma happens when the airways in the lungs are extra sensitive and overreact to triggers by "
              "swelling, tightening and filling with mucus, which makes it hard to breathe. It seems to come from a "
              "mix of genes and early exposures, and common triggers for an attack are pollen, dust mites, pet "
              "dander, smoke, cold air, colds and exercise."},
    {"term": "acne", "aka": ["pimples", "pimple", "zits", "zit", "breakouts"], "no_plural": True,
     "cause": "Acne happens when pores get clogged with skin oil, called sebum, and dead skin cells, and bacteria "
              "grow inside and cause swelling. It's most common in teenagers because puberty hormones make the oil "
              "glands work overtime; it often runs in families, and squeezing spots tends to make it worse."},
    {"term": "body odor", "aka": ["body odour", "b o"],
     "cause": "Sweat itself barely smells: body odor comes from bacteria on your skin breaking down the sweat from "
              "special glands in your armpits and groin. Those glands switch on at puberty, which is when it "
              "starts, and it gets stronger with heat, stress, foods like garlic and onions, and clothes that trap "
              "moisture."},
    {"term": "shivering", "aka": ["shiver", "shivers"], "no_plural": True,
     "cause": "Shivering is your body making heat: when your core temperature drops, your brain makes your muscles "
              "tighten and relax many times a second, and all that work warms you up. You also shiver at the start "
              "of a fever, because your brain has turned up its thermostat, so you feel cold even though you're "
              "warm."},
    {"term": "sunburn", "aka": ["sun burn"],
     "cause": "Sunburn is caused by ultraviolet (UV) rays from the sun damaging the DNA in your skin cells. Your body "
              "rushes extra blood to the area to repair it, which makes the skin red, hot and sore a few hours "
              "later; fair skin can burn in 15 minutes of midday sun, even on cloudy days, since most UV passes "
              "through clouds."},
    {"term": "freckles", "aka": ["freckle"], "no_plural": True,
     "cause": "Freckles are small spots where your skin has made extra melanin, the pigment that protects it from "
              "the sun. They're mostly genetic and most common in people with fair skin and red hair, and sunlight "
              "brings them out, which is why they darken in summer and fade in winter."},
    {"term": "wrinkles", "aka": ["wrinkle"], "no_plural": True,
     "cause": "Wrinkles form as skin ages and makes less collagen and elastin, the proteins that keep it firm and "
              "springy, so it gets thinner and creases where it folds. Sun exposure is the biggest outside cause, "
              "breaking those fibers down faster, and smoking, repeated facial expressions and genes play a part "
              "too."},
    {"term": "gray hair", "aka": ["grey hair", "gray hairs", "grey hairs", "white hair", "white hairs",
                                  "graying hair", "greying hair"], "no_plural": True,
     "cause": "Hair turns gray when the pigment cells in your hair roots slowly die off and stop adding melanin, "
              "the color, to each new strand. When it starts is mostly set by your genes, often in your 30s; stress "
              "and smoking may speed it up a little, but a fright can't turn hair white overnight."},
    {"term": "blister",
     "cause": "A blister is a bubble of fluid that forms when the top layer of skin is damaged and separates from the "
              "layer below. Most come from friction, like new shoes rubbing your heel or a rake handle rubbing your "
              "palm, and burns, sunburn, frostbite and some infections cause them too; the fluid cushions the skin "
              "while it heals."},
    {"term": "bruise",
     "cause": "A bruise forms when a bump or knock breaks tiny blood vessels under your skin without breaking the "
              "skin itself. The blood leaks into the tissue and shows through as a purple or blue mark, which turns "
              "green and yellow over a week or two as your body breaks the blood down and clears it away."},
    {"term": "dandruff",
     "cause": "Dandruff is mostly caused by a yeast called Malassezia that lives on everyone's scalp and feeds on its "
              "oils. In some people it irritates the skin and makes skin cells shed faster than usual, so they "
              "clump into white flakes; dry winter air and stress make it worse, and anti-dandruff shampoos work by "
              "taming the yeast."},
    {"term": "dizziness", "aka": ["dizzy spells", "dizzy spell", "lightheadedness"], "no_plural": True,
     "cause": "Dizziness most often comes from standing up too fast, not drinking enough, skipping meals or an inner "
              "ear problem that throws off your sense of balance. Low blood pressure, anxiety, motion, some "
              "medicines and viral infections can cause it too; see a doctor if it's sudden, severe or keeps "
              "coming back."},
    {"term": "pins and needles", "no_plural": True,
     "cause": "Pins and needles usually happen when you sit or lean on a limb in a way that presses on a nerve and "
              "squeezes the blood vessels feeding it, so the nerve starts misfiring. When you move and the pressure "
              "lifts, it sends a burst of tingly, prickly signals as it wakes back up; doctors call it "
              "paresthesia."},
    {"term": "blushing", "aka": ["blush", "blushes"], "no_plural": True,
     "cause": "Blushing happens when embarrassment or excitement triggers a burst of adrenaline, which widens the "
              "blood vessels in your face so more blood flows near the skin. It's an automatic reflex you can't "
              "switch off, and scientists think it evolved as an honest signal to others that you know you've "
              "slipped up."},
    {"term": "crying", "aka": ["cry"], "no_plural": True,
     "cause": "We cry when strong feelings like sadness, pain, frustration or even joy overwhelm us, and the brain's "
              "emotion centers signal the tear glands. Tears also tell others we need comfort, which is why babies "
              "cry when they're hungry, tired or uncomfortable, and many people feel calmer after a good cry."},
    {"term": "sleepwalking",
     "cause": "Sleepwalking happens when part of the brain wakes up from deep sleep while the rest stays asleep, so "
              "you can walk and even talk without knowing it. It's most common in children and runs in families, "
              "and too little sleep, stress, fever and an irregular schedule make it more likely; most kids grow "
              "out of it."},
    {"term": "heartburn", "aka": ["acid reflux"], "no_plural": True,
     "cause": "Heartburn happens when stomach acid splashes back up into your esophagus, the tube to your throat, "
              "because the ring of muscle between them relaxes when it shouldn't. Big or fatty meals, spicy food, "
              "coffee, alcohol, lying down soon after eating and pregnancy make it more likely; it has nothing to "
              "do with your heart."},
    {"term": "jet lag",
     "cause": "Jet lag happens when you cross several time zones quickly and your body clock, which runs on a "
              "roughly 24-hour rhythm, is still set to home time. You feel sleepy, hungry or wide awake at the wrong "
              "hours until it catches up, which takes about a day per time zone, and flying east is usually harder "
              "than flying west."},
    {"term": "food poisoning", "no_plural": True,
     "cause": "Food poisoning is caused by eating food or drinking water contaminated with germs like norovirus, "
              "salmonella, E. coli or campylobacter, or the toxins they make. It usually comes from undercooked meat, "
              "eggs or seafood, unwashed produce, food left out too long or unwashed hands, and symptoms start "
              "within hours to a couple of days."},
    {"term": "diabetes",
     "cause": "Type 1 diabetes happens when the immune system destroys the cells in the pancreas that make insulin, "
              "and nobody knows exactly what sets it off. Type 2, which is far more common, develops when the body "
              "stops responding well to insulin, mainly because of genes, extra weight, inactivity and age."},
    {"term": "wisdom teeth", "aka": ["wisdom tooth"], "no_plural": True,
     "cause": "We have wisdom teeth because our ancestors had bigger jaws and a tough diet of raw plants and meat "
              "that wore their teeth down, so a third set of molars came in handy. Our jaws have since gotten "
              "smaller, so wisdom teeth often lack room to come in properly, which is why so many people have them "
              "removed."},
    {"term": "appendix",
     "cause": "Scientists long thought the appendix was useless, but it seems to act as a safe house for good gut "
              "bacteria, helping refill your intestines after an illness like diarrhea flushes them out, and it "
              "holds immune tissue too. You can live fine without it, which is why it's removed when it gets "
              "infected."},
    {"term": "eyebrows", "aka": ["eyebrow"], "no_plural": True,
     "cause": "Eyebrows mainly keep sweat and rain out of your eyes: their arched shape and sideways-pointing hairs "
              "steer water toward the sides of your face. They're also a big part of how we show feelings like "
              "surprise, worry or anger, and they help people recognize faces."},
    {"term": "fingerprints", "aka": ["fingerprint"], "no_plural": True,
     "cause": "Fingerprints seem to sharpen your sense of touch: the ridges make your fingertips vibrate as they "
              "slide over a surface, helping nerves feel fine textures, and they may help with grip. They form in "
              "the womb by about 17 weeks, and no two people, not even identical twins, share the same ones."},
    {"term": "belly button", "aka": ["belly buttons", "bellybutton", "navel", "navels", "tummy button"],
     "no_plural": True,
     "cause": "Your belly button is the scar left where your umbilical cord was attached before you were born; the "
              "cord carried food and oxygen from your mother. After birth the stump dries up and falls off within "
              "a couple of weeks, and how the skin heals decides whether you have an innie or an outie."},
    {"term": "burping", "aka": ["burp", "burps", "belching", "belch"], "no_plural": True,
     "cause": "Burping is your stomach letting out extra air you swallowed, which builds up when you eat or drink "
              "fast, gulp fizzy drinks full of carbon dioxide, chew gum or talk while eating. The pressure opens "
              "the valve at the top of your stomach and the gas escapes up through your mouth."},
    {"term": "side stitch", "aka": ["side stitches", "stitch in my side", "stitch in your side", "side cramp",
                                    "side cramps", "side ache"], "no_plural": True,
     "cause": "A side stitch, the sharp pain under your ribs when you run, most likely comes from irritation of the "
              "lining of your belly or a cramping diaphragm as your organs jostle with each stride. It's more "
              "common if you eat or drink a lot before exercising; slowing down and breathing deeply usually makes "
              "it fade."},
    {"term": "allergy", "aka": ["allergies"], "no_plural": True,
     "cause": "Allergies happen when your immune system mistakes something harmless, like pollen, dust mites, pet "
              "dander, mold or a food such as peanuts, for a threat. It makes antibodies against it, and the next "
              "time you meet it your body releases histamine, which causes the sneezing, itching, runny nose or "
              "hives; the tendency often runs in families."},
    {"term": "flu", "aka": ["the flu", "influenza"], "no_plural": True,
     "cause": "The flu is caused by influenza viruses, which spread through droplets when infected people cough, "
              "sneeze or talk, and on hands and surfaces. The viruses change a little every year, which is why "
              "there's a new flu shot each fall, and flu season peaks in winter when people spend more time "
              "crowded indoors."},
    {"term": "sore throat", "aka": ["scratchy throat"],
     "cause": "Most sore throats are caused by viruses, the same ones behind colds and flu, which inflame the back of "
              "the throat. Strep bacteria cause some, especially in children, and dry air, allergies, smoke and "
              "yelling can irritate it too; see a doctor if it's severe, lasts more than a week or comes with a "
              "high fever."},
    {"term": "baby teeth", "aka": ["baby tooth", "milk teeth", "milk tooth", "primary teeth"], "no_plural": True,
     "cause": "We have baby teeth because a young child's small jaw has no room for a full set of big adult teeth. "
              "The 20 baby teeth let kids chew and learn to talk while the 32 permanent teeth form underneath, and "
              "from about age 6 the adult teeth push them out as the jaw grows."},
    {"term": "dark circles", "aka": ["dark circles under my eyes", "dark circles under the eyes",
                                     "dark circles under eyes", "under eye circles", "dark under eye circles"],
     "no_plural": True,
     "cause": "Dark circles mostly come from genes and the thin skin under your eyes, which lets bluish veins show "
              "through, and they get more noticeable as skin thins with age. Lack of sleep, allergies, rubbing your "
              "eyes, dehydration and too much sun make them look darker."},
    {"term": "scar", "aka": ["scarring"],
     "cause": "A scar forms when a wound goes deeper than the top layer of skin and your body patches it with tough "
              "collagen fibers laid down fast instead of normal skin. The new tissue lines up differently and has no "
              "hair or sweat glands, so it looks shinier, flatter or raised, though most scars fade a lot within a "
              "year or two."},
    {"term": "wart",
     "cause": "Warts are caused by human papillomavirus (HPV) getting into the top layer of skin through tiny cuts or "
              "scrapes and making skin cells grow fast into a rough bump. They spread by touch and in damp places "
              "like pool decks and showers, and most go away on their own within a year or two."},
]
