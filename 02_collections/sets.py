"""TOPIC: Sets
=====================================================================
SCENARIO
--------
You are tagging articles and comparing the skill lists of two
candidates. Duplicates should never show up twice, and you keep
asking "what do these two lists share?". Sets answer in one line.

TOPIC
-----
- A set keeps each value once: {"a", "b"} - no duplicates.
- set(my_list) drops duplicates; .add() and .discard() change it.
- Set math: | union, & intersection, - difference.
- Gotcha: an empty set is set() - {} makes an empty DICT.

QUESTIONS
---------
Q1. (predict) What does this print?
      print(len({1, 2, 2, 3, 3, 3}))
Q2. (bug spot) This code crashes. Why, and what is the fix?
      empty = {}
      empty.add(1)
Q3. (write code) saturday = ["ana", "raj", "mia"] and
    sunday = ["raj", "mia", "tom"]. Print everyone who attended
    BOTH days, using sets.

Run: python 02_collections/sets.py
Answers: answers/02_collections.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# Duplicate entries collapse; order is not guaranteed
tags = {"python", "web", "python", "tutorial"}
print(tags)
print(len(tags))               # 3 - one "python" survived

# De-duplicating a list: convert to a set (and back if needed)
raw = ["css", "html", "css", "sql"]
print(set(raw))

# .add inserts one item; .discard removes safely
# (.remove also removes, but raises KeyError if the item is absent)
tags.add("docker")
tags.discard("web")
tags.discard("web")            # no error - it was already gone
print(tags)

# Set math reads like plain English
frontend = {"html", "css", "python"}
backend = {"python", "sql", "css"}

print(frontend | backend)      # everything, once
print(frontend & backend)      # in both
print(frontend - backend)      # only in frontend

# Membership: the clean way to ask "is it there?"
print("sql" in backend)        # True
