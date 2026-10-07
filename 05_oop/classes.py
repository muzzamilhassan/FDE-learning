"""TOPIC: Classes
=====================================================================
SCENARIO
--------
You are building a tiny online shop. Every product has a name and a
price, and should be able to describe itself and take a discount. A
class lets you write that once, then build many products from it.

TOPIC
-----
- A class is a blueprint. Calling it like Product("Pen", 2.0) builds
  one object (an instance) from it.
- __init__ runs automatically on creation and sets up the instance.
  self means "this particular instance".
- Methods are functions inside the class; their first parameter is
  always self.
- Gotcha: forget self in a method's parameters and every call
  crashes with a TypeError.

QUESTIONS
---------
Q1. (predict) Product is defined below. What does this print?
        first = Product("Pen", 2.0)
        second = Product("Pen", 2.0)
        first.price = 4.0
        print(first.name, first.price, "|", second.name, second.price)

Q2. (bug spot) Why does cart.show() crash?
        class Cart:
            def __init__(self):
                self.items = []
            def show():
                return f"{len(self.items)} items"

Q3. (write code) Build a Customer class with name and email
    attributes and a greet() method that returns
    "Welcome back, <name>!". Create one customer and print greet().

Run: python 05_oop/classes.py
Answers: answers/05_oop.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

class Product:
    def __init__(self, name, price):
        self.name = name        # data stored on THIS instance
        self.price = price

    def describe(self):
        # self is how a method reads its own instance's data
        return f"{self.name} costs ${self.price}"

    def apply_discount(self, percent):
        # a method can change the instance's data too
        self.price = self.price - self.price * percent / 100


pen = Product("Pen", 2.0)         # calling the class builds an instance
notebook = Product("Notebook", 5.0)

print(pen.describe())             # Pen costs $2.0
print(notebook.describe())        # Notebook costs $5.0

pen.apply_discount(50)
print(pen.describe())             # Pen costs $1.0 - only pen changed
print(notebook.describe())        # Notebook costs $5.0 - untouched

# Each instance keeps its OWN data:
pen.price = 999.0
print(pen.price, notebook.price)  # 999.0 5.0
