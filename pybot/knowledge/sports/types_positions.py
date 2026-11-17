"""Kinds and positions: "What are the different styles of wrestling?", "What types of skiing are
there?", "What do the positions in rugby do?". Each entry extends the sport with the same id (no
"names": see pybot/modules/sports.py) with a `types` cell (styles, disciplines, kinds of race) or
a `positions` cell. Lists the examples module already holds (swimming strokes, cycling races,
golf clubs, positions in baseball, basketball, soccer, football, volleyball and hockey) stay
there: no cell here for those."""

SPORTS = [
    {"id": "wrestling",
     "types": "The main styles are folkstyle, taught in US schools and colleges, and the two Olympic styles: freestyle, "
              "where you can attack the legs, and Greco-Roman, which bans holds below the waist. Sumo, judo and "
              "Brazilian jiu-jitsu are related grappling sports, and pro wrestling like WWE is scripted entertainment."},
    {"id": "skiing",
     "types": "The main types are alpine (downhill) skiing on groomed resort slopes, cross-country (Nordic) skiing on "
              "flat or rolling trails, freestyle and park skiing with jumps and tricks, backcountry touring off-piste, "
              "telemark and ski jumping. Most beginners start with alpine lessons at a resort."},
    {"id": "track",
     "aka": ["running races", "running race", "road races", "foot races"],
     "types": "Running races range from track sprints (100 to 400 m), middle distance (800 m to the mile) and long "
              "distance (5,000 and 10,000 m) to road races like the 5K, 10K, half marathon and marathon, plus "
              "cross-country, trail races, ultramarathons, relays and obstacle races like Spartan and Tough Mudder."},
    {"id": "climbing",
     "types": "The main types are bouldering (short walls over crash pads, no ropes), top-rope climbing (the rope runs "
              "through an anchor above you), lead or sport climbing (you clip the rope into bolts as you go), trad "
              "climbing (placing your own protection) and speed climbing. Most people start bouldering or top-roping "
              "at a gym."},
    {"id": "surfing",
     "types": "The main types are shortboarding (fast, turn-heavy surfing), longboarding (gliding and walking the board "
              "on 9-foot-plus boards), bodyboarding, stand-up paddleboarding and big-wave surfing, while kitesurfing "
              "and windsurfing add a kite or a sail."},
    {"id": "skateboarding",
     "types": "The main styles are street (tricks on stairs, rails and ledges), park and bowl (ramps and pools), vert "
              "(big half-pipes), freestyle on flat ground, cruising and longboarding, and downhill racing. Street and "
              "park are the Olympic events."},
    {"id": "snowboarding",
     "types": "The main styles are freeride (all-mountain riding, including powder), freestyle (park jumps, rails and the "
              "half-pipe), alpine carving on hard boots, backcountry splitboarding, and racing such as snowboard cross "
              "and parallel slalom."},
    {"id": "martial_arts",
     "types": "Striking arts include karate, taekwondo, boxing, kickboxing and Muay Thai; grappling arts include judo, "
              "wrestling and Brazilian jiu-jitsu; MMA mixes both, kung fu, aikido and tai chi focus more on form and "
              "flow, and Krav Maga is built for self-defense."},
    {"id": "archery",
     "types": "The main bows are the recurve, used at the Olympics; the compound, whose pulleys make the draw easier to "
              "hold; the traditional longbow; and the barebow, a recurve without sights. Disciplines include target, "
              "field, 3D archery at animal-shaped targets, and bowhunting."},
    {"id": "fencing",
     "types": "Fencing has three weapons, each its own event: foil, which scores with the tip on the torso; épée, which "
              "scores with the tip anywhere on the body; and sabre, which scores with the edge or tip anywhere above "
              "the waist. Foil and sabre use right of way, épée doesn't."},
    {"id": "horse_racing",
     "types": "The main types are flat racing, with thoroughbreds over set distances like the Kentucky Derby; jump "
              "racing over hurdles and fences, like the Grand National steeplechase; and harness racing, where "
              "trotters and pacers pull a driver in a light cart called a sulky."},
    {"id": "formula1",
     "types": "The main kinds of motorsport are open-wheel racing (Formula 1, IndyCar), stock cars (NASCAR), "
              "sports-car endurance racing like Le Mans, rallying, touring cars, motorcycle racing (MotoGP), drag "
              "racing and karting, where most drivers start."},
    {"id": "rugby",
     "positions": "Rugby union's 15 players are eight forwards, two props, a hooker, two locks, two flankers and the "
                  "number 8, who win the ball in scrums, lineouts and rucks, and seven backs, the scrum-half, fly-half, "
                  "two centres, two wings and the fullback, who pass, run and kick to score tries."},
    {"id": "cricket",
     "positions": "Cricket has no fixed positions: the captain places the 11 fielders for each bowler in spots like slip, "
                  "gully, point, cover, mid-off, mid-on, square leg and fine leg, with the wicketkeeper behind the "
                  "stumps. Players are mainly batters, bowlers (fast or spin), all-rounders and the wicketkeeper."},
    {"id": "lacrosse",
     "positions": "Men's field lacrosse has three attackers, who score from around the goal; three midfielders, who run "
                  "both ends and take faceoffs; three defenders with long poles; and a goalie. Women's teams have 12 "
                  "players in attack, midfield and defense, plus the goalie."},
    {"id": "water_polo",
     "positions": "A water polo team has six field players and a goalkeeper: a center, who posts up in front of the goal; "
                  "a center defender, who guards them; two wings; two drivers; and the point, often the best passer. "
                  "Only the goalkeeper may touch the ball with both hands."},
    {"id": "field_hockey",
     "positions": "Field hockey teams have 11 players: a goalkeeper, defenders, midfielders and forwards, usually in a "
                  "shape like 4-3-3, and only the goalkeeper may use their body to stop the ball."},
    {"id": "softball",
     "positions": "Softball uses baseball's nine positions: pitcher, catcher, first, second and third base, shortstop, "
                  "and left, center and right field, and slow-pitch adds a tenth fielder, the short fielder, in the "
                  "outfield."},
]
