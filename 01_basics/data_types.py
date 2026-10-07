"""TOPIC: Data Types
=====================================================================
SCENARIO
--------
Your coffee-cart checkout takes an order: the item count is a whole
number, the price has decimals, and the coupon code is text. Every
value in Python has a type, and the type decides what you can do.

TOPIC
-----
- Core types: int, float, str, bool, and None (no value at all).
- type(value) shows the type; int(), float(), str() convert.
- bool() follows the emptiness rule: 0, "", and None are False.
- Gotcha: / ALWAYS gives a float, so 7 / 1 is 7.0, not 7.

QUESTIONS
---------
Q1. (predict) What do these two lines print?
      print(type(7))
      print(type(7 / 1))
Q2. (bug spot) With price_text = "19.99", why does
    int(price_text) crash - and what would work instead?
Q3. (write code) Turn the text "42" into a number, double it,
    then print the result together with its type.

Run: python 01_basics/data_types.py
Answers: answers/01_basics.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# Four values, four types - None means "nothing here yet"
item_count = 3              # int   -> whole numbers
price = 4.50                # float -> decimal numbers
coupon_code = "SAVE10"      # str   -> text in quotes
gift_note = None            # None  -> no value

print(type(item_count))     # <class 'int'>
print(type(price))          # <class 'float'>
print(isinstance(coupon_code, str))    # True - a safe type check

# Convert with int(), float(), str() - the name is the target type
quantity = int("7")         # "7" -> 7
label = str(9.5)            # 9.5 -> "9.5"
print(quantity + 1, label)  # 8 9.5

# int() chops off the decimals - it never rounds
slices = int(3.99)
print(slices)               # 3

# "19.99" is not a whole number, so int() refuses it.
# float() accepts it:
price_text = "19.99"
price_back = float(price_text)
print(price_back)           # 19.99

# bool() follows the emptiness rule: empty -> False
print(bool(0), bool(""))    # False False
print(bool("0"))            # True - a non-empty string!

# / ALWAYS produces a float, even for a clean division
print(7 / 1)                # 7.0
