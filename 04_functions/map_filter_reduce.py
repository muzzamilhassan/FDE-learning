"""TOPIC: map, filter, reduce
=====================================================================
SCENARIO
--------
Your orders report receives raw rows: amounts as text, plus a few
negatives from refunds that went wrong. You need to convert,
clean, then total them - a classic data pipeline. map, filter,
and reduce are the three building blocks for exactly this.

TOPIC
-----
- map(fn, items) applies fn to every item.
- filter(fn, items) keeps the items where fn gives True.
- reduce(fn, items, start) folds everything down to ONE value.
- Gotcha: map and filter are LAZY - one pass only, then the
  iterator is empty.

QUESTIONS
---------
Q1. (predict) What does this print?
      nums = [1, 2, 3, 4]
      print(list(map(lambda num: num * num, nums)))
Q2. (bug spot) What does each line print, and why is the last
    one empty?
      totals = map(lambda value: value + 1, [10, 20])
      print(list(totals))
      print(list(totals))
Q3. (write code) Given raw = ["3", "15", "8", "22", "10"], use
    map to convert to ints, filter to keep values >= 10, then
    sum() the result. (Expected total: 47.)

Run: python 04_functions/map_filter_reduce.py
Answers: answers/04_functions.py
=====================================================================
"""

from functools import reduce

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

raw = ["12", "7", "30", "5"]

# map: apply one function to every item (here: str -> int)
amounts = list(map(int, raw))
print(amounts)                 # [12, 7, 30, 5]

# filter: keep items where the function returns True
big = list(filter(lambda amount: amount >= 10, amounts))
print(big)                     # [12, 30]

# map and filter in a row: one small step at a time
doubled = map(lambda value: value * 2, [1, 2, 3, 4])
big_doubled = filter(lambda value: value >= 4, doubled)
print(list(big_doubled))       # [4, 6, 8]

# LAZY: one pass only, then the iterator is spent
lazy = map(lambda value: value * 2, [1, 2, 3])
print(list(lazy))              # [2, 4, 6]
print(list(lazy))              # [] - already consumed!

# reduce folds a sequence down to ONE value, left to right
product = reduce(lambda running, value: running * value, [1, 2, 3, 4], 1)
print(product)                 # 24

# Often a built-in or a comprehension says the same thing clearly
print(sum([1, 2, 3, 4]))                     # instead of reduce
print([value * 2 for value in [1, 2, 3]])    # instead of map
print([value for value in amounts if value >= 10])    # instead of filter
