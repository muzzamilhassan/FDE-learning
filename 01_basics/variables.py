"""TOPIC: Variables
=====================================================================
SCENARIO
--------
You are building the sign-up page for a small library app. You need
to store a reader's name, age, and membership status, and later swap
two shelf labels around when the shelves get reorganised.

TOPIC
-----
- name = value stores a value. No keyword needed in front of the name.
- Names use snake_case. ALL_CAPS means "please do not change me".
- Assign two names in one line: x, y = 1, 2. Swap: x, y = y, x.
- Gotcha: using a name before you assign it raises NameError.

QUESTIONS
---------
Q1. (predict) What does the final print below show?
Q2. (bug spot) Why does print(city) crash before city = "Paris"?
Q3. (write code) Store a book title, a price, and a True/False
    in-stock flag, then print one sentence that uses all three.

Run: python 01_basics/variables.py
Answers: answers/01_basics.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

reader_name = "Aisha"        # snake_case is the normal style
reader_age = 27
has_membership = True        # True and False start with a capital

print(f"Reader: {reader_name}, age {reader_age}, member: {has_membership}")

# Assign two names in one line
shelf_a, shelf_b = "Cookbooks", "Sci-Fi"
print(f"Shelves: {shelf_a} / {shelf_b}")

# Swap the two names -- no temp variable needed
shelf_a, shelf_b = shelf_b, shelf_a
print(f"Swapped: {shelf_a} / {shelf_b}")

# ALL_CAPS marks a value you promise not to change
MAX_BOOKS = 5
print(f"Max books per visit: {MAX_BOOKS}")

# Assigning again simply replaces the old value
books_borrowed = 2
books_borrowed = books_borrowed + 3   # now 5
books_borrowed += 1                   # shortcut for "add 1": now 6

print(f"Borrowed so far: {books_borrowed}")
