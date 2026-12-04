#Exercise 11

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.issued = False

    def __str__(self):
        status = "Issued" if self.issued else "Available"
        return f"{self.title} by {self.author} ({status})"


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []  # aggregation: books come from outside

    def add_book(self, book):
        self.books.append(book)

    def issue(self, title):
        for book in self.books:
            if book.title == title:
                if book.issued:
                    print(f"{title} is already issued")
                else:
                    book.issued = True
                    print(f"{title} issued")
                return
        print(f"{title} not found")

    def show(self):
        print(f"--- {self.name} ---")
        for book in self.books:
            print(book)  # uses __str__


b1 = Book("Python Basics", "Ali Raza")
b2 = Book("Web with Django", "Sara Khan")

lib = Library("City Library")
lib.add_book(b1)
lib.add_book(b2)

lib.issue("Python Basics")
lib.issue("Python Basics")
lib.issue("Flutter Guide")
lib.show()