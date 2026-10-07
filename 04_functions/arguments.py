"""TOPIC: Arguments
=====================================================================
SCENARIO
--------
Your hotel-booking app has one book_room() function, but calls
come from everywhere: a web form, a terminal, a test. Some callers
pass every option; most pass just a name. Argument kinds let one
function serve all of them.

TOPIC
-----
- Positional arguments match by order; keywords match by name.
- A default (nights=1) fills in when the caller leaves it out.
- *args packs extra positional values into a tuple; **kwargs
  packs extra keyword values into a dict.
- Gotcha: a mutable default like [] is built ONCE and shared by
  every call.

QUESTIONS
---------
Q1. (predict) What do these two prints show?
      def order(drink, size):
          return f"{size} {drink}"
      print(order("latte", size="large"))
      print(order(size="small", drink="tea"))
Q2. (bug spot) In add_tag below, what does the SECOND call
    print, and why is that a surprise? Fix it so each call
    starts fresh.
Q3. (write code) Write average(*scores) that returns the average
    of any number of scores, then call it with three scores and
    print the result.

Run: python 04_functions/arguments.py
Answers: answers/04_functions.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

def book_room(guest, nights=1, breakfast=False):
    plan = "breakfast included" if breakfast else "room only"
    return f"{guest}: {nights} night(s), {plan}"

print(book_room("Aisha", 3))               # positional: order matters
print(book_room(nights=2, guest="Ben"))    # keywords: any order works
print(book_room("Chen", breakfast=True))   # mix: positionals first

# GOTCHA: a mutable default is built ONCE and shared by all calls
def add_tag(tag, tags=[]):     # every call mutates the SAME list
    tags.append(tag)
    return tags

print(add_tag("urgent"))       # ['urgent']
print(add_tag("later"))        # ['urgent', 'later'] - surprise!

# The fix: default to None and build a fresh list inside
def add_tag_fixed(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags

print(add_tag_fixed("urgent"), add_tag_fixed("later"))

# *args: extra positional values arrive as a TUPLE
def total(*prices):
    return sum(prices)

print(total(10, 20, 5))        # 35

# **kwargs: extra keyword values arrive as a DICT
def profile(name, **details):
    print(name, details)

profile("Ravi", city="Pune", age=30)

# A bare * makes later parameters keyword-only: callers MUST name them
def retry(attempts=3, *, timeout=5):
    return f"{attempts} tries, timeout={timeout}s"

print(retry(timeout=10))       # retry(10) alone would be a TypeError
