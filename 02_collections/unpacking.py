"""TOPIC: Unpacking
=====================================================================
SCENARIO
--------
Your app stores settings rows like ("theme", "dark"), merges user
overrides into defaults, and passes a whole list of values into a
function in one call. Unpacking splits values apart and spreads
them back out in one clean line.

TOPIC
-----
- low, high = point pulls the values straight into variables.
- A star catches everything left: first, *rest = items.
- {**defaults, **extra} merges dicts - later keys win.
- At call time * spreads a list into arguments; ** spreads a
  dict into keyword arguments.

QUESTIONS
---------
Q1. (predict) What does this print?
      first, *middle, last = [1, 2, 3, 4, 5]
      print(middle)
Q2. (bug spot) first, second = [1, 2, 3] crashes. Which error
    is it, and name one way to fix it.
Q3. (write code) Write add(first_num, second_num, third_num)
    that returns the sum, then call it by spreading
    values = [5, 10, 15] with * and print the result.

Run: python 02_collections/unpacking.py
Answers: answers/02_collections.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# Unpack a tuple or list into variables - the counts must match
point = (10, 20)
low_num, high_num = point
print(low_num, high_num)       # 10 20

# A star catches "everything left"
first, *rest = [1, 2, 3, 4]
print(first, rest)             # 1 [2, 3, 4]

first, *middle, last = [1, 2, 3, 4, 5]
print(middle)                  # [2, 3, 4]

# Underscore receives a value you are ignoring
person_name, _, city = ("Ada", 37, "London")
print(person_name, city)       # Ada London

# ** merges dicts inside a literal - later keys win
defaults = {"theme": "light", "lang": "en"}
overrides = {"theme": "dark"}
config = {**defaults, **overrides}
print(config)                  # {'theme': 'dark', 'lang': 'en'}

# * spreads a list into separate positional arguments
def add(first_num, second_num, third_num):
    return first_num + second_num + third_num

values = [5, 10, 15]
print(add(*values))            # 30 - same as add(5, 10, 15)

# ** spreads a dict into keyword arguments
def greet(name, greeting):
    return f"{greeting}, {name}!"

info = {"name": "Ada", "greeting": "Hello"}
print(greet(**info))           # Hello, Ada!
