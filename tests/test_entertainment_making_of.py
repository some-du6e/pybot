"""How famous films were made (knowledge/entertainment/making_of.py). Every message is invented.
ROUTES must reach the named entry; NEAR_MISSES share a title or trigger word (Titanic, gravity, dune,
avatar, jaws, 1917, voice, sound effects, cast, rating, smoke, trailer) but ask about history, science,
parties, trips, toys or the user's own life."""

import unittest

from pybot import Bot

ROUTES = [
    ("Just finished Avatar 2. How did they shoot the scenes under the ocean?", "ent.making_of.avatar_underwater"),
    ("How did they make the Na'vi in Avatar look so real?", "ent.making_of.avatar"),
    ("Rewatched Fellowship of the Ring. How were the hobbits made to look so short?", "ent.making_of.lotr_hobbits"),
    ("How did Peter Jackson film the huge battles in Lord of the Rings?", "ent.making_of.lotr"),
    ("Did Tom Cruise actually fly the plane in Top Gun Maverick?", "ent.making_of.top_gun"),
    ("We saw Oppenheimer in IMAX. Was the bomb test scene done with CGI?", "ent.making_of.oppenheimer"),
    ("Rewatched Titanic over the weekend. Did they really build a whole ship for the film?", "ent.making_of.titanic"),
    ("Was the spinning hallway in Inception a real set?", "ent.making_of.inception"),
    ("Were the crashes in Mad Max Fury Road done for real?", "ent.making_of.fury_road"),
    ("How did they film Gravity? It looked like real space.", "ent.making_of.gravity"),
    ("How do movies fake zero gravity scenes?", "ent.making_of.zero_gravity"),
    ("Was the shark in Jaws a real animal or a machine?", "ent.making_of.jaws"),
    ("How did they get lightsabers to glow before computers?", "ent.making_of.lightsabers"),
    ("How did they make the Death Star explode in the first movie?", "ent.making_of.star_wars"),
    ("How did Christopher Nolan make the black hole in Interstellar?", "ent.making_of.interstellar"),
    ("How was the rotating spaceship in 2001: A Space Odyssey filmed?", "ent.making_of.space_odyssey"),
    ("Was 1917 really filmed in one shot?", "ent.making_of.one_take"),
    ("How many years does it take to make an animated movie like Frozen?", "ent.making_of.pixar_time"),
    ("My daughter wants to know how Toy Story was made on computers.", "ent.making_of.toy_story"),
    ("Do Broadway singers ever lose their voice?", "ent.making_of.broadway_voice"),
    ("Was the truck flip in The Dark Knight real?", "ent.making_of.dark_knight"),
    ("How did they make it look like Spider-Man was swinging between buildings?", "ent.making_of.superhero_flying"),
    ("Is the Hulk CGI or is Mark Ruffalo actually in there?", "ent.making_of.hulk"),
    ("How did they make Hagrid look so huge next to Harry?", "ent.making_of.harry_potter"),
    ("How did the Wizard of Oz go from black and white to color?", "ent.making_of.wizard_of_oz"),
    ("Just saw Barbie. Were those pink houses real sets?", "ent.making_of.barbie"),
    ("My kids loved Dune. Were the giant sandworms real or computer-made?", "ent.making_of.dune"),
    ("How do they make the planets in The Mandalorian look real without going on location?",
     "ent.making_of.mandalorian"),
    ("Does Keanu Reeves do his own stunts?", "ent.making_of.own_stunts"),
    ("How do actors cry on cue?", "ent.making_of.cry_on_cue"),
    ("Who makes the sounds of footsteps in movies?", "ent.making_of.foley"),
    ("Do voice actors record together for cartoons?", "ent.making_of.voice_acting"),
    ("How did they make Robert De Niro look young in The Irishman?", "ent.making_of.de_aging"),
    ("How do they film car chases without hurting anyone?", "ent.making_of.car_chases"),
    ("How do actors make it look like they're really punching each other?", "ent.making_of.fight_scenes"),
    ("Does Joaquin Phoenix stay in character between takes?", "ent.making_of.method_acting"),
    ("How do they decide who gets cast as the lead in a big movie?", "ent.making_of.casting"),
    ("Who decides if a movie gets a PG-13 or an R rating?", "ent.making_of.ratings_board"),
    ("Why do cinemas play twenty minutes of trailers before the film starts?", "ent.making_of.trailers_before"),
    ("How do they get such close footage of animals in Planet Earth?", "ent.making_of.nature_documentary"),
    ("How do they train the dogs in movies to act?", "ent.making_of.animal_actors"),
    ("How do they make it snow in movies filmed in summer?", "ent.making_of.movie_weather"),
    ("Is the smoke on stage at concerts safe to breathe?", "ent.making_of.stage_fog"),
    ("How do bands use fire on stage without getting burned?", "ent.making_of.pyrotechnics"),
    ("What does a band do at soundcheck?", "ent.making_of.soundcheck"),
    ("How long did it take to make Coraline with stop motion?", "ent.making_of.stop_motion"),
    ("How are anime shows dubbed into English so the lips match?", "ent.making_of.dubbing"),
]

NEAR_MISSES = [
    "Why did the Titanic sink so fast?",
    "How did they find the Titanic wreck?",
    "How many people died on the Titanic?",
    "I watched a video about gravity in space. How does it work?",
    "How did Oppenheimer build the atomic bomb?",
    "Is Inception actually worth watching?",
    "How do sand dunes form in the desert?",
    "How do I change my avatar on Discord?",
    "How do shark jaws work?",
    "I'm flying to DC next week. How do they handle security lines?",
    "My daughter wants a Barbie Dreamhouse for Christmas. Is it worth it?",
    "How do I keep my voice healthy when I sing every night in my band?",
    "I want to learn sound effects for my YouTube videos. Where do I get them?",
    "How do I become a voice actor?",
    "What happened in Russia in 1917?",
    "How long is Toy Story?",
    "Is interstellar travel possible?",
    "How do I build my own lightsaber?",
    "How do I look younger without botox?",
    "I'm planning a trip to New Zealand to see Hobbiton. Is it worth it?",
    "We're flying to Orlando for the Harry Potter wizarding world. How do they handle the crowds?",
    "My son loves Star Wars. What should I make for his birthday party?",
    "How do I do different voices for characters when I read bedtime stories?",
    "Is body doubling a real thing for staying focused?",
    "How do I turn up the volume on my LED screen?",
    "Which Pixar movie would make a good movie night for a five-year-old?",
    "How do I add sound effects to my home movie?",
    "Is it safe to take my kids to a concert where people smoke?",
    "How do they set off the fireworks at Disney?",
    "Is PG-13 okay for my ten-year-old?",
    "How do I stay in character as a dungeon master?",
    "My daughter got cast in the school play. How can I help her learn lines?",
    "How do I park a camper trailer at a campsite?",
    "Is it better to watch anime dubbed or subbed?",
    "How do they get pictures of planet Earth from space?",
]


def note(msg):
    c = Bot(seed=1).respond(msg)
    return c.note or ""


class MakingOfTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        for msg, want in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_near_misses_stay_out(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith("ent.making_of."), note(msg))


if __name__ == "__main__":
    unittest.main()
