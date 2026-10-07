"""TOPIC: Equality (== vs is)
=====================================================================
SCENARIO
--------
Your bookmark app saves a list of links, then asks two questions:
"did the user already save this list?" and "is this field empty?".
Mixing up == and is makes both checks lie to you.

TOPIC
-----
- == asks: do the two values look the same?
- is asks: are they literally the same object in memory?
- Two separately made lists are == but never is.
- Gotcha: test for "nothing" with `is None`, not `== None`.

QUESTIONS
---------
Q1. (predict) What does this print?
      print([1, 2] == [1, 2], [1, 2] is [1, 2])
Q2. (bug spot) A teammate wrote `if saved == None:` to detect
    "nothing saved yet". Why is `is None` the right tool here?
Q3. (write code) With items_a = ["pen"] and items_b = ["pen"],
    print "same contents" when == is True, and "same object"
    only when `is` is True.

Run: python 01_basics/equality.py
Answers: answers/01_basics.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# == compares what is INSIDE, so two equal lists match
list_one = [1, 2]
list_two = [1, 2]
print(list_one == list_two)     # True  - same contents
print(list_one is list_two)     # False - two separate objects

# is compares identity: one object with two names
alias = list_one
print(alias is list_one)        # True - literally the same list

# The Python idiom for "is it nothing?" is `is None`
bookmarks = None
print(bookmarks is None)        # True

# == surprises worth knowing
print(1 == True)                # True  - bools ARE numbers
print(0 == False)               # True  - same reason
print("1" == 1)                 # False - text vs number
print("a" == "a")               # True  - text compares by value
