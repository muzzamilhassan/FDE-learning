"""TOPIC: Conditions (if / elif / else)
=====================================================================
SCENARIO
--------
You are building the checkout page for a small online store. It
must pick the right shipping fee, badge top scorers, and label the
day as a weekend. Every one of those decisions is a condition.

TOPIC
-----
- if / elif / else: the FIRST True branch runs, the rest is
  skipped.
- The block is the indented lines (4 spaces) - no braces.
- "value_if_true if condition else value_if_false" picks a value
  in one line.
- Gotcha: order matters - put the most specific check first.

QUESTIONS
---------
Q1. (predict) What does this print?
      temp = 25
      label = "Hot" if temp > 20 else "Cold"
      print(10 < temp < 30, label)
Q2. (bug spot) A user with score 95 sees "Pass" instead of
    "Distinction". Why, and how do you fix it?
      if score >= 60:
          grade = "Pass"
      elif score >= 90:
          grade = "Distinction"
      else:
          grade = "Fail"
Q3. (write code) Write shipping_cost(total) using a conditional
    expression: 0 when total >= 50, otherwise 4.99. Print the
    cost for totals of 75 and 30.

Run: python 03_control_flow/conditions.py
Answers: answers/03_control_flow.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# Only the first True branch runs; the rest of the chain is skipped
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:              # matched here...
    grade = "B"                # ...so "else" is never checked
else:
    grade = "C"
print(f"Score {score} -> Grade {grade}")

# A conditional expression produces a value in a single line
age = 20
status = "Adult" if age >= 18 else "Minor"
print(status)                  # Adult

# Chained comparison reads like maths; both sides must hold
temperature = 15
if 10 < temperature < 20:
    print("mild weather")

# Combine conditions with and / or / not
day = "Saturday"
is_weekend = day == "Saturday" or day == "Sunday"
print(is_weekend)              # True
