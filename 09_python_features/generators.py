"""TOPIC: Generators
=====================================================================
SCENARIO
--------
Your sensor app collects thousands of readings per hour. Holding
them all in a list eats memory, so instead you write a generator
that hands you one reading at a time, exactly when you ask.

TOPIC
-----
- A function with yield in it is a generator function.
- Calling it runs NOTHING - it just hands back a generator object.
- Each next() runs the body until the next yield, then pauses
  there with all its variables remembered.
- Gotcha: a generator can be consumed only ONCE. After that it is
  empty.

QUESTIONS
---------
Q1. (predict) What does this print?
        def pair():
            yield 1
            yield 2
        gen = pair()
        print(list(gen))
        print(list(gen))

Q2. (bug spot) doubles(3) should give [0, 2, 4] but gives [0].
    Why?
        def doubles(number):
            for i in range(number):
                return i * 2

Q3. (write code) Write a fibonacci(count) generator that yields
    the first count Fibonacci numbers, so
    list(fibonacci(7)) == [0, 1, 1, 2, 3, 5, 8].

Run: python 09_python_features/generators.py
Answers: answers/09_python_features.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# Step 1: a function with `yield` is a generator function
def count_up(limit):
    number = 1
    while number <= limit:
        yield number              # pause here, hand it out, wait to be asked
        number += 1


# Step 2: CALLING it runs nothing - you just get a generator object
gen = count_up(3)                 # no body code has run yet!

# Step 3: each next() runs the body up to the next yield, then pauses
print(next(gen))                  # 1
print(next(gen))                  # 2 - resumes right after the last yield

# Step 4: list() collects whatever is left of THIS generator
print(list(gen))                  # [3]


# Lazy and memory friendly: values appear one at a time, never stored
def even_squares(max_number):
    for number in range(max_number):
        if number % 2 == 0:
            yield number * number


print(list(even_squares(6)))      # [0, 4, 16]

# A generator expression: like a list comprehension but lazy
squares = (number * number for number in range(4))   # (), not []
print(sum(squares))               # 14 - made one at a time
