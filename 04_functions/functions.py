"""TOPIC: Functions
=====================================================================
SCENARIO
--------
You are building a tiny expense tracker. The same "format a
receipt" logic is copy-pasted in three places, so every bug fix
means three edits. Functions let you write logic once, give it a
name, and reuse it everywhere.

TOPIC
-----
- def name(parameters): defines a function; the body is indented.
- return hands a value back and exits the function right away.
- Printing is NOT returning - no return means you get None back.
- return first, second packs two values into one tuple; unpack
  them at the call site.

QUESTIONS
---------
Q1. (predict) What does this print, and why only one letter?
      def classify(score):
          if score >= 90:
              return "A"
          if score >= 80:
              return "B"
          return "C"
      print(classify(85))
Q2. (bug spot) The last line raises TypeError. Why? Fix it.
      def double(price):
          print(price * 2)
      total = double(4)
      print(total * 10)
Q3. (write code) Write min_max(numbers) that returns the
    smallest and largest value, then unpack both in one line:
    low, high = min_max([4, 11, 7, 2])

Run: python 04_functions/functions.py
Answers: answers/04_functions.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

def greet(name):
    return f"Hello, {name}!"

print(greet("Sam"))            # Hello, Sam!

# return exits right away, so later checks never run - no else needed
def classify(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    return "C"

print(classify(95), classify(85), classify(40))    # A B C

# Two returned values arrive packed in one tuple; unpack in one line
def min_and_max(numbers):
    return min(numbers), max(numbers)

low, high = min_and_max([5, 2, 9, 1, 7])
print(low, high)               # 1 9

# Printing is not returning: no return means you get None back
def log_event(message):
    print(f"[LOG] {message}")

result = log_event("app started")
print(result)                  # None
