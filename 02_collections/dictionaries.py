"""TOPIC: Dictionaries
=====================================================================
SCENARIO
--------
You are storing user profiles: name, age, role, email. You want to
fetch any field instantly by name, add fields over time, and
handle missing ones gracefully instead of crashing.

TOPIC
-----
- A dict maps keys to values: {"name": "Ada"}. Keys are unique,
  values can repeat.
- .get(key, default) gives back the default instead of crashing.
- Assigning to a key adds it or overwrites it; .pop(key) removes.
- Gotcha: user["missing"] raises KeyError - use .get() or check
  with `in` first.

QUESTIONS
---------
Q1. (predict) With stock = {"apple": 3, "pear": 0}, what does
    this print?
      print(stock.get("banana", 0) + stock["apple"])
Q2. (bug spot) This crashes whenever "banana" is not in stock.
    Why, and what is the fix?
      if stock["banana"] > 0:
          print("We have bananas")
Q3. (write code) Loop over the word "banana" and build a dict
    mapping each letter to how many times it appears.

Run: python 02_collections/dictionaries.py
Answers: answers/02_collections.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

user = {"name": "Alice", "age": 25, "role": "Developer"}

# Square brackets read by key - but crash if the key is missing
print(user["name"])                    # Alice

# .get() returns a default for missing keys instead
print(user.get("email", "not provided"))     # not provided
print("email" in user)                 # False - `in` checks keys

# Assigning adds a new key, or overwrites an existing one
user["email"] = "alice@example.com"    # new key
user["age"] = 26                       # existing key updated
print(user)

# .pop() removes a key AND gives back its value
old_role = user.pop("role")
print(old_role, list(user.keys()))

# The most common dict loop: pairs from .items()
for key, value in user.items():
    print(f"  {key}: {value}")

# A practical pattern: counting things safely
word = "level"
counts = {}
for letter in word:
    counts[letter] = counts.get(letter, 0) + 1
print(counts)                  # {'l': 2, 'e': 2, 'v': 1}

# | merges two dicts; the right side wins on duplicate keys
base = {"theme": "light", "font": 12}
local = {"font": 14}
print(base | local)            # {'theme': 'light', 'font': 14}
