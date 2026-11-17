"""Where to learn a named programming language ("I'm looking for resources for learning Python"): a few
real courses, a book or reference, and the habit that matters. With no language named, "how do I learn
to code" stays with technology/programming.py and "resources to learn coding" with the lists row
edu.coding_resources."""

_LANGUAGES = (
    (("python",),
     "Great ways to learn Python are the free official tutorial at python.org, Automate the Boring Stuff with "
     "Python (free to read online), Harvard's CS50P on edX and Python for Everybody on Coursera, with Codecademy's "
     "Learn Python for hands-on practice. Pick one, code a little every day and build a small project, like a quiz "
     "game."),
    (("javascript", "js"),
     "For JavaScript, freeCodeCamp's JavaScript course and The Odin Project are free and project-based, "
     "javascript.info is an excellent free tutorial, and MDN Web Docs is the go-to reference. Build small things in "
     "the browser as you go, like a to-do list or a quiz."),
    (("java",),
     "For Java, the University of Helsinki's free Java Programming MOOC is excellent, Codecademy's Learn Java is good "
     "for interactive practice, and 'Head First Java' is a friendly book. Start with small console programs, then "
     "build a simple game."),
    (("sql",),
     "For SQL, start with the free interactive lessons at SQLBolt and Khan Academy's SQL course, then Mode's SQL "
     "tutorial or Codecademy's Learn SQL. Practice by querying a real dataset, for example in SQLite or Google "
     "BigQuery's free sandbox."),
    (("html", "css", "web development", "web design", "front end", "frontend"),
     "For web development, The Odin Project and freeCodeCamp are free, project-based paths through HTML, CSS and "
     "JavaScript, and MDN Web Docs is the best reference. Build and publish a simple personal site early, for "
     "example on GitHub Pages."),
)
_NAMES = sorted(set(w for names, _ in _LANGUAGES for w in names))


def _resources(turn, ctx):
    for names, text in _LANGUAGES:
        if any(turn.has(n) for n in names):
            return text
    return _LANGUAGES[0][1]


ENTRIES = [
    {"id": "education.resources.coding_language",
     "any": _NAMES,
     "also": [["resource", "resources", "course", "courses", "tutorial", "tutorials", "books", "book", "websites",
               "website", "sites", "platform", "platforms", "learn", "learning", "study", "teach myself", "classes",
               "class"],
              ["looking for", "recommend", "recommendation", "recommendations", "suggest", "suggestions", "where",
               "what", "best", "good", "any", "how", "start", "begin", "beginner", "beginners"]],
     "not": ["get a job", "find a job", "jobs", "salary", "difference", "versus", "vs", "or javascript", "or python", "or java", "install",
             "error", "bug", "debug", "snake", "snakes", "coffee", "my son", "my daughter", "my kid", "my child",
             "kids"],
     "answers": [_resources],
     "ask": "What would you like to build?"},
]
