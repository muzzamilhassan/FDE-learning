"""TOPIC: Comprehensions
=====================================================================
SCENARIO
--------
You are adding search to a notes app. Incoming tags arrive messy:
duplicates, stray whitespace, mixed case. Comprehensions let you
build the clean list, the lookup dict, and the unique-letter set
in one readable line each.

TOPIC
-----
- [expression for item in items] builds a list in one line.
- An if at the end filters: keep only the matching items.
- {key: value for ...} builds a dict; {value for ...} builds a
  set (duplicates collapse).
- Gotcha: [name.upper for name in names] forgets the () - you
  collect methods instead of text.

QUESTIONS
---------
Q1. (predict) What does this print?
      nums = [1, 2, 3, 4, 5]
      print([num * num for num in nums if num % 2 == 1])
Q2. (bug spot) The result holds method objects, not text. Why?
    What one character fixes it?
      names = ["ada", "bo"]
      caps = [name.upper for name in names]
Q3. (write code) scores = [("ada", 90), ("bo", 55), ("cy", 72)].
    Write ONE dict comprehension that keeps only the names
    scoring 60 or more: {"ada": 90, "cy": 72}.

Run: python 04_functions/comprehensions.py
Answers: answers/04_functions.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

tags = ["  tech ", "NEWS", "tech", "  ", "fun"]

# Transform: the expression on the left runs for every item
clean = [tag.strip().lower() for tag in tags]
print(clean)                   # ['tech', 'news', 'tech', '', 'fun']

# Filter: the trailing if decides what gets kept
kept = [tag for tag in clean if tag]    # '' is falsy, so it drops
print(kept)                    # ['tech', 'news', 'tech', 'fun']

# Transform + filter together in a single line
short = [tag.upper() for tag in kept if len(tag) <= 4]
print(short)                   # ['TECH', 'NEWS', 'TECH', 'FUN']

# Dict comprehension: build key -> value pairs in one pass
prices = {"pen": 3, "bag": 25, "cup": 9}
with_tax = {item: round(cost * 1.2, 2) for item, cost in prices.items()}
print(with_tax)                # {'pen': 3.6, 'bag': 30.0, 'cup': 10.8}

# Set comprehension: like a list comp, but duplicates collapse
letters = {tag[0] for tag in kept}
print(letters)                 # {'t', 'n', 'f'} (any print order)

# Two `for`s in one comprehension is legal but getting dense
matrix = [[1, 2], [3, 4]]
flat = [num for row in matrix for num in row]
print(flat)                    # [1, 2, 3, 4] - a plain loop is clearer
