"""TOPIC: Tuples
=====================================================================
SCENARIO
--------
Your app passes GPS coordinates and (min, max) stats between
functions. You want to hand these values around knowing nothing
can silently modify them. Tuples are locked once created.

TOPIC
-----
- A tuple is ordered and locked: once made, it never changes.
- Unpack it straight into variables: low, high = point.
- Because it never changes, a tuple can be a dict key.
- Gotcha: the COMMA makes the tuple - (42) is just the number 42.

QUESTIONS
---------
Q1. (predict) What do these two lines print?
      print(type((5)))
      print(type((5,)))
Q2. (bug spot) With coords = (10, 20), why does
    coords[0] = 99 crash - and how do you get (99, 20)?
Q3. (write code) Write min_max(numbers) that returns the
    smallest and largest value, then unpack the result in one
    line: low, high = min_max([4, 11, 7, 2])

Run: python 02_collections/tuples.py
Answers: answers/02_collections.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

point = (10, 20)
print(point)                   # (10, 20)

# Unpacking pulls the values out in one line
lat, lon = point
print(lat, lon)                # 10 20

# The comma makes the tuple, not the parentheses
single = (42,)                 # a tuple with one item
oops = (42)                    # just the int 42 in brackets
print(type(single))
print(type(oops))

# Changing a tuple crashes, so build a NEW tuple instead
# point[0] = 99  ->  TypeError: 'tuple' object does not support item assignment
moved = (99,) + point[1:]
print(moved)                   # (99, 20)

# count() and index() are the only lookup methods a tuple has
rolls = (3, 1, 3, 5, 3)
print(rolls.count(3))          # 3
print(rolls.index(5))          # 3 - position of the first 5

# A tuple can be a dict key because it never changes
cities = {
    (40.71, -74.00): "New York",
    (51.50, -0.12): "London",
}
print(cities[(40.71, -74.00)])     # New York

# Functions can hand back two values packed in one tuple
def min_and_max(numbers):
    return min(numbers), max(numbers)

low, high = min_and_max([5, 2, 9, 1])
print(low, high)               # 1 9
