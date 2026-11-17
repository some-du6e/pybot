"""Racket sports: tennis, table tennis, badminton, pickleball and squash. Format in
pybot/modules/sports.py."""

SPORTS = [
    {"id": "tennis",
     "names": ["tennis", "wimbledon", "australian open", "french open", "roland garros", "us open tennis", "atp", "wta"],
     "not": ["table tennis", "tennis shoes", "tennis shoe", "tennis elbow", "tennis skirt", "tennis bracelet",
             "tennis ball for my", "tennis balls for my"],
     "overview": "Tennis is played on a rectangular court split by a net, as singles or doubles: players hit the ball over "
                 "the net into the other side, and win a point when the opponent can't return it into the court. "
                 "Matches are won in sets, and the four Grand Slams are the sport's biggest events.",
     "size": "Kids' tennis rackets go by height and age: about 19 inches for ages 2 to 4, 21 for 4 to 5, 23 for 6 to 8, "
                 "25 for 9 to 10 and 26 for 10 and up, moving to a 27-inch adult racket around 11 or 12. Adults usually pick "
                 "a grip size between 4 1/8 and 4 5/8 inches.",
     "controversy": "Tennis controversies include Maria Sharapova's 2016 doping ban for meldonium, Novak Djokovic's deportation "
                 "from Australia in 2022 over his COVID-19 vaccine status, and Serena Williams's clash with the umpire in the "
                 "2018 US Open final.",
     "olympic": "Yes, tennis was in the first modern Olympics in 1896, dropped after 1924, and returned for good in 1988. "
                 "Andy Murray is the only player with two Olympic singles golds.",
     "places": "The bucket-list tennis venues are the four Grand Slams: Wimbledon in London, Roland Garros in Paris, "
                 "Melbourne Park and the US Open's Flushing Meadows in New York, plus Indian Wells in California.",
     "players": "Tennis is played as singles, one against one, or doubles, two against two, and mixed doubles pairs a "
                "man and a woman on each side. Doubles uses the wider court, including the alleys.",
     "format": "A tennis match is best of three sets, or best of five in men's Grand Slam singles. A set goes to six "
               "games with a two-game lead, with a tiebreak at 6-6, so a match can take anywhere from about an hour to "
               "more than four hours.",
     "scoring": "Points go love (0), 15, 30, 40 and game, and at 40-40, called deuce, you need two points in a row to "
                "win the game. Six games win a set if you lead by two, with a tiebreak to seven points at 6-6, and most "
                "matches are best of three sets.",
     "rules": "You serve diagonally into the opposite service box and get two tries, and after that the ball may bounce "
              "only once before it's returned. You lose the point if you hit into the net or outside the lines or let "
              "the ball bounce twice, and players switch ends after every odd game.",
     "origin": "Modern lawn tennis was developed in England in the 1870s from real tennis, an indoor game French monks "
               "and kings had played since the Middle Ages, first with the palm of the hand. The first Wimbledon "
               "Championships were held in 1877, making it the oldest tennis tournament.",
     "popular": "Yes, tennis is one of the world's most popular sports, with close to 90 million players and a huge "
                "global TV audience, especially in Europe, the US, Australia and parts of Asia. The four Grand Slams "
                "are its biggest events.",
     "goat": "Novak Djokovic has the strongest case on the numbers, with a men's record 24 Grand Slam singles titles and "
             "the most weeks at world No. 1, ahead of Rafael Nadal (22) and Roger Federer (20). Serena Williams, with "
             "23 Grand Slam singles titles in the Open era, is usually named the greatest woman.",
     "records": "Novak Djokovic holds the men's record of 24 Grand Slam singles titles and Margaret Court the overall "
                "record of 24, with Serena Williams on 23 in the Open era. Rafael Nadal won a record 14 French Opens, and "
                "Martina Navratilova (nine) and Roger Federer (eight) hold the Wimbledon singles records.",
     "events": "The four Grand Slams are the Australian Open (January, hard court), the French Open at Roland Garros "
               "(May to June, clay), Wimbledon (July, grass) and the US Open (late August to September, hard court). "
               "Below them come the ATP and WTA Finals and the Masters 1000 events.",
     "equipment": "To start you need a racket (an adult beginner usually suits a 100 to 105 square inch head weighing "
                  "about 280 to 300 g), a can of balls and tennis shoes with good side-to-side support, not running "
                  "shoes. Kids should use a shorter junior racket matched to their height.",
     "made_of": "Modern tennis rackets are mostly carbon fiber (graphite) composites, sometimes blended with fiberglass "
                "or Kevlar, strung with polyester or nylon strings. Tennis balls are a hollow rubber core covered in "
                "wool and nylon felt and pressurized with air.",
     "dimensions": "A tennis court is 78 feet (23.77 m) long and 27 feet wide for singles, 36 feet for doubles. The net "
                   "is 3 feet high at the center and 3.5 feet at the posts, and the service line is 21 feet from the "
                   "net.",
     "beginner": "Take a few lessons to learn the grips, a continental grip for serves and volleys and an eastern or "
                 "semi-western one for forehands, then focus on footwork and getting the ball over the net consistently "
                 "rather than hard. Rally with someone at your level and hit against a practice wall.",
     "improve": "Work on consistency first: rally crosscourt to a target, keep your feet moving between shots and "
                "split-step as your opponent hits. Practice serves alone with a basket of balls, film your strokes on "
                "your phone, and play people slightly better than you.",
     "benefits": "Tennis is a great full-body workout: sprinting, stopping and swinging build heart fitness, leg power, "
                 "agility and bone strength, and an hour of singles burns roughly 400 to 600 calories. Studies link "
                 "racket sports with a longer life, and it's sociable at any age.",
     "injuries": "Common tennis injuries are tennis elbow (tendon pain on the outside of the elbow), shoulder strains from "
                 "serving, wrist problems, ankle sprains and calf strains. The right grip size, good technique, forearm "
                 "and shoulder strength work and a proper warm-up help prevent them.",
     "age": "Kids can start tennis at about 4 to 6 with red balls on a small court and short rackets, moving up to orange "
            "and green balls as they grow. Small-group lessons keep it fun.",
     "learn_time": "Most adults can rally and play a casual game after 2 to 3 months of weekly lessons and practice, and "
                   "reach a solid intermediate level in a year or two. Serves and backhands usually take longest.",
     "skills": [
         ([r"forehands?"],
          "The keys to a good forehand are footwork and the grip, usually eastern or semi-western: turn your shoulders "
          "early, step into the ball, make contact out in front of your body and swing low to high, finishing over your "
          "opposite shoulder."),
         ([r"backhands?"],
          "For a two-handed backhand, turn your shoulders early so your back half faces the net, step toward the ball "
          "and swing low to high, making contact out in front with your non-dominant hand driving the stroke. A one-hander "
          "needs a firmer wrist and a bigger shoulder turn."),
         ([r"serv(e|es|ing)", r"double faults?"],
          "For a good serve, use the continental grip, toss the ball a little in front of you and to your hitting side, "
          "slightly higher than you can reach, and hit it at full stretch with a relaxed arm and a snap of the wrist. "
          "Get consistency and placement first, then add power and spin."),
         ([r"volley\w*", r"net play", r"at the net"],
          "Volley with a continental grip and a short punch, not a swing: keep the racket head up and in front of you, "
          "step toward the ball and block it firmly into the court. Split-step as your opponent hits so you can move "
          "either way."),
         ([r"footwork", r"move better", r"court movement"],
          "Split-step every time your opponent hits, stay on the balls of your feet, and take small adjustment steps to "
          "get the right distance from the ball before each shot. Recover toward the middle after hitting; ladder drills "
          "and shadow swings help a lot."),
         ([r"top ?spin", r"spin"],
          "Topspin comes from brushing up the back of the ball: start with your racket head below the ball, swing low to "
          "high with a relaxed wrist, and finish over your shoulder. A semi-western grip makes it easier, and it lets "
          "you hit hard while the ball still dips into the court."),
         ([r"surfaces?", r"clay courts?", r"grass courts?", r"hard courts?"],
          "Tennis is played on three main surfaces: hard courts, used at the Australian and US Opens, clay, used at the "
          "French Open, which is slow with high bounces, and grass at Wimbledon, which is fast and low. Most public "
          "courts are hard courts."),
         ([r"grips?", r"hold (the|my|a) racket"],
          "Most players use a continental grip, like shaking hands with the racket edge, for serves, volleys and "
          "slices, and an eastern or semi-western grip for forehands, with the palm more behind the handle. Two-handed "
          "backhands usually pair a continental bottom hand with an eastern top hand."),
     ]},

    {"id": "table_tennis",
     "names": ["table tennis", "ping pong", "pingpong"],
     "overview": "Table tennis, or ping-pong, is played on a 9 by 5 foot table split by a 6-inch net: players hit a light "
                 "40 mm plastic ball with rubber-covered paddles so it bounces once on the opponent's side. Games go to "
                 "11 points, and China has dominated it for decades.",
     "olympic": "Yes, table tennis has been an Olympic sport since Seoul 1988, and China has won the large majority of its "
                 "gold medals.",
     "scoring": "A table tennis game goes to 11 points and must be won by two, and each player serves two points in a "
                "row before switching (one each at 10-10). Matches are usually best of five or seven games.",
     "rules": "The serve must be tossed at least 16 cm from an open palm and bounce once on each side, and in a rally the "
              "ball must bounce once on your opponent's side. You lose the point for missing, hitting it off the table, "
              "or touching the table with your free hand.",
     "origin": "Table tennis began in Victorian England in the 1880s as an after-dinner parlor game, played with books as "
               "a net and cigar-box lids as paddles. Ping-Pong was a trademarked name, and it became an Olympic sport in "
               "1988.",
     "popular": "Yes, table tennis is one of the most played sports in the world, with hundreds of millions of players, "
                "and it's hugely popular in China, Japan, South Korea, Germany and Sweden. China has won most Olympic "
                "golds since it joined the Games in 1988.",
     "goat": "China's Ma Long is widely considered the greatest table tennis player ever, with six Olympic golds and "
             "every major title. Jan-Ove Waldner of Sweden and Deng Yaping are also legends.",
     "equipment": "You need a paddle (a pre-made all-round bat is fine to start), 40 mm three-star balls and a regulation "
                  "table with a net, plus non-marking shoes. Serious players build custom bats with separate blades and "
                  "rubbers.",
     "beginner": "Learn the shakehand grip and the basic forehand and backhand drive first, then the push for low balls "
                 "and a simple serve. Rally slowly for consistency before speed, and join a local club where players "
                 "of all levels will hit with you.",
     "skills": [
         ([r"spin", r"top ?spin", r"loop\w*"],
          "To create topspin, brush up and forward across the back of the ball rather than hitting it flat, starting "
          "below the ball and finishing high with a relaxed wrist and forearm. Read your opponent's spin from their "
          "paddle angle and adjust yours to match."),
         ([r"serv(e|es|ing)"],
          "Toss the ball at least 16 cm straight up from your open palm and hit it as it falls, so it bounces once on "
          "each side. Vary spin by brushing under the ball for backspin or across it for sidespin, and keep serves short "
          "and low so they're hard to attack."),
         ([r"backhands?"],
          "For a backhand drive, stand square to the table with the bat in front of your stomach, elbow forward, then "
          "brush forward and slightly up from your waist with a relaxed wrist, finishing with the bat pointing at your "
          "target. Stay low and close to the table, and practice it slowly until it's consistent."),
         ([r"forehands?"],
          "For a forehand drive, stand side-on with your right foot slightly back (for right-handers), rotate your waist "
          "and swing the bat forward and up from hip height, contacting the ball at the top of the bounce and "
          "finishing near your forehead. Let your body turn, not just your arm."),
     ]},

    {"id": "badminton",
     "names": ["badminton", "shuttlecock", "shuttlecocks"],
     "overview": "Badminton is a racket sport where players hit a feathered shuttlecock over a high net, singles or "
                 "doubles, scoring when it lands in the opponent's court. It's the fastest racket sport, with smashes "
                 "over 400 km/h, and it's hugely popular across Asia.",
     "olympic": "Yes, badminton has been an Olympic sport since Barcelona 1992, with singles, doubles and mixed doubles "
                 "events, and Asian players, especially from China, have won most of the golds.",
     "scoring": "Badminton uses rally scoring: every rally wins a point, games go to 21 and must be won by two (capped at "
                "30), and matches are best of three games.",
     "rules": "Serves are hit underhand from below the waist, diagonally into the opposite service court, and the "
              "shuttle must not touch the ground on your side. You lose the rally if it lands out, hits the net or you "
              "touch the net.",
     "origin": "Badminton grew from an old game called battledore and shuttlecock and took shape in British India in the "
               "1860s, where it was known as Poona. It's named after Badminton House, the Duke of Beaufort's estate in "
               "England, where it was played around 1873, and became an Olympic sport in 1992.",
     "popular": "Yes, badminton is one of the world's most played sports, with hundreds of millions of players, and "
                "it's especially big in China, Indonesia, Malaysia, India, Japan, South Korea, Thailand and Denmark.",
     "goat": "China's Lin Dan, with two Olympic golds and five world titles, is usually called the greatest badminton "
             "player ever, and Malaysia's Lee Chong Wei, his great rival, was world No. 1 for a record 349 weeks.",
     "equipment": "You need a light racket (80 to 90 g suits most beginners), shuttlecocks (nylon for practice, feather "
                  "for serious play) and non-marking indoor court shoes with good grip.",
     "skills": [
         ([r"smash\w*"],
          "For a smash, get behind the shuttle early, turn side-on with your racket arm back, then jump or step and hit "
          "it at the highest point in front of you, snapping your forearm and wrist down at the end. Aim steeply down "
          "into the court."),
         ([r"serv(e|es|ing)"],
          "In doubles, use a short backhand serve that just clears the net and drops near the front line, and in "
          "singles a high, deep forehand serve to the back of the court. Keep the shuttle below your waist and the "
          "racket head pointing down."),
     ]},

    {"id": "pickleball",
     "names": ["pickleball", "pickle ball"],
     "overview": "Pickleball mixes tennis, badminton and ping-pong: players use solid paddles and a plastic ball with holes "
                 "on a badminton-sized court with a low net, usually in doubles. Serves are underhand and games go to 11, "
                 "and it has been the fastest-growing sport in the US for several years.",
     "olympic": "No, pickleball isn't an Olympic sport yet, and it isn't on the program for Los Angeles 2028, though its fast "
                 "growth has fans pushing for it.",
     "scoring": "Pickleball games usually go to 11 and must be won by two, and only the serving side can score. In "
                "doubles you call three numbers before serving: your score, the opponent's score, and 1 or 2 for which "
                "server you are.",
     "rules": "Serve underhand and diagonally, and let the ball bounce once on each side before anyone volleys (the "
              "two-bounce rule). You can't volley while standing in the 7-foot non-volley zone at the net, called the "
              "kitchen, and faults include hitting out or into the net.",
     "origin": "Pickleball was invented in 1965 on Bainbridge Island, Washington, by Joel Pritchard, Bill Bell and Barney "
               "McCallum, who improvised a game for their bored kids with ping-pong paddles and a perforated ball.",
     "popular": "Yes, pickleball is booming: it has been the fastest-growing sport in the US for several years, with "
                "around 20 million American players, and it's spreading in Canada, Europe and Asia. Its small court and "
                "easy start make it popular at every age.",
     "equipment": "You only need a paddle (composite or graphite paddles around 7.5 to 8.5 ounces suit most players), a "
                  "few outdoor or indoor pickleballs, and court shoes with good side support. Many parks have courts or "
                  "lend paddles.",
     "beginner": "Learn the basic rules (underhand serve, two-bounce rule, the kitchen), then practice soft dinks at the "
                 "kitchen line, consistent deep serves and returns, and getting to the net after the return. Open-play "
                 "sessions at local courts are the easiest way in.",
     "benefits": "Pickleball is a gentle but real workout: it improves balance, agility and heart health, an hour burns "
                 "roughly 350 to 500 calories, and the small court is easier on the joints than tennis. It's also very "
                 "social.",
     "injuries": "Common pickleball injuries are ankle sprains, wrist fractures and falls from backpedaling, Achilles and "
                 "calf strains, and pickleball elbow. Warm up, wear court shoes, and never run backward for a lob.",
     "skills": [
         ([r"dink\w*", r"soft game", r"third shot", r"drops?"],
          "A dink is a soft shot from the kitchen line that drops into your opponent's kitchen: bend your knees, keep "
          "your paddle out in front with a loose grip, and lift the ball with a short pendulum motion from your "
          "shoulder. Aim low over the net and be patient until they pop one up."),
         ([r"serv(e|es|ing)"],
          "Serve underhand with the paddle below your waist, contacting the ball in front of you and swinging low to "
          "high toward the opposite service court. Aim deep, near the baseline, so the returner stays back, and focus "
          "on consistency over power."),
     ]},

    {"id": "squash",
     "names": [],
     "weak": ["squash"],
     "not": ["butternut", "acorn", "spaghetti squash", "summer squash", "winter squash", "zucchini", "pumpkin", "recipe",
             "roast", "soup", "garden", "grow", "plant", "cook", "bake", "squash bug", "squash bugs", "squash plants"],
     "overview": "Squash is played by two players in a four-walled court, hitting a small rubber ball off the front wall "
                 "with a racket so it lands before bouncing twice. It's one of the most intense workouts in sport, and "
                 "it will be an Olympic sport for the first time at Los Angeles 2028.",
     "scoring": "Squash uses point-a-rally scoring to 11, won by two, and matches are usually best of five games. The "
                "ball must hit the front wall above the tin and below the out line.",
    },
]
