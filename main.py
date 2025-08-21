class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.__is_available = True   # encapsulated (private)

    def borrow(self):
        if self.__is_available:
            self.__is_available = False
            return f"'{self.title}' borrowed successfully."
        return f"'{self.title}' is not available."

    def return_book(self):
        self.__is_available = True
        return f"'{self.title}' returned successfully."

    def is_available(self):
        return self.__is_available


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book: Book):
        if book.is_available():
            book.borrow()
            self.borrowed_books.append(book)
            return f"{self.name} borrowed '{book.title}'."
        return f"Sorry, '{book.title}' is not available."

    def return_book(self, book: Book):
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)
            return f"{self.name} returned '{book.title}'."
        return f"{self.name} does not have '{book.title}'."


class Library:
    def __init__(self):
        self.__books = []   # encapsulated list of books

    def add_book(self, book: Book):
        self.__books.append(book)
        return f"Book '{book.title}' added to library."

    def remove_book(self, book: Book):
        if book in self.__books:
            self.__books.remove(book)
            return f"Book '{book.title}' removed from library."
        return "Book not found."

    def search_book(self, title):
        for book in self.__books:
            if book.title.lower() == title.lower():
                return f"Found: '{book.title}' by {book.author} - {'Available' if book.is_available() else 'Not Available'}"
        return "Book not found."

    def list_books(self):
        if not self.__books:
            return "No books in library."
        return [f"{book.title} by {book.author} ({'Available' if book.is_available() else 'Borrowed'})" for book in self.__books]



library = Library()

# Add books
b1 = Book("1984", "George Orwell")
b2 = Book("The Hobbit", "J.R.R. Tolkien")

print(library.add_book(b1))
print(library.add_book(b2))

# List all books
print(library.list_books())

# Member borrows book
m1 = Member("mks")
print(m1.borrow_book(b1))
print(library.list_books())  

# Return book
print(m1.return_book(b1))
print(library.list_books())

# Search
print(library.search_book("The Hobbit"))


