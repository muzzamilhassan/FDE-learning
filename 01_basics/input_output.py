"""TOPIC: Input and Output
=====================================================================
SCENARIO
--------
Your quiz app greets the player by name, shows the score with two
decimals, and asks a question before the first round. Everything
going out goes through print() and everything coming in comes
through input().

TOPIC
-----
- print() joins values with spaces; sep= and end= change that.
- f-strings format values: {price:.2f}, {n:,}, {p:.1%}.
- input() ALWAYS returns text, even when the user types 5.
- Gotcha: text + number crashes - convert first with int().

QUESTIONS
---------
Q1. (predict) What exactly do these two lines print?
      print("a", "b", sep="-", end="!")
      print("c")
Q2. (bug spot) The user types 5, then nums + "0" prints "50".
    Why is that text, and how do you get the number 50?
Q3. (write code) Read a name and an age from input, then print
    "<name> will be <age + 1> next year." (convert the age!).

Run: python 01_basics/input_output.py
Answers: answers/01_basics.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# print() takes several values and joins them with spaces
print("Hello", "World", sep=" - ")     # Hello - World
print("No newline here", end=" -> ")   # end= replaces the newline
print("done")

# f-strings can format a value while inserting it
price = 1234.5
print(f"Total: ${price:,.2f}")         # Total: $1,234.50
accuracy = 0.876
print(f"Accuracy: {accuracy:.1%}")     # Accuracy: 87.6%

# input() pauses and ALWAYS gives back text - even for "5".
# Convert numbers right away: age = int(input("Age: "))
# The `or "Guest"` below swaps an empty answer for a default.
try:
    name = input("Your name (or press enter): ") or "Guest"
    print(f"Welcome, {name}!")
except EOFError:
    print("(no keyboard here - imagine a name was typed)")
