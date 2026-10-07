"""TOPIC: Modules & Imports
=====================================================================
SCENARIO
--------
Your little app now does maths AND manages users. Instead of one
huge file, that code lives in math_utils.py and user_service.py,
and main.py glues the pieces together by importing what it needs.

TOPIC
-----
- import math_utils gives you the whole module: math_utils.add(...).
- from user_service import UserService gives you one name directly.
- Every file has a __name__: "__main__" for the file you ran, and
  the module's own name for every file you imported.
- Run this file from INSIDE its folder, so Python finds its
  sibling files.

QUESTIONS
---------
Q1. (predict) main.py below ends with these two prints. What two
    values do they show when you run "python main.py"? And what
    would "python math_utils.py" do that importing it does not?
        print("my __name__                =", __name__)
        print("imported module's __name__ =", math_utils.__name__)

Q2. (bug spot) Why does the second line crash with a NameError?
        import math_utils
        print(add(2, 3))

Q3. (write code) Add an average(numbers) function to math_utils.py
    (hint: sum() and len()), import it here, and print
    average([2, 4, 9]).

Run (from inside the folder): cd 07_modules && python main.py
Answers: answers/07_modules.py
=====================================================================
"""

import math_utils                      # style 1: the whole module
from user_service import UserService   # style 2: one name, directly

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

def main():
    # style 1 keeps it obvious where each function comes from
    print("math_utils.add(10, 20)     =", math_utils.add(10, 20))
    print("math_utils.multiply(3, 4)  =", math_utils.multiply(3, 4))

    # style 2 is shorter to call
    service = UserService()
    service.add_user("Alice")
    service.add_user("Bob")
    service.add_user("Alice")          # duplicate: add_user says no
    print("service.get_users()      =", service.get_users())

    # __name__ differs: the file you ran vs a file you imported
    print("my __name__                =", __name__)
    print("imported module's __name__ =", math_utils.__name__)


if __name__ == "__main__":
    main()
