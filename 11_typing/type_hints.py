"""TOPIC: Type Hints
=====================================================================
SCENARIO
--------
A teammate calls your get_price function. Is the input a number, a
code string, or either? Type hints let you write the answer right
in the code, so editors autocomplete correctly and tools catch
mistakes before the program even runs.

TOPIC
-----
- A hint says what type a value should be: `count: int = 0` for a
  variable, `def fee(amount: float) -> str` for a function.
- `X | None` means "X, or nothing". `X | Y` means "either one".
- Containers take a type too: list[str], dict[str, int].
- Gotcha: Python does NOT check hints while running -- wrong types
  still run. Checkers like mypy catch them before you run.

QUESTIONS
---------
Q1. (predict)
        def repeat(text: str, times: int = 2) -> str:
            return text * times

        print(repeat("ha"))
        print(repeat(3, 3))
    What two lines print, and why does the second one work at all?
Q2. (bug spot)
        def split_total(amount, people) -> float:
            return amount / people
    What is missing from this signature? Write the full one.
Q3. (write code) Write average(numbers: list[float]) -> float that
    returns 0.0 for an empty list, otherwise the mean. Try it on
    [] and [2, 4, 6].

Run: python 11_typing/type_hints.py
Answers: answers/11_typing.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# A hint after a name says what should live in it.
price: float = 9.99
title: str = "NumPy basics"
print(title, price)


# Functions: one type per input, -> type for the return.
def fee(amount: float) -> str:
    return f"fee = {amount / 10}"


print(fee(50.0))


# `X | None`: the result might be missing -- say so up front.
# dict[str, str] means: str keys, str values.
def find_email(book: dict[str, str], name: str) -> str | None:
    return book.get(name)


emails = {"ana": "ana@mail.com"}
print(find_email(book=emails, name="ana"))    # ana@mail.com
print(find_email(book=emails, name="sam"))    # None


# Containers take a type too: this one takes a list of ints.
def total(counts: list[int]) -> int:
    return sum(counts)


print(total([2, 4, 6]))

# Hints are not enforced -- Python runs this wrong-typed line anyway.
age: int = "not a number"
print("assigned anyway:", age)
