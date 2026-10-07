"""
Answers for 15_ml_sklearn - try the questions first!
"""

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# ------------------------------------------------------------------
# ml_workflow.py
# ------------------------------------------------------------------

# (the same tiny customer dataset as the lesson)
rng = np.random.default_rng(42)
n_customers = 60
age = rng.integers(18, 70, n_customers)
income_k = rng.normal(45, 15, n_customers).round(1)
visits = rng.integers(0, 20, n_customers)
tilt = (income_k - 45) / 15 + (visits - 10) / 5 - (age - 35) / 20
subscribed = (tilt + rng.normal(0, 1.2, n_customers) > 0.2).astype(int)
df = pd.DataFrame({"age": age, "income_k": income_k,
                   "visits": visits, "subscribed": subscribed})
X = df[["age", "income_k", "visits"]]
y = df["subscribed"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Q1: the train score is higher -- the model has already seen those
#     answers. The test score is the honest number.
print("wf Q1: train", round(model.score(X_train, y_train), 3),
      "vs test", round(model.score(X_test, y_test), 3))

# Q2: without random_state the split shuffles differently on every
#     run, so the score wobbles. random_state=42 pins the shuffle.
first = train_test_split(X, y, test_size=0.25)
second = train_test_split(X, y, test_size=0.25)
pinned_a = train_test_split(X, y, test_size=0.25, random_state=42)
pinned_b = train_test_split(X, y, test_size=0.25, random_state=42)
print("wf Q2: same rows without random_state?",
      first[0].index.equals(second[0].index))          # -> False
print("wf Q2: same rows with random_state=42?",
      pinned_a[0].index.equals(pinned_b[0].index))     # -> True

# Q3: same split, different model -- swap one line of the recipe.
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)
print("wf Q3: knn", round(knn.score(X_test, y_test), 3),
      "vs logistic", round(model.score(X_test, y_test), 3))

# ------------------------------------------------------------------
# model_evaluation.py
# ------------------------------------------------------------------

# (the same tiny fraud dataset as the lesson)
rng = np.random.default_rng(7)
amount = np.concatenate([rng.normal(60, 25, 90).clip(5),
                         rng.normal(450, 80, 6),
                         rng.normal(55, 18, 4)]).round(2)
hour = rng.integers(0, 24, 100)
fraud = np.concatenate([np.zeros(90, int), np.ones(10, int)])
tx = pd.DataFrame({"amount": amount, "hour": hour, "fraud": fraud})
X = tx[["amount", "hour"]]
y = tx["fraud"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)

# Q1: about 0.9 -- it always says "not fraud", which is right for
#     the 9-in-10 okay rows. The second print is 0: zero frauds
#     caught, so that accuracy is worthless here.
dummy = DummyClassifier(strategy="most_frequent")
dummy.fit(X_train, y_train)
print("ev Q1: dummy accuracy", round(dummy.score(X_test, y_test), 3),
      "frauds caught", int((dummy.predict(X_test) == 1).sum()))

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# Q2: the arguments are swapped -- sklearn wants (y_true, y_pred).
#     Swapping transposes the matrix, so the fp and fn boxes trade
#     places and every precision/recall number reads wrong.
wrong = confusion_matrix(y_pred, y_test)
right = confusion_matrix(y_test, y_pred)
print("ev Q2: swapped ", wrong.ravel(), "vs correct", right.ravel())

# Q3: five splits each. The real model's mean beats the dummy's --
#     and unlike the dummy it actually catches frauds.
cv_dummy = cross_val_score(dummy, X, y, cv=5)
cv_model = cross_val_score(model, X, y, cv=5)
print("ev Q3: dummy mean", round(cv_dummy.mean(), 3),
      "vs model mean", round(cv_model.mean(), 3))

# ------------------------------------------------------------------
# preprocessing.py
# ------------------------------------------------------------------

# (the same tiny bike-shop dataset as the lesson)
rng = np.random.default_rng(3)
n_customers = 60
city = rng.choice(["Berlin", "Lisbon", "Krakow"], n_customers,
                  p=[0.5, 0.3, 0.2])
age = rng.integers(18, 70, n_customers)
income_eur = (rng.normal(42, 14, n_customers) * 1000).round(0)
tilt = ((income_eur - 42000) / 14000 + (45 - age) / 25
        + (city == "Berlin") * 0.6)
bought = (tilt + rng.normal(0, 0.7, n_customers) > 0.5).astype(int)
df = pd.DataFrame({"age": age, "income_eur": income_eur,
                   "city": city, "bought": bought})
X = df[["age", "income_eur", "city"]]
y = df["bought"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
num_cols = ["age", "income_eur"]

# Q1: a strict encoder raises ValueError on the unknown city. With
#     handle_unknown="ignore" the row simply gets 0 in every city
#     column ("no city information") and nothing crashes.
strict = OneHotEncoder(sparse_output=False)
strict.fit(X_train[["city"]])
oslo = pd.DataFrame([{"city": "Oslo"}])
try:
    strict.transform(oslo)
except ValueError as err:
    print("pp Q1:", type(err).__name__)     # -> ValueError
safe = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
safe.fit(X_train[["city"]])
print("pp Q1: with ignore ->", safe.transform(oslo))

# Q2: fitting the scaler on ALL rows lets test-set averages seep
#     into training. Fit on train rows only, then transform both.
leaky = StandardScaler().fit(X[num_cols])           # saw test rows
honest = StandardScaler().fit(X_train[num_cols])    # train rows only
leaky_knn = KNeighborsClassifier(5)
leaky_knn.fit(leaky.transform(X_train[num_cols]), y_train)
honest_knn = KNeighborsClassifier(5)
honest_knn.fit(honest.transform(X_train[num_cols]), y_train)
leaky_score = leaky_knn.score(leaky.transform(X_test[num_cols]), y_test)
honest_score = honest_knn.score(honest.transform(X_test[num_cols]), y_test)
print("pp Q2: leaky", round(leaky_score, 3),
      "vs honest", round(honest_score, 3))

# Q3: the full recipe from the lesson, glued into one Pipeline.
number_part = ("num", StandardScaler(), num_cols)
city_part = ("cat", OneHotEncoder(handle_unknown="ignore"), ["city"])
prep = ColumnTransformer([number_part, city_part])
pipe = Pipeline([("prep", prep),
                 ("model", LogisticRegression(max_iter=1000))])
pipe.fit(X_train, y_train)
print("pp Q3: pipeline test accuracy", round(pipe.score(X_test, y_test), 3))

# ------------------------------------------------------------------
# Run: python answers/15_ml_sklearn.py
# ------------------------------------------------------------------
