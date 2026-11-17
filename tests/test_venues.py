"""Venue x aspect answers (pybot/modules/venues.py): invented asks about parks, concerts, festivals,
theater, cinemas, film festivals and escape rooms, and near misses that must stay with other modules."""

import unittest

from pybot import Bot
from pybot.modules import venues

# (message, venue.aspect the reply must come from, a word the reply must contain)
CASES = [
    ("We're heading to Six Flags on Saturday. What should we pack?", "theme_park.bring", "sunscreen"),
    ("Taking the family to an amusement park next week. How do we avoid the long lines?", "theme_park.crowds",
     "opening"),
    ("When is the least crowded time of year to visit a theme park?", "theme_park.best_time", "weekdays"),
    ("Any ways to save money on theme park tickets?", "theme_park.cost", "online"),
    ("Is it weird to go to Universal Studios by myself?", "theme_park.alone", "single-rider"),
    ("What happens at Cedar Point if it rains?", "theme_park.weather", "poncho"),
    ("My nephew is 44 inches. Is he tall enough for most rides at an amusement park?", "theme_park.height",
     "inches"),
    ("Do theme parks have anything for wheelchair users?", "theme_park.access", "wheelchair"),
    ("What's the most intense ride at an amusement park?", "theme_park.thrill", "coaster"),
    ("Can my toddler go down the slides at a water park?", "water_park.kids", "toddlers"),
    ("Is a waterpark safe for young kids?", "water_park.kids", "life jacket"),
    ("Packing for a water park trip tomorrow, what do I need?", "water_park.bring", "swimsuit"),
    ("Are you allowed to bring your own food into a music festival?", "music_festival.food", "campsite"),
    ("First time camping at Glastonbury. What do I need to know about the tents?", "music_festival.camping", "tent"),
    ("How much does a ticket to Coachella usually cost?", "music_festival.cost", "Coachella"),
    ("Is going to a festival solo a bad idea?", "music_festival.alone", "solo"),
    ("How do you stay safe at a big music festival?", "music_festival.safety", "buddy"),
    ("Can I volunteer at a music festival to get in free?", "music_festival.volunteer", "shifts"),
    ("Should I wear earplugs at a rock concert?", "concert.hearing", "decibels"),
    ("Is it okay to go to a concert by myself?", "concert.alone", "alone"),
    ("Can I take photos with my phone at a concert?", "concert.photos", "phone"),
    ("Can a 6 year old go to a concert?", "concert.kids", "ear defenders"),
    ("How long does a typical concert last?", "concert.length", "headliner"),
    # "General admission or reserved seats, what's the difference?" is ent.stage_facts.general_admission's.
    ("Should I get seats or a standing ticket for a concert?", "concert.seats", "standing"),
    ("I've never been to a gig. What's it like?", "concert.first_time", "opening acts"),
    ("What is the largest concert crowd ever?", "concert.records", "Copacabana"),
    ("When are you supposed to clap during a musical?", "theater.applause", "curtain call"),
    ("Where should I sit for the best view at a Broadway show?", "theater.seats", "mezzanine"),
    ("Can you take pictures during a play?", "theater.photos", "intermission"),
    ("Is The Lion King musical OK for a 5 year old?", "theater.kids", "age"),
    ("What happens if I'm late to the theatre?", "theater.arrive", "Latecomers"),
    ("Where's the best place to sit in a movie theater?", "cinema.seats", "two-thirds"),
    ("Is it sad to go to the cinema alone?", "cinema.alone", "alone"),
    ("How do I get my short film into Sundance?", "film_festival.submit", "FilmFreeway"),
    ("Which film festival is the oldest?", "film_festival.history", "Venice"),
    ("Is there a dress code at Cannes?", "film_festival.dress", "black tie"),
    ("What is the top prize at the Cannes film festival?", "film_festival.awards", "Palme"),
    ("We booked an escape room for Friday night. How does it work?", "escape_room.how_it_works", "clues"),
    ("How long does an escape room take?", "escape_room.length", "60 minutes"),
    ("How many people do you need for an escape room?", "escape_room.group", "players"),
    ("Are escape rooms scary?", "escape_room.thrill", "horror"),
    ("Are virtual concerts free to watch?", "virtual_concert.cost", "free"),
    ("What do I need to watch an online concert?", "virtual_concert.bring", "internet"),
    ("Going to Six Flags tomorrow. Which rides should we do first?", "theme_park.rides", "headliners"),
    ("What's the best order to do the rides at an amusement park?", "theme_park.rides", "opening"),
    ("Are the parades and fireworks at Disney World worth staying for?", "theme_park.shows", "fireworks"),
    ("How do we get to the theme park, and is parking expensive?", "theme_park.getting_there", "parking"),
    ("Do amusement parks have lockers for our bags?", "theme_park.lockers", "lockers"),
    ("Can you leave a theme park and come back in later?", "theme_park.reentry", "re-entry"),
    ("I get motion sick easily. Can I still enjoy an amusement park?", "theme_park.motion_sick", "spinning"),
    ("What's the food like at Universal Studios?", "theme_park.food", "Butterbeer"),
    ("Should we buy our Cedar Point tickets online or at the gate?", "theme_park.tickets", "online"),
    ("We're going to Disney next month with the kids. When is the best time to go?", "theme_park.best_time", "weekdays"),
    ("We're planning a family vacation to Disney. How much does it cost?", "theme_park.cost", "$110"),
    ("I'm planning a trip to Disney. Is the park hopper worth it?", "theme_park.hopper", "same day"),
    ("We're going to Disney for a long weekend. How many days should we spend in the parks?", "theme_park.length",
     "3 to 5 days"),
    ("Heading to Universal next week. How do I avoid long lines?", "theme_park.crowds", "opening"),
    ("Is Saturday or Sunday better for an amusement park?", "theme_park.best_time", "Sunday"),
    ("What happens if I drop my phone on a roller coaster?", "theme_park.lost_items", "lost and found"),
    ("My mom doesn't like rides. What else is there to do at a theme park?", "theme_park.besides_rides", "shows"),
    ("How do roller coasters work without an engine?", "theme_park.how_it_works", "gravity"),
    ("Why do roller coasters give you butterflies in your stomach?", "theme_park.stomach", "weightless"),
    ("Is it rude to leave a play at intermission?", "theater.leave_early", "intermission"),
    ("Where should we eat before a Broadway show?", "theater.food", "pre-theater"),
    ("Can I sing along at a musical?", "theater.sing_along", "cast"),
    ("Do I need to speak Italian to enjoy the opera?", "theater.language", "surtitles"),
    ("How did Broadway get started?", "theater.history", "Times Square"),
    ("Is it okay to sing along at a concert?", "concert.sing_along", "chorus"),
    ("Can I leave a concert early to beat the traffic?", "concert.leave_early", "encore"),
    # a time word alone does not make it a live ask
    ("How early should I get to the amusement park this weekend?", "theme_park.arrive", "opening"),
    ("What should I bring to a water park this weekend?", "water_park.bring", "swimsuit"),
    ("Is it a good idea to go to an amusement park this weekend?", "theme_park.worth", "weekday"),
    ("When does Coachella usually happen?", "music_festival.when", "April"),
    ("What time of year is the Cannes film festival?", "film_festival.when", "May"),
    # the kind as a whole, named in the ask or pointed back to
    ("We're thinking about Coachella next year. Is it worth it?", "music_festival.worth", "lineup"),
    ("Why do so many people love going to concerts?", "concert.why_popular", "live"),
    ("My friend keeps asking me to see a musical. Are musicals worth the money?", "theater.worth", "matinee"),
    ("What are the benefits of going to a theme park with the family?", "theme_park.kids", "height"),
    ("Why are escape rooms so popular?", "escape_room.why_popular", "team"),
    ("I'm curious about podcasts. Why are they so popular?", "podcasts.why_popular", "commuting"),
    ("How much do video games usually cost these days?", None, None),
    ("I'm looking for a new video game to play. How much does it usually cost?", "video_games.cost", "$60"),
    ("How much do board games usually cost?", "board_games.cost", "Catan"),
    ("Are TV shows bad for toddlers?", "tv.kids", "hour a day"),
    ("How do I choose a good podcast to listen to?", "podcasts.choose", "episodes"),
    ("How do I pick a good movie for movie night?", "films.choose", "mood"),
]

# Asks other modules or entries answer, and words that only look like a venue.
NOT_VENUES = [
    "What should I wear to a theme park?",
    "What's the height requirement for most roller coasters?",
    "Which roller coaster is the fastest in the world?",
    "Is Lightning Lane worth paying for at Disney?",
    "What are the best rides at Disneyland for little kids?",
    "What do I need to bring to an arena concert?",
    "What time should I arrive at a concert if I have a standing ticket?",
    "How long do Broadway musicals usually run, and is there an intermission?",
    "Any strategy tips for beating an escape room?",
    "Are there any concerts near me this weekend?",
    "What time does the water park open today?",
    "Who is headlining Coachella this year?",
    "My son plays at the park every day. Is it safe?",
    "I want to set up a home theater. Which seats are best?",
    "Is gig work safe for college students?",
    "Is the school Christmas concert too long for a toddler?",
    "How long does the Diwali festival last?",
    "Should I save my photos as TIFF or JPEG?",
    "We're visiting Cannes next summer. Is it expensive?",
    "I'm afraid of heights. Should I go up the tower at the theme park?",
    "I'm learning to play a musical instrument. How long should I practice?",
    "What are some good theme parks for young kids?",
    "Which music festival is best for a first-timer?",
    "Can you recommend a water park for toddlers?",
    "I'm looking for a new TV show to watch. Is Netflix worth it?",
    "I want to buy a new TV. Is it worth getting OLED?",
    "I'm looking for a new movie to watch. Do you have any recommendations?",
    "Are there any good movies for kids?",
    "Is it worth buying a gaming chair?",
    "Can we bring our own food into Six Flags?",
    "We're going to Legoland with our 4 year old. Which rides are good for little kids?",
    "Why do movies cost so much to make?",
    "I'm going on a Disney cruise. What should I pack?",
    "I want to listen to Disney songs. Any recommendations?",
    "I'm moving to Universal City next month. Any tips?",
    "Is Disneyland busy right now?",
    "Who won the Palme d'Or this year?",
    "What are the dates for Glastonbury this year?",
    "What should I expect at the ballet?",
    "I'm going to the opera for the first time. Any tips?",
    "Can I bring snacks into the theater?",
]


class VenuesTest(unittest.TestCase):
    def test_cases(self):
        for msg, want, word in CASES:
            if want is None:
                continue
            got = Bot(seed=0).respond(msg)
            self.assertEqual((got.module, got.note), ("venues", want), msg + " -> " + got.text[:100])
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_near_misses_stay_away(self):
        for msg in NOT_VENUES:
            got = Bot(seed=0).respond(msg)
            self.assertNotEqual(got.module, "venues", msg + " -> " + got.note)

    def test_every_cell_is_short_and_named(self):
        venues._load()
        names = set(n for n, _ in venues.ASPECTS)
        for v in venues._VENUES:
            for aspect, cell in v["cells"].items():
                self.assertIn(aspect, names, v["id"])
                for text in ([cell] if isinstance(cell, str) else cell):
                    self.assertLess(len(text), 420, "%s.%s" % (v["id"], aspect))
            for aspect in v.get("elsewhere", ()):
                self.assertIn(aspect, names, v["id"])


if __name__ == "__main__":
    unittest.main()
