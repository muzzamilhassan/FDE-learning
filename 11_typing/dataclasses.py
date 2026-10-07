"""TOPIC: Dataclasses
=====================================================================
SCENARIO
--------
Your shop app stores customer records: name, tier, and a list of
tags. Writing the same setup code for every record type is boring
and easy to get wrong. @dataclass writes that code for you.

TOPIC
-----
- Put @dataclass on a class and list its fields with types. You
  get __init__, nice printing, and == for free.
- Printing shows every field: Customer(name='Ana', tier='free').
- == compares field VALUES: same values means equal records.
- Gotcha: list and dict defaults need field(default_factory=list).
  A plain `= []` is refused, because one shared list would leak
  between records.

QUESTIONS
---------
Q1. (predict)
        @dataclass
        class Point:
            x: int
            y: int = 0

        p = Point(2)
        q = Point(2, 0)
        print(p)
        print(p == q)
    What two lines print?
Q2. (bug spot)
        @dataclass
        class Cart:
            items: list[str] = []
    What error does Python raise, and what is the fix?
Q3. (write code) Write a Book dataclass with title, author, pages,
    and a shelf default of "to-read". Make two identical books,
    print one, and print whether they are equal.

Run: python -m 11_typing.dataclasses   (from the repo root)
Answers: answers/11_typing.py
=====================================================================
"""

from dataclasses import dataclass, field

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# NOTE: this file is named dataclasses.py, same as Python's own
# module -- that is why we run it with -m from the repo root.

# @dataclass + typed fields = init, printing and == done for you.
@dataclass
class Customer:
    name: str
    tier: str = "free"
    tags: list[str] = field(default_factory=list)   # fresh list each


ana = Customer("Ana")
print(ana)

# == compares the field values, not which object it is.
ana_twin = Customer("Ana")
print("equal:", ana == ana_twin)

# Each record owns its own tags list.
ana.tags.append("early")
print("twin tags:", ana_twin.tags)
