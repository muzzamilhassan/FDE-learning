"""TOPIC: Model Evaluation - When Accuracy Lies
=====================================================================
SCENARIO
--------
A payments company flags fraudulent card transactions. Fraud is
rare: about 1 row in 10. A "model" that always says NOT FRAUD would
still be 90% accurate -- and catch zero frauds. We need numbers
that expose that trick.

TOPIC
-----
- Accuracy is just the share of correct guesses, so it lies when one
  class is rare.
- The confusion matrix counts every outcome: frauds caught (tp),
  frauds missed (fn), false alarms (fp), quiet rows (tn).
- precision: of our alarms, how many were right? recall: of all the
  real frauds, how many did we catch?
- Gotcha: always beat a dumb baseline first -- DummyClassifier
  scores about 90% here while catching nothing.

QUESTIONS
---------
Q1. (predict) What do the two prints show? (The test rows keep the
    same 9-to-1 okay-to-fraud mix.)
        dummy = DummyClassifier(strategy="most_frequent")
        dummy.fit(X_train, y_train)
        print(dummy.score(X_test, y_test))
        print((dummy.predict(X_test) == 1).sum())
Q2. (bug spot) A teammate unpacked the matrix this way, and their
    false alarms and misses come out the wrong way round. Why?
        tn, fp, fn, tp = confusion_matrix(y_pred, y_test).ravel()
Q3. (write code) Run cross_val_score(..., cv=5) for the dummy and
    for the real model, and print both means. Does the real model
    win?

Run: python 15_ml_sklearn/model_evaluation.py
Answers: answers/15_ml_sklearn.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import cross_val_score, train_test_split

# A tiny imbalanced dataset: 90 okay transactions, 10 frauds.
rng = np.random.default_rng(7)
amount = np.concatenate([rng.normal(60, 25, 90).clip(5),   # okay rows
                         rng.normal(450, 80, 6),           # big frauds
                         rng.normal(55, 18, 4)]).round(2)  # sneaky
hour = rng.integers(0, 24, 100)
fraud = np.concatenate([np.zeros(90, int), np.ones(10, int)])
tx = pd.DataFrame({"amount": amount, "hour": hour, "fraud": fraud})
print(tx["fraud"].value_counts())

X = tx[["amount", "hour"]]
y = tx["fraud"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)

# Baseline first: always guess the majority class, "not fraud".
dummy = DummyClassifier(strategy="most_frequent")
dummy.fit(X_train, y_train)
print("dummy accuracy:", round(dummy.score(X_test, y_test), 3))
dummy_predictions = dummy.predict(X_test)
print("dummy frauds caught:", int((dummy_predictions == 1).sum()))

# A real model learns that big amounts are suspicious.
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
print("model accuracy:", round(model.score(X_test, y_test), 3))

# The confusion matrix tells the story that accuracy hides.
y_pred = model.predict(X_test)
tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()
print(f"quiet: {tn}  false alarms: {fp}  missed: {fn}  caught: {tp}")

# precision: of the alarms we raised, how many were right?
print("precision:", round(tp / (tp + fp), 3))

# recall: of all the real frauds, how many did we catch?
print("recall:", round(tp / (tp + fn), 3))

# The same story per class, printed by sklearn in one table.
print(classification_report(y_test, y_pred, digits=2))

# Five different splits: one lucky split cannot flatter the model.
scores = cross_val_score(model, X, y, cv=5)
print("cv scores:", scores.round(3))
print("cv mean:", round(scores.mean(), 3))
