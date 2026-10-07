"""TOPIC: Lambda
=====================================================================
SCENARIO
--------
Your game app shows a leaderboard. Players are dicts, and the UI
needs them sorted by score. Writing a full named function just to
pick one sort key feels heavy - a lambda is the small, throwaway
tool built for exactly this job.

TOPIC
-----
- lambda parameters: expression - a tiny function with no name.
- One expression only: no statements, no return keyword.
- Its main job: the key= argument of sorted(), min() and max().
- Gotcha: sorting dicts directly crashes - dicts have no natural
  order, so you must say WHICH value to compare.

QUESTIONS
---------
Q1. (predict) What does this print?
      words = ["banana", "fig", "pear"]
      print(sorted(words, key=lambda word: len(word)))
Q2. (bug spot) sorted(users) raises TypeError. Why, and what
    one change fixes it?
      users = [{"name": "Ann", "age": 30}, {"name": "Bo", "age": 25}]
Q3. (write code) products = [{"name": "pen", "price": 3},
    {"name": "bag", "price": 25}, {"name": "cup", "price": 9}].
    Use sorted(key=...) to list the names from cheapest to
    priciest, and max(key=...) to get the priciest name.

Run: python 04_functions/lambda.py
Answers: answers/04_functions.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# A lambda is a value like any other: passable and callable
double = lambda number: number * 2     # fine for demos; prefer def
print(double(21))                      # 42

# The main use: a tiny key that tells sorted() WHAT to compare
players = [
    {"name": "Ada", "score": 90},
    {"name": "Bo", "score": 75},
    {"name": "Cy", "score": 90},
]

by_score = sorted(players, key=lambda player: player["score"])
for player in by_score:
    print(player["name"], player["score"])
# Bo (75) first; equal scores keep their original order

# min() and max() accept the same key= argument
lowest = min(players, key=lambda player: player["score"])
print(lowest["name"])                  # Bo

# Lambdas take defaults and keyword parameters, just like def
power = lambda base, exp=2: base ** exp
print(power(5), power(3, exp=3))       # 25 27
