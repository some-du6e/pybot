"""Fallback topics: a pet that is scared, and pets in hot weather. Format in pybot/topics/__init__.py.

These answer the pet side of messages whose other words belong to another topic ("My puppy
is scared of the vacuum", "How do I keep my dog cool in this heat wave?"). The fallback's
subject signal (modules/fallback_rank.py) ranks pet topics first for "my dog", so these
need only the pet word and the worry.
"""

from .home_life import PET

TOPICS = [
    {"id": "pets.fear",
     "any": ["scared", "afraid", "frightened", "terrified", "fearful", "panic*", "shaking", "trembl*",
             "hides", "cowers", "cowering", "thunder*", "fireworks", "loud noise*"],
     "also": [PET],
     "not": ["i am afraid", "i am scared", "i am terrified", "i am frightened", "afraid that", "scared that",
             "afraid my", "scared my", "afraid it", "scared it", "afraid he", "afraid she", "scared he",
             "scared she"],
     "tip": ("Thunder, fireworks, the vacuum and visitors scare a lot of pets. Give them a quiet den to "
             "retreat to, mask noise with music or a fan, and stay calm yourself. Then pair the trigger "
             "with treats at a low level, like the vacuum off across the room, and move closer over days."),
     "ask": "What sets it off most?"},
    {"id": "pets.heat",
     "any": ["heat", "heat wave", "heatwave", "hot weather", "hot day*", "too hot", "so hot", "very hot",
             "heatstroke", "heat stroke", "overheat*", "hot car", "hot pavement", "stay cool", "cool down",
             "cool off", "keep him cool", "keep her cool", "keep them cool", "keep it cool", "keep cool",
             "keep my dog cool", "keep my cat cool", "keep my pet cool", "keep my puppy cool", "keep the dog cool"],
     "also": [PET],
     "not": ["in heat", "goes into heat", "heat cycle"],
     "tip": ("In hot weather, walk early or late in the day and test the pavement with your hand: if it's "
             "too hot to hold for 7 seconds, it's too hot for paws. Keep fresh water and shade around, offer "
             "a cooling mat or damp towel, and never leave a pet in a parked car, even briefly."),
     "ask": "Is there a cool spot indoors?"},
]
