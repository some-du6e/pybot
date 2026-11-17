"""Sports injuries by name, for pybot/modules/sports_injuries.py.

One row per injury. "names" are regexes matched as whole words on the normalized message
(lowercase, contractions expanded, hyphens turned into spaces: "Osgood-Schlatter" is
"osgood schlatter"). "weak" names count only when one of the row's "need" regexes also matches
("ucl" is the Champions League too, "acl" an access control list). "infer" names the injury
without its name: every group must match, plus a pain word ("my elbow hurts after tennis" is
tennis elbow). Cells: "what" (what it is and why it
happens), "treat", "prevent", "time" (healing and return to play), "play" (can I play on it).
A missing "play" cell falls back to "time", any other missing cell to "treat".

Running injuries (shin splints, runner's knee, IT band, plantar fasciitis, Achilles, blisters)
live in pybot/knowledge/fitness/injuries.py.
"""

_RACKET = [r"tennis", r"squash", r"badminton", r"pickleball", r"padel", r"rackets?", r"racquets?", r"backhands?",
           r"forehands?"]
_OVERHEAD = [r"pitch\w*", r"throw\w*", r"serv(e|es|ing)", r"volleyball", r"spik\w*", r"baseball", r"softball",
             r"overhead", r"quarterback\w*"]

# "Can I keep playing with a pulled hamstring?" and the other muscle strains.
_STRAIN_PLAY = ("Not at full effort until it stops hurting: playing on a fresh strain often turns a one or two week "
                "injury into a month or more. Keep moving within what's pain-free, like walking, easy cycling or "
                "upper-body work, and go back once you can sprint and stretch it without pain.")

INJURIES = [
    {"id": "tennis_elbow",
     "names": [r"tennis elbow", r"lateral epicondylitis"],
     "infer": [[r"elbows?"], _RACKET],
     "what": "Tennis elbow is an overuse injury of the tendons on the outside of the elbow, where the forearm muscles "
             "that pull your wrist back attach. It comes from repeated gripping and wrist action, often a late, wristy "
             "backhand, a grip that's too tight or the wrong size, or stiff strings, and it hurts most when you grip, "
             "lift or shake hands.",
     "treat": "Ease off the strokes that hurt for a few weeks, ice the outside of the elbow for 15 minutes after "
              "playing, and wear a counterforce strap just below the elbow. Slow strengthening, like lowering a light "
              "dumbbell with your palm down or twisting a FlexBar, is the best-proven fix. Check your grip size and "
              "loosen your strings, and see a physio if it lasts more than a few weeks.",
     "prevent": "Hit your backhand with your shoulder and body turn rather than your wrist (a two-handed backhand "
                "helps), keep a relaxed grip, and use a racket with the right grip size and softer, lower-tension "
                "strings. Strengthen your forearms with wrist curls and extensions, warm up before you play, and "
                "build up your playing time gradually.",
     "time": "Mild tennis elbow often settles in 6 to 12 weeks with less playing, a strap and strengthening "
             "exercises, but stubborn cases can take 6 months to a year; about 9 in 10 people recover without "
             "surgery. Most players can keep hitting lightly as long as it doesn't hurt during or after.",
     "play": "Usually yes, if the pain stays mild and is no worse the next day. Wear a counterforce strap, play "
             "shorter sessions, ease off backhands and serves, and stop if it gets sharper, since playing through "
             "real pain can turn weeks of recovery into months."},

    {"id": "golfers_elbow",
     "names": [r"golfer's elbow", r"golfers elbow", r"medial epicondylitis"],
     "infer": [[r"elbows?"], [r"golf\w*"]],
     "what": "Golfer's elbow is pain on the inner side of the elbow, where the forearm muscles that bend your wrist "
             "and grip attach. It's an overuse injury from repeated gripping and swinging, often from hitting the "
             "ground on fat shots, a tight grip or too much practice too soon, and it also shows up in throwers, "
             "climbers and lifters.",
     "treat": "Rest from the swings and grips that hurt for a couple of weeks, ice the inner elbow for 15 minutes "
              "after activity, and try a counterforce strap just below the elbow. Then add slow wrist curls with a "
              "light weight to rebuild the tendon. See a doctor or physio if your fingers go numb or it hasn't "
              "improved in a few weeks.",
     "prevent": "Warm up before you hit balls, keep your grip pressure light, avoid digging into the turf with heavy "
                "fat shots, and build up practice time gradually. Strengthen your forearms with wrist curls and by "
                "squeezing a soft ball, and have a pro check your swing and grip size.",
     "time": "Most cases improve in 6 weeks to 3 months with rest and strengthening, though some take 6 months or "
             "more. Go back with short range sessions and easy swings once gripping no longer hurts."},

    {"id": "pitchers_elbow",
     "names": [r"tommy john", r"ulnar collateral ligament", r"little league elbow", r"pitcher's elbow",
               r"pitchers elbow", r"thrower's elbow", r"throwers elbow"],
     "weak": [r"ucl"],
     "need": [r"elbows?", r"ligaments?", r"tear\w*", r"tore", r"torn", r"surgery", r"pitch\w*", r"throw\w*", r"baseball",
              r"softball", r"rehab\w*", r"sprain\w*"],
     "infer": [[r"elbows?"], [r"pitch\w*", r"throw\w*", r"baseball", r"softball", r"little league"]],
     "what": "Elbow pain in pitchers is usually strain on the ulnar collateral ligament (UCL) on the inner elbow, "
             "or, in kids, little league elbow, an irritated growth plate. It comes from throwing too many pitches, "
             "too hard and too often, and a fully torn UCL needs Tommy John surgery to rebuild it.",
     "treat": "Stop throwing as soon as the inner elbow hurts and rest it, icing it after activity; young pitchers "
              "should see a doctor, since growth plate injuries need several weeks off. Come back with a gradual "
              "throwing program, and see a sports doctor for a pop, numbness in the ring and little fingers, or pain "
              "that keeps returning.",
     "prevent": "Follow pitch-count and rest-day limits, like MLB's Pitch Smart guidelines for kids, don't pitch for "
                "several teams at once, and take at least three months a year off from throwing. Good mechanics "
                "that use the legs and hips take load off the elbow, and kids should master the fastball and "
                "changeup before breaking balls.",
     "time": "Pitchers usually need 12 to 18 months to come back from Tommy John surgery, and position players "
             "about 6 to 9. Without surgery, a mild UCL sprain takes a few weeks to a few months, and little "
             "league elbow needs four to six weeks of no throwing, then a gradual return."},

    {"id": "jammed_finger",
     "names": [r"jam(med|ming|s)? (my|his|her|their|your|a|the) (\w+ )?(fingers?|thumbs?)", r"jammed (fingers?|thumbs?)",
               r"(fingers?|thumbs?) (got |was |is )?jammed", r"(sprained|sprain) (my |his |her |a )?(fingers?|thumbs?)",
               r"(finger|thumb) sprains?"],
     "infer": [[r"fingers?", r"thumbs?"], [r"basketball", r"volleyball", r"catch\w*", r"the ball", r"netball",
                                          r"handball", r"goalkeep\w*", r"keeper"]],
     "what": "A jammed finger is a sprain of a finger joint, usually the middle knuckle, when a ball hits the tip "
             "of the finger and pushes it back toward the hand. It's common in basketball, volleyball and catching "
             "sports, and the joint gets swollen, stiff and sore to bend.",
     "treat": "Ice it for 15 minutes a few times a day, keep your hand raised, and buddy-tape it to the finger next "
              "to it while it heals. Don't pull on it to pop it back. See a doctor if it looks crooked, you can't "
              "fully straighten the tip (a possible mallet finger), or the pain and swelling aren't easing after a "
              "few days, since it could be broken.",
     "prevent": "Keep your hands up and ready with your fingers spread and slightly bent, watch the ball all the way "
                "into your hands, and catch with soft hands rather than stiff, straight fingers. If a finger has "
                "been jammed before, buddy-tape it for games for a few weeks.",
     "time": "A mildly jammed finger usually feels better in one to two weeks, though some stiffness and swelling "
             "around the knuckle can last a few months. Most players keep playing with it buddy-taped once they "
             "can catch and grip without sharp pain.",
     "play": "Usually yes, once the worst swelling settles: buddy-tape it to the next finger and keep playing. Get "
             "an X-ray first if it looks bent, you can't straighten it, or the pain and swelling are still bad "
             "after a couple of days."},

    {"id": "ankle_sprain",
     "names": [r"(sprain\w*|rolled|rolling|roll|twist\w*|turned|turning|go over on|went over on|going over on) "
               r"(my |his |her |their |your |an |the )?(left |right |bad |weak )?ankles?", r"ankle (sprains?|injur\w*)",
               r"sprained ankles?", r"ankles? (rolled|twisted|turned|gave way|gave out|went over)",
               r"rolled ankles?", r"twisted ankles?"],
     "what": "A sprained ankle is a stretched or torn ligament, usually on the outside of the ankle, when the foot "
             "rolls inward. It's the most common sports injury, especially in basketball, soccer and volleyball, "
             "and causes swelling, bruising and pain when you put weight on it.",
     "treat": "For the first two days rest it, ice it for 15 to 20 minutes every few hours, wrap it with a "
              "compression bandage and keep it raised. Start gentle walking as soon as it allows, then ankle "
              "circles and balancing on one foot. See a doctor if you can't take four steps on it or the ankle bone "
              "itself is tender, since it could be broken.",
     "prevent": "Do balance training a few times a week, like standing on one foot or on a wobble board, and "
                "strengthen your calves with heel raises. Wear supportive shoes, warm up before games, and tape or "
                "brace an ankle you've sprained before, since an old sprain is the biggest risk for a new one.",
     "time": "A mild sprain usually heals in one to three weeks, a moderate one in three to six, and a severe tear "
             "can take three months or more. You're ready for sport once you can hop, jog and cut on it without "
             "pain, and taping it or wearing a brace for a few months makes rolling it again less likely.",
     "play": "Not until you can walk, jog, hop and change direction on it without pain, which takes one to three "
             "weeks for a mild sprain. Going back too soon is the main reason ankles get sprained again; when you "
             "return, tape it or wear a lace-up brace."},

    {"id": "swimmers_shoulder",
     "names": [r"swimmer's shoulder", r"swimmers shoulder"],
     "infer": [[r"shoulders?"], [r"swim\w*", r"freestyle", r"front crawl", r"backstroke", r"butterfly", r"laps"]],
     "what": "Swimmer's shoulder is pain at the front or top of the shoulder from overuse, usually irritated "
             "rotator cuff tendons getting pinched under the bone above them. It comes from thousands of overhead "
             "strokes, especially with a sudden jump in distance, a hand that crosses the midline as it enters the "
             "water, too little body roll, or always breathing to one side.",
     "treat": "Cut back your distance, skip paddles and butterfly for a while, and do more kick sets, icing the "
              "shoulder after swimming. Strengthen your rotator cuff and shoulder blade muscles with band "
              "exercises like external rotations and rows. See a physio if it hurts at night or hasn't eased in "
              "two weeks.",
     "prevent": "Increase your distance by no more than about 10% a week, rotate your body with each stroke, enter "
                "the water in line with your shoulder instead of crossing over, and breathe to both sides. Do band "
                "exercises for your rotator cuff and upper back two or three times a week.",
     "time": "Mild swimmer's shoulder often settles in two to six weeks with less distance and strengthening work, "
             "while more stubborn tendinitis can take two to three months. Build back up with shorter, easier sets "
             "and stop if the pain returns."},

    {"id": "rotator_cuff",
     "names": [r"rotator cuffs?( (tear|tears|injur\w*|strain|tendinitis|tendonitis|problems?))?", r"shoulder impingement"],
     "infer": [[r"shoulders?"], _OVERHEAD],
     "what": "The rotator cuff is the group of four small muscles and tendons that hold your upper arm in the "
             "shoulder socket. Overhead sports like baseball, tennis, volleyball and swimming strain it through "
             "repetition, causing a dull ache, pain lifting your arm overhead or behind your back, and pain lying "
             "on that side at night.",
     "treat": "Rest from throwing or overhead work for a week or two, ice the shoulder for 15 minutes after "
              "activity, then rebuild with band exercises like external rotations, rows and wall slides. See a "
              "doctor if your arm feels weak, you can't lift it, or the pain started with a pop or a fall, since "
              "that could be a tear.",
     "prevent": "Warm up your shoulder with bands before you throw or serve, strengthen your rotator cuff and upper "
                "back twice a week, and build up throwing or serving volume gradually. Technique that uses your "
                "legs and core takes load off the shoulder.",
     "time": "Rotator cuff tendinitis or a mild strain usually improves in two to six weeks of rest and rehab "
             "exercises. A partial tear can take a few months, and after surgery for a full tear it's about six "
             "months or more before full overhead sport."},

    {"id": "acl_tear",
     "names": [r"anterior cruciate( ligament)?", r"cruciate ligament", r"(tore|torn|tear|tearing|ruptured|blew out|blown) (my |his |her |their |an |the )?acls?"],
     "weak": [r"acl", r"acls"],
     "need": [r"knees?", r"ligaments?", r"tear\w*", r"tore", r"torn", r"injur\w*", r"surgery", r"reconstruction", r"rehab\w*",
              r"sprain\w*", r"physio\w*", r"brace", r"play\w*", r"sports?", r"games?", r"soccer", r"football", r"basketball",
              r"ski\w*", r"athletes?", r"recover\w*", r"heal\w*", r"mri", r"pivot\w*"],
     "what": "The ACL (anterior cruciate ligament) is the main ligament that keeps your shinbone from sliding "
             "forward and twisting under your thigh bone. It usually tears without contact, when you plant and "
             "pivot, cut sharply or land awkwardly from a jump; many people feel a pop, then the knee swells "
             "within hours and feels unstable.",
     "treat": "Ice it, keep it raised, use crutches if walking hurts, and see a doctor or sports physio soon; an "
              "exam and an MRI confirm a tear. Athletes who want to get back to cutting and pivoting sports usually "
              "have ACL reconstruction surgery followed by months of physio, while less active people often do "
              "well with rehab alone.",
     "prevent": "Injury-prevention warm-ups like FIFA 11+ cut ACL tears by about half: they train you to land "
                "softly with your knees over your toes rather than caving in, and to cut with bent knees. "
                "Strengthen your hamstrings, glutes and core and practice balance and landing drills; female "
                "athletes, who tear ACLs two to eight times more often, benefit most.",
     "time": "After ACL reconstruction, most athletes return to cutting and pivoting sports after 9 to 12 months, "
             "with straight-line jogging from about three to four months. Going back before nine months roughly "
             "doubles the risk of tearing it again, so passing strength and hop tests matters more than the date.",
     "play": "Not in sports with cutting, pivoting or jumping: a knee without an ACL tends to give way, which can "
             "damage the meniscus and cartilage. Some people return to straight-line activities like cycling or "
             "jogging after rehab, but most athletes need reconstruction and 9 to 12 months of rehab first."},

    {"id": "mcl_sprain",
     "names": [r"medial collateral( ligament)?"],
     "weak": [r"mcl", r"mcls"],
     "need": [r"knees?", r"ligaments?", r"tear\w*", r"tore", r"torn", r"injur\w*", r"surgery", r"rehab\w*", r"sprain\w*",
              r"brace", r"play\w*", r"sports?", r"games?", r"soccer", r"football", r"hockey", r"ski\w*", r"recover\w*",
              r"heal\w*", r"grade"],
     "what": "The MCL (medial collateral ligament) runs along the inner side of the knee and is usually sprained by "
             "a blow to the outside of the knee or a twist, common in soccer, football, hockey and skiing. It "
             "causes pain and swelling on the inner knee, and a bad sprain makes the knee feel loose.",
     "treat": "Ice it, wrap it and keep it raised, using crutches if walking hurts. Most MCL sprains heal without "
              "surgery: a hinged knee brace and physio to rebuild your quads and hamstrings are the usual "
              "treatment. See a doctor to grade the sprain and check the ACL and meniscus too.",
     "prevent": "Strengthen your quads, hamstrings and hips, practice landing and cutting with your knees over your "
                "toes, and use an injury-prevention warm-up like FIFA 11+. In contact sports, good tackling "
                "technique and a knee brace after an earlier sprain help.",
     "time": "A mild MCL sprain (grade 1) usually heals in one to three weeks, a partial tear (grade 2) in three "
             "to six weeks, and a complete tear (grade 3) in six weeks to three months, often in a brace."},

    {"id": "meniscus_tear",
     "names": [r"meniscus( tear| tears)?", r"menisci", r"torn cartilage in (my|his|her|the) knee"],
     "what": "The meniscus is a C-shaped pad of cartilage in the knee that cushions the joint. It tears when you "
             "twist with your foot planted, or with wear as you get older, causing pain on one side of the knee, "
             "swelling over a day or two, stiffness, and sometimes catching or locking.",
     "treat": "Rest, ice and a compression wrap help at first, and many small tears settle with physio to "
              "strengthen your thigh and hip muscles. See a doctor if the knee locks, gives way or stays swollen; "
              "tears that keep catching are trimmed or repaired with keyhole surgery.",
     "prevent": "Strengthen your quads, hamstrings and hips, warm up before you play, and practice cutting and "
                "landing with your knees bent and over your toes. Shoes with the right grip for the surface help, "
                "since studs that stick in the turf make twisting injuries more likely.",
     "time": "With physio alone many small tears settle in six to eight weeks. After surgery to trim the torn "
             "piece most people return to sport in four to six weeks, while a repair that stitches it takes "
             "three to six months."},

    {"id": "hamstring_strain",
     "names": [r"(pull\w*|strain\w*|tweak\w*|tore|tear|torn|hurt|injur\w*) (my |his |her |their |a |the )?hamstrings?",
               r"hamstrings? (strains?|pulls?|injur\w*|tears?)", r"pulled hamstrings?", r"strained hamstrings?",
               r"torn hamstrings?"],
     "what": "A pulled hamstring is a strain or tear in the muscles at the back of the thigh, usually while "
             "sprinting, kicking or stretching for a ball. You feel a sudden sharp pain or a pop at the back of "
             "the thigh, sometimes with bruising later, and it hurts to straighten the leg or run.",
     "treat": "Stop playing, then ice the back of your thigh for 15 to 20 minutes every few hours and wrap it for "
              "the first two days. Walk gently as soon as it allows, add easy stretches once they don't hurt, then "
              "strengthen with bridges and eventually Nordic curls before you sprint again. See a doctor if there's "
              "heavy bruising or you can't walk normally.",
     "prevent": "Nordic hamstring curls once or twice a week cut hamstring injuries by about half, the best-proven "
                "prevention there is. Warm up properly with leg swings and build-up sprints, strengthen your glutes "
                "too, and avoid sudden jumps in how much sprinting you do.",
     "time": "A mild hamstring strain usually takes one to three weeks, a moderate one four to eight weeks, and a "
             "severe tear three months or more. Go back only once you can sprint at full speed without pain, since "
             "hamstrings that return too early often tear again.",
     "play": _STRAIN_PLAY},

    {"id": "groin_strain",
     "names": [r"(pull\w*|strain\w*|tweak\w*|tore|tear|torn|hurt|injur\w*) (my |his |her |their |a |the )?groin",
               r"groin (strains?|pulls?|injur\w*|tears?)", r"pulled groin", r"adductor (strains?|injur\w*)"],
     "what": "A groin strain is a pulled muscle on the inner thigh (the adductors), common in soccer, hockey and "
             "other sports with kicking, skating and quick changes of direction. It causes sharp pain in the groin "
             "or inner thigh, especially when you bring your legs together or kick.",
     "treat": "Rest from running and kicking, ice the inner thigh for 15 to 20 minutes a few times a day for the "
              "first couple of days, and wrap it. Then do gentle adductor stretches and strengthening, like "
              "squeezing a ball between your knees and side-lying leg lifts, building up to Copenhagen planks "
              "before you play again.",
     "prevent": "Strengthen your adductors with Copenhagen planks and ball squeezes, which cut groin injuries by "
                "about 40% in soccer players, warm up with side shuffles and leg swings, and build up sprinting and "
                "kicking gradually after a break.",
     "time": "A mild groin strain usually heals in one to three weeks, a moderate one in four to six weeks, and a "
             "severe tear can take two to three months.",
     "play": _STRAIN_PLAY},

    {"id": "calf_strain",
     "names": [r"(pull\w*|strain\w*|tweak\w*|tore|tear|torn) (my |his |her |their |a |the )?calf( muscle)?",
               r"calf (strains?|pulls?|tears?|injur\w*)", r"pulled calf", r"tennis leg"],
     "what": "A calf strain is a pulled muscle in the back of the lower leg, often when you push off suddenly to "
             "sprint or lunge; in tennis it's called tennis leg. It feels like a sudden kick or snap in the calf, "
             "then hurts when you walk or rise onto your toes.",
     "treat": "Rest it, ice the calf for 15 to 20 minutes every few hours for the first two days, wrap it and keep "
              "it raised; a small heel lift in your shoe makes walking easier. Once it settles, start gentle calf "
              "stretches and heel raises, building up before you run again.",
     "prevent": "Do heel raises with straight and bent knees a few times a week, warm up with easy jogging and "
                "skipping before you sprint, and build up running gradually after a break.",
     "time": "A mild calf strain takes about one to three weeks, a moderate one four to six weeks, and a bad tear "
             "up to three months.",
     "play": _STRAIN_PLAY},

    {"id": "pulled_muscle",
     "names": [r"pulled (a|my) (\w+ )?muscle", r"(pull|pulling|strain|strained|tweak|tweaked) a muscle",
               r"pulled muscles?", r"muscle (strains?|pulls?)", r"strained muscles?"],
     "what": "A pulled muscle is a strain: muscle fibers stretched or torn, usually when the muscle is working hard "
             "while lengthening, like sprinting, kicking or lunging. It causes sudden pain, then tightness, "
             "weakness and sometimes bruising, most often in the hamstrings, groin, calf or lower back.",
     "treat": "Stop and rest it, ice it for 15 to 20 minutes every few hours for the first two days, wrap it and "
              "keep it raised. After that, gentle movement and light stretching help more than full rest, then "
              "strengthening before you go back to full speed. See a doctor for a pop with heavy bruising or if "
              "you can't put weight on it.",
     "prevent": "Warm up with 10 minutes of easy movement and dynamic stretches, build up training gradually, and "
                "strengthen the muscles you strain most; tired muscles strain more, so rest days and sleep matter "
                "too.",
     "time": "A mild strain usually heals in one to three weeks, a moderate one in four to eight weeks, and a "
             "severe tear can take three months or more. Go back once you can move at full speed without pain.",
     "play": _STRAIN_PLAY},

    {"id": "concussion",
     "names": [r"concuss\w*", r"head injur\w*", r"(hit|bang\w*|bump\w*|knock\w*|smack\w*|whack\w*) (my|his|her|their|your|the) head",
               r"(hit|struck|kicked|elbowed|kneed|bumped|knocked|smacked|whacked) (in|on) (the|my|his|her|their) head",
               r"(hit|knock|blow|bang|bump|ball) to (the|my|his|her|their) head", r"head (clash|clashes|butt)",
               r"(blow|knock|bump|hit) (to|on) the head", r"head (knock|knocks|collision|bump)"],
     "what": "A concussion is a brain injury caused by a blow to the head, or a hard jolt to the body, that shakes "
             "the brain. Signs include headache, dizziness, confusion, nausea, blurred vision, sensitivity to light "
             "and noise and feeling foggy, and you don't have to be knocked out to have one.",
     "treat": "Stop playing right away and don't go back that day: when in doubt, sit it out. Rest for a day or two "
              "with less screen time, then return to light activity as symptoms allow, and see a doctor. Go to the "
              "emergency room for repeated vomiting, a worsening headache, confusion, slurred speech or weakness.",
     "prevent": "Wear a properly fitted helmet where the sport uses one, learn safe technique like tackling with "
                "your head up and out of the contact, and strengthen your neck. Follow the rules on head contact, "
                "and never play on after a knock to the head, since a second hit before healing is far more "
                "dangerous.",
     "time": "Most concussions clear up in about one to four weeks, often sooner in adults and longer in kids and "
             "teens. Once symptoms are gone, players follow a step-by-step return-to-play plan over about a week, "
             "from light exercise to full contact, with a doctor's clearance.",
     "play": "No. Never play with a concussion or on the same day as a suspected one, since a second hit before the "
             "brain heals can cause a much worse injury. Return only after symptoms are gone and a doctor clears "
             "you, through a gradual return-to-play plan."},

    {"id": "turf_toe",
     "names": [r"turf toe"],
     "what": "Turf toe is a sprain of the big toe's main joint, when it's bent too far upward as you push off, "
             "common on artificial turf in football and soccer. The base of the big toe gets painful, swollen and "
             "stiff, especially when you push off or rise onto your toes.",
     "treat": "Rest it, ice it for 15 to 20 minutes a few times a day and keep your foot raised. Tape the big toe "
              "to limit how far it bends, and wear stiff-soled shoes or a carbon insert while it heals. See a "
              "doctor if you can't put weight on it or the swelling is severe.",
     "prevent": "Wear cleats or shoes with a stiffer sole, or add a carbon fiber insert, make sure they fit well, "
                "and tape your big toe if you've had turf toe before.",
     "time": "Mild turf toe usually settles in one to two weeks, a moderate sprain in two to six weeks, and a "
             "severe one can take two to three months."},

    {"id": "stress_fracture",
     "names": [r"stress fractures?", r"stress reactions?"],
     "what": "A stress fracture is a tiny crack in a bone from repeated impact rather than one big blow, most often "
             "in the shin, foot or heel of runners, dancers and jumpers. The pain is pinpoint, gets worse during "
             "activity and eases with rest, and the spot is tender to press.",
     "treat": "Stop running or jumping on it and see a doctor; an X-ray or MRI confirms it. Treatment is about six "
              "to eight weeks off impact, sometimes in a boot or on crutches, while you keep fit by swimming or "
              "cycling. Low calcium, vitamin D or not eating enough can be a cause, so get those checked.",
     "prevent": "Increase training by no more than about 10% a week, replace worn-out shoes, mix in low-impact "
                "cross-training, and eat enough calories, calcium and vitamin D. Pinpoint bone pain that builds "
                "during a run is a sign to rest early.",
     "time": "Most stress fractures heal in six to eight weeks, then you build back up to running over a few more "
             "weeks. Some spots, like the navicular in the foot or the top of the thigh bone, take longer and need "
             "closer follow-up."},

    {"id": "jumpers_knee",
     "names": [r"jumper's knee", r"jumpers knee", r"patellar tend\w*"],
     "infer": [[r"(below|under|beneath|bottom of) (the |my |his |her )?(knee ?caps?|patella)"]],
     "what": "Jumper's knee (patellar tendinitis) is pain in the tendon just below the kneecap from repeated jumping "
             "and landing, common in volleyball and basketball players. It hurts at the bottom of the kneecap when "
             "you jump, land, squat or climb stairs, often most at the start of activity.",
     "treat": "Cut back on jumping for a few weeks, ice below the kneecap after activity, and try a patellar strap. "
              "The best-proven treatment is loading the tendon slowly, with wall-sit holds and slow squats (on a "
              "decline board if you have one) most days, built up over weeks. See a physio if it lasts more than a "
              "month.",
     "prevent": "Build up jumping volume gradually, strengthen your quads, hips and calves, land softly with bent "
                "knees, and stretch your quads and hamstrings.",
     "time": "Mild jumper's knee often eases in a few weeks with less jumping and strengthening, but tendon pain "
             "that has built up for months usually takes three months or more of steady rehab."},

    {"id": "osgood_schlatter",
     "names": [r"osgood schlatter(s|'s)?", r"osgood's disease"],
     "what": "Osgood-Schlatter disease is a painful bump just below the kneecap in growing kids, usually 10 to 15, "
             "where the kneecap tendon pulls on the growth plate at the top of the shinbone during running and "
             "jumping sports. It's very common and causes no lasting harm.",
     "treat": "Ice the bump for 15 minutes after activity, cut back on running and jumping when it flares, and "
              "stretch the quads and hamstrings. A knee strap below the kneecap and pads for kneeling help, and "
              "kids can usually keep playing within the limits of the pain.",
     "prevent": "It comes with growth spurts, so it can't always be prevented, but regular quad and hamstring "
                "stretching, rest days, and not playing the same jumping sport all year make flare-ups less "
                "likely.",
     "time": "It usually goes away once the growth spurt is over, typically within 12 to 24 months, though the bump "
             "below the knee may stay.",
     "play": "Yes, most kids with Osgood-Schlatter can keep playing as long as the pain is manageable, with ice "
             "afterwards, quad stretches and less running and jumping on bad days. Playing on it does no lasting "
             "harm, and it goes away once they stop growing."},

    {"id": "severs_disease",
     "names": [r"sever's( disease)?", r"severs disease", r"calcaneal apophysitis"],
     "what": "Sever's disease is heel pain in growing kids, usually 8 to 14, where the Achilles tendon pulls on the "
             "growth plate at the back of the heel during running and jumping sports like soccer and basketball.",
     "treat": "Ice the heel after activity, put cushioned heel cups in their shoes, stretch the calves daily, and "
              "cut back on running when it flares. Supportive shoes help, and so does avoiding barefoot play and "
              "flat, thin-soled cleats.",
     "prevent": "Regular calf stretching, cushioned shoes or heel cups, and rest days during growth spurts make "
                "flare-ups less likely.",
     "time": "Flare-ups usually settle in a few weeks to a couple of months, and it goes away for good once the "
             "heel bone stops growing, typically by about 15.",
     "play": "Yes, kids can usually keep playing if the pain stays mild, with heel cups, calf stretches and ice "
             "afterwards. A week or two of rest is worth it when they're limping."},

    {"id": "dislocated_shoulder",
     "names": [r"dislocat\w* (my |his |her |their |a |the )?shoulders?", r"shoulder dislocat\w*",
               r"(popped|pop) (my |his |her )?shoulder out", r"shoulder (popped|pops|came) out"],
     "what": "A dislocated shoulder is when the top of the arm bone pops out of the shoulder socket, usually "
             "forward, from a fall on an outstretched arm or a hit with the arm raised, common in rugby, football, "
             "wrestling and skiing. It's very painful, the shoulder looks squared off, and you can't move the arm.",
     "treat": "Keep the arm still in the position that hurts least and go to an emergency room to have it put back, "
              "rather than letting a teammate try. Afterwards you'll wear a sling for a short time, then do physio "
              "to strengthen the rotator cuff and shoulder blade muscles.",
     "prevent": "Strengthen your rotator cuff and shoulder blade muscles, learn to fall and tackle safely, and after "
                "a first dislocation finish your rehab fully; a shoulder brace helps in contact sports.",
     "time": "Most people return to light activity in a few weeks and to contact or overhead sports in about three "
             "to four months, once strength and movement are back. Young athletes often dislocate it again, so "
             "some choose surgery to stabilize it."},

    {"id": "wrist_injury",
     "names": [r"(sprain\w*|broke|break|broken|fractur\w*) (my |his |her |their |a |the )?wrists?",
               r"wrist (sprains?|fractures?|injur\w*)", r"broken wrists?", r"sprained wrists?", r"scaphoid"],
     "infer": [[r"wrists?"], [r"fell", r"fall\w*", r"crash\w*", r"wip(e|ed) out"],
               [r"snowboard\w*", r"skat\w*", r"skateboard\w*", r"rollerblad\w*", r"bik\w*", r"cycl\w*", r"ski\w*",
                r"gymnastics", r"soccer", r"basketball", r"volleyball", r"football", r"rugby"]],
     "what": "Wrist injuries in sport usually come from falling on an outstretched hand, common in snowboarding, "
             "skating and cycling. A sprain stretches the ligaments, while a fracture often breaks the end of the "
             "forearm or the small scaphoid bone at the base of the thumb.",
     "treat": "Ice it, wrap it, keep it raised and rest it for a couple of days. Get an X-ray if it's very swollen, "
              "looks bent, you can't grip, or it's tender in the hollow at the base of the thumb, since a scaphoid "
              "fracture can feel like a sprain and heals badly if it's missed.",
     "prevent": "Wear wrist guards for snowboarding, skating and inline skating, which cut wrist injuries by about "
                "85%, and learn to fall by rolling rather than catching yourself on a straight arm.",
     "time": "A mild wrist sprain heals in one to two weeks and a moderate one in a few weeks, while a broken wrist "
             "usually spends about six weeks in a cast."},

    {"id": "thigh_bruise",
     "names": [r"charley horse", r"dead leg", r"(thigh|quad) (bruise|contusion)", r"bruised (my )?(thigh|quad)",
               r"corked (my )?thigh", r"cork(ed)? thigh"],
     "what": "A dead leg, or charley horse, is a deep bruise in the thigh muscle from a knee or a hard hit, common "
             "in soccer, rugby and football; in the US charley horse also means a sudden muscle cramp. The thigh "
             "gets sore, stiff and hard to bend for a few days.",
     "treat": "Ice it for 15 to 20 minutes every few hours for the first day or two, ideally with the knee bent to "
              "keep the muscle stretched, and wrap it. Avoid heat, massage and alcohol for the first 48 hours, "
              "which can make the bleeding worse, then start gentle stretching and walking.",
     "prevent": "Thigh pads help in contact sports, and so does keeping your knees and body under control in "
                "challenges. For cramps, drink enough, warm up and stretch your calves and thighs.",
     "time": "A mild thigh bruise usually settles in a few days to two weeks, a bad one in three to six weeks."},

    {"id": "hip_flexor",
     "names": [r"hip flexors?( strains?| injur\w*)?"],
     "what": "A hip flexor strain is a pulled muscle at the front of the hip, the muscles that lift your knee, "
             "from sprinting, kicking or sudden starts. It hurts at the front of the hip or groin when you lift "
             "your knee, kick or climb stairs.",
     "treat": "Rest from sprinting and kicking, ice the front of the hip for 15 to 20 minutes a few times a day "
              "for the first two days, then do gentle stretches like a kneeling lunge stretch and strengthening "
              "like straight-leg raises and bridges before you sprint again.",
     "prevent": "Warm up with leg swings and high knees, stretch your hip flexors after long sitting, and "
                "strengthen your hips and core.",
     "time": "Mild hip flexor strains usually heal in one to three weeks, more severe ones in four to six weeks or "
             "more.",
     "play": _STRAIN_PLAY},
]
