"""TOPIC: Properties
=====================================================================
SCENARIO
--------
Your shop is live and users type anything into the price box,
including negative numbers. @property lets you check every price
change in one place, while item.price still looks like plain data.

TOPIC
-----
- @property makes a method readable like an attribute: reading
  item.price runs the getter.
- @price.setter runs when you ASSIGN: item.price = 5 runs the
  setter.
- Keep the real value in self._price - the underscore means
  "internal, not for outsiders".
- Gotcha: a property with no setter is read-only. Assigning to it
  raises an AttributeError.

QUESTIONS
---------
Q1. (predict) What does this print?
        class Gauge:
            def __init__(self):
                self.level = 0
            @property
            def level(self):
                return self._level
            @level.setter
            def level(self, value):
                print("setting", value)
                self._level = value
        gauge = Gauge()
        gauge.level = 25
        print(gauge.level)

Q2. (bug spot) Which line crashes, and why?
        class Deal:
            def __init__(self):
                self.price = 10
            @property
            def price(self):
                return self._price
        deal = Deal()

Q3. (write code) Write a Stock class with a quantity property that
    rejects negative values. Set it to 5, then try -1 and handle
    the error with try/except.

Run: python 05_oop/properties.py
Answers: answers/05_oop.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price      # assigning here RUNS the setter below

    @property
    def price(self):
        # the GETTER: runs when you READ item.price
        return self._price

    @price.setter
    def price(self, value):
        # the SETTER: runs when you ASSIGN item.price = value
        if value < 0:
            raise ValueError("price cannot be negative")
        self._price = value     # note the underscore: NOT self.price


# Step 1: creating the instance already runs the setter (via __init__)
item = Product("Laptop", 999.99)

# Step 2: reading runs the getter
print(item.price)               # 999.99

# Step 3: assigning runs the setter - which checks the value
item.price = 899.99
print(item.price)               # 899.99

# Step 4: a bad value is rejected in one place, every single time
try:
    item.price = -5
except ValueError as err:
    print("Rejected:", err)     # Rejected: price cannot be negative
