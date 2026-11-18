"""Individual sports: golf, swimming, track and field, marathons, cycling, gymnastics and skating.
Format in pybot/modules/sports.py."""

SPORTS = [
    {"id": "golf",
     "names": ["golf", "golfer", "golfers", "golfing", "pga", "lpga", "pga tour", "ryder cup", "golf course",
               "the masters"],
     "not": ["mini golf", "miniature golf", "putt putt", "disc golf", "frisbee golf", "volkswagen golf", "vw golf",
             "golf gti", "golf cart rental", "golf cart", "golf carts", "golf umbrella"],
     "overview": "In golf, players hit a small ball into a series of holes, usually 18, in as few strokes as possible. "
                 "Each hole has a par, the number of strokes a good player should need, and the lowest total wins. The "
                 "four men's majors are the Masters, the PGA Championship, the US Open and The Open.",
     "safety": "Golf is very safe: the main risks are back and elbow strain from swinging, sunburn and heat, and being hit "
                 "by a ball, which is why golfers shout 'fore'. Warm up, wear sunscreen and stay alert to other groups.",
     "olympic": "Yes, golf returned to the Olympics in Rio 2016 after a 112-year gap, with men's and women's 72-hole stroke "
                 "play events. Scottie Scheffler and Lydia Ko won gold at Paris 2024.",
     "controversy": "Golf's biggest recent controversy is the Saudi-backed LIV Golf league, which lured stars like Phil Mickelson "
                 "and Jon Rahm with huge contracts from 2022 and split the men's game.",
     "places": "Famous golf destinations include St Andrews, the home of golf in Scotland, Pebble Beach in California, "
                 "Pinehurst in North Carolina, Bandon Dunes in Oregon and the links of Ireland. Augusta National, home of the "
                 "Masters, is private.",
     "players": "Golf is usually played alone or in groups of up to four, called a foursome. Pros compete as "
                "individuals, while team events like the Ryder Cup pit Europe against the United States.",
     "format": "A full round of golf is 18 holes, usually par 70 to 72, and takes about four to four and a half hours; "
               "nine holes take about two. Pro tournaments are 72 holes over four days, with a cut after the first "
               "two rounds.",
     "scoring": "You count every stroke, and each hole has a par of 3, 4 or 5. One under par is a birdie, two under an "
                "eagle, one over a bogey and two over a double bogey, the lowest total wins, and a handicap lets players "
                "of different levels compete fairly.",
     "rules": "Play the ball as it lies and count every stroke, plus penalties: a lost ball or one hit out of bounds "
              "costs a stroke and a replay from the original spot, and taking relief from a water hazard (penalty area) "
              "costs one. The player farthest from the hole plays first, and you may carry 14 clubs at most.",
     "origin": "Golf as we know it began in Scotland in the 1400s; King James II even banned it in 1457 because it "
               "distracted from archery practice. St Andrews, the home of golf, set the 18-hole standard in 1764, and "
               "The Open, first played in 1860, is the oldest major.",
     "popular": "Yes, golf is played by over 60 million people worldwide, and it's especially popular in the United "
                "States, the UK and Ireland, Japan, South Korea, Canada and Australia. The Masters and the Ryder Cup "
                "draw huge TV audiences.",
     "goat": "Jack Nicklaus holds the record with 18 major championships, and Tiger Woods, with 15 majors and a "
             "record-tying 82 PGA Tour wins, is his great rival for greatest ever. Annika Sorenstam and Mickey Wright "
             "are often named the greatest women.",
     "records": "Jack Nicklaus won the most men's majors (18), Tiger Woods and Sam Snead share the PGA Tour record of 82 "
                "wins, and Kathy Whitworth won the most LPGA events (88). The lowest round in PGA Tour history is Jim "
                "Furyk's 58, in 2016.",
     "events": "The four men's majors are the Masters at Augusta in April, the PGA Championship in May, the US Open in "
               "June and The Open in July. The Ryder Cup, Europe against the US every two years, is the biggest team "
               "event.",
     "equipment": "A beginner needs only half a set: a driver or 3-wood, a hybrid, a 7- and 9-iron, a pitching wedge, a "
                  "sand wedge and a putter, plus balls, a glove and golf shoes or sneakers with good grip. A used set "
                  "saves money until you know you'll stick with it.",
     "made_of": "Modern golf balls have a rubber core inside one or more layers and a urethane or ionomer cover with about "
                "300 to 400 dimples. Club heads are steel or titanium, and shafts are steel or graphite.",
     "dimensions": "The hole is 4.25 inches (108 mm) across, and the ball must be at least 1.68 inches wide. Par-3 holes "
                   "run about 100 to 250 yards and par-5s over 450, and a full 18-hole course is usually 6,000 to 7,500 "
                   "yards.",
     "beginner": "Take a lesson or two to learn the grip, stance and posture, then practice at a driving range and on the "
                 "putting green before playing a short par-3 or nine-hole course. A used half set of clubs is plenty to "
                 "begin with.",
     "improve": "Most strokes are lost near the green, so spend half your practice on putting and chipping. On the "
                "range, hit to a specific target with one or two clubs at a time, film your swing, and take a lesson to "
                "fix one thing at a time.",
     "benefits": "Walking 18 holes covers about 5 to 7 km (4 to 6 miles) and can burn over 1,000 calories, and golf "
                 "improves balance, flexibility and focus while getting you outdoors. It's one of the few sports people "
                 "play well into their 80s.",
     "injuries": "Golf injuries are mostly from overuse: lower back pain, golfer's elbow (pain on the inner elbow), and "
                 "wrist and shoulder strains. A full warm-up, sound swing technique, core and hip mobility work and not "
                 "overdoing range sessions help prevent them.",
     "cost": "Golf can be pricey but doesn't have to be: municipal courses often charge $20 to $50 a round, a bucket of "
             "range balls costs about $10, and a used half set of clubs can be found for $100 to $200. Private clubs and "
             "resort courses are where costs climb.",
     "learn_time": "Most beginners can hit the ball reasonably after a few lessons and play a full round within a few "
                   "months, but breaking 100 usually takes a year or two of regular play, and breaking 90 longer.",
     "skills": [
         ([r"good score", r"average score", r"typical score", r"break (100|90|80)", r"what (should|do) (i|beginners) (shoot|score)"],
          "A beginner usually shoots 100 to 120 for 18 holes, and breaking 100 is the first big goal; the average "
          "recreational golfer scores around 90 to 100. Count every stroke honestly, and play from the forward tees "
          "while you learn."),
         ([r"swing\w*", r"driv(e|es|er|ing)", r"tee shots?", r"hit (it|the ball|a golf ball|the golf ball|my ball|my drives?|my tee shots?) (farther|further|straighter|longer)",
           r"distance"],
          "For a solid swing, set up with your knees flexed and back straight, turn your shoulders away while keeping "
          "your head steady, then start the downswing with your hips and swing through to a full, balanced finish. "
          "Smooth tempo matters more than power."),
         ([r"putt\w*"],
          "Good putting is distance control: keep your head and lower body still, rock your shoulders like a pendulum "
          "with quiet wrists, and make the backstroke and follow-through the same length. Read the slope from behind "
          "the ball, and practice lag putts from 20 to 30 feet."),
         ([r"chip\w*", r"short game", r"pitch shots?", r"bunkers?", r"sand traps?", r"sand shots?"],
          "For a chip, stand narrow with the ball back in your stance and your weight on your front foot, then make a "
          "small putting-style stroke with firm wrists so the ball pops up and rolls out. In bunkers, open the clubface "
          "and hit the sand about 2 inches behind the ball."),
         ([r"slic(e|es|ing)", r"hooks?", r"hooking"],
          "A slice usually comes from an open clubface at impact and an out-to-in swing path. Check your grip isn't too "
          "weak (you should see two or three knuckles on your lead hand), aim your feet and shoulders parallel to the "
          "target, and swing from inside the ball's line."),
         ([r"handicaps?"],
          "A golf handicap measures your ability as roughly how many strokes over par you usually shoot, so players of "
          "different levels can compete fairly. Under the World Handicap System it's based on the best 8 of your last "
          "20 rounds, adjusted for each course's difficulty, with a maximum of 54."),
         ([r"dimples?"],
          "Dimples help a golf ball fly roughly twice as far: they create a thin layer of turbulent air that clings to "
          "the ball, which shrinks the wake behind it and cuts drag, while backspin adds lift. A smooth ball would drop "
          "much sooner."),
         ([r"etiquette", r"dress code", r"what (should|do) (i|you) wear"],
          "Golf etiquette comes down to pace and care: be ready when it's your turn, stay quiet and still while others "
          "swing, repair divots and ball marks, rake bunkers, and let faster groups play through. Most courses expect a "
          "collared shirt, slacks or golf shorts, and soft-spiked shoes."),
     ]},

    {"id": "swimming",
     "names": ["swimming", "swimmer", "swimmers", "swim team", "swim meet", "competitive swimming", "swim", "swims"],
     "not": ["swimsuit", "swimsuits", "swimwear", "swim trunks", "swimming pool cleaning", "pool cleaning", "dog swim",
             "swim diaper", "swim diapers", "swimming in debt", "swimming in work", "swimming in paperwork",
             "swimming in emails", "swimming in bills", "sink or swim"],
     "overview": "Competitive swimming has four strokes, freestyle, backstroke, breaststroke and butterfly, raced over "
                 "50 to 1,500 m in a pool, plus individual medleys that use all four and open-water races. It's one of "
                 "the biggest Olympic sports.",
     "frequency_train": "Swimming three or four times a week for 30 to 60 minutes builds fitness and technique steadily, mixing "
                 "drills, steady swims and a few faster intervals. Competitive age-group swimmers train five to nine "
                 "sessions a week, and rest days help your shoulders recover.",
     "controversy": "Swimming's controversies include East Germany's state doping program in the 1970s and 80s, the high-tech "
                 "polyurethane supersuits banned in 2010 after a flood of world records, and debates over Chinese swimmers' "
                 "positive tests before Tokyo 2020.",
     "origin": "People have swum for thousands of years, and swimmers appear in Egyptian and Stone Age art, but "
               "competitive swimming took off in England in the 1830s. It has been part of every modern Olympics since "
               "1896, and women's events began in 1912.",
     "popular": "Yes, swimming is one of the most popular activities in the world, both for fitness and competition, "
                "and it's among the most-watched Olympic sports. The US, Australia, China and Great Britain are the big "
                "swimming nations.",
     "goat": "Michael Phelps is the greatest swimmer ever: he won 28 Olympic medals, 23 of them gold, including a record "
             "eight golds at Beijing 2008. Katie Ledecky, with nine Olympic golds and long-standing distance freestyle "
             "records, is the greatest female swimmer.",
     "records": "Michael Phelps holds the records for most Olympic golds (23) and medals (28) in any sport, and Katie "
                "Ledecky has the most golds by a female swimmer, nine. The men's 50 m freestyle world record is Cesar "
                "Cielo's 20.91 seconds from 2009.",
     "events": "The biggest events are the Olympic Games, the World Aquatics Championships and national trials. "
               "Olympic races run from the 50 m freestyle sprint to the 1,500 m freestyle, plus relays and a 10 km "
               "open-water marathon.",
     "equipment": "Competitive swimmers need a snug swimsuit (jammers or a racing suit), goggles that seal well and a "
                  "silicone cap, and for training a kickboard, pull buoy, fins and paddles. Bring a water bottle too, "
                  "since you sweat in the pool.",
     "dimensions": "An Olympic pool is 50 m long and 25 m wide, at least 2 m deep, with 10 lanes (8 used in finals). "
                   "Many community pools are 25 m or 25 yards, called short-course pools.",
     "beginner": "Start with lessons, where an instructor teaches floating, breathing and kicking before full strokes. "
                 "Get comfortable putting your face in the water and blowing bubbles, then learn freestyle with a "
                 "kickboard; two or three short sessions a week build confidence fast.",
     "improve": "Work on technique before distance: a long, streamlined body, breathing out steadily underwater and "
                "rolling to the side to breathe, and a high-elbow pull. Use drills like catch-up and single-arm, swim "
                "intervals with short rests, and join a masters group or get a coach's eye.",
     "injuries": "Swimmer's shoulder, pain from overusing the rotator cuff, is the most common swimming injury, followed "
                 "by breaststroker's knee and lower back strain from butterfly and breaststroke. Good technique, "
                 "breathing to both sides, shoulder strengthening and building distance gradually prevent most of it.",
     "age": "Babies can join parent-and-child water classes from about 6 months, and most kids are ready for formal "
            "swimming lessons around age 4. Pediatricians support lessons from age 1 for many children, to lower the "
            "risk of drowning.",
     "learn_time": "Most adults can learn to swim a basic freestyle or breaststroke length after about 10 to 20 lessons, "
                   "and kids often take a few months of weekly lessons. Comfort in the water comes first and takes the "
                   "longest for nervous swimmers.",
     "skills": [
         ([r"breath\w*"],
          "In freestyle, breathe out steadily through your nose and mouth while your face is in the water, then roll your "
          "head to the side with your body, one goggle still in the water, and take a quick breath. Breathing every "
          "three strokes, alternating sides, keeps your stroke balanced."),
         ([r"freestyle", r"front crawl", r"swim faster", r"faster", r"speed"],
          "Freestyle speed comes from a long, flat body: keep your head down looking at the bottom, reach forward and "
          "pull with a high elbow, rotating your hips and shoulders together, and kick from the hips with straight, "
          "relaxed legs. Drills like catch-up and 6-kick switch help a lot."),
         ([r"flip turns?", r"turns?"],
          "For a flip turn, take your last stroke about one body length from the wall, tuck your chin and somersault "
          "forward with your knees to your chest, plant your feet on the wall facing up, then push off on your back and "
          "rotate onto your front as you glide."),
         ([r"tread(ing)? water"],
          "To tread water, stay upright with your head back, scull your hands in a flat figure-eight just under the "
          "surface, and use an eggbeater or slow scissor kick. Stay relaxed and breathe slowly; panicking uses energy "
          "much faster."),
         ([r"butterfly", r"fly stroke"],
          "In butterfly, move your body in a smooth wave from the chest down, with two dolphin kicks per arm pull: one as "
          "your hands enter and one as they push past your hips. Breathe forward, low to the water, as your arms come "
          "through, and practice with fins first."),
         ([r"kick\w*"],
          "A good flutter kick comes from your hips, not your knees: keep your legs long and loose, toes pointed, and "
          "make small, fast kicks that just break the surface. Kickboard sets and kicking with fins build it quickly."),
     ]},

    {"id": "track",
     "names": ["track and field", "track & field", "athletics", "sprint", "sprints", "sprinting", "sprinter", "sprinters",
               "100 meter", "100 meters", "100m", "100 metres", "hurdles", "long jump", "high jump", "triple jump",
               "pole vault", "shot put", "javelin", "discus", "hammer throw", "decathlon", "heptathlon",
               "fastest man", "fastest woman", "fastest runner", "fastest human", "fastest person"],
     "weak": [],
     "not": ["college athletics", "athletics department", "school athletics"],
     "overview": "Track and field, called athletics in most of the world, includes running events on a 400 m track, from "
                 "100 m sprints to the 10,000 m, plus hurdles and relays, and field events: the long, triple and high "
                 "jumps, pole vault, shot put, discus, javelin and hammer. It's the centerpiece of the Summer Olympics.",
     "controversy": "Track's biggest scandals include Ben Johnson's steroid-tainted 100 m win at the 1988 Olympics, Marion Jones "
                 "losing her five 2000 Olympic medals for doping, and Russia's state-sponsored doping program exposed in 2015.",
     "records": "Usain Bolt holds the men's 100 m and 200 m world records, 9.58 and 19.19 seconds, both set in 2009, and "
                "Florence Griffith-Joyner's women's records of 10.49 and 21.34 have stood since 1988. Mondo Duplantis "
                "has raised the pole vault world record more than ten times.",
     "goat": "Usain Bolt is widely seen as the greatest sprinter ever, with world records in the 100 m (9.58 s) and "
             "200 m (19.19 s) and eight Olympic golds. Carl Lewis, with nine Olympic golds in sprinting and long jump, "
             "and Jesse Owens, who won four golds at Berlin in 1936, are the other legends.",
     "origin": "Running and throwing contests are among the oldest sports: the first ancient Olympics in 776 BC had a "
               "single sprint of about 192 m. Modern track and field grew in English schools and universities in the "
               "1800s and has been at every modern Olympics since 1896.",
     "events": "The biggest events are the Olympic Games and the World Athletics Championships, plus the Diamond League "
               "meetings each summer. In the US, the NCAA championships and the Olympic Trials are the highlights.",
     "popular": "Track and field is one of the most-watched parts of the Olympics, with huge followings in Jamaica, Kenya, "
                "Ethiopia, the US, the UK and much of Europe. Sprint finals like the Olympic 100 m are among the most "
                "watched minutes in sport.",
     "dimensions": "A standard outdoor track is 400 m around the inside lane, with eight or nine lanes about 1.22 m wide, "
                   "so four laps make 1,600 m, just short of a mile. Indoor tracks are usually 200 m.",
     "beginner": "Join a school team or a local running club, which will try you in sprints, distance and field events "
                 "to find what suits you. Start with two or three sessions a week of technique drills, strides and "
                 "easy running, and build speed gradually to avoid hamstring pulls.",
     "skills": [
         ([r"run faster", r"sprint faster", r"faster", r"speed", r"get quicker", r"acceleration"],
          "To run faster, add one or two speed sessions a week: short sprints of 20 to 60 m at full effort with full "
          "rest, hill sprints, and drills like A-skips and high knees for form. Strength work for glutes, hamstrings and "
          "calves and plenty of rest between hard days are just as important."),
         ([r"starts?", r"blocks", r"starting blocks"],
          "For a fast start, set your blocks so your front knee is about level with your back toes, lean your shoulders "
          "just over your hands on set, and drive out low and powerfully on the gun, pumping your arms and staying low "
          "for the first 10 to 20 m before rising gradually."),
     ]},

    {"id": "marathon",
     "names": ["marathon", "marathons", "ultramarathon", "ultra marathon", "boston marathon", "new york marathon",
               "london marathon", "running race", "road race"],
     "not": ["movie marathon", "binge", "marathon session", "tv marathon", "netflix", "dance marathon",
             # "I'm training for a marathon. How many hours of sleep do I need?" asks about sleep, not race times
             "sleep", "sleeping", "slept", "nap", "naps", "napping"],
     "overview": "A marathon is a 42.195 km (26.2 mile) road race, and the half marathon is 21.1 km (13.1 miles). Big-city "
                 "marathons like Boston, London, Berlin, Chicago, New York and Tokyo draw tens of thousands of runners, "
                 "most aiming simply to finish.",
     "qualify": "The Boston Marathon is the one big race that needs a qualifying time from a certified marathon, by age and "
                 "gender: for 2026 it's 2:55 for men and 3:25 for women aged 18 to 34, with more time for older groups. "
                 "Since more runners qualify than there are places, you usually need to beat your standard by a few minutes.",
     "dimensions": "A marathon is 42.195 km (26.2 miles), a half marathon 21.1 km (13.1 miles), a 10K 6.2 miles and a 5K "
                   "3.1 miles. The odd marathon distance was fixed at the 1908 London Olympics, from Windsor Castle to "
                   "the royal box, and made official in 1921.",
     "format": "Most runners finish a marathon in about 4 to 5 hours, while elite men run just over 2 hours and the world "
               "record is 2:00:35. A half marathon takes most people 2 to 2.5 hours, and a 5K about 25 to 40 minutes.",
     "training": "Most first-marathon plans take 16 to 20 weeks, with three to five runs a week and one long run that "
                 "grows to about 18 to 20 miles three weeks before race day, then a taper. Run most miles at an easy, "
                 "chatty pace, and practice your race-day fuel and shoes on long runs.",
     "beginner": "Start with a shorter race: a couch-to-5K plan gets most beginners running 5 km in about 9 weeks with "
                 "three runs a week. Build your weekly distance by about 10% at a time, get fitted for running shoes, "
                 "and save the marathon for after a half.",
     "records": "Kelvin Kiptum holds the men's marathon world record of 2:00:35, set in Chicago in 2023, and Eliud "
                "Kipchoge, a two-time Olympic champion, ran the first sub-two-hour marathon, 1:59:40, in a special 2019 "
                "event that didn't count as a record.",
     "origin": "The marathon honors the legend of Pheidippides, a Greek messenger said to have run from the battlefield "
               "at Marathon to Athens in 490 BC to announce victory. It was created for the first modern Olympics in "
               "1896, and the Boston Marathon followed in 1897.",
     "events": "The World Marathon Majors are Tokyo, Boston, London, Sydney, Berlin, Chicago and New York. Boston, first "
               "run in 1897, is the oldest annual marathon and requires a qualifying time.",
     "nutrition": "Eat a familiar, carb-heavy dinner the night before and a light breakfast like a bagel or oatmeal with a "
                  "banana 2 to 3 hours before the start. During the race take a gel or sports drink about every 30 to 45 "
                  "minutes after the first hour, and never try new food on race day.",
     "injuries": "Common running injuries are runner's knee, shin splints, Achilles tendinitis, plantar fasciitis, IT "
                 "band syndrome and stress fractures, mostly from building mileage too fast. Increase distance "
                 "gradually, rotate good shoes, and add strength work for hips and calves.",
     "benefits": "Training for a race builds heart and lung fitness, burns roughly 100 calories per mile, strengthens "
                 "bones and lifts your mood, and a goal race keeps you consistent. Many runners say crossing a finish "
                 "line is a huge confidence boost.",
     "skills": [
         ([r"pac(e|es|ing)", r"how fast (should|do) i (run|go)"],
          "Run most training at an easy pace where you can still hold a conversation, and on race day start a little "
          "slower than goal pace for the first few miles. Even splits, or a slightly faster second half, are the "
          "classic way to run your best time."),
         ([r"breath\w*", r"side stitch\w*", r"stitch"],
          "Breathe deeply into your belly through both nose and mouth, in a steady rhythm like in for three steps and out "
          "for two. Slowing down until you can talk easily fixes most breathing trouble, and exhaling hard as your "
          "opposite foot lands can ease a side stitch."),
     ]},

    # Shorter races have their own training, times and fuel; a 5K plan is not a marathon plan.
    {"id": "5k",
     "names": ["5k", "5 k", "5km", "5 km", "five k", "parkrun", "parkruns", "fun run", "fun runs", "charity run",
               "color run", "colour run", "turkey trot", "couch to 5k"],
     "not": ["movie", "binge"],
     "overview": "A 5K is a 5-kilometer (3.1-mile) race, the most popular first race: most runners finish in 25 to 40 "
                 "minutes and walkers in about 45 to 60. Parkrun puts on free, timed 5Ks every Saturday morning in "
                 "parks in over 20 countries.",
     "training": "Give yourself 6 to 9 weeks of three runs a week: start with run-walk intervals, like 1 minute running "
                 "and 90 seconds walking, and lengthen the running parts each week until you can jog 30 minutes "
                 "nonstop. Keep most runs at a chatty pace, and take it easy for the last two or three days before "
                 "the race.",
     "beginner": "A couch-to-5K plan gets most beginners running 5 km in about 9 weeks with three runs a week, starting "
                 "with 60 seconds of running and 90 seconds of walking. Keep the pace easy enough to talk, rest a day "
                 "between runs, and get fitted for proper running shoes.",
     "format": "Most people finish a 5K in 25 to 40 minutes, and around 30 minutes is a common first-race time; "
               "getting ready from scratch takes about 6 to 9 weeks of three runs a week. Strong club runners go "
               "under 20 minutes, and elite men run under 13.",
     "dimensions": "A 5K is 5 kilometers, or about 3.1 miles: twelve and a half laps of a standard 400 m track.",
     "nutrition": "A 5K needs no special fuel: eat a light, familiar breakfast like toast with peanut butter or a banana "
                  "one to two hours before, drink a glass of water, and don't try anything new on race day. Afterwards "
                  "have water and a normal meal with carbs and protein.",
     "injuries": "Most beginner injuries, like shin splints, runner's knee and sore calves, come from adding running "
                 "too fast. Stick to three runs a week with rest days between, follow your plan's gradual build, and "
                 "replace worn-out shoes.",
     "benefits": "Training for a 5K builds heart and lung fitness, burns about 300 calories per race, lifts your mood "
                 "and gives you a clear goal that keeps you consistent, and crossing your first finish line is a big "
                 "confidence boost.",
     "skills": [
         ([r"pac(e|es|ing)", r"how fast (should|do) i (run|go)"],
          "Start slower than feels natural, since race-day adrenaline pulls you out too fast, and settle into a pace "
          "you could hold a few words of conversation at. Pick it up in the last kilometer if you feel good."),
         ([r"breath\w*", r"side stitch\w*", r"stitch"],
          "Breathe deeply into your belly through both nose and mouth in a steady rhythm, and slow down if you can't "
          "say a short sentence. For a side stitch, exhale hard and press into the sore spot until it passes."),
     ]},

    {"id": "10k",
     "names": ["10k", "10 k", "10km", "10 km", "ten k"],
     "overview": "A 10K is a 10-kilometer (6.2-mile) race, the classic next step after a 5K: most recreational runners "
                 "finish in 50 to 75 minutes, and big ones like the Peachtree Road Race and the Bolder Boulder draw "
                 "tens of thousands.",
     "training": "If you can already run 5 km, give yourself 8 to 10 weeks of three or four runs a week: mostly easy "
                 "runs, one weekly long run that grows by about a kilometer at a time to 9 or 10 km, and later one "
                 "session of intervals or a tempo run. Take an easier week every third or fourth week and ease off "
                 "in the last five days.",
     "beginner": "Build up to running 5 km comfortably first, then follow an 8 to 10-week 10K plan with three runs a "
                 "week: two easy runs and a long run that grows each week. Walk breaks are fine, and keep the weekly "
                 "increase to about 10%.",
     "format": "Most recreational runners finish a 10K in 50 to 75 minutes, with an hour a common goal, and elite men "
               "run under 27 minutes. If you can already run 5 km, preparing takes about 8 to 10 weeks.",
     "dimensions": "A 10K is 10 kilometers, or about 6.2 miles: 25 laps of a standard 400 m track.",
     "nutrition": "For a 10K, a light carb breakfast two to three hours before, like oatmeal or a bagel with a banana, is "
                  "plenty, and you won't need gels unless you'll be out more than an hour. Sip water at the aid "
                  "stations, and don't try anything new on race day.",
     "injuries": "Shin splints, runner's knee, IT band pain and Achilles soreness are the usual 10K training injuries, "
                 "mostly from adding distance too fast. Build by about 10% a week, keep most runs easy and add two "
                 "short strength sessions for hips and calves.",
     "skills": [
         ([r"pac(e|es|ing)", r"how fast (should|do) i (run|go)"],
          "Run the first 2 or 3 km a little slower than goal pace, settle in through the middle, and only push in the "
          "last 2 km. Even splits beat a fast start that leaves you walking."),
     ]},

    {"id": "half_marathon",
     "names": ["half marathon", "half marathons", "21k", "21 km", "13 1 miles"],
     "not": ["movie", "binge"],
     "overview": "A half marathon is 21.1 km (13.1 miles), a popular goal between a 10K and a full marathon: most runners "
                 "finish in about 2 to 2.5 hours, and big ones like the Great North Run draw over 50,000.",
     "training": "If you can run 3 to 5 km now, give yourself 10 to 14 weeks: three or four runs a week, mostly at an "
                 "easy, chatty pace, with one long run that grows by about a mile a week to 10 or 11 miles (16 to 18 "
                 "km) two weeks before race day, then a taper. Practice drinking and taking gels on your long runs.",
     "beginner": "Get comfortable running 5 km first, then follow a 12-week beginner half marathon plan with three runs "
                 "a week: two short easy runs and a long run that grows each week to about 10 miles. Run-walk is "
                 "perfectly fine, and keep the weekly increase to about 10%.",
     "format": "Most runners finish a half marathon in about 2 to 2.5 hours, with under 2 hours a popular goal, and elite "
               "men run under an hour. Training for one takes about 10 to 14 weeks if you can already run 5 km.",
     "dimensions": "A half marathon is 21.1 km (13.1 miles), exactly half of the 42.195 km (26.2-mile) marathon.",
     "nutrition": "Eat a familiar, carb-rich dinner the night before and a light breakfast like oatmeal or a bagel with "
                  "a banana two to three hours before the start. During the race, sip water or sports drink at aid "
                  "stations and take a gel every 40 to 45 minutes after the first hour, all practiced on long runs.",
     "injuries": "Common half marathon training injuries are runner's knee, shin splints, IT band pain, Achilles "
                 "tendinopathy and plantar fasciitis, mostly from building mileage too fast. Increase by about 10% a "
                 "week, take an easy week every month and strengthen your hips and calves.",
     "benefits": "Half marathon training builds real endurance and heart health, burns roughly 100 calories per mile, "
                 "and its 10 to 14-week build is long enough to change your fitness but short enough to fit around "
                 "work and family.",
     "skills": [
         ([r"pac(e|es|ing)", r"how fast (should|do) i (run|go)"],
          "Do most training at an easy pace you could chat at, and on race day start 10 to 15 seconds per mile slower "
          "than goal pace for the first 2 or 3 miles. Even splits, or a slightly faster second half, give your best "
          "time."),
         ([r"breath\w*", r"side stitch\w*", r"stitch"],
          "Breathe deeply into your belly in a relaxed rhythm, like in for three steps and out for two. If you're "
          "gasping, you're going too fast: ease off until you can talk in short sentences."),
     ]},

    {"id": "cycling",
     "names": ["cycling", "cyclist", "cyclists", "tour de france", "giro d'italia", "giro d italia", "vuelta", "bike race",
               "bike races", "bike racing", "bicycle race", "bicycle racing", "road cycling", "track cycling",
               "velodrome", "peloton", "cycling race", "cycling races", "cyclocross",
               "criterium", "criteriums"],
     "not": ["peloton bike", "peloton app", "peloton class", "peloton classes", "spin class", "stationary bike",
             "cycling class", "indoor cycling"],
     "overview": "Competitive cycling covers road racing, like the three-week Tour de France, plus time trials, track "
                 "racing in velodromes, mountain biking, cyclocross and BMX. Road riders race in teams and shelter in "
                 "the pack, the peloton, to save energy.",
     "nutrition": "On rides over about 90 minutes, eat 30 to 60 g of carbs an hour, like bananas, energy bars, gels or rice "
                 "cakes, starting in the first hour, and drink about a bottle an hour, more in the heat. Have a carb-rich "
                 "meal 2 to 3 hours before and carbs plus protein afterward.",
     "format": "The Tour de France runs for three weeks in July over 21 stages and about 3,300 to 3,500 km, with two "
               "rest days. The rider with the lowest overall time wears the yellow jersey and wins, while the green "
               "(points), polka-dot (climbing) and white (best young rider) jerseys go to others.",
     "origin": "The first recorded bicycle race was a 1,200 m sprint in Paris in 1868, and the Tour de France began in "
               "1903 as a newspaper promotion. Cycling has been in every modern Olympics since 1896.",
     "popular": "Yes, cycling is hugely popular both for fun and as a sport. Road racing is huge in France, Belgium, "
                "Italy, Spain and the Netherlands, and millions line the roads or watch the Tour de France on TV each "
                "July.",
     "goat": "Belgium's Eddy Merckx is considered the greatest cyclist ever, with five Tour de France and five Giro "
             "d'Italia titles and about 525 pro wins. Tadej Pogacar, a four-time Tour winner, is the rider most often "
             "compared to him today.",
     "records": "Jacques Anquetil, Eddy Merckx, Bernard Hinault and Miguel Indurain share the record of five Tour de "
                "France wins (Lance Armstrong's seven were stripped for doping), and Mark Cavendish has the most Tour "
                "stage wins, 35. The UCI hour record is Filippo Ganna's 56.792 km from 2022.",
     "events": "The biggest races are the three Grand Tours, the Tour de France (July), the Giro d'Italia (May) and the "
               "Vuelta a Espana (late summer), the five one-day Monuments like Paris-Roubaix and the Tour of Flanders, "
               "the World Championships and the Olympics.",
     "controversy": "Doping is cycling's biggest scandal: Lance Armstrong was stripped of his seven Tour de France titles "
                    "in 2012 for a long doping program, and the 1998 Festina affair exposed team-wide EPO use. Testing "
                    "and the athlete biological passport have since made the sport much cleaner.",
     "equipment": "To start you need a bike that fits (a bike shop can size you), a helmet, padded cycling shorts, a water "
                  "bottle and lights, plus a spare tube, tire levers and a mini pump. Clipless pedals and cycling shoes "
                  "can come later, once you ride regularly.",
     "benefits": "Cycling builds heart and lung fitness and leg strength while being easy on the joints, and an hour of "
                 "moderate riding burns about 400 to 600 calories. Regular riders have a lower risk of heart disease, "
                 "and riding to work fits exercise into your day.",
     "injuries": "Common cycling injuries are overuse problems like knee pain, often from a saddle at the wrong height, "
                 "lower back and neck pain and numb hands, plus scrapes and wrist and collarbone fractures from crashes. "
                 "A professional bike fit and a good helmet prevent many of them.",
     "beginner": "Start with a bike that fits, a helmet, and rides of 30 to 60 minutes on quiet roads or paths, adding "
                 "about 10% a week. Learn to shift into an easy gear before hills, carry a spare tube, and try a "
                 "beginner-friendly group ride to learn from others.",
     "safety": "Wear a helmet every ride, use front and rear lights even by day, ride predictably in the same direction "
               "as traffic, and make eye contact with drivers at junctions. Quiet routes, bike lanes and a bell make "
               "city riding much safer.",
     "skills": [
         ([r"hills?", r"climb\w*", r"uphill"],
          "On hills, shift to an easier gear before the climb gets steep, keep a steady cadence of about 70 to 90 rpm "
          "and stay seated for most of it, standing only for short, steep bits. Pace yourself so you can still breathe "
          "in a rhythm at the top; hill repeats once a week build strength."),
         ([r"cadence", r"gears?", r"shift\w*"],
          "Aim for a cadence of about 80 to 90 pedal turns a minute, shifting to keep it steady rather than grinding a big "
          "gear. Shift before you need to, ease off the pedals for a moment as you change, and avoid crossing the chain "
          "from the biggest ring to the biggest cog."),
         ([r"faster", r"speed", r"endurance", r"longer rides?", r"ride longer"],
          "To get faster, ride three or four times a week with one long steady ride, one interval session (like 4 x 4 "
          "minutes hard with 4 minutes easy) and easy rides in between. Get a proper bike fit, keep your tires pumped "
          "up, and ride in a lower, tucked position into the wind."),
     ]},

    {"id": "triathlon",
     "names": ["triathlon", "triathlons", "triathlete", "triathletes", "ironman", "ironman triathlon", "sprint triathlon",
               "olympic triathlon"],
     "not": ["iron man movie", "marvel"],
     "overview": "A triathlon is a race that combines swimming, cycling and running, back to back. The sprint distance is a "
                 "750 m swim, 20 km ride and 5 km run, the Olympic distance doubles that, and a full Ironman is a 3.8 km "
                 "(2.4 mile) swim, 180 km (112 mile) bike and a full 42.2 km marathon.",
     "dimensions": "A full Ironman is a 2.4-mile (3.8 km) swim, a 112-mile (180 km) bike ride and a 26.2-mile marathon, "
                   "140.6 miles in all, with a 17-hour cutoff. A half Ironman (70.3) is half of each, and a sprint "
                   "triathlon is about a 750 m swim, 20 km ride and 5 km run.",
     "format": "Most age-group athletes finish a full Ironman in 11 to 17 hours, the cutoff, while the pros take about 8; "
               "a sprint triathlon takes most people 1 to 2 hours.",
     "beginner": "Start with a sprint triathlon: train two or three times a week in each sport for 8 to 12 weeks, with "
                 "most attention on the swim if it's your weakest, and practice a few brick sessions, a ride straight "
                 "into a run. Any bike works for your first race.",
     "origin": "The modern triathlon began in San Diego in 1974, and the first Ironman was held in Hawaii in 1978 to settle "
               "a debate over who was fitter, swimmers, cyclists or runners. Triathlon joined the Olympics in 2000.",
     "equipment": "For your first triathlon you need goggles and a swim cap, any road-worthy bike and a helmet, running "
                  "shoes, and a tri suit or swimsuit you can wear throughout. A wetsuit helps in cold open water, and "
                  "elastic laces speed up transitions.",
    },

    {"id": "gymnastics",
     "names": ["gymnastics", "gymnast", "gymnasts"],
     "overview": "Gymnastics combines strength, flexibility and balance in routines judged on difficulty and execution. "
                 "Women's artistic gymnastics has four events (vault, uneven bars, balance beam and floor) and men's six "
                 "(floor, pommel horse, rings, vault, parallel bars and high bar); rhythmic and trampoline are separate "
                 "disciplines.",
     "controversy": "Gymnastics' biggest scandal was the abuse by former USA Gymnastics team doctor Larry Nassar, who was "
                 "sentenced in 2018 after more than 150 women and girls, including Olympians, testified against him.",
     "scoring": "A gymnastics score adds a difficulty score, based on the skills and connections in the routine with no "
                "upper limit, to an execution score out of 10 that judges cut for errors like bent knees, wobbles and "
                "falls. This open-ended system replaced the perfect 10 in 2006.",
     "goat": "Simone Biles is widely considered the greatest gymnast of all time, with 30 World Championship medals and "
             "11 Olympic medals, seven of them gold, plus several skills named after her. Nadia Comaneci, who scored the "
             "first perfect 10 in 1976, and Larisa Latynina are the other legends.",
     "records": "Simone Biles has the most World and Olympic medals of any gymnast, 41 in all, and Larisa Latynina won "
                "18 Olympic medals, a record for a woman in any sport. Nadia Comaneci scored the first perfect 10 at the "
                "1976 Montreal Olympics, aged 14.",
     "origin": "Gymnastics goes back to ancient Greece, but the modern sport took shape in Germany in the early 1800s, "
               "when Friedrich Ludwig Jahn introduced the parallel bars, rings and high bar. Men's gymnastics was in "
               "the first modern Olympics in 1896, and women's team events began in 1928.",
     "popular": "Gymnastics is one of the most-watched Olympic sports, especially in the US, Russia, China, Japan, "
                "Romania and Brazil, and millions of kids take recreational classes for strength and coordination.",
     "age": "Kids can start parent-and-tot gymnastics at 2 or 3 and structured classes around 5 or 6. Elite gymnasts "
            "usually start young, but recreational and adult gymnastics are great for strength and flexibility at any "
            "age.",
     "beginner": "Start with a recreational class at a gym with certified coaches, where you'll learn rolls, cartwheels, "
                 "handstands and bridges on mats. Build flexibility and core strength at home, and progress skills only "
                 "with a coach spotting you.",
     "injuries": "Common gymnastics injuries are wrist pain, ankle sprains, lower back stress injuries from repeated "
                 "arching, and knee and Achilles problems from landings. Good coaching, gradual skill progressions, "
                 "rest and strength work for wrists and core lower the risk.",
     "benefits": "Gymnastics builds strength, flexibility, balance, coordination and body awareness better than almost "
                 "any sport, and it lays a strong foundation for other sports.",
     "equipment": "Beginners need only a leotard or fitted shorts and T-shirt, since gyms provide mats and apparatus. "
                  "Later, gymnasts add hand grips for bars, wrist supports and sometimes chalk.",
     "skills": [
         ([r"cartwheels?"],
          "Start in a lunge facing your direction, reach your hands down to the floor one after the other in a straight "
          "line, and kick your legs up and over, straight and wide, landing one foot at a time. Practice against a wall "
          "or over a line on the floor."),
         ([r"handstands?"],
          "Practice handstands against a wall first: place your hands shoulder-width apart, lock your elbows, push the "
          "floor away and kick up, then squeeze your core and glutes so your body forms one straight line. Look at the "
          "floor between your hands and build up to 30 seconds."),
         ([r"back ?handsprings?", r"back ?flips?", r"flips?"],
          "Learn back handsprings and flips only with a coach spotting you and on proper mats. First build a strong "
          "bridge, a back walkover and good jumping power, then progress through drills like back handsprings over a "
          "barrel or a mat."),
     ]},

    {"id": "figure_skating",
     "names": ["figure skating", "figure skater", "figure skaters", "ice skating", "ice skater", "ice skaters", "ice skate"],
     "overview": "Figure skating combines jumps, spins and footwork set to music on ice, in singles, pairs and ice "
                 "dance. Skaters are judged on the difficulty and quality of their elements and on program components "
                 "like skating skills and artistry, and it's one of the Winter Olympics' most watched sports.",
     "controversy": "Figure skating's most famous scandals are the 1994 attack on Nancy Kerrigan arranged by Tonya Harding's "
                 "ex-husband, the 2002 Olympic judging scandal that led to a new scoring system, and Kamila Valieva's doping "
                 "case at the 2022 Winter Olympics.",
     "beginner": "Take a learn-to-skate class at a local rink: you'll learn to fall and get up safely, glide, stop and "
                 "skate backward before any jumps. Rent skates at first, and wear warm, flexible clothes and gloves.",
     "goat": "Yuzuru Hanyu of Japan, a two-time Olympic champion, is often called the greatest men's figure skater, and "
             "Sonja Henie, who won three Olympic golds from 1928 to 1936, Katarina Witt and Kim Yuna are among the "
             "greatest women.",
     "scoring": "Figure skating uses the ISU Judging System: each jump, spin and step sequence has a base value, judges "
                "add or subtract grade of execution points, and program component scores reward skating skills and "
                "artistry. Points from the short program and free skate are added together.",
     "skills": [
         ([r"stop(ping)?"],
          "The easiest stop is the snowplow: bend your knees, turn one or both toes slightly inward and push your skates "
          "out to scrape the ice, keeping your weight centered. A T-stop, dragging one foot behind the other at a right "
          "angle, comes next."),
     ]},
]
