"""TOPIC: Dunder Methods
=====================================================================
SCENARIO
--------
You are adding books to the shop's search results. You want each
book to print nicely, to count as equal when title and price match,
and to let a checkout page add two prices with a plain + sign.

TOPIC
-----
- "Dunder" methods (double underscores) are hooks Python calls FOR
  you: print() calls __str__, == calls __eq__, + calls __add__.
- __str__ is the friendly text for users; __repr__ is the precise
  text the console and lists show.
- __eq__ lets "same data" mean equal; __len__ hooks into len().
- Gotcha: without __eq__, == asks "same object in memory?" - so two
  identical-looking instances are never equal.

QUESTIONS
---------
Q1. (predict) What does this print, and why?
        class Item:
            def __init__(self, name):
                self.name = name
        print(Item("pen") == Item("pen"))

Q2. (bug spot) Book below has __eq__, so b1 == b2 works. Why does
    b1 == 42 crash instead of just saying False?
        print(b1 == 42)

Q3. (write code) Add a __len__ method to Book so len(book) returns
    the page count. Then print len(b1).

Run: python 05_oop/dunder_methods.py
Answers: answers/05_oop.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

class Book:
    def __init__(self, title, price, pages):
        self.title = title
        self.price = price
        self.pages = pages

    def __str__(self):
        # print() and str() call this - keep it friendly
        return f"{self.title} (${self.price})"

    def __repr__(self):
        # the console and lists call this - keep it precise
        return f"Book({self.title!r}, {self.price}, {self.pages})"

    def __eq__(self, other):
        # runs for ==: same title AND price counts as the same book
        return self.title == other.title and self.price == other.price

    def __add__(self, other):
        # runs for +: the total price of a two-book bundle
        return self.price + other.price


b1 = Book("Dune", 14.99, 412)
b2 = Book("Dune", 14.99, 500)     # different pages, still "equal" below
b3 = Book("Hex", 9.99, 300)

print(b1)             # Dune ($14.99)            <- __str__
print(repr(b1))       # Book('Dune', 14.99, 412) <- __repr__
print(b1 == b2)       # True                     <- __eq__ (pages ignored)
print(b1 + b3)        # 24.98                    <- __add__
print([b1, b3])       # lists show each item with __repr__
