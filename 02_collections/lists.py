"""TOPIC: Lists
=====================================================================
SCENARIO
--------
You are building the playlist feature of a music app. Songs get
added, skipped, and reordered all the time. A list is Python's
home for ordered data you can change in place.

TOPIC
-----
- A list keeps items in order; indexes start at 0.
- Grow with .append(x) and .insert(i, x); shrink with .pop() and
  .remove(x).
- sorted(items) makes a NEW sorted list; .sort() reorders in place.
- Gotcha: .append([4, 5]) adds the WHOLE list as one item -
  .extend() adds each item separately.

QUESTIONS
---------
Q1. (predict) What does this print?
      nums = [1, 2, 3]
      nums.append([4, 5])
      print(len(nums))
Q2. (bug spot) result = numbers.sort() ends in something
    surprising. What, and why?
Q3. (write code) With scores = [88, 45, 92, 67, 74], build top3:
    the three highest scores, highest first, WITHOUT changing
    scores itself.

Run: python 02_collections/lists.py
Answers: answers/02_collections.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# A list keeps items in order; index 0 is the first item
playlist = ["aphelion", "bloom", "cascade"]
print(playlist[0])             # aphelion
print(playlist[-1])            # cascade - counts from the end

# .append adds ONE item at the end; .insert places it at an index
playlist.append("daylight")
playlist.insert(0, "aurora")   # everything else shifts right
print(playlist)

# .pop removes AND gives back an item (the last one by default)
skipped = playlist.pop(1)
print(skipped, playlist)

# .remove deletes the first match by value
playlist.remove("cascade")
print(playlist)

# .append vs .extend: one lump vs item by item
nums = [1, 2]
nums.append([3, 4])
print(nums)                    # [1, 2, [3, 4]] - a list inside!
nums.extend([5, 6])
print(nums)                    # [1, 2, [3, 4], 5, 6]

# Slicing [start:stop:step] - the stop index is NOT included
songs = ["a", "b", "c", "d", "e", "f"]
print(songs[1:4])              # ['b', 'c', 'd']
print(songs[:2])               # ['a', 'b'] - start defaults to 0
print(songs[-2:])              # ['e', 'f'] - the last two
print(songs[::-1])             # reversed copy

# sorted() leaves the original alone; .sort() reorders for real
numbers = [5, 2, 9, 1]
print(sorted(numbers))         # [1, 2, 5, 9]
numbers.sort(reverse=True)
print(numbers)                 # [9, 5, 2, 1] - numbers itself changed
