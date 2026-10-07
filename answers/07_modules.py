"""
Answers for 07_modules - try the questions first!
"""

# ------------------------------------------------------------------
# main.py
# ------------------------------------------------------------------

# Q1: "__main__" (main.py, the file you ran) and "math_utils" (the
#     file you imported). Running "python math_utils.py" ALSO runs
#     its if __name__ == "__main__": self-test block - importing it
#     never does.
import json                            # a stdlib module, safe to import

print("this file's __name__        =", __name__)      # __main__
print("imported module's __name__ =", json.__name__)  # json

# Q2: `import math_utils` binds only the NAME math_utils - add lives
#     inside it, so bare add(2, 3) is a NameError. Two fixes:
#       math_utils.add(2, 3)            # fix 1: go through the module
#       from math_utils import add      # fix 2: import the name itself
#       add(2, 3)

# Q3: add this function to math_utils.py, then use it in main.py.
def average(numbers):
    return sum(numbers) / len(numbers)

# In main.py you would write:
#   from math_utils import add, average
#   print(average([2, 4, 9]))           # 5.0

print("average([2, 4, 9]) =", average([2, 4, 9]))    # 5.0

# ------------------------------------------------------------------
# math_utils.py (no questions - one note)
# ------------------------------------------------------------------
# Its assert self-tests run only via "python math_utils.py", because
# an imported module's __name__ is "math_utils", not "__main__".

# ------------------------------------------------------------------
# user_service.py (no questions - one note)
# ------------------------------------------------------------------
# get_users returns list(self._users), a COPY. A caller sorting or
# changing their copy cannot corrupt the service's real list.

# ------------------------------------------------------------------
# Run: python answers/07_modules.py
# ------------------------------------------------------------------
