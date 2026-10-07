"""
Answers for 13_numpy - try the questions first!
"""

import numpy as np

# ------------------------------------------------------------------
# array_basics.py
# ------------------------------------------------------------------

# Q1: (2, 3) 2 int64 -- two inner lists = 2 rows of 3 numbers, a
#     table has 2 dimensions, and whole numbers share one int type.
grid = np.array([[1, 2, 3], [4, 5, 6]])
print("basics Q1 ->", grid.shape, grid.ndim, grid.dtype)

# Q2: [[999 2 3] [4 5 6]] -- grid[0] is a VIEW of the row, so
#     writing to `row` writes into grid. The fix word is copy:
#     row = grid[0].copy()
grid = np.array([[1, 2, 3], [4, 5, 6]])
row = grid[0].copy()
row[0] = 999
print("basics Q2 ->", grid.tolist())

# Q3: Build the mask on the age column, then keep whole rows.
houses = np.array([[850, 2, 15],
                   [1200, 3, 8],
                   [950, 2, 40],
                   [1400, 4, 5]])
older = houses[houses[:, 2] > 10]
print("basics Q3 ->\n", older)

# ------------------------------------------------------------------
# array_math.py
# ------------------------------------------------------------------

# Q1: [[0 1 2] [1 2 3] [2 3 4]], shape (3, 3) -- the column
#     stretches across and the row stretches down.
left = np.arange(3).reshape(3, 1)
right = np.arange(3)
print("math Q1 ->\n", left + right)

# Q2: nan + anything is nan, so ONE missing day poisons the mean.
#     np.nanmean skips the nan values instead.
sales = np.array([120.0, np.nan, 90.0, 140.0])
print("math Q2 ->", np.mean(sales), "vs", np.nanmean(sales))

# Q3: houses @ weights does a dot product for each row, + bias
#     shifts each one, np.maximum(outputs, 0) is ReLU. All four
#     outputs are positive here, so ReLU changes nothing.
houses = np.array([[850, 2, 15],
                   [1200, 3, 8],
                   [950, 2, 40],
                   [1400, 4, 5]])
weights = np.array([0.4, -0.2, 0.7])
bias = 0.1
outputs = houses @ weights + bias
relu = np.maximum(outputs, 0)
print("math Q3 ->", np.round(relu, 1))


# ------------------------------------------------------------------
# Run: python answers/13_numpy.py
# ------------------------------------------------------------------
