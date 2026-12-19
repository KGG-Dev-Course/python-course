class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.pages_read = 0

    def read(self, pages):
        # min() keeps the smaller number, so we never go past the last page
        self.pages_read = min(self.pages_read + pages, self.pages)

    def progress(self):
        return self.pages_read / self.pages * 100

    def is_finished(self):
        return self.pages_read == self.pages

    def describe(self):
        if self.is_finished():
            status = "finished"
        else:
            status = f"{self.progress():.0f}% read"
        return f"{self.title} by {self.author}: {status}"


def main():
    shelf = [
        Book("The Hobbit", "J.R.R. Tolkien", 310),
        Book("Matilda", "Roald Dahl", 240),
        Book("Holes", "Louis Sachar", 272),
    ]

    shelf[0].read(120)
    shelf[1].read(150)
    shelf[1].read(100)

    print("My reading list")
    for book in shelf:
        print(f"- {book.describe()}")

    finished = [book for book in shelf if book.is_finished()]
    print(f"Books finished: {len(finished)} of {len(shelf)}")


if __name__ == "__main__":
    main()
