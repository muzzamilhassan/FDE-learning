"""
Answers for 01_basics - try the questions first!
"""

# ------------------------------------------------------------------
# variables.py
# ------------------------------------------------------------------

# Q1: 2 + 3 makes 5, then += 1 adds one more - so 6 prints.
books_borrowed = 2
books_borrowed = books_borrowed + 3
books_borrowed += 1
print(f"Borrowed so far: {books_borrowed}")    # Borrowed so far: 6

# Q2: Reading a name before it is assigned raises NameError -
#     Python does not guess what `city` should be.
city = "Paris"
print(city)                    # works only AFTER the assignment

# Q3: Three variables, one f-string sentence that uses all three.
title = "The Pragmatic Learner"
price = 12.99
in_stock = True
print(f"{title} costs ${price}. In stock: {in_stock}")

# ------------------------------------------------------------------
# data_types.py
# ------------------------------------------------------------------

# Q1: 7 is an int, but the / operator ALWAYS produces a float,
#     even when the division is exact.
print(type(7))                 # <class 'int'>
print(type(7 / 1))             # <class 'float'>

# Q2: "19.99" is not a whole number, so int() raises ValueError -
#     convert with float() instead.
price_text = "19.99"
price = float(price_text)
print(price, type(price))      # 19.99 <class 'float'>

# Q3: Convert once, then normal maths works on the int.
number = int("42") * 2
print(number, type(number))    # 84 <class 'int'>

# ------------------------------------------------------------------
# strings.py
# ------------------------------------------------------------------

# Q1: Slices include the start index but EXCLUDE the stop index,
#     so [1:4] takes indexes 1, 2 and 3 -> "yth".
print("Python"[1:4])           # yth

# Q2: Strings are immutable - .upper() returns a NEW string and
#     throws it away unless you assign it back.
shout = "hey"
shout = shout.upper()          # capture the new string
print(shout)                   # HEY

# Q3: Chain .strip() (spaces) with .title() (capitalisation).
display_name = "  ada LOVELACE  ".strip().title()
print(display_name)            # Ada Lovelace

# ------------------------------------------------------------------
# operators.py
# ------------------------------------------------------------------

# Q1: // counts how many whole 2s fit in 7 (3) and % gives the
#     leftover remainder (1).
print(7 // 2, 7 % 2)           # 3 1

# Q2: / always returns a float (4.5); // gives the whole-number
#     floor when you are counting indivisible things.
items = 9
print(items // 2)              # 4

# Q3: `and` is True only when BOTH sides are True - exactly the
#     rule for entering.
age = 20
has_ticket = True
print(age >= 18 and has_ticket)    # True

# ------------------------------------------------------------------
# input_output.py
# ------------------------------------------------------------------

# Q1: sep= replaces the space between values and end= replaces
#     the newline, so the second print continues on that line.
print("a", "b", sep="-", end="!")
print("c")                     # a-b!c

# Q2: input() ALWAYS returns str, so + glues text ("50") instead
#     of adding numbers. Convert first to get the number 50.
nums = "5"                     # what input() gave back
print(nums + "0")              # 50 - but as TEXT
print(int(nums) * 10)          # 50 - a real number

# Q3: Convert immediately with int(); `or` handles an empty answer.
#     (try/except just keeps this file runnable without a keyboard.)
try:
    player_name = input("Name: ") or "Guest"
    age_text = input("Age: ")
    player_age = int(age_text) if age_text else 0
    print(f"{player_name} will be {player_age + 1} next year.")
except EOFError:
    print("(no input available - run me in a terminal)")

# ------------------------------------------------------------------
# equality.py
# ------------------------------------------------------------------

# Q1: == compares contents (equal) while `is` compares identity,
#     and two separately written lists are two different objects.
print([1, 2] == [1, 2], [1, 2] is [1, 2])    # True False

# Q2: There is exactly one None object, so `is None` asks the
#     identity question directly - `== None` can be tricked by a
#     value with its own comparison rules.
saved = None
if saved is None:
    print("nothing saved yet")

# Q3: == fires on equal contents; `is` fires only for one shared
#     object (items_b is a separate copy, so it never prints).
items_a = ["pen"]
items_b = ["pen"]
if items_a == items_b:
    print("same contents")
if items_a is items_b:
    print("same object")       # never prints here

# ------------------------------------------------------------------
# Run: python answers/01_basics.py
# ------------------------------------------------------------------
