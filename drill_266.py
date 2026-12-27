class Library:
    def __init__(self, books):
        self.books = books
    def __len__(self):
        return len(self.books)
    def __str__(self):
        return f"Library contains {len(self.self)} books"
    def __getitem__(self, key):
        return self.books[key]
    def __iter__(self):
        return iter(self.books)

library = Library(["Python", "Java", "C++", "Rust"])

print(library)
print(len(library))
print(library[0])
print(library[1:3])

for book in library:
    print(book)



