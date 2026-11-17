"""Task #142 sweep: invented entertainment asks (tests/probes_entertainment.py holds more) must reach
the entry for their facet, and near misses from other areas must stay away from the new rows."""

import unittest

from pybot import Bot
from tests.probes_entertainment import PROBES

# (message, knowledge entry id the reply must come from). Wordings differ from the probe file.
CASES = [
    # outings
    ("First time going to a stand-up comedy show tomorrow, what should I expect?", "ent.outings.comedy_expect"),
    ("How long do comedy club shows usually last?", "ent.outings.comedy_length"),
    ("If I sit in the front row will the comedian pick on me?", "ent.outings.comedy_crowd_work"),
    ("How do comics deal with hecklers?", "ent.outings.hecklers"),
    ("We're taking the kids to a magic show on Saturday. What is it like?", "ent.outings.magic_show"),
    ("I want to learn some easy card tricks to impress my friends.", "ent.outings.learn_magic"),
    ("How do magicians make a coin disappear?", "ent.outings.magic_secrets"),
    ("Is the circus still worth going to these days?", "ent.outings.circus"),
    ("What is Cirque du Soleil like?", "ent.outings.cirque_du_soleil"),
    ("Any strategy tips for beating an escape room?", "ent.outings.escape_room_tips"),
    ("We've never been to a drive-in theater. How does it work?", "ent.outings.drive_in_how"),
    ("What do we need to pack for the drive-in movie tonight?", "ent.outings.drive_in_bring"),
    ("Are there still arcades around?", "ent.outings.arcades"),
    ("Is a trampoline park okay for a 7th birthday party?", "ent.outings.trampoline_park"),
    ("Would bowling be a good first date?", "ent.outings.activity_first_date"),
    ("I'm terrified of roller coasters but my friends love them. How do I get over the fear?",
     "ent.outings.coaster_fear"),
    ("What's the height requirement for most roller coasters?", "ent.outings.coaster_height"),
    ("Which roller coaster is the fastest in the world?", "ent.outings.coaster_records"),
    ("Is Lightning Lane worth paying for at Disney?", "ent.outings.express_pass"),
    ("We're going to Legoland with our 4 year old. Which rides are good for little kids?",
     "ent.outings.rides_little_kids"),
    ("What do I need to bring to an arena concert?", "ent.outings.concert_bring"),
    ("What time should I arrive at a concert if I have a standing ticket?", "ent.outings.concert_arrive"),
    ("Which music festival is the most famous?", "ent.outings.biggest_music_festival"),
    ("What is the biggest festival in the world?", "ent.outings.biggest_festival_world"),
    ("There are so many music festivals. How do I choose my first one?", "ent.outings.pick_festival"),
    ("Can anyone attend the Toronto film festival?", "ent.outings.film_festival_tickets"),
    ("What are fun songs to sing at karaoke?", "ent.outings.karaoke_songs"),
    ("I want to try cosplay for the first time. Any tips?", "ent.outings.cosplay_start"),
    ("Any recommendations for shows to see in Vegas?", "ent.outings.vegas_shows"),
    ("Any ideas for cheap fun things to do this weekend?", "ent.outings.cheap_fun"),
    ("What's something fun to do on a Saturday night besides going to a bar?", "ent.outings.night_ideas"),
    # stage
    ("How long do Broadway musicals usually run, and is there an intermission?", "ent.stage.show_length"),
    ("Which play has been running the longest in the West End?", "ent.stage.longest_running"),
    ("How do people get discount Broadway tickets?", "ent.stage.cheap_tickets"),
    ("Is Wicked a good first musical?", "ent.stage.first_musical"),
    ("We got tickets to Hamilton! What should I know before we go?", "ent.stage.hamilton"),
    ("Am I allowed to bring snacks into the movie theater?", "ent.stage.food_in_theater"),
    ("What's a good opera for a beginner?", "ent.stage.first_opera"),
    # screen
    ("What does it mean when a movie is rated R?", "ent.screen.movie_ratings"),
    ("Can you explain what PG means for a film?", "ent.screen.movie_ratings"),
    ("What does the ESRB rating M mean on a video game?", "ent.screen.game_ratings"),
    ("How long are most movies these days?", "ent.screen.movie_length"),
    ("How long does it take to make a movie?", "ent.screen.make_a_movie_time"),
    ("Why are blockbuster movies so expensive to make?", "ent.screen.movie_budget"),
    ("When do the Academy Awards usually air?", "ent.screen.oscars_when"),
    ("Who votes for the Oscars?", "ent.screen.oscars_how"),
    ("What film has won the most Oscars?", "ent.screen.most_oscars"),
    ("Are the Golden Globes the same as the Oscars?", "ent.screen.globes_vs_oscars"),
    ("How can I become an extra in a movie?", "ent.screen.movie_extra"),
    ("What exactly does a movie producer do?", "ent.screen.producer"),
    ("I've had a bad day. Can you suggest a feel-good movie?", "ent.screen.feel_good"),
    ("Recommend me a sad movie for a good cry.", "ent.screen.sad_movies"),
    ("Any movie ideas to watch with my grandparents this Sunday?", "ent.screen.with_parents"),
    ("What's a good series my 14 year old and I could watch together?", "ent.screen.with_teens"),
    ("My daughter's having a slumber party. What movie should the girls watch?", "ent.screen.sleepover"),
    ("Snowed in this weekend. What should I binge?", "ent.screen.cozy_watch"),
    ("We're doing a movie marathon on Saturday. Any tips?", "ent.screen.movie_marathon"),
    ("Hulu or Netflix, which is better?", "ent.screen.streaming_compare"),
    ("Is Disney Plus or Netflix better for kids?", "ent.screen.streaming_compare"),
    ("Any movie ideas for a date night at home with my girlfriend?", "ent.screen.date_night_movie"),
    ("Is there a good reality show about cooking?", "ent.screen.reality_tv"),
    ("I want to cut the cord. How can I watch local channels without cable?", "ent.screen.live_tv_no_cable"),
    ("Which TV show has the most seasons?", "ent.screen.longest_tv"),
    ("Where can I read celebrity gossip?", "ent.screen.celebrity_news"),
    ("Is there any way to meet a famous actor?", "ent.screen.meet_celebrity"),
    ("How much do YouTubers earn?", "ent.screen.creator_pay"),
    ("What's Twitch and how does it work?", "ent.screen.twitch"),
    ("I'm addicted to Instagram reels. How do I quit scrolling?", "ent.screen.cut_back_scrolling"),
    # reading and listening
    ("Our book club needs a good book to read next. Any ideas?", "ent.reading.book_club_pick"),
    ("Any tips for hosting a book club for the first time?", "ent.reading.book_club_run"),
    ("My husband is not much of a reader. What book might hook him?", "ent.reading.reluctant_reader"),
    ("I want to read more books this year. How do I build the habit?", "ent.reading.habit"),
    ("I need a good beach read for my holiday.", "ent.reading.page_turners"),
    ("Can you suggest a fantasy series I can binge read?", "ent.reading.book_series"),
    ("Is listening to an audiobook the same as reading?", "ent.reading.audiobooks_count"),
    ("I've never listened to a podcast. Where should I start?", "ent.reading.podcast_start"),
    ("What podcasts are good for a road trip?", "ent.reading.podcasts_on_the_go"),
    ("Any good podcasts about history?", "ent.reading.history_podcasts"),
    # games
    ("What are good video games for a 6 year old?", "ent.games.young_kids"),
    ("Should I let my 9 year old play Fortnite?", "ent.games.fortnite_age"),
    ("Is Roblox safe for my 8 year old?", "ent.games.roblox_age"),
    ("Is Minecraft okay for kids?", "ent.games.minecraft_age"),
    ("Is Call of Duty appropriate for a 12 year old?", "ent.games.call_of_duty_age"),
    ("My wife is not a gamer. What's a good video game for beginners?", "ent.games.first_game"),
    ("Any good couch co-op games for two?", "ent.games.coop"),
    ("What video game has sold the most copies ever?", "ent.games.best_selling"),
    ("How do I get into retro gaming?", "ent.games.retro"),
    ("Can you recommend some cozy games for the Switch?", "ent.games.relaxing"),
    ("When was Mario created?", "ent.games.mario"),
    ("How much do professional esports players earn?", "ent.games.pro_gamer_pay"),
    ("I'm curious about virtual reality. Which headset should I get to start?", "ent.games.vr_headset"),
    ("We need a board game for just the two of us.", "ent.games.two_player_board"),
    ("What are good games for a large group of friends at a party?", "ent.games.big_group"),
    ("My son loves chess. What other strategy games would he like?", "ent.games.like_chess"),
    ("What are the rules of Catan?", "ent.games.catan"),
    ("Why does Monopoly take so long?", "ent.games.monopoly"),
    ("How do you play Uno?", "ent.games.uno"),
    ("How does scoring work in Scrabble?", "ent.games.scrabble"),
    ("How do you play the board game Clue?", "ent.games.clue"),
    ("How do you win at the board game Risk?", "ent.games.risk"),
    ("How do you play Ticket to Ride?", "ent.games.ticket_to_ride"),
    ("How do you play Codenames?", "ent.games.codenames"),
    ("Any tips for running a quiz night at the pub?", "ent.games.trivia_night"),
    ("Give me some quiz round ideas.", "ent.games.trivia_categories"),
    ("How do I host a board game night?", "ent.games.game_night_plan"),
    ("What food should I put out for poker night?", "ent.games.game_night_snacks"),
    # behind the scenes and how it works
    ("What actually happens backstage during a musical?", "ent.insider.backstage_theater"),
    ("What is a day on a movie set really like?", "ent.insider.film_set"),
    ("What are the biggest anime conventions?", "ent.insider.conventions"),
    ("First time at Comic-Con this summer. What should I pack?", "ent.insider.convention_bring"),
    ("How does the TikTok algorithm choose videos for me?", "ent.insider.feed_algorithms"),
    ("What's the business model of streaming services like Netflix?", "ent.insider.streaming_money"),
    ("How does the Billboard Hot 100 work?", "ent.insider.charts"),
    ("What does a game designer actually do?", "ent.insider.game_developer"),
    ("Who invented movies?", "ent.insider.first_movie"),
    ("What does MMORPG stand for?", "ent.insider.rpg_mmo"),
    ("How is a TV series different from a film?", "ent.insider.movie_vs_series"),
    # picks
    ("Who is the most famous superhero?", "ent.picks.superheroes"),
    ("Who are the best stand-up comedians?", "ent.picks.comedians"),
    ("Who is the greatest magician of all time?", "ent.picks.magicians"),
    ("My daughter finished Harry Potter. What books are similar?", "ent.picks.after_harry_potter"),
    ("Which streaming service has the biggest library of films?", "ent.picks.most_movies_service"),
    ("Is IMAX worth the extra money?", "ent.picks.imax"),
    ("Are movie tickets cheaper on Tuesdays?", "ent.picks.cheap_movie_days"),
    ("I never know what to watch next. How can I find good shows?", "ent.picks.discover_shows"),
    ("Can you recommend a good crime series?", "ent.picks.tv_by_genre"),
    ("What are some funny sitcoms to binge?", "ent.picks.tv_by_genre"),
    ("I need a new show. What's a good comedy show to watch?", "ent.picks.tv_by_genre"),
    ("What are the best Xbox games to play?", "ent.picks.games_by_platform"),
    ("Any fun phone games for a long flight?", "ent.picks.games_by_platform"),
    # facts
    ("What is the best movie of all time?", "ent.facts.highest_rated_movie"),
    ("Which movie is the highest grossing ever?", "ent.facts.highest_grossing_movie"),
    ("What's the best selling board game ever?", "ent.facts.best_selling_board_game"),
    ("How are Emmy winners picked?", "ent.facts.awards_how"),
    ("When are the Tony Awards held?", "ent.facts.awards_when"),
    ("Tell me about the Cannes Film Festival.", "ent.facts.film_festivals"),
    ("Going to TIFF for the first time. What should I expect?", "ent.facts.film_festival_first_time"),
    ("What is Valorant?", "ent.facts.games_what_is"),
    ("What is the Super Bowl halftime show?", "ent.facts.halftime_show"),
    ("What are the biggest K-pop groups?", "ent.facts.kpop_groups"),
    # more outings and screen
    ("Can we bring snacks into Universal Studios?", "ent.outings.theme_park_food"),
    ("Taking my toddler to the aquarium for the first time. Any tips?", "ent.outings.zoo_with_kids"),
    ("When are you supposed to clap at the symphony?", "ent.outings.symphony"),
    ("We have tickets to see the ballet. What should we expect?", "ent.outings.ballet"),
    ("What are fun activities to do with friends this weekend?", "ent.outings.group_activity"),
    ("What do I need to set up karaoke at home?", "ent.outings.karaoke_gear"),
    ("How do I start a vinyl record collection?", "ent.outings.vinyl_collecting"),
    ("What are the best rides at Cedar Point?", "ent.outings.best_rides"),
    ("How many days do you need at Disney World?", "ent.outings.disney_days"),
    ("Are VIP concert packages worth it?", "ent.outings.vip_tickets"),
    ("How much does a concert ticket usually cost?", "ent.outings.concert_ticket_cost"),
    ("How much is a Hulu subscription?", "ent.screen.streaming_prices"),
    ("How can I make movie nights at home feel like a real cinema?", "ent.screen.movies_at_home"),
    ("How do I spot misinformation online?", "ent.screen.fake_news"),
    # making films
    ("I'd love to start making short films with my phone. Any tips?", "ent.insider.make_films"),
    ("What does it take to become a movie director?", "ent.insider.become_director"),
    # films by qualifier and "something like X"
    ("Can you suggest some films set in New York?", "ent.movie_lists.set_in_new_york"),
    ("What are some good 90s movies?", "ent.movie_lists.decade_90s"),
    ("What are the most famous movie quotes?", "ent.movie_lists.quotes"),
    ("Who are the greatest film directors?", "ent.movie_lists.directors"),
    ("Can you recommend some Korean films?", "ent.movie_lists.korean"),
    ("What are some inspiring movies?", "ent.movie_lists.inspiring"),
    ("Any movies with a great plot twist?", "ent.movie_lists.plot_twist"),
    ("What are some good heist movies?", "ent.movie_lists.heist"),
    ("Any good films about space?", "ent.movie_lists.space"),
    ("Are there legal ways to stream films for free?", "ent.movie_lists.free_to_watch"),
    ("What are the best sites for movie reviews?", "ent.movie_lists.reviews"),
    ("Any ideas for a themed movie night?", "ent.movie_lists.movie_night"),
    ("Which movies are coming out soon?", "ent.movie_lists.upcoming"),
    ("Any films like Knives Out?", "ent.movie_lists.like_title"),
    ("I just finished Squid Game. What should I watch next?", "ent.movie_lists.like_title"),
]

# Near misses: the word that triggers a new row is used in another sense or another area.
NEAR_MISSES = [
    "Should I pack an extra jacket for the trip?",
    "What's the best musical instrument for a 7 year old to learn?",
    "My son plays video games for hours. How do I set limits?",
    "How tall do you have to be to ride in the front seat of a car?",
    "My daughter has her first game of soccer on Saturday. Any tips?",
    "I'm hosting a gluten-free dinner this weekend. Any recipe ideas?",
    "How do I relax before a big game?",
    "What's the risk of injury in the game of rugby?",
    "I have no clue how to play this game.",
    "Is it safe to drive in the snow to get to the movies?",
    "I'm going to Cannes next summer. Any travel tips?",
    "What's the biggest festival in Spain?",
    "Should I follow celebrity diets?",
    "How can I save money on YouTube Premium?",
    "Should I stop using my phone before bed?",
    "How do I show my mom I care about her?",
    "I have plans tonight but I feel sick. What should I do?",
    "My eye keeps twitching. Why?",
    "What's the release date of the new Avatar movie?",
    "I'm on a budget. Is it cheaper to stream movies or buy them?",
    "How do I console my daughter after a bad day at school?",
    "Should I switch my son to a new school?",
    "My house is a circus with three kids. How do I get organized?",
    "I want to read more about the history of Rome.",
    "Is Disney World or Universal better for little kids?",
    "What does a producer do in a food chain?",
    "I'm looking for a new watch. Where can I find good ones?",
    "I want a good watch for my teenage son.",
    "I'm buying my wife a watch for our anniversary. Any ideas?",
    "What's the best convention for nurses to attend?",
    "My record player won't start. How do I fix it?",
    "We're having a picnic at the park. What food should we bring?",
    "My daughter wants to join the school orchestra. Any tips?",
    "How do I read the charts in my math homework?",
    "How can I digitize old movies from VHS tapes?",
    "I'm visiting Cannes next month. Tell me about the city.",
    "lol what is this?",
    "Is ballet good exercise for adults?",
    "Are there long lines at the cinema on Fridays?",
    "What shorts should I wear to the movies?",
    "Who is the director of the movie Titanic?",
    "What should I watch with friends? Something like a comedy?",
    "How do I turn on subtitles for movies on Netflix?",
    "I would like to watch something on Wednesday.",
]

# Camera film and plastic film are not the movies (senses.SENSES "film films").
FILM_SENSES = [
    "Where can I get my film developed?",
    "Is it worth shooting on 35mm film?",
    "Should I buy cling film or foil?",
]

# A trigger stem must not match a longer word that only shares its letters (senses.PREFIX_EXCEPTIONS).
PREFIX_SENSES = [
    ("Can you recommend a good thriller to watch tonight?", "sports.extreme_sports", False),
    ("I love a thrill. What extreme sports should I try?", "sports.extreme_sports", True),
]


# "Popular right now" with a genre gets that genre's trends row (pybot/trends/entertainment.py).
TREND_CASES = [
    ("Which horror films have been big lately?", "media.horror_movies"),
    ("What action movies are trending?", "media.action_movies"),
    ("Any popular rom-coms lately?", "media.romance_movies"),
    ("What kids movies are popular right now?", "media.animated_movies"),
    ("What sitcoms are popular these days?", "media.tv_comedy"),
    ("Which fantasy series are trending right now?", "media.tv_scifi"),
    ("What detective shows are popular lately?", "media.tv_crime"),
    ("What reality shows are trending?", "media.reality_tv"),
    ("What games are popular for kids lately?", "media.kids_games"),
    ("What movies are popular right now?", "media.movies"),
    ("What's a popular show right now?", "media.tv"),
]


class EntertainmentSweep(unittest.TestCase):
    def test_genre_trends(self):
        bot = Bot(seed=3)
        for msg, want in TREND_CASES:
            bot.reset()
            got = bot.respond(msg)
            self.assertEqual((got.module, got.note), ("trends", want), msg)

    def test_cases_reach_their_entry(self):
        bot = Bot(seed=3)
        for msg, want in CASES:
            bot.reset()
            got = bot.respond(msg)
            self.assertEqual((got.module, got.note), ("knowledge", want), msg + " -> " + got.text[:120])

    def test_near_misses_stay_away(self):
        bot = Bot(seed=3)
        for msg in NEAR_MISSES:
            bot.reset()
            got = bot.respond(msg)
            note = got.note or ""
            self.assertFalse(note.startswith(("ent.outings.", "ent.stage.", "ent.screen.", "ent.reading.",
                                              "ent.games.", "ent.insider.", "ent.picks.", "ent.facts.",
                                              "ent.movie_lists.")),
                             msg + " -> " + note)
        for msg in FILM_SENSES:
            bot.reset()
            note = bot.respond(msg).note or ""
            self.assertFalse(note.startswith(("ent.", "media.")), msg + " -> " + note)

    def test_prefix_senses(self):
        bot = Bot(seed=3)
        for msg, note, same in PREFIX_SENSES:
            bot.reset()
            self.assertEqual(bot.respond(msg).note == note, same, msg)

    def test_probes_are_answered_briefly(self):
        bot = Bot(seed=3)
        for msg in PROBES:
            bot.reset()
            text = bot.reply(msg)
            self.assertTrue(text and len(text) < 700, msg)


if __name__ == "__main__":
    unittest.main()
