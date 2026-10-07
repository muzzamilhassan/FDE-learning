"""
Solution for Project 07 - First ML Classifier (sklearn).

Same functions and demo as the starter in 99_projects/, fully
implemented: split -> baseline -> train -> evaluate. The dataset is
generated from rules, so no downloads and no API keys. Run it with:
    python answers/projects/project_07_ml_classifier_solution.py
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
    """Given: a synthetic dataset with a real (noisy) pattern in it."""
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
    """One honest split, frozen by random_state (same every run)."""
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y)
    print(f"  train: {len(X_train)} members | test: {len(X_test)} members")
    print("  stratify=y keeps the renew/churn ratio equal in both halves.")
    return X_train, X_test, y_train, y_test


def baseline_accuracy(X_train, X_test, y_train, y_test) -> float:
    """The do-nothing score every real model must beat."""
    dummy = DummyClassifier(strategy="most_frequent")
    dummy.fit(X_train, y_train)
    accuracy = accuracy_score(y_test, dummy.predict(X_test))
    print(f"  DummyClassifier accuracy: {accuracy:.3f}")
    print("  (it predicts the majority class every single time)")
    return accuracy


def train_logistic(X_train, y_train):
    """The real model, fitted on the train set."""
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)
    print("  LogisticRegression fitted.")
    return model


def evaluate_model(model, X_test, y_test) -> None:
    """Accuracy plus the full precision/recall report."""
    predictions = model.predict(X_test)
    print(f"  LogisticRegression accuracy: "
          f"{accuracy_score(y_test, predictions):.3f}")
    print("\n  classification report (0 = churn, 1 = renew):")
    print(classification_report(y_test, predictions, digits=3))


def main() -> None:
    print("=" * 58)
    print("  FIRST ML CLASSIFIER -- solution")
    print("=" * 58)

    print("\nStep 1: the data")
    X, y = make_dataset()
    print(f"  {len(X)} members, {len(FEATURES)} features: {FEATURES}")
    balance = y.value_counts(normalize=True).round(3)
    print(f"  class balance: {balance.to_dict()}  (1 = will renew)")
    print(f"  so a model that always says 'renew' scores ~{balance.get(1, 0):.2f}.")

    print("\nStep 2: split")
    X_train, X_test, y_train, y_test = split_data(X, y)

    print("\nStep 3: the do-nothing baseline")
    baseline_accuracy(X_train, X_test, y_train, y_test)

    print("\nStep 4: train")
    model = train_logistic(X_train, y_train)

    print("\nStep 5: evaluate")
    evaluate_model(model, X_test, y_test)

    print("\nTrained, evaluated, and honest about it. That is the whole job.")


if __name__ == "__main__":
    main()
