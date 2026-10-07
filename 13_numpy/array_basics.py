"""TOPIC: NumPy Array Basics
=====================================================================
SCENARIO
--------
You get a tiny dataset: 4 houses, each described by 3 numbers
(size, bedrooms, age). A model wants ONE table of numbers -- rows
are houses, columns are features. NumPy's array is that table, and
it is what nearly every AI library expects as input.

TOPIC
-----
- np.array([[...], [...]]) builds a grid: inner lists are rows, and
  every row must have the same length. Check .shape (rows, cols)
  and .dtype (the one number type every cell shares).
- a[row, col] picks a cell, a[:, 0] a whole column, and .reshape()
  gives the same numbers a new shape (-1 = "work this one out").
- True/False masks filter data: houses[houses[:, 0] > 1000] keeps
  the whole rows that match.
- Gotcha: houses[0] is a VIEW of the row, not a copy -- change it
  and the original array changes too.

QUESTIONS
---------
Q1. (predict)
        grid = np.array([[1, 2, 3], [4, 5, 6]])
        print(grid.shape, grid.ndim, grid.dtype)
Q2. (bug spot)
        grid = np.array([[1, 2, 3], [4, 5, 6]])
        row = grid[0]
        row[0] = 999
        print(grid)
    The teammate only meant to change `row` -- what does grid print
    now, and what one word fixes it?
Q3. (write code) From the houses matrix in the examples (4 rows of
    size, bedrooms, age), keep only the rows where the age column
    (column 2) is greater than 10.

Run: python 13_numpy/array_basics.py
Answers: answers/13_numpy.py
=====================================================================
"""

import numpy as np

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# Rows are houses, columns are features: size, bedrooms, age.
houses = np.array([[850, 2, 15],
                   [1200, 3, 8],
                   [950, 2, 40],
                   [1400, 4, 5]])
print("houses:\n", houses)

# The "what am I holding?" checks: size and cell type.
print("shape:", houses.shape)     # (4, 3) -> 4 rows, 3 columns
print("ndim  :", houses.ndim)     # 2 -> a table has two dimensions
print("dtype:", houses.dtype)     # one shared number type

# One index picks a whole row; [row, col] picks a single cell.
print("first house:", houses[0])
print("first size :", houses[0, 0])

# : means "all of it" -- here every row of column 0.
print("size column:", houses[:, 0])

# Masks: compare the whole array at once, keep what came out True.
prices = np.array([0.2, 0.9, 0.5, 0.7])
print("mask:", prices > 0.5)
print("kept:", prices[prices > 0.5])
big = houses[houses[:, 0] > 1000]     # whole rows with size > 1000
print("big houses:\n", big)

# reshape: same numbers, new shape. -1 = "work this one out".
six = np.arange(6)
print("as (2, 3) grid:\n", six.reshape(2, 3))
print("as (3, 2) grid:\n", six.reshape(3, -1))

# Quick arrays without typing lists.
print("arange :", np.arange(0, 10, 2))
print("zeros  :", np.zeros(3))
print("ones   :", np.ones(4))
print("linspace:", np.linspace(0, 1, 5))
