"""TOPIC: Operators
=====================================================================
SCENARIO
--------
You are wiring up the rules of an online store: totals need
arithmetic, the admin page needs permission checks, and the search
bar must know whether a tag exists. Operators do all three jobs.

TOPIC
-----
- / gives a float; // rounds down to a whole number; ** is power.
- % gives the remainder - the go-to "is it even?" test.
- Logic uses plain words (and, or, not); in tests membership.
- Gotcha: // rounds DOWN, so -7 // 2 is -4, not -3.

QUESTIONS
---------
Q1. (predict) What does this print?
      print(7 // 2, 7 % 2)
Q2. (bug spot) The cashier counts whole items, but this prints
    4.5. Which operator prints 4 instead?
      items = 9
      print(items / 2)
Q3. (write code) With age = 20 and has_ticket = True, print one
    True/False value that is True only when age >= 18 AND
    has_ticket are both true.

Run: python 01_basics/operators.py
Answers: answers/01_basics.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# Arithmetic in action
print("15 / 4 =", 15 / 4)      # 3.75  float division
print("15 // 4 =", 15 // 4)    # 3     floor division (rounds down)
print("15 % 4 =", 15 % 4)      # 3     remainder
print("2 ** 3 =", 2 ** 3)      # 8     power

# The remainder answers "does it divide evenly?"
cart_total = 24
print(cart_total % 2 == 0)     # True - an even total

# Logic operators combine True/False values in plain words
is_admin = True
is_logged_in = False
print(is_admin and is_logged_in)    # False - both must be True
print(is_admin or is_logged_in)     # True  - one is enough
print(not is_logged_in)             # True

# Membership: does this collection hold this value?
tags = ["sale", "new"]
print("sale" in tags)          # True
print("old" not in tags)       # True
print("py" in "python")        # True - works inside text too

# Comparisons chain like in maths
age = 25
print(18 <= age <= 65)         # True - both sides must hold

# Gotcha: // rounds down, even below zero
print(-7 // 2)                 # -4
