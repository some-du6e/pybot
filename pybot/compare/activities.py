"""Activity pairs (task #77): paddling boats, snorkeling and scuba, running surfaces, Pilates
styles and mind-body practices (lifting sports are in health_fitness.py). The rows themselves are in pybot/knowledge/sports/."""

PAIRS = [
    {"id": "activity.canoe_kayak",
     "sides": [["canoe", "canoes", "canoeing"], ["kayak", "kayaks", "kayaking"]],
     "answer": "In a kayak you sit low with your legs out in front and use a double-bladed paddle, so it's faster "
               "and easier to handle alone. A canoe is an open boat where you kneel or sit on a raised seat with a "
               "single-bladed paddle, usually two to a boat, and it carries more gear for lake trips."},
    {"id": "activity.kayak_paddleboard",
     "sides": [["kayak", "kayaks", "kayaking"],
               ["paddleboard", "paddle board", "paddleboarding", "paddle boarding", "sup", "stand up paddleboarding"]],
     "answer": "A kayak is more stable, faster over distance and keeps you drier, with room for gear, so it suits "
               "longer trips and choppy water. A paddleboard is a bigger balance and core workout, simpler to carry "
               "and store if inflatable, and more fun for swimming breaks, but it's slower and catches the wind."},
    {"id": "activity.snorkel_scuba",
     "sides": [["snorkeling", "snorkelling", "snorkel"], ["scuba", "scuba diving", "diving"]],
     "answer": "Snorkeling is floating at the surface with a mask, snorkel and fins, looking down at shallow reefs: "
               "no training needed and almost free. Scuba diving uses a tank of air so you can stay down for an hour "
               "at up to 18 meters (60 feet) after a three-to-four-day certification course."},
    {"id": "activity.sit_on_top_sit_inside",
     "sides": [["sit on top", "sit on tops", "sit on top kayak"], ["sit in", "sit inside", "sit in kayak", "sit inside kayak"]],
     "answer": "Sit-on-top kayaks are wide, stable and easy to climb back onto, so they're best for beginners, warm "
               "water and fishing. Sit-inside kayaks keep you drier and warmer and are faster for touring, but "
               "they're harder to re-enter after a capsize."},
    {"id": "activity.trail_road_running",
     "sides": [["trail running", "trail runs", "trail run", "trails"], ["road running", "road runs", "road run", "roads", "pavement"]],
     "also": [["run", "running", "runner", "runners", "jog", "jogging"]],
     "answer": "Trail running is slower and harder on your stabilizing muscles, with climbs, roots and rocks, but "
               "it's softer underfoot and easier on your joints, so judge it by time rather than pace. Road "
               "running is steady and fast, better for training for races, and needs cushioned road shoes."},
    {"id": "activity.treadmill_outdoor_running",
     "sides": [["treadmill", "treadmills"], ["outside", "outdoors", "outdoor", "on the road", "on the street", "on pavement"]],
     "also": [["run", "running", "runner", "runners", "jog", "jogging"]],
     "answer": "A treadmill is easier on your joints, steady and safe in any weather, and a 1% incline makes it feel "
               "closer to running outside. Running outdoors works more balancing muscles, handles hills and wind, "
               "and is usually more interesting, so many runners mix both."},
    {"id": "activity.mat_reformer_pilates",
     "sides": [["mat", "mat pilates", "mat class", "mat classes"], ["reformer", "reformer pilates", "reformer class",
                                                                   "reformer classes"]],
     "also": [["pilates"]],
     "answer": "Mat Pilates uses your body weight on a thick mat, so it's cheap, portable and great for learning the "
               "basics. Reformer Pilates adds a sliding carriage with springs for adjustable resistance and support, "
               "which makes it more intense and varied but usually means studio classes at $30 to $60 each."},
    {"id": "activity.tai_chi_yoga",
     "sides": [["tai chi", "taichi"], ["yoga"]],
     "answer": "Tai chi is done standing, moving slowly and continuously through a flowing sequence, which makes it "
               "great for balance and gentle enough for almost anyone. Yoga holds poses on a mat, standing, seated "
               "and lying down, so it builds more flexibility and strength, with styles from gentle to very "
               "intense."},
]
