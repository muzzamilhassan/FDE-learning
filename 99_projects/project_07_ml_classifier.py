"""
=====================================================================
PROJECT: First ML Classifier  (Difficulty: intermediate)
=====================================================================
SCENARIO
--------
You are on the growth team of "PulseFit", a fitness app with a
monthly subscription. Support keeps asking: "which members are about
to churn?" You train the company's FIRST machine-learning model --
and compare it honestly against a do-nothing baseline before anyone
gets carried away.

WHAT YOU WILL PRACTICE
----------------------
- Features X and labels y, and a class balance check
- train_test_split with a fixed random_state and stratify
- DummyClassifier: the baseline every model must beat
- LogisticRegression: fit, predict, accuracy, classification report

YOUR TASKS
----------
1. Write split_data(): one train/test split with test_size=0.25,
   random_state=42 and stratify=y.
2. Write baseline_accuracy(): fit DummyClassifier(strategy=
   "most_frequent") on the train set and score it on the test set.
3. Write train_logistic(): fit LogisticRegression(max_iter=1000) on
   the train set and return it.
4. Write evaluate_model(): print the accuracy and the classification
   report on the test set.
(Optional stretch: predict for a hand-made super-user and a ghost
with predict_proba.)

STARTER CODE
------------
Run with: python 99_projects/project_07_ml_classifier.py
A full solution is in answers/projects/.
=====================================================================
"""

from __future__ import annotations

import random

import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

FEATURES = ["monthly_logins", "avg_session_min", "support_tickets",
            "days_since_login", "is_pro"]


def make_dataset(n: int = 500) -> tuple[pd.DataFrame, pd.Series]:
    """Given: a synthetic dataset with a REAL pattern hidden in it.

    Every row is one member. Renewal likelihood rises with logins,
    session length and the pro-plan bump, and falls with open support
    tickets and days since the last login -- plus noise, like life.
    """
    rng = random.Random(7)
    rows, labels = [], []
    for _ in range(n):
        is_pro = 1 if rng.random() < 0.4 else 0
        logins = rng.randint(0, 60)
        minutes = rng.randint(1, 90)
        tickets = rng.randint(0, 8)
        idle = rng.randint(0, 45)
        score = (0.05 * logins + 0.015 * minutes - 0.20 * tickets
                 - 0.06 * idle + 0.40 * is_pro + rng.uniform(-0.7, 0.7))
        rows.append({
            "monthly_logins": logins,
            "avg_session_min": minutes,
            "support_tickets": tickets,
            "days_since_login": idle,
            "is_pro": is_pro,
        })
        labels.append(1 if score > 0 else 0)
    return pd.DataFrame(rows, columns=FEATURES), pd.Series(labels,
                                                           name="will_renew")


def split_data(X: pd.DataFrame, y: pd.Series):
    """TODO 1: train_test_split(X, y, test_size=0.25, random_state=42,
    stratify=y) -- that is 4 return values. Print the sizes."""
    print("TODO: implement split_data()")
    return None, None, None, None


def baseline_accuracy(X_train, X_test, y_train, y_test) -> float | None:
    """TODO 2: fit DummyClassifier(strategy="most_frequent") on the
    TRAIN set only, then accuracy_score on the test set. Print it."""
    print("TODO: implement baseline_accuracy()")
    return None


def train_logistic(X_train, y_train):
    """TODO 3: fit LogisticRegression(max_iter=1000) and return it."""
    print("TODO: implement train_logistic()")
    return None


def evaluate_model(model, X_test, y_test) -> None:
    """TODO 4: print accuracy_score AND
    classification_report(y_test, predictions)."""
    print("TODO: implement evaluate_model()")


def main() -> None:
    print("=" * 58)
    print("  FIRST ML CLASSIFIER -- starter")
    print("  Beat the do-nothing baseline, then evaluate honestly.")
    print("=" * 58)

    print("\nStep 1: the data")
    X, y = make_dataset()
    print(f"  {len(X)} members, {len(FEATURES)} features: {FEATURES}")
    print(f"  class balance: {y.value_counts(normalize=True).round(3).to_dict()}")

    print("\nStep 2: split")
    X_train, X_test, y_train, y_test = split_data(X, y)
    if X_train is None:
        print("  implement split_data() to continue.")
        return

    print("\nStep 3: the do-nothing baseline")
    if baseline_accuracy(X_train, X_test, y_train, y_test) is None:
        print("  implement baseline_accuracy() to continue.")
        return

    print("\nStep 4: train")
    model = train_logistic(X_train, y_train)
    if model is None:
        print("  implement train_logistic() to continue.")
        return

    print("\nStep 5: evaluate")
    evaluate_model(model, X_test, y_test)

    print("\nDone -- did your model beat the dummy? By how much?")


if __name__ == "__main__":
    main()
