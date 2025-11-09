# magic methods = dunder methods (double underscore) __init__, __str__,__eq__
# they are automatically called by many of pythons built in operations
# they allow developers to define or customize the behaviour of objects


class Book:

    def __init__(self, title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages

    def __str__(self):
        return f"{self.title} {self.author}"

    def __eq__(self, other):
        return self.title == other.title and self.author == self.author

    def __lt__(self, other):
        return self.num_pages < other.num_pages

    def __gt__(self, other):
        return self.num_pages > other.num_pages

    def __contains__(self, keyword):
        return keyword in self.title or keyword in self.author

    # def _(self, key):
    #     if self.key == "title":
    #         return self.title
    #     elif self.key == "author":
    #         return self.author
    #     elif self.key == "num_pages":
    #         return self.num_pages

    def __getitem__(self, key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "num_pages":
            return self.num_pages
        else:
            raise KeyError(f"{key} not found in Book")


book1 = Book("MunaMadan", "laxmi pd. Devkota", 120)
book2 = Book("Ramayan", "bhanu bk acharya", 130)
book3 = Book("Hetan", "laxmi pd. sharma", 230)
book4 = Book("Hetan", "laxmi pd. sharma", 230)

print(book1)
print(book2)
print(book3)
print(book3 == book4)
print(
    f"book1 have less Pages than 2: {book1<book2}  book1:{book1.num_pages} book2:{book2.num_pages}"
)
print(
    f"book1 have more Pages than 2: {book1>book2}  book1:{book1.num_pages} book2:{book2.num_pages}"
)


print(f" does munamadan exist in book1:{"MunaMadan" in book1}")
print(f" does mahabharata exist in book1:{"xx" in book2}")


boooks = [book1, book2, book3, book4]
print("-----------")
for boook in boooks:
    print(boook["title"])
    print(boook["author"])
    print(boook["num_pages"])
    print("-----------")
