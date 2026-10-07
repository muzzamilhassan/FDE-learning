"""
Answers for 09_python_features - try the questions first!
"""

import functools
import time
from contextlib import contextmanager

# ------------------------------------------------------------------
# iterators.py
# ------------------------------------------------------------------

# Q1: "h" then "i", then next(it) raises StopIteration and crashes.
# Why: strings iterate one character at a time, and the third
# next() is one too many.
it = iter("hi")
print("iter Q1:", next(it), next(it))      # h i
try:
    next(it)
except StopIteration:
    print("iter Q1: StopIteration raised (caught so this file runs)")

# Q2: an iterator is one-way. The first sum(it) used it all up, so
#     the second sum sees an empty iterator and returns 0. Use
#     sum(nums) instead - it builds a fresh iterator each time.
nums = [1, 2, 3]
print("iter Q2:", sum(nums), sum(nums))    # 6 6

# Q3: __iter__ returns the iterator; __next__ gives the next value
#     or raises StopIteration when done.
class Countdown:
    def __init__(self, start):
        self.count = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.count == 0:
            raise StopIteration
        value = self.count
        self.count -= 1
        return value


print("iter Q3:", list(Countdown(3)))      # [3, 2, 1]

# ------------------------------------------------------------------
# generators.py
# ------------------------------------------------------------------

# Q1: "[1, 2]" then "[]".
# Why: a generator is consumed once; the second list() finds it
# already empty.
def pair():
    yield 1
    yield 2


gen = pair()
print("gen Q1:", list(gen), list(gen))     # [1, 2] []

# Q2: `return i * 2` exits the whole function on the first loop pass,
#     so only 0 ever comes out. yield hands out a value and KEEPS
#     going.
def doubles(number):
    for i in range(number):
        yield i * 2                        # fix: yield, not return


print("gen Q2:", list(doubles(3)))         # [0, 2, 4]

# Q3: yield inside a loop gives one Fibonacci number per request.
def fibonacci(count):
    current = 0
    nxt = 1
    for _ in range(count):
        yield current
        current, nxt = nxt, current + nxt


print("gen Q3:", list(fibonacci(7)))       # [0, 1, 1, 2, 3, 5, 8]

# ------------------------------------------------------------------
# decorators.py
# ------------------------------------------------------------------

# Q1: "HELLO".
# Why: @shout replaces greet with wrapper, which calls the original
# greet and upper-cases whatever it returns.
def shout(func):
    def wrapper():
        return func().upper()
    return wrapper


@shout
def greet():
    return "hello"


print("dec Q1:", greet())                  # HELLO

# Q2: the wrapper computes func(...) * 2 but never returns it, so
#     the function falls off the end and returns None. Add `return`.
def double(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs) * 2   # fix: return the result
    return wrapper


@double
def get_price():
    return 10


print("dec Q2:", get_price())              # 20

# Q3: keep the count in the enclosing scope; bump it on every call.
def count_calls(func):
    calls = 0

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal calls
        calls += 1
        result = func(*args, **kwargs)
        print(f"dec Q3: {func.__name__} has run {calls} time(s)")
        return result

    return wrapper


@count_calls
def ping():
    return "pong"


ping()
ping()
# dec Q3: ping has run 1 time(s)
# dec Q3: ping has run 2 time(s)

# ------------------------------------------------------------------
# context_managers.py
# ------------------------------------------------------------------

# Q1: "<b>", "bold text", "</b>" - in that order.
# Why: setup runs on entering, the block runs at the yield, cleanup
# runs on leaving.
@contextmanager
def tag(name):
    print(f"<{name}>")
    yield
    print(f"</{name}>")


with tag("b"):
    print("cm Q1: bold text")

# Q2: "done", "work", "start".
# Why: lines BEFORE the yield are setup (run on entering); lines
# AFTER it are cleanup (run on leaving). The two are swapped.
@contextmanager
def tracker():
    print("cm Q2: start")     # setup belongs BEFORE the yield
    yield
    print("cm Q2: done")      # cleanup belongs AFTER the yield


with tracker():
    print("cm Q2: work")

# Q3: __enter__ saves the start time; __exit__ always runs, so the
#     elapsed time prints even if the block crashes.
class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        elapsed = time.perf_counter() - self.start
        print(f"cm Q3: block took {elapsed:.4f}s")
        return False               # never hide errors


with Timer():
    print(f"cm Q3: summed to {sum(range(200_000))}")

# ------------------------------------------------------------------
# Run: python answers/09_python_features.py
# ------------------------------------------------------------------
