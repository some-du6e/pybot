"""Reading as a hobby ("I'm looking for a new book to read. <ask>?"): using the library (e-books,
holds and interlibrary loan, renewals and fines, what else it offers), finding books you'll like,
famous authors, the best-selling books, and one pick for a singular genre ask ("What's a good
mystery?"). Plural list asks ("What are some good fantasy books?") are the examples module's rows
in pybot/knowledge/lists/hobbies.py; a list answer to a singular ask lost on dev
(docs/generalization.md), so the picks lead with one book and why."""

# A singular ask for one book: plural or list cues leave it to the examples rows.
_ONE = [["book to read", "a book", "a new book", "the book", "novel", "a good read", "audiobook", "to read",
         "read next", "reading", "book recommendation*", "book club"]]
_NOT_ONE = ["books", "novels", "series", "authors", "writers", "list", "some", "a few", "options", "kids", "children",
            "toddler*", "write", "writing", "movie*", "film*", "show", "shows", "tv", "podcast*", "game*", "song*",
            "music", "genre*", "award*", "prize*"]

ENTRIES = [
    {"id": "hobbies.reading.library_ebooks",
     "any": ["e books from the library", "ebooks from the library", "borrow e books", "borrow ebooks",
             "borrow audiobooks", "borrow an e book", "borrow an ebook", "library e books", "library ebooks",
             "library audiobooks", "library app*", "libby", "overdrive", "hoopla", "digital library",
             "free e books", "free ebooks", "free audiobooks", "e books for free", "ebooks for free",
             "audiobooks for free", "library books on my kindle", "library books on kindle",
             "kindle books from the library", "read library books on", "library books on my phone"],
     "not": ["write", "publish", "self publish", "sell my", "pirat*", "torrent*"],
     "answers": ["Yes: most public libraries lend e-books and audiobooks free through the Libby app, and many also "
                 "offer Hoopla, which has instant borrows with no waitlist. Sign in with your library card, borrow and "
                 "read right in the app, or in the US send books to a Kindle. Loans return themselves when they end, so "
                 "there are never late fees."]},
    {"id": "hobbies.reading.library_holds",
     "any": ["place a hold", "put a hold", "hold on a book", "reserve a book", "request a book", "book is checked out",
             "books are checked out", "always checked out", "waitlist", "wait list", "library does not have",
             "library does not carry", "my library has no", "interlibrary loan", "inter library loan",
             "suggest a purchase", "request a purchase", "long wait", "waiting list"],
     "also": [["library", "libraries", "librarian", "book", "books", "libby", "e book*", "ebook*", "audiobook*"]],
     "answers": ["If a book is checked out, place a hold online, in the app or at the desk, and the library will email "
                 "you when it's your turn. If your library doesn't own it, ask for an interlibrary loan, which borrows it "
                 "from another library for free or a small fee, or fill in the 'suggest a purchase' form, since many "
                 "libraries buy requested titles."]},
    {"id": "hobbies.reading.library_loans",
     "any": ["renew", "renewing", "renewal", "late fee*", "overdue", "fines", "fined", "how long can i keep",
             "how long can i borrow", "loan period", "due date", "return a book late", "returned late", "lost a library",
             "lost my library", "lost book", "damaged a library", "how many books can i"],
     "also": [["library", "libraries", "librarian", "book", "books"]],
     "not": ["passport", "license", "licence", "car", "parking", "tax", "subscription", "visa"],
     "answers": ["Most libraries lend books for two or three weeks and let you renew online, in the app or by phone, "
                 "usually two or three times unless someone is waiting for the book. Many have dropped late fines "
                 "altogether; where they remain, they're often a few cents a day, and a lost or damaged book is billed "
                 "at its replacement cost."]},
    {"id": "hobbies.reading.library_offers",
     "any": ["what does the library offer", "what do libraries offer", "what can i do at the library",
             "library services", "services at the library", "besides books", "other than books", "library offer*",
             "libraries offer", "use the library", "using the library", "use my library", "use my local library",
             "make the most of my library", "most out of my library", "most out of the library", "library events",
             "library programs", "library card get me", "do with a library card", "can i get at the library",
             "borrow from the library"],
     "also": [["library", "libraries", "librarian"]],
     "answers": ["Besides books, most public libraries lend e-books, audiobooks, movies and music, offer free streaming "
                 "through Kanopy and Hoopla, and give free access to databases, language apps and sometimes museum "
                 "passes, tools or board games. They also run book clubs, author talks, classes and story times, and "
                 "have free Wi-Fi, computers, printing and quiet study rooms."]},
    {"id": "hobbies.reading.find_books",
     "any": ["find books", "find new books", "find a good book", "find good books", "discover new books",
             "discover books", "books i will like", "books i would like", "book i will like", "book i would like",
             "what to read next", "find my next book", "my next read", "choose a book", "pick a book", "picking books",
             "choosing books", "find something to read", "find something good to read", "book recommendations app",
             "apps for book recommendations", "websites for book recommendations"],
     "not": ["kids", "children", "son", "daughter", "student*", "class", "school", "textbook*", "cheap", "buy",
             "sell", "used books"],
     "answers": ["Try Goodreads or StoryGraph, which suggest books based on ones you rate, and search 'books like' plus a "
                 "favorite title. Librarians and bookstore staff love giving recommendations, prize shortlists like the "
                 "Booker and Pulitzer are reliable picks, and reading the free first chapter in Libby or on Kindle tells "
                 "you fast whether a book is for you."]},
    {"id": "hobbies.reading.authors",
     "any": ["famous authors", "popular authors", "best authors", "great authors", "greatest authors",
             "well known authors", "famous writers", "popular writers", "best writers", "great writers",
             "greatest writers", "famous novelists", "popular novelists", "good authors", "authors i should read",
             "authors should i read", "authors to read", "writers to read", "author recommendations",
             "recommend an author", "recommend some authors", "best selling authors", "bestselling authors",
             "top authors", "authors worth reading", "classic authors", "author to read", "good author"],
     "not": ["songwriter*", "screenwriter*", "kids", "children", "become", "how do i", "how to"],
     "answers": ["Writers worth knowing include Jane Austen, Charles Dickens, Mark Twain, Leo Tolstoy, George Orwell "
                 "and Toni Morrison among the classics, Agatha Christie and Stephen King for page-turners, J.R.R. "
                 "Tolkien and J.K. Rowling for fantasy, and modern favorites like Kazuo Ishiguro, Colleen Hoover and "
                 "Brandon Sanderson. Tell me a genre you like and I can narrow it down."]},
    {"id": "hobbies.reading.best_selling",
     "any": ["best selling book of all time", "bestselling book of all time", "best selling books of all time",
             "bestselling books of all time", "most sold book*", "most popular book of all time",
             "most popular books of all time", "most read book*", "best selling book ever", "best selling books ever",
             "best selling novel*", "bestselling novel*", "most widely read", "most copies"],
     "answers": ["The Bible is the best-selling book of all time, with an estimated 5 billion copies. Among novels, Don "
                 "Quixote, A Tale of Two Cities, The Lord of the Rings, The Little Prince and Harry Potter and the "
                 "Philosopher's Stone have each sold well over 100 million copies, and Agatha Christie is the "
                 "best-selling novelist ever, at around 2 billion books."]},
    # One pick for a singular genre ask.
    {"id": "hobbies.reading.pick_mystery",
     "any": ["mystery", "mysteries", "whodunit*", "detective"],
     "also": _ONE,
     "not": _NOT_ONE + ["mystery box", "mystery shopper", "murder mystery party", "dinner party"],
     "answers": ["Try And Then There Were None by Agatha Christie: ten strangers are lured to an island and start dying "
                 "one by one, and the ending still surprises readers. For something modern, The Silent Patient by Alex "
                 "Michaelides is a gripping, twisty read."]},
    {"id": "hobbies.reading.pick_thriller",
     "any": ["thriller", "thrillers", "suspense", "psychological thriller", "page turner"],
     "also": _ONE,
     "not": _NOT_ONE,
     "answers": ["Gone Girl by Gillian Flynn is a great pick: a wife vanishes on her anniversary, and the story flips "
                 "completely halfway through. If you like it, The Girl on the Train and The Silent Patient have the same "
                 "can't-put-it-down twists."]},
    {"id": "hobbies.reading.pick_romance",
     "any": ["romance", "romantic", "love story"],
     "also": _ONE,
     "not": _NOT_ONE + ["romantic comedy movie", "date", "dating", "partner", "boyfriend", "girlfriend", "wife",
                        "husband", "valentine*", "gift"],
     "answers": ["Try Pride and Prejudice by Jane Austen: the slow-burn romance between Elizabeth Bennet and Mr. Darcy "
                 "is witty and still the model for the genre. For something modern and funny, Emily Henry's Beach Read "
                 "or Book Lovers are big favorites."]},
    {"id": "hobbies.reading.pick_fantasy",
     "any": ["fantasy", "epic fantasy", "high fantasy"],
     "also": _ONE,
     "not": _NOT_ONE + ["fantasy football", "fantasy league", "fantasy sports", "fantasy draft"],
     "answers": ["The Hobbit by J.R.R. Tolkien is a perfect first fantasy: a cozy, funny adventure with dragons and "
                 "dwarves that leads into The Lord of the Rings. For something newer, Brandon Sanderson's Mistborn has a "
                 "clever magic system and a heist plot."]},
    {"id": "hobbies.reading.pick_scifi",
     "any": ["science fiction", "sci fi", "scifi"],
     "also": _ONE,
     "not": _NOT_ONE,
     "answers": ["Project Hail Mary by Andy Weir is a great pick: a science teacher wakes up alone on a spaceship and has "
                 "to save Earth, with lots of humor and clever problem-solving. For a big classic, Dune by Frank Herbert "
                 "is the epic that shaped the genre."]},
    {"id": "hobbies.reading.pick_historical",
     "any": ["historical fiction", "historical novel"],
     "also": _ONE,
     "not": _NOT_ONE,
     "answers": ["The Book Thief by Markus Zusak is a wonderful pick: a girl in Nazi Germany steals books and shares them "
                 "with a Jewish man hidden in her basement, narrated by Death. All the Light We Cannot See by Anthony "
                 "Doerr is another moving World War II favorite."]},
    {"id": "hobbies.reading.pick_nonfiction",
     "any": ["non fiction", "nonfiction", "true story"],
     "also": _ONE,
     "not": _NOT_ONE + ["difference", "vs", "versus", "or fiction", "fiction or", "what is non fiction",
                        "what is nonfiction"],
     "answers": ["Try Educated by Tara Westover, a memoir about growing up in a survivalist family with no schooling and "
                 "teaching herself her way to a Cambridge PhD; it reads like a novel. For big ideas, Sapiens by Yuval "
                 "Noah Harari tells the whole story of humankind in one book."]},
    {"id": "hobbies.reading.pick_ya",
     "any": ["young adult", "ya", "for a teenager", "for teens", "for a teen", "teen book"],
     "also": _ONE,
     "not": _NOT_ONE,
     "answers": ["The Hunger Games by Suzanne Collins is a great pick: a teenager volunteers for a televised fight to the "
                 "death to save her sister, and it's impossible to put down. The Fault in Our Stars and Six of Crows are "
                 "two more favorites."]},
    {"id": "hobbies.reading.pick_horror",
     "any": ["horror", "scary", "creepy"],
     "also": _ONE,
     "not": _NOT_ONE + ["haunted house", "halloween party"],
     "answers": ["The Shining by Stephen King is the classic pick: a family snowed in at an empty mountain hotel as the "
                 "father slowly comes apart. For a slower, eerier chill, try Shirley Jackson's The Haunting of Hill "
                 "House."]},
    {"id": "hobbies.reading.pick_self_help",
     "any": ["self help", "self improvement", "personal growth", "personal development"],
     "also": _ONE,
     "not": _NOT_ONE,
     "answers": ["Atomic Habits by James Clear is the one most people find useful: it shows how tiny daily changes add up, "
                 "with practical ways to build good habits and break bad ones. For your mindset, try Mindset by Carol "
                 "Dweck."]},
    {"id": "hobbies.reading.pick_memoir",
     "any": ["memoir", "biography", "autobiography"],
     "also": _ONE,
     "not": _NOT_ONE,
     "answers": ["Try Educated by Tara Westover, about growing up off the grid with no schooling and making it to "
                 "Cambridge, or Becoming by Michelle Obama, a warm, candid look at her life before and in the White "
                 "House. For a business story, Shoe Dog by Nike founder Phil Knight is a great read."]},
    {"id": "hobbies.reading.pick_classic",
     "any": ["classic", "a classic", "classic novel", "classic book"],
     "also": _ONE,
     "not": _NOT_ONE + ["classic car*", "classic rock", "classical music"],
     "answers": ["To Kill a Mockingbird by Harper Lee is a great classic to start with: a girl in 1930s Alabama watches "
                 "her father defend a Black man wrongly accused, and it's warm, funny and moving. For something short, "
                 "The Great Gatsby or Of Mice and Men can be read in a weekend."]},
    {"id": "hobbies.reading.library_borrowing",
     "any": ["how does the library work", "how do libraries work", "borrowing books", "borrow books", "borrow a book",
             "check out books", "check out a book", "checking out books", "library work", "join the library",
             "use a library", "sign up for the library", "get books from the library", "books from the library"],
     "also": [["library", "libraries", "librarian"]],
     "not": ["e book*", "ebook*", "audiobook*", "kindle", "libby", "late", "overdue", "renew*", "lost", "fine", "fines",
             "school library", "my students", "code library", "python library", "software"],
     "answers": ["Get a free library card with a photo ID and proof of address, then borrow books for two or three weeks, "
                 "renewing online if you need longer, and drop them in the return box when you're done. If a book is "
                 "out, place a hold and you'll be told when it's ready, and most libraries also lend e-books and "
                 "audiobooks free through the Libby app."]},
    {"id": "hobbies.reading.bestsellers_now",
     "any": ["bestseller list", "best seller list", "bestsellers list", "best sellers right now", "bestsellers right now",
             "popular books right now", "books are popular right now", "popular right now", "trending books",
             "books everyone is reading", "new releases", "latest books", "hottest books", "top books right now",
             "best books right now", "most popular books now"],
     "also": [["book", "books", "read", "reading", "novel*", "bestseller*", "best seller*", "list"]],
     "not": ["movie*", "film*", "show*", "tv", "game*", "song*", "music", "album*", "podcast*", "app*", "phone*"],
     "answers": ["The New York Times Best Seller list, updated every week, is the standard place to check, and Amazon's "
                 "Best Sellers chart and Goodreads show what readers are picking up right now. Big recent hits with "
                 "staying power include Fourth Wing, Lessons in Chemistry, Tomorrow, and Tomorrow, and Tomorrow, The "
                 "Women by Kristin Hannah and James by Percival Everett."]},
]
