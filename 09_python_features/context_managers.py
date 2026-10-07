"""TOPIC: Context Managers
=====================================================================
SCENARIO
--------
Your backup script opens a connection, does some work, and must
ALWAYS release that connection - even if a step crashes halfway
through. A context manager bundles setup and guaranteed cleanup
into one readable with-block.

TOPIC
-----
- with obj as x: calls __enter__(), runs the block, then ALWAYS
  calls __exit__() - even if the block crashed.
- The name after as receives whatever __enter__() returned.
- Quick style: @contextmanager turns a function into a context
  manager; the yield marks where the block runs.
- Gotcha: with @contextmanager, lines BEFORE the yield are setup
  (run on entering) and lines AFTER it are cleanup (run on
  leaving). Swap them and the order flips.

QUESTIONS
---------
Q1. (predict) What does this print, in what order?
        @contextmanager
        def tag(name):
            print(f"<{name}>")
            yield
            print(f"</{name}>")
        with tag("b"):
            print("bold text")

Q2. (bug spot) This should print "start", then "work", then
    "done". What order prints, and why?
        @contextmanager
        def tracker():
            print("done")
            yield
            print("start")
        with tracker():
            print("work")

Q3. (write code) Write a Timer class whose __enter__ saves the
    start time and whose __exit__ prints how long the with-block
    took.

Run: python 09_python_features/context_managers.py
Answers: answers/09_python_features.py
=====================================================================
"""

import time
from contextlib import contextmanager

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# Class style - Step 1: __enter__ is the setup
class Step:
    def __enter__(self):
        print("step: begin")
        return self                # what `as` would bind

    def __exit__(self, exc_type, exc, tb):
        # Step 2: __exit__ ALWAYS runs, even if the block crashed
        print("step: end")
        return False               # False = never hide errors


with Step():
    print("  ...working...")


# Function style - Step 1: everything BEFORE the yield is setup
@contextmanager
def timer(label):
    start = time.perf_counter()
    try:
        # Step 2: the with-block runs right at the yield
        yield label
    finally:
        # Step 3: everything AFTER the yield is cleanup - always runs
        elapsed = time.perf_counter() - start
        print(f"{label} took {elapsed:.4f}s")


with timer("quick loop") as name:
    print(f"  timing: {name}")
    sum(range(100_000))
