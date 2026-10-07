"""TOPIC: Iterators
=====================================================================
SCENARIO
--------
You are scanning a huge log file, but you only ever need one line
at a time. The iterator protocol lets you walk any collection
value by value, without loading the whole thing into memory.

TOPIC
-----
- iter(thing) gets an iterator; next(it) asks it for the next
  value.
- When nothing is left, next() raises StopIteration.
- A for loop is exactly this: iter() once, then next() until
  StopIteration - which the loop catches for you.
- Gotcha: an iterator is one-way. Once used up, it stays empty.

QUESTIONS
---------
Q1. (predict) What does this print (including any error)?
        it = iter("hi")
        print(next(it))
        print(next(it))
        print(next(it))

Q2. (bug spot) The first print shows 6, the second shows 0. Why?
        nums = [1, 2, 3]
        it = iter(nums)
        print(sum(it))
        print(sum(it))

Q3. (write code) Write a Countdown class with __iter__ and
    __next__ so that list(Countdown(3)) == [3, 2, 1].

Run: python 09_python_features/iterators.py
Answers: answers/09_python_features.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

letters = ["a", "b", "c"]

# iter() grabs an iterator; next() asks for the next value
it = iter(letters)
print(next(it))                   # a
print(next(it))                   # b
print(next(it))                   # c

# A fresh iterator starts from the beginning; the old one is spent
it = iter(letters)
print(next(it))                   # a
# one more next(it) now would raise StopIteration - the "empty" signal

# This is ALL a for loop does:
# Step 1: iter() gets an iterator
# Step 2: next() hands out values one by one
# Step 3: StopIteration ends the loop quietly
manual = iter(["x", "y"])
while True:
    try:
        print(next(manual))
    except StopIteration:
        break                     # exactly where a for loop would stop

# Strings are iterable too - character by character
for char in "ok":
    print(char)
