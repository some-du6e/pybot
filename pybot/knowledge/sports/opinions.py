"""Opinion cells: "Who's your favorite basketball player?", "Do you have a favorite rugby team?",
"What do you think of cricket?". A friendly pick with one reason, then the question back.
`fav_player`, `fav_team` and `take` (the sport itself); olympics has `fav_event`. Sports
without a cell get their goat, teams or overview cell with a short lead (pybot/modules/sports.py).
Keep picks to settled greats and stable facts, never "current champion" claims."""

SPORTS = [
    {"id": "basketball",
     "fav_player": "Michael Jordan is my pick: six titles, six Finals MVPs and a will to win nobody has matched. For "
                   "today's game, it's hard not to love watching Stephen Curry, whose shooting changed how basketball "
                   "is played. Who's your favorite?",
     "fav_team": "I'd go with the Golden State Warriors of the Stephen Curry years for the joy of watching them move "
                 "the ball, though the Boston Celtics and Los Angeles Lakers, with the most titles, are the classic "
                 "choices. Which team do you root for?",
     "take": "I think it's one of the most exciting sports there is: it's fast, high-scoring and often decided in the "
             "last minute, and all you need to play is a ball and a hoop. Do you play, or mostly watch?"},
    {"id": "soccer",
     "fav_player": "Lionel Messi is my pick: eight Ballon d'Or awards, the 2022 World Cup with Argentina and dribbling "
                   "that looks effortless, with Cristiano Ronaldo and Pele close behind for many fans. Who's your "
                   "favorite?",
     "fav_team": "Barcelona's passing teams of the Messi years were the most fun I can think of to watch, though Real "
                 "Madrid, with the most European Cups, is the giant of the club game. Which team do you support?",
     "take": "I love it: it's the world's game, simple enough to play anywhere with a ball, and one goal can decide a "
             "whole match, so every attack feels tense. The World Cup is the biggest event in sport. Do you play or "
             "follow a team?"},
    {"id": "american_football",
     "fav_player": "Tom Brady is the easy pick: a record seven Super Bowl titles and comebacks like the 28-3 rally "
                   "against Atlanta. Patrick Mahomes is the most fun to watch today. Who's your "
                   "favorite?",
     "fav_team": "Hard to pick one, but the Green Bay Packers are a great story, owned by their fans and winners of the "
                 "first two Super Bowls, and the Kansas City Chiefs of the Mahomes era are a joy to watch. Which team "
                 "do you root for?",
     "take": "I think it's a great sport to watch: every play is a little set piece of strategy, and the Super Bowl is "
             "the biggest night on the American sports calendar. Do you have a team?"},
    {"id": "baseball",
     "fav_player": "Babe Ruth is my pick for what he did to the game, and Shohei Ohtani, who pitches like an ace and "
                   "hits like a slugger, is the most remarkable player in a century. Who's your favorite?",
     "fav_team": "The New York Yankees, with the most World Series titles, are the giant, but the Chicago Cubs' 2016 "
                 "title after 108 years is my favorite story in the sport. Which team do you follow?",
     "take": "I love its slow build: a game can turn on one pitch, and the stats and history give every at-bat a "
             "story. A summer afternoon at the ballpark is hard to beat. Do you play or watch?"},
    {"id": "hockey",
     "fav_player": "Wayne Gretzky is my pick, with records like 2,857 points that may never be broken, and Connor "
                   "McDavid is the most thrilling skater today. Who's your favorite?",
     "fav_team": "The Montreal Canadiens, with a record 24 Stanley Cups, have the richest history, and Original Six "
                 "rivalries like Bruins against Canadiens are what I'd pick to watch. Which team do you cheer for?",
     "take": "I think it's the most exciting sport to see live: it's fast and physical, and the puck can change ends "
             "in seconds. Do you play or follow a team?"},
    {"id": "tennis",
     "fav_player": "Roger Federer is my pick for the most graceful game ever, though Novak Djokovic, with the most "
                   "men's Grand Slam titles, and Rafael Nadal, with 14 French Opens, have strong cases too. Who's your "
                   "favorite?",
     "take": "I love it: it's one on one with no teammates to hide behind, and a match can swing on a handful of "
             "points. The four Grand Slams, Wimbledon above all, are the highlights. Do you play?"},
    {"id": "golf",
     "fav_player": "Tiger Woods is my pick: 15 majors and a stretch in 2000 and 2001 when he held all four at once. "
                   "Today Scottie Scheffler is the one to watch. Who's your favorite?",
     "take": "It's a lovely game: a walk outdoors with a challenge you can never quite master, and handicaps let "
             "players of any level compete together. Do you play?"},
    {"id": "cricket",
     "fav_player": "Sachin Tendulkar is my pick, with a record 100 international centuries, and Virat Kohli is the "
                   "great of the modern game. Who's your favorite?",
     "fav_team": "Australia has the best record, with six men's World Cups, but nobody matches India's passion for "
                 "the game. Which team do you follow?",
     "take": "I love its variety: a five-day Test is a slow, tactical chess match, while a T20 is three hours of "
             "fireworks. Do you play or follow a team?"},
    {"id": "rugby",
     "fav_player": "Jonah Lomu is my pick for sheer impact, and Richie McCaw, who captained the All Blacks to two World "
                   "Cups, for greatness. Who's your favorite?",
     "fav_team": "New Zealand's All Blacks, with the haka and the best win record in the sport, are the obvious pick, "
                 "though South Africa has won a record four World Cups. Which team do you support?",
     "take": "I love its mix of power and teamwork, and the respect between players and referees. A Six Nations "
             "weekend or a World Cup is a great place to start watching. Do you play or watch?"},
    {"id": "formula1",
     "fav_player": "Ayrton Senna is my pick for his raw speed and his duels with Alain Prost, and Lewis Hamilton and "
                   "Michael Schumacher share the record of seven world titles. Who's your favorite driver?",
     "fav_team": "Ferrari is the romantic pick, the oldest and most successful team in Formula 1, and McLaren and "
                 "Mercedes have the great modern eras. Which team do you support?",
     "take": "I love the mix of driver skill, engineering and strategy, where a pit stop or a tire call can win the "
             "race. Monaco and Silverstone are classic weekends to watch. Do you follow a team?"},
    {"id": "boxing",
     "fav_player": "Muhammad Ali is my pick, for his speed, his showmanship and fights like the Rumble in the Jungle, "
                   "with Sugar Ray Robinson often called the best pound for pound. Who's your favorite?",
     "take": "It's raw and dramatic, one on one with nowhere to hide, and a fight can turn on a single punch. "
             "Training like a boxer is one of the best workouts there is, too. Do you watch or train?"},
    {"id": "mma",
     "fav_player": "Georges St-Pierre and Jon Jones are most often named the best ever, and Khabib Nurmagomedov, who "
                   "retired unbeaten at 29-0, is my favorite to rewatch. Who's yours?",
     "take": "It's the most complete combat sport, mixing striking, wrestling and submissions, so anyone can win in "
             "many ways. Do you watch or train?"},
    {"id": "olympics",
     "fav_event": "Gymnastics is my pick for the drama of a single routine, with the men's 100 m final a close second, "
                  "ten seconds that stop the world. Which events do you love watching?",
     "take": "I love the Olympics: nearly every country together, sports you only see every four years and stories "
             "like Usain Bolt's or Simone Biles'. Do you prefer the Summer or the Winter Games?"},
]
