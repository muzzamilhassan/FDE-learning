"""
Answers for 11_typing - try the questions first!
"""

from dataclasses import dataclass, field

# ------------------------------------------------------------------
# type_hints.py
# ------------------------------------------------------------------

# Q1: haha then 9. Hints are not checked while the code runs --
#     repeat(3, 3) passes ints where str was promised and still
#     works, because 3 * 3 is just 9.

# Q2: The two parameters have no hints, so callers cannot tell what
#     to pass. Full signature:
#     def split_total(amount: float, people: int) -> float:

# Q3:

def average(numbers: list[float]) -> float:
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


# ------------------------------------------------------------------
# dataclasses.py
# ------------------------------------------------------------------

# Q1: Point(x=2, y=0) then True. y fills from its default, and
#     dataclass == compares field values.

# Q2: A plain `= []` default would be ONE shared list for every
#     Cart, so Python refuses it with ValueError: mutable default
#     <class 'list'> ... The fix: field(default_factory=list)

# Q3:

@dataclass
class Book:
    title: str
    author: str
    pages: int
    shelf: str = "to-read"


if __name__ == "__main__":
    print("average []       ->", average([]))
    print("average [2, 4, 6]->", average([2, 4, 6]))
    book_a = Book("Fluent Python", "Luciano Ramalho", 790)
    book_b = Book("Fluent Python", "Luciano Ramalho", 790)
    print(book_a)
    print("equal:", book_a == book_b)


# ------------------------------------------------------------------
# Run: python answers/11_typing.py
# ------------------------------------------------------------------
