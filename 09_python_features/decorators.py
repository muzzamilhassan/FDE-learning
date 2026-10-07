"""TOPIC: Decorators
=====================================================================
SCENARIO
--------
You keep copy-pasting the same "started / finished" log lines into
a dozen functions. A decorator lets you write that logging once
and bolt it onto any function with a single @ line.

TOPIC
-----
- A decorator is a function that takes a function and returns a
  new function to replace it.
- @log_call above a def is shorthand for: add = log_call(add).
- The replacement (wrapper) takes *args, **kwargs, calls the
  original, and returns its result.
- Gotcha: if the wrapper forgets to return the result, every
  caller gets None.

QUESTIONS
---------
Q1. (predict) What does this print?
        def shout(func):
            def wrapper():
                return func().upper()
            return wrapper
        @shout
        def greet():
            return "hello"
        print(greet())

Q2. (bug spot) get_price() prints None instead of 20. Why?
        def double(func):
            def wrapper(*args, **kwargs):
                func(*args, **kwargs) * 2
            return wrapper
        @double
        def get_price():
            return 10
        print(get_price())

Q3. (write code) Write a count_calls decorator that prints how
    many times the decorated function has run so far, on every
    call.

Run: python 09_python_features/decorators.py
Answers: answers/09_python_features.py
=====================================================================
"""

import functools

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# Step 1: the decorator takes the original function as its argument
def log_call(func):
    # Step 2: wrapper is the replacement function
    @functools.wraps(func)        # keeps func's name and docstring
    def wrapper(*args, **kwargs):
        print(f"-> calling {func.__name__}")
        # Step 3: call the original with whatever arguments arrived
        result = func(*args, **kwargs)
        print(f"<- {func.__name__} returned {result}")
        # Step 4: ALWAYS hand the result back
        return result
    # Step 5: return the replacement
    return wrapper


# Step 6: this one line means: add = log_call(add)
@log_call
def add(a, b):
    return a + b


print(add(2, 3))
# -> calling add
# <- add returned 5
# 5


# Without the @ symbol, the same idea by hand:
def shout(func):
    def wrapper():
        return func().upper()
    return wrapper


def greet():
    return "hi there"


greet = shout(greet)              # exactly what @shout would do
print(greet())                    # HI THERE
