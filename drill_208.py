class Book:
    library_name = "Central Library"
    total_books = 0

    def display_details(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Library Name: {self.library_name}")

    def borrow(self):
        self.availability = False

    def return_book(self):
        self.availability = True

    def check_availability(self):
        if self.availability is True:
            print(f"{self.title} book is available")
        else:
            print(f"{self.title} book is not available")

b1 = Book()
b2 = Book()

b1.title = 'Marvel'
b1.author = 'David'

b2.title = 'Harry Potter'
b2.author = 'John'

b1.availability = True
b2.availability = True

b1.display_details()
b2.display_details()

b1.borrow()

b1.check_availability()
b2.check_availability()

b1.return_book()

b1.check_availability()
b2.check_availability()

