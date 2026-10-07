"""TOPIC: Inheritance
=====================================================================
SCENARIO
--------
Your shop sells many kinds of products. A book is a product, but it
also has an author and a page count. Inheritance lets Book reuse
everything from Product and only add what makes books different.

TOPIC
-----
- class Child(Parent) means: Child starts with everything the
  Parent has.
- Child's __init__ calls super().__init__(...) so the parent's
  setup still runs.
- Redefining a method in the child is called overriding - the
  child's version wins. Inside it, super().method() reuses the
  parent's version.
- Gotcha: a child __init__ without super().__init__ skips the
  parent's setup, so the parent's data never gets created.

QUESTIONS
---------
Q1. (predict) What does this print?
        class Product:
            def describe(self):
                return "generic product"
        class Book(Product):
            def describe(self):
                return "a book"
        print(Book().describe())

Q2. (bug spot) Why does print(b.price) crash?
        class Product:
            def __init__(self, price):
                self.price = price
        class Book(Product):
            def __init__(self, title):
                self.title = title
        b = Book("Dune")
        print(b.price)

Q3. (write code) Write an eBook class that inherits from Book (from
    the examples below) and adds a file_size_mb attribute. Give it
    a describe() that includes the file size.

Run: python 05_oop/inheritance.py
Answers: answers/05_oop.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def describe(self):
        return f"{self.name} costs ${self.price}"


class Book(Product):                    # Book gets everything from Product
    def __init__(self, name, price, author, pages):
        super().__init__(name, price)   # Product sets up name and price
        self.author = author            # Book-only extras
        self.pages = pages

    def describe(self):                 # override: this version wins
        base = super().describe()       # ...but still reuses the parent's
        return f"{base}, by {self.author} ({self.pages} pages)"


item = Product("Pencil", 1.5)
book = Book("Dune", 14.99, "Frank Herbert", 412)

print(item.describe())              # Pencil costs $1.5
print(book.describe())              # Dune costs $14.99, by Frank Herbert (412 pages)

print(isinstance(book, Product))    # True - a Book IS a Product
print(isinstance(item, Book))       # False - not every Product is a Book
