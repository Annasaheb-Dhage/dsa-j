
# Library Management System
# Book class
class Book:

    # Constructor to initialize book details
    def __init__(self, book_id, title, author, price):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.price = price

# Member class
class Member:

    # Constructor to initialize member details
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

# StudentMember inherits Member
class StudentMember(Member):

    def __init__(self, member_id, name):
        super().__init__(member_id, name)

        # Student can borrow maximum 2 books
        self.borrow_limit = 2

# FacultyMember inherits Member
class FacultyMember(Member):

    def __init__(self, member_id, name):
        super().__init__(member_id, name)

        # Faculty can borrow maximum 5 books
        self.borrow_limit = 5

# Library class
class Library:

    def __init__(self):
        self.books = []

    # Method to add book
    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully!")

    # Method to issue book
    def issue_book(self, member, book_id):

        # Search book by ID
        for book in self.books:

            if book.book_id == book_id:

                # Check borrowing limit
                if len(member.borrowed_books) < member.borrow_limit:

                    member.borrowed_books.append(book)
                    self.books.remove(book)

                    print("Book issued successfully!")
                else:
                    print("Borrowing limit reached!")

                return

        print("Book not available!")

    # Method to return book
    def return_book(self, member, book_id):

        for book in member.borrowed_books:

            if book.book_id == book_id:

                member.borrowed_books.remove(book)
                self.books.append(book)

                print("Book returned successfully!")
                return

        print("Book not found in borrowed list!")

    # Display available books
    def display_books(self):

        print("\nAvailable Books:")

        for book in self.books:
            print(book.book_id, book.title,
                  book.author, book.price)


# Destructor demonstration
class Demo:

    def __del__(self):
        print("Object deleted successfully!")


# Main program
library = Library()

# Create book objects
b1 = Book(1, "Python", "Guido", 500)
b2 = Book(2, "Java", "James", 600)
b3 = Book(3, "C Programming", "Dennis", 400)

# Add books to library
library.add_book(b1)
library.add_book(b2)
library.add_book(b3)

# Create member objects
student = StudentMember(101, "Rahul")
faculty = FacultyMember(201, "Amit")

# Display books
library.display_books()

# Issue books
library.issue_book(student, 1)
library.issue_book(faculty, 2)

# Return book
library.return_book(student, 1)

# Display available books again
library.display_books()

# Demonstrate destructor
obj = Demo()
del obj
