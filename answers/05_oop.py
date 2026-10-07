"""
Answers for 05_oop - try the questions first!
"""

# ------------------------------------------------------------------
# classes.py
# ------------------------------------------------------------------

# Q1: "Pen 4.0 | Pen 2.0"
# Why: each instance keeps its OWN data - changing first.price never
# touches second, even though both came from the same blueprint.
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


first = Product("Pen", 2.0)
second = Product("Pen", 2.0)
first.price = 4.0
print(first.name, first.price, "|", second.name, second.price)  # Pen 4.0 | Pen 2.0

# Q2: show() forgot self. Python passes the instance to every method,
#     so a method with no parameters has nowhere to put it -> TypeError.
class Cart:
    def __init__(self):
        self.items = []

    def show(self):                    # <-- adding self is the fix
        return f"{len(self.items)} items"


cart = Cart()
print(cart.show())                     # 0 items

# Q3: A Customer class with name/email and a greet method.
class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def greet(self):
        return f"Welcome back, {self.name}!"


alice = Customer("Alice", "alice@example.com")
print(alice.greet())                   # Welcome back, Alice!

# ------------------------------------------------------------------
# inheritance.py
# ------------------------------------------------------------------

# Q1: "a book"
# Why: the child's describe() overrides the parent's - Book's version
# wins whenever you call it on a Book.
class Product:
    def describe(self):
        return "generic product"


class Book(Product):
    def describe(self):
        return "a book"


print(Book().describe())               # a book

# Q2: print(b.price) raises AttributeError. Defining __init__ in the
#     child REPLACES the parent's, and it never called
#     super().__init__, so self.price was never created.
class Product:
    def __init__(self, price):
        self.price = price


class Book(Product):
    def __init__(self, title, price):
        super().__init__(price)        # <-- the fix
        self.title = title


book = Book("Dune", 14.99)
print(book.title, book.price)          # Dune 14.99

# Q3: eBook inherits from Book and extends describe() via super().
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def describe(self):
        return f"{self.name} costs ${self.price}"


class Book(Product):
    def __init__(self, name, price, author, pages):
        super().__init__(name, price)
        self.author = author
        self.pages = pages

    def describe(self):
        return f"{self.name} by {self.author} ({self.pages} pages)"


class eBook(Book):
    def __init__(self, name, price, author, pages, file_size_mb):
        super().__init__(name, price, author, pages)
        self.file_size_mb = file_size_mb

    def describe(self):
        return f"{super().describe()} - {self.file_size_mb} MB"


dune = eBook("Dune", 9.99, "Frank Herbert", 412, 2.4)
print(dune.describe())                 # Dune by Frank Herbert (412 pages) - 2.4 MB

# ------------------------------------------------------------------
# properties.py
# ------------------------------------------------------------------

# Q1: three lines: "setting 0", "setting 25", "25".
# Why: self.level = 0 inside __init__ is an assignment too, so the
# setter runs there first - properties are active from construction.
class Gauge:
    def __init__(self):
        self.level = 0                 # prints: setting 0

    @property
    def level(self):
        return self._level

    @level.setter
    def level(self, value):
        print("setting", value)
        self._level = value


gauge = Gauge()
gauge.level = 25                       # prints: setting 25
print(gauge.level)                     # 25

# Q2: it crashes inside __init__ at self.price = 10. A property with
#     no setter is read-only, so even that first assignment raises
#     AttributeError. Fix: store in self._price, or add a setter.
class Deal:
    def __init__(self):
        self._price = 10               # store it internally instead

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):            # adding a setter also fixes it
        self._price = value


deal = Deal()
deal.price = 20
print(deal.price)                      # 20

# Q3: validation lives in the setter, so EVERY assignment is checked.
class Stock:
    def __init__(self):
        self.quantity = 0

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("quantity cannot be negative")
        self._quantity = value


apples = Stock()
apples.quantity = 5
print(apples.quantity)                 # 5
try:
    apples.quantity = -1
except ValueError as err:
    print("Rejected:", err)            # Rejected: quantity cannot be negative

# ------------------------------------------------------------------
# dunder_methods.py
# ------------------------------------------------------------------

# Q1: False
# Why: without __eq__, == asks "same object in memory?" - and these
# are two separate instances, so the answer is always False.
class Item:
    def __init__(self, name):
        self.name = name


print(Item("pen") == Item("pen"))      # False

# Q2: b1 == 42 crashes because __eq__ reads other.title, and an int
#     has no title. Guard with isinstance and return NotImplemented:
#     Python then falls back to plain "not equal" instead of crashing.
class Book:
    def __init__(self, title, price, pages):
        self.title = title
        self.price = price
        self.pages = pages

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented      # the safe fallback
        return self.title == other.title and self.price == other.price


b1 = Book("Dune", 14.99, 412)
print(b1 == Book("Dune", 14.99, 500))  # True
print(b1 == 42)                        # False - no crash

# Q3: __len__ hooks into len(), so a book can report its page count.
class Book:
    def __init__(self, title, price, pages):
        self.title = title
        self.price = price
        self.pages = pages

    def __len__(self):
        return self.pages


dune = Book("Dune", 14.99, 412)
print(len(dune))                       # 412

# ------------------------------------------------------------------
# Run: python answers/05_oop.py
# ------------------------------------------------------------------
