class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __str__(self):                    # for users
        return f"{self.title} ({self.pages} pages)"

    def __repr__(self):                   # for programmers
        return f"Book({self.title!r}, {self.pages})"

    def __len__(self):
        return self.pages

book = Book("Foundations of Computing", 320)
print(book)
print(repr(book))
print(len(book))
print([book, Book("Data Structures", 410)])
print(f"Selected: {book}")
