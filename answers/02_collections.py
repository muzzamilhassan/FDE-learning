"""
Answers for 02_collections - try the questions first!
"""

# ------------------------------------------------------------------
# lists.py
# ------------------------------------------------------------------

# Q1: 4. append() adds the WHOLE list [4, 5] as ONE item, so nums
#     becomes [1, 2, 3, [4, 5]]. Use extend() to add each item.
nums = [1, 2, 3]
nums.append([4, 5])
print(len(nums), nums)         # 4 [1, 2, 3, [4, 5]]

# Q2: It prints None. .sort() reorders the list IN PLACE and
#     returns None. Use sorted(numbers) for a new sorted copy.
numbers = [3, 1, 2]
result = numbers.sort()
print(result, numbers)         # None [1, 2, 3]

# Q3: sorted(scores, reverse=True) builds a new descending list
#     without touching the original, then [:3] keeps the top three.
scores = [88, 45, 92, 67, 74]
ranked = sorted(scores, reverse=True)
top3 = ranked[:3]
print(top3, scores)            # [92, 88, 74] [88, 45, 92, 67, 74]

# ------------------------------------------------------------------
# tuples.py
# ------------------------------------------------------------------

# Q1: <class 'int'> then <class 'tuple'>. The comma makes the
#     tuple; without it the parentheses are just grouping.
print(type((5)))               # <class 'int'>
print(type((5,)))              # <class 'tuple'>

# Q2: TypeError - tuples are immutable, so items cannot be
#     reassigned. Build a NEW tuple instead.
coords = (10, 20)
coords = (99,) + coords[1:]
print(coords)                  # (99, 20)

# Q3: Returning two values packs them into a tuple; unpacking at
#     the call pulls them straight back apart.
def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([4, 11, 7, 2])
print(low, high)               # 2 11

# ------------------------------------------------------------------
# dictionaries.py
# ------------------------------------------------------------------

# Q1: 3. get("banana", 0) finds no key and returns the default 0,
#     then 0 + stock["apple"] equals 3 - no KeyError anywhere.
stock = {"apple": 3, "pear": 0}
print(stock.get("banana", 0) + stock["apple"])    # 3

# Q2: stock["banana"] raises KeyError on a missing key. Guard
#     with .get() plus a default, or check with `in` first.
stock = {"apple": 3}
if stock.get("banana", 0) > 0:
    print("We have bananas")
else:
    print("no bananas, and no crash")

# Q3: Seed each letter with .get(letter, 0) so the first sighting
#     starts the count at 1 instead of raising KeyError.
word = "banana"
counts = {}
for letter in word:
    counts[letter] = counts.get(letter, 0) + 1
print(counts)                  # {'b': 1, 'a': 3, 'n': 2}

# ------------------------------------------------------------------
# sets.py
# ------------------------------------------------------------------

# Q1: 3. Sets keep only unique values, so the duplicate 2s and
#     3s collapse into {1, 2, 3}.
print(len({1, 2, 2, 3, 3, 3}))    # 3

# Q2: AttributeError - {} builds an empty DICT, and dicts have
#     no .add(). Build an empty set with set() instead.
empty = set()
empty.add(1)
print(empty)                   # {1}

# Q3: Turn both lists into sets and intersect with & - it keeps
#     exactly the names present on both days.
saturday = ["ana", "raj", "mia"]
sunday = ["raj", "mia", "tom"]
both_days = set(saturday) & set(sunday)
print(both_days)               # {'raj', 'mia'}

# ------------------------------------------------------------------
# unpacking.py
# ------------------------------------------------------------------

# Q1: [2, 3, 4]. The star grabs everything BETWEEN the first and
#     last captured values.
first, *middle, last = [1, 2, 3, 4, 5]
print(middle)                  # [2, 3, 4]

# Q2: ValueError: too many values to unpack. Fix with a star
#     (first, *rest = ...) or slice first: numbers[:2].
first, *rest = [1, 2, 3]
print(first, rest)             # 1 [2, 3]

# Q3: * spreads the list into three separate positional
#     arguments - one value per parameter.
def add(first_num, second_num, third_num):
    return first_num + second_num + third_num

values = [5, 10, 15]
print(add(*values))            # 30

# ------------------------------------------------------------------
# Run: python answers/02_collections.py
# ------------------------------------------------------------------
