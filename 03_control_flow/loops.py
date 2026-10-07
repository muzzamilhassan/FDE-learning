"""TOPIC: Loops (for, while, range, enumerate)
=====================================================================
SCENARIO
--------
You are printing a receipt for a customer's order. You need a
countdown before the "order confirmed" screen, numbered line
items, and a queue that keeps being served until it is empty.

TOPIC
-----
- for walks over any sequence: lists, strings, and range().
- range(stop) counts from 0 and never includes stop.
- enumerate(items, start=1) gives the position AND the item.
- Gotcha: a while whose condition never turns False runs forever.

QUESTIONS
---------
Q1. (predict) What does this print?
      total = 0
      for num in range(1, 5):
          if num == 3:
              continue
          total += num
      print(total)
Q2. (bug spot) This countdown never stops. Why?
      count = 3
      while count > 0:
          print(count)
Q3. (write code) Given dishes = ["Pizza", "Salad", "Soup"], write
    a for loop with enumerate that prints:
      1. Pizza
      2. Salad
      3. Soup

Run: python 03_control_flow/loops.py
Answers: answers/03_control_flow.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# range(stop) counts from 0 up to (but not including) stop
for number in range(3):
    print(number, end=" ")
print()                        # 0 1 2

# enumerate gives the position and the value together
fruits = ["apple", "banana", "cherry"]
for position, fruit in enumerate(fruits, start=1):
    print(f"{position}. {fruit}")

# A while loop must move its condition toward False
queue = 3
while queue > 0:
    print(f"Serving... {queue} left")
    queue -= 1                 # without this line: infinite loop

# A negative step counts down - and still stops before 0
for count_down in range(3, 0, -1):
    print(count_down, end=" ")
print()                        # 3 2 1

# break stops the whole loop; continue skips only this round
for num in range(1, 6):
    if num == 3:
        continue               # skip 3 entirely
    if num == 5:
        break                  # stop before printing 5
    print(num, end=" ")
print()                        # 1 2 4
