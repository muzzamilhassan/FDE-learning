"""TOPIC: The ML Workflow - Your First Model
=====================================================================
SCENARIO
--------
A streaming service calls customers to pitch a premium plan. Calls
cost money, so the team wants to predict who will subscribe before
dialing. A small table of past customers holds the answer.

TOPIC
-----
- X (features) are the input columns, like age and income. y (target)
  is the answer to predict -- here subscribed: 1 yes, 0 no.
- The recipe: split the rows, .fit() on the train half, .score() on
  the test half.
- random_state pins the shuffle so every run gets the same split.
- Gotcha: never grade a model on its training rows -- it has already
  seen those answers, so the score only proves memorising.

QUESTIONS
---------
Q1. (predict) The model is fitted. Which line prints the higher
    number, and why?
        print(model.score(X_train, y_train))
        print(model.score(X_test, y_test))
Q2. (bug spot) This script prints a different score every run. Which
    line is to blame, and which one argument fixes it?
        X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25)
        model = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
        print(model.score(X_te, y_te))
Q3. (write code) Train a KNeighborsClassifier(n_neighbors=5) on the
    same split and print its test accuracy next to the logistic
    regression's.

Run: python 15_ml_sklearn/ml_workflow.py
Answers: answers/15_ml_sklearn.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# A tiny table of past customers, built from a pattern plus noise.
rng = np.random.default_rng(42)
n_customers = 60
age = rng.integers(18, 70, n_customers)
income_k = rng.normal(45, 15, n_customers).round(1)   # in thousands
visits = rng.integers(0, 20, n_customers)             # pricing page
# Richer, younger, frequent visitors subscribe more often.
tilt = (income_k - 45) / 15 + (visits - 10) / 5 - (age - 35) / 20
subscribed = (tilt + rng.normal(0, 1.2, n_customers) > 0.2).astype(int)

df = pd.DataFrame({"age": age, "income_k": income_k,
                   "visits": visits, "subscribed": subscribed})
print(df["subscribed"].value_counts())

# X = the input columns (a table), y = the answer (one column).
X = df[["age", "income_k", "visits"]]
y = df["subscribed"]
print(X.shape, y.shape)    # 60 rows x 3 features, and 60 answers

# Split BEFORE fitting: hold out rows the model never trains on.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
print(len(X_train), "train rows /", len(X_test), "test rows")

# Fit: the only step where learning happens.
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Grade it. Training rows flatter the model -- test rows tell truth.
print("train accuracy:", round(model.score(X_train, y_train), 3))
print("test  accuracy:", round(model.score(X_test, y_test), 3))

# Predict for two brand-new customers: one keen, one cold.
new_customers = pd.DataFrame({"age": [24, 58],
                              "income_k": [78.0, 22.0],
                              "visits": [16, 1]})
print("predicted:", model.predict(new_customers))
probabilities = model.predict_proba(new_customers)
print("P(subscribe):", probabilities[:, 1].round(2))

# The model is just an equation -- coef_ shows each feature's pull.
weights = model.coef_[0].round(2)
print("weights (age, income_k, visits):", weights)
