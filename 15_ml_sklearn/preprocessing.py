"""TOPIC: Preprocessing - Feeding Models Clean Numbers
=====================================================================
SCENARIO
--------
A bike-shop chain wants to predict which customers will buy an
e-bike. The raw table is messy: age in years, income in euros (huge
numbers), and the city as text. Models are just maths, so everything
must turn into comparable numbers first.

TOPIC
-----
- StandardScaler rescales each number column, so a big column like
  income cannot drown out a small one like age.
- OneHotEncoder turns one text column into one 0/1 column per city.
- A Pipeline glues cleaning + model into one object: .fit() and
  .predict() take raw rows and run every step in order.
- Gotcha: fit the scaler on TRAIN rows only -- fitting it on all
  rows leaks test-set hints into training.

QUESTIONS
---------
Q1. (predict) You fit a OneHotEncoder WITHOUT handle_unknown="ignore"
    and then transform a row whose city is "Oslo" -- a city the
    encoder never saw in training. What happens?
        ohe = OneHotEncoder(sparse_output=False).fit(X_train[["city"]])
        ohe.transform(pd.DataFrame([{"city": "Oslo"}]))
Q2. (bug spot) This scores fine, but the number is a lie. Which line
    leaks, and why is that wrong?
        X_tr, X_te, y_tr, y_te = train_test_split(X, y)
        scaler = StandardScaler().fit(X)
        knn.fit(scaler.transform(X_tr), y_tr)
Q3. (write code) Build a Pipeline: a ColumnTransformer that scales
    age and income_eur and one-hot encodes city, then
    LogisticRegression. Fit it and print the test accuracy.

Run: python 15_ml_sklearn/preprocessing.py
Answers: answers/15_ml_sklearn.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# A tiny messy table: ages, big euro incomes, text cities.
rng = np.random.default_rng(3)
n_customers = 60
city = rng.choice(["Berlin", "Lisbon", "Krakow"], n_customers,
                  p=[0.5, 0.3, 0.2])
age = rng.integers(18, 70, n_customers)
income_eur = (rng.normal(42, 14, n_customers) * 1000).round(0)
# Buyers tend to be richer, younger, and from Berlin.
tilt = ((income_eur - 42000) / 14000 + (45 - age) / 25
        + (city == "Berlin") * 0.6)
bought = (tilt + rng.normal(0, 0.7, n_customers) > 0.5).astype(int)

df = pd.DataFrame({"age": age, "income_eur": income_eur,
                   "city": city, "bought": bought})
print(df.head())

X = df[["age", "income_eur", "city"]]
y = df["bought"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)

# KNN compares distances. Income (tens of thousands) drowns out age
# (tens), so the "nearest" neighbours are nonsense:
num_cols = ["age", "income_eur"]
raw_knn = KNeighborsClassifier(5)
raw_knn.fit(X_train[num_cols], y_train)
print("KNN on raw numbers:  ",
      round(raw_knn.score(X_test[num_cols], y_test), 3))

# StandardScaler gives every number column mean 0 and spread 1.
scaler = StandardScaler().fit(X_train[num_cols])     # TRAIN rows only
X_train_scaled = scaler.transform(X_train[num_cols])
X_test_scaled = scaler.transform(X_test[num_cols])   # same stats
scaled_knn = KNeighborsClassifier(5)
scaled_knn.fit(X_train_scaled, y_train)
print("KNN on scaled numbers:", round(scaled_knn.score(X_test_scaled, y_test), 3))

# Text cannot be subtracted: one 0/1 column per city instead.
encoder = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
encoder.fit(X_train[["city"]])
print(list(encoder.get_feature_names_out()))

# An unseen city does not crash: every city column becomes 0.
oslo_row = pd.DataFrame([{"city": "Oslo"}])
print(encoder.transform(oslo_row))

# ColumnTransformer: scale the number columns, encode the city.
number_part = ("num", StandardScaler(), ["age", "income_eur"])
city_part = ("cat", OneHotEncoder(handle_unknown="ignore"), ["city"])
prep = ColumnTransformer([number_part, city_part])

# Pipeline = prep steps then model, glued into one object.
pipe = Pipeline([("prep", prep),
                 ("model", LogisticRegression(max_iter=1000))])
pipe.fit(X_train, y_train)    # every step is fit on TRAIN rows only
print("pipeline test accuracy:", round(pipe.score(X_test, y_test), 3))

# One brand-new raw row: the SAME fitted prep runs, then the model.
new_customer = pd.DataFrame([{"age": 41, "income_eur": 52000,
                              "city": "Oslo"}])
print("prediction (1 = buys):", pipe.predict(new_customer))
probabilities = pipe.predict_proba(new_customer)
print("P(buy):", round(float(probabilities[0, 1]), 2))
