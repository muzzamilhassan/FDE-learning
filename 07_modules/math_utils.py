"""TOPIC: The math_utils module
=====================================================================
SCENARIO
--------
Your study app needs the same maths helpers in three different
files. They live here once, and every other file imports them
from here.

TOPIC
-----
- Any .py file is a module. Its name is the file name: math_utils.
- Every top-level function here can be imported by other files.
- Code under if __name__ == "__main__": runs only when THIS file
  is run directly - never when it is imported. A perfect spot for
  quick self-tests.

Questions live in main.py - run: cd 07_modules && python main.py
Answers: answers/07_modules.py
=====================================================================
"""

# ------------------------------------------------------------------
# MODULE CODE (other files import these)
# ------------------------------------------------------------------

def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


# ------------------------------------------------------------------
# SELF-TEST - runs only via "python math_utils.py", never on import
# ------------------------------------------------------------------

if __name__ == "__main__":
    print("Running math_utils self-tests...")
    assert add(5, 5) == 10            # assert crashes loudly if wrong
    assert multiply(3, 4) == 12
    print("All math_utils tests passed.")
