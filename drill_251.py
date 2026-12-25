class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    @classmethod
    def from_string(cls, string):
        title, author, price = string.split("-")
        return cls(title, author, int(price))

    @classmethod
    def from_dict(cls, dictionary):
        title = dictionary["title"]
        author = dictionary["author"]
        price = dictionary["price"]
        return cls(title, author, float(price))

str1 = "Atomic Habits-James Clear-450"
o1 = Book.from_string(str1)
print(o1.title)
print(o1.author)
print(o1.price)

dict1 = {"title": "The Alchemist", "author": "Paulo Coelho", "price": 350}
o2 = Book.from_dict(dict1)
print(o2.title)
print(o2.author)
print(o2.price)




