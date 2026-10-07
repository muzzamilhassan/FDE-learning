"""TOPIC: NumPy Math: Whole-Array Arithmetic
=====================================================================
SCENARIO
--------
A single "neuron" in a model computes one number from a list of
inputs: multiply each input by its weight, add them up, add a bias.
NumPy does that for one sample or a thousand with the same line of
code -- no loops.

TOPIC
-----
- + - * / work elementwise: each cell meets its matching cell, with
  no loop -- much faster than going one by one in Python.
- weights @ values multiplies pairwise, then adds up: exactly what
  a neuron does with its weights and inputs.
- Broadcasting stretches a size-1 side to fit (array + 5; a column
  + a row fills a grid). Aggregations take an axis: axis=0 gives
  one number per column, axis=1 one per row.
- Gotcha: one np.nan poisons the whole mean -- np.nanmean skips
  the holes instead.

QUESTIONS
---------
Q1. (predict)
        left = np.arange(3).reshape(3, 1)
        right = np.arange(3)
        print(left + right)
    What matrix prints, and what shape is it?
Q2. (bug spot)
        sales = np.array([120.0, np.nan, 90.0, 140.0])
        print(np.mean(sales))
    This prints nan on real data with one missing day. Why, and
    which function fixes it?
Q3. (write code) With weights = np.array([0.4, -0.2, 0.7]) and
    bias = 0.1, use the houses matrix from array_basics to compute
    every house's neuron output: houses @ weights + bias. Then
    apply ReLU with np.maximum(outputs, 0).

Run: python 13_numpy/array_math.py
Answers: answers/13_numpy.py
=====================================================================
"""

import time

import numpy as np

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# Elementwise: each price meets its own quantity.
prices = np.array([10.0, 20.0, 30.0])
quantities = np.array([2, 1, 4])
print("totals:", prices * quantities)

# The same job two ways: double every number, then add one.
big = np.arange(100_000, dtype=np.float64)
start = time.perf_counter()
slow = [value * 2 + 1 for value in big]        # Python loop
loop_ms = (time.perf_counter() - start) * 1000
start = time.perf_counter()
fast = big * 2 + 1                             # one array line
array_ms = (time.perf_counter() - start) * 1000
print(f"loop: {loop_ms:.1f} ms | array: {array_ms:.2f} ms")
print("same result:", np.array_equal(slow, fast))

# A single number reaches every cell.
print("prices + 5:", prices + 5)

# A (3, 1) column + a (3,) row stretch each other to (3, 3).
column = np.array([[10], [20], [30]])
row = np.array([1, 2, 3])
print("column + row:\n", column + row)

# axis=0 collapses DOWN the rows (one number per column),
# axis=1 goes ACROSS (one number per row).
small = np.array([[1, 2, 3],
                  [4, 5, 6]])
print("sum axis=0:", small.sum(axis=0))
print("sum axis=1:", small.sum(axis=1))
print("mean axis=0:", small.mean(axis=0))

# The dot product: multiply pairwise, then add up. That is exactly
# what a neuron does to one sample.
weights = np.array([0.5, -1.0, 2.0])
bias = 0.1
first_house = np.array([850.0, 2.0, 15.0])
output = weights @ first_house + bias
print("neuron output:", round(output, 2))

# Missing data: one nan poisons a normal mean.
sales = np.array([120.0, np.nan, 90.0, 140.0])
print("mean   :", np.mean(sales))
print("nanmean:", np.nanmean(sales))
