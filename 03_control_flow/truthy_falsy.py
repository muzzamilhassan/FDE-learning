"""TOPIC: Truthy and Falsy Values
=====================================================================
SCENARIO
--------
Your app asks users to type a coupon code. An empty box, the
number 0, and an empty list of saved codes should all count as
"no code". Python judges every value inside an if - so you need
to know exactly which values count as False.

TOPIC
-----
- Empty things are falsy: 0, 0.0, "", [], {}, set(), None, False.
- Everything else is truthy - even "0", [0], and -1.
- bool(value) shows exactly how an if will judge a value.
- Gotcha: 0 is falsy, so "if count:" hides a real answer of zero.

QUESTIONS
---------
Q1. (predict) What does this print?
      print(bool("0"), bool([0]), bool(""), bool(set()))
Q2. (bug spot) Why does "0 items left" never appear?
      items_left = 0
      if items_left:
          print(f"{items_left} items left")
Q3. (write code) Write first_item(cart) that returns the first
    item, or "Cart is empty" when the cart has nothing in it.
    Test it with ["apple"] and with [].

Run: python 03_control_flow/truthy_falsy.py
Answers: answers/03_control_flow.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# bool() reveals exactly how an if would judge each value
print(bool(0), bool(""), bool([]))       # False False False
print(bool("0"), bool([0]), bool(-1))    # True True True
# "0" is a non-empty STRING and [0] a non-empty LIST: truthy!

# Truthiness makes empty checks read like plain English
cart = []
if not cart:                   # preferred over len(cart) == 0
    print("Cart is empty - show the 'start shopping' banner")

# The falsy family - every one of these counts as False
for value in [0, 0.0, "", [], {}, set(), None, False]:
    print(repr(value), "counts as", bool(value))

# Gotcha: 0 is falsy, so use `is not None` when zero is a real answer
items_left = 0
if items_left is not None:
    print(f"Items left: {items_left}")     # still prints
