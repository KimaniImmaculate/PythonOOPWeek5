# Parent class
class Publication:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def get_info(self):
        return f"'{self.title}' by {self.author}, published in {self.year}"

# Child class (Book inherits from Publication)
class Book(Publication):
    def __init__(self, title, author, year, pages, genre):
        super().__init__(title, author, year)   # call parent constructor
        self.__pages = pages    # private attribute (encapsulation)
        self.genre = genre
    
    # Getter for private attribute
    def get_pages(self):
        return self.__pages

    # Setter for private attribute
    def set_pages(self, new_pages):
        if new_pages > 0:
            self.__pages = new_pages
        else:
            print("❌ Pages must be greater than 0")

    # Extra methods
    def read(self):
        print(f"📖 You are reading '{self.title}'...")
    
    def describe(self):
        return f"{self.get_info()} - {self.genre}, {self.__pages} pages"

# Create objects
book1 = Book("Things Fall Apart", "Chinua Achebe", 1958, 209, "Fiction")
book2 = Book("Python Programming", "John Zelle", 2010, 552, "Educational")

# Using methods
print(book1.describe())
book1.read()
print("Pages:", book1.get_pages())
book1.set_pages(220)
print("Updated pages:", book1.get_pages())

print(book2.describe())
book2.read()
