class Book:
    total_books = 0

    def __init__(self, title, ISBN):
        self.title = title
        self.__ISBN = ISBN
        Book.total_books += 1

    @property
    def ISBN(self):
        return self.__ISBN

    def display_info(self):
        print("Title:", self.title)
        print("ISBN:", self.ISBN)


book = Book("Python Programming", "9781234567890")

book.display_info()
print("Total number of books:", Book.total_books)
