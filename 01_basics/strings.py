"""TOPIC: Strings
=====================================================================
SCENARIO
--------
Users of your recipe app type display names with extra spaces and
odd capitalisation, and they enter tags as one lump such as
"dessert,cake,quick". You need to clean, slice, and rebuild text.

TOPIC
-----
- f"Hi {name}" drops values straight into the text.
- s[0] is the first letter, s[-1] the last. A slice s[start:stop]
  includes the start but NOT the stop.
- Strings never change: every method returns a NEW string.
- Gotcha: s[0] on an empty string raises IndexError.

QUESTIONS
---------
Q1. (predict) What does this print?
      print("Python"[1:4])
Q2. (bug spot) Why does this still print lowercase "hey"?
      shout = "hey"
      shout.upper()
      print(shout)
Q3. (write code) Clean "  ada LOVELACE  " into "Ada Lovelace"
    (strip the spaces, then fix the capitalisation) and print it.

Run: python 01_basics/strings.py
Answers: answers/01_basics.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

name = "Sarah"
role = "chef"
print(f"Hello, {name} the {role}!")    # values inside text

recipe = "Pancakes"
print(recipe[0])               # P    - first letter
print(recipe[-1])              # s    - last letter
print(recipe[0:4])             # Panc - the stop is NOT included

# Methods hand back a NEW string; the original never changes
messy = "  banana bread  "
clean = messy.strip()          # outer spaces removed
print(f"{messy!r} became {clean!r}")
print(clean.title())           # Banana Bread

# split() cuts text into a list; join() glues a list into text
tags = "dessert,cake,quick".split(",")
print(tags)                    # ['dessert', 'cake', 'quick']
print(" | ".join(tags))        # dessert | cake | quick

# replace() swaps every occurrence
print("choco.chip".replace(".", "-"))    # choco-chip

# Gotcha: [0] has nothing to grab on an empty string
empty_name = ""
print(len(empty_name))         # 0 - so empty_name[0] would raise IndexError
