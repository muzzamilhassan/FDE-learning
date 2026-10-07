"""
Answers for 04_functions - try the questions first!
"""

# ------------------------------------------------------------------
# functions.py
# ------------------------------------------------------------------

# Q1: "B". classify(85) fails the first check (85 < 90), passes
#     the second (85 >= 80), and `return` exits before "C".
def classify(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    return "C"

print(classify(85))            # B

# Q2: double() only PRINTS; with no return it hands back None,
#     and None * 10 raises TypeError. Return the value instead.
def double(price):
    return price * 2

print(double(4) * 10)          # 80

# Q3: return both values as a tuple, then unpack in one line.
def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([4, 11, 7, 2])
print(low, high)               # 2 11

# ------------------------------------------------------------------
# arguments.py
# ------------------------------------------------------------------

# Q1: "large latte" then "small tea". Positionals match by
#     order; keywords match by NAME, so swapped order still works.
def order(drink, size):
    return f"{size} {drink}"

print(order("latte", size="large"))
print(order(size="small", drink="tea"))

# Q2: ['urgent', 'later']. The default list is created ONCE when
#     the def line runs, so both calls share one list. Default
#     to None and build a fresh list inside.
def add_tag(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags

print(add_tag("urgent"), add_tag("later"))    # ['urgent'] ['later']

# Q3: *scores gathers any number of values into a tuple, so
#     sum() and len() work on it directly.
def average(*scores):
    return sum(scores) / len(scores)

print(average(8, 9, 10))       # 9.0

# ------------------------------------------------------------------
# lambda.py
# ------------------------------------------------------------------

# Q1: ['fig', 'pear', 'banana'] - sorted by length 3, 4, 6.
words = ["banana", "fig", "pear"]
print(sorted(words, key=lambda word: len(word)))

# Q2: dicts have no < ordering, so sorting them directly
#     crashes. Add a key so sorted compares the ages instead.
users = [{"name": "Ann", "age": 30}, {"name": "Bo", "age": 25}]
by_age = sorted(users, key=lambda user: user["age"])
for user in by_age:
    print(user["name"])        # Bo, then Ann

# Q3: key= works in sorted and max alike; the lambda picks the
#     field to compare.
products = [
    {"name": "pen", "price": 3},
    {"name": "bag", "price": 25},
    {"name": "cup", "price": 9},
]
cheapest_first = sorted(products, key=lambda product: product["price"])
names = []
for product in cheapest_first:
    names.append(product["name"])
print(names)                   # ['pen', 'cup', 'bag']
priciest = max(products, key=lambda product: product["price"])
print(priciest["name"])        # bag

# ------------------------------------------------------------------
# map_filter_reduce.py
# ------------------------------------------------------------------

# Q1: [1, 4, 9, 16] - map squares every item, list() collects.
nums = [1, 2, 3, 4]
print(list(map(lambda num: num * num, nums)))

# Q2: [11, 21] then []. A map object is a lazy one-pass
#     iterator: after the first list() it is exhausted.
totals = map(lambda value: value + 1, [10, 20])
print(list(totals), list(totals))    # [11, 21] []

# Q3: Convert first, then filter, then sum - one step per line.
raw = ["3", "15", "8", "22", "10"]
amounts = list(map(int, raw))
big = list(filter(lambda amount: amount >= 10, amounts))
print(sum(big))                # 47

# ------------------------------------------------------------------
# comprehensions.py
# ------------------------------------------------------------------

# Q1: [1, 9, 25] - the odd numbers 1, 3, 5 pass the filter,
#     then get squared.
nums = [1, 2, 3, 4, 5]
print([num * num for num in nums if num % 2 == 1])

# Q2: name.upper (no parentheses) references the method without
#     CALLING it. Add the (): name.upper().
names = ["ada", "bo"]
caps = [name.upper() for name in names]
print(caps)                    # ['ADA', 'BO']

# Q3: Loop over the tuples, keep score >= 60, and build
#     name -> score pairs.
scores = [("ada", 90), ("bo", 55), ("cy", 72)]
passed = {name: score for name, score in scores if score >= 60}
print(passed)                  # {'ada': 90, 'cy': 72}

# ------------------------------------------------------------------
# Run: python answers/04_functions.py
# ------------------------------------------------------------------
