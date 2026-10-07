"""
=====================================================================
PROJECT: Data Explorer  (Difficulty: intermediate)
=====================================================================
SCENARIO
--------
You are the first data hire at "Bean There", a small cafe chain.
Management exported 200 cafe orders to a CSV that nobody has looked
at -- and of course some customer ratings were never recorded. They
want a script that checks data quality, cleans it up, and answers
five concrete business questions.

WHAT YOU WILL PRACTICE
----------------------
- pd.read_csv and the first-look ritual: .head()/.info()/.describe()
- Missing values: .isna().sum() and .fillna(median)
- New columns, groupby sums and .nlargest
- Turning business questions into numbers, saved with .to_csv

YOUR TASKS
----------
1. Write load_cafe_data() and first_look(): load the CSV with the
   dates parsed, then run the head/info/describe ritual.
2. Write missing_report() and clean_ratings(): count the missing
   values per column, then fill missing ratings with the median.
3. Write add_revenue(), revenue_by_category() and top_products(): a
   revenue column, plus the two groupby summaries.
4. Write answer_questions(): one-line answers to the cafe's five
   questions, and save the per-category totals to a small CSV.
(Optional stretch: a "#" bar next to each category total.)

STARTER CODE
------------
Run with: python 99_projects/project_06_data_explorer.py
A full solution is in answers/projects/.
=====================================================================
"""

from __future__ import annotations

import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

SAMPLE_DIR = Path(__file__).parent / "sample_data"
DATA_FILE = SAMPLE_DIR / "cafe_orders.csv"
SUMMARY_FILE = SAMPLE_DIR / "revenue_summary.csv"

MENU: list[tuple[str, str, float]] = [
    ("Latte", "drinks", 4.50),
    ("Cappuccino", "drinks", 4.00),
    ("Flat White", "drinks", 4.25),
    ("Chai Tea", "drinks", 3.75),
    ("Blueberry Muffin", "bakery", 3.25),
    ("Butter Croissant", "bakery", 3.50),
    ("Chocolate Cookie", "bakery", 2.75),
    ("Cinnamon Bagel", "bakery", 3.00),
]


def generate_cafe_data(rows: int = 200, path: Path = DATA_FILE) -> None:
    """Given: create a messy-but-realistic cafe_orders.csv once.

    Later runs reuse the same file. customer_rating is left empty on
    roughly 10% of rows, just like a real cafe export.
    """
    if path.exists():
        print(f"  {path.name} already exists -- reusing it.")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    rng = random.Random(42)  # seeded, so everyone gets the same data
    lines = ["order_id,date,product,category,quantity,unit_price,"
             "customer_rating"]
    for order_id in range(1, rows + 1):
        product, category, price = rng.choice(MENU)
        day = date.today() - timedelta(days=rng.randint(0, 89))
        rating = "" if rng.random() < 0.10 else f"{rng.uniform(3.0, 5.0):.1f}"
        lines.append(
            f"{order_id},{day.isoformat()},{product},{category},"
            f"{rng.randint(1, 4)},{price:.2f},{rating}"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"  Generated {rows} rows in {path}.")


def load_cafe_data(path: Path = DATA_FILE) -> pd.DataFrame:
    """TODO 1: pd.read_csv(path, parse_dates=["date"])."""
    print("TODO: implement load_cafe_data()")
    return pd.DataFrame()


def first_look(df: pd.DataFrame) -> None:
    """TODO 1: print df.head(), then df.info(), then df.describe().
    Do this ritual EVERY time you meet a new dataset."""
    print("TODO: implement first_look()")


def missing_report(df: pd.DataFrame) -> pd.Series:
    """TODO 2: df.isna().sum(); print only the columns that have some."""
    print("TODO: implement missing_report()")
    return pd.Series(dtype=int)


def clean_ratings(df: pd.DataFrame) -> pd.DataFrame:
    """TODO 2: on a COPY, fill missing ratings with the median.
    (Why is the median safer than the mean here?)"""
    print("TODO: implement clean_ratings()")
    return df.copy()


def add_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """TODO 3: on a copy, add column `revenue` = quantity * unit_price."""
    print("TODO: implement add_revenue()")
    return df.copy()


def revenue_by_category(df: pd.DataFrame) -> pd.Series:
    """TODO 3: total revenue per category, biggest first."""
    print("TODO: implement revenue_by_category()")
    return pd.Series(dtype=float)


def top_products(df: pd.DataFrame, n: int = 3) -> pd.Series:
    """TODO 3: group by product, sum revenue, keep the top n."""
    print("TODO: implement top_products()")
    return pd.Series(dtype=float)


def answer_questions(df: pd.DataFrame) -> None:
    """TODO 4: print one line per question:
    best category? top 3 products? average rating per category (after
    cleaning)? best weekday? share of revenue from orders of 3+ items?
    Then save revenue_by_category(df) to SUMMARY_FILE."""
    print("TODO: implement answer_questions()")


def clean_up():
    """Given: delete the sample files, so every run regenerates them."""
    for path in (DATA_FILE, SUMMARY_FILE):
        if path.exists():
            path.unlink()
    if SAMPLE_DIR.exists() and not any(SAMPLE_DIR.iterdir()):
        SAMPLE_DIR.rmdir()


def main() -> None:
    print("=" * 58)
    print("  DATA EXPLORER -- starter")
    print("  Fill in the TODOs to answer the cafe's five questions.")
    print("=" * 58)

    print("\nStep 0: sample data")
    generate_cafe_data()

    print("\nStep 1: load + first look")
    df = load_cafe_data()
    if df.empty:
        print("  df is empty -- implement load_cafe_data(), then rerun.")
        clean_up()
        return
    first_look(df)

    print("\nStep 2: data quality")
    missing_report(df)
    df = clean_ratings(df)

    print("\nStep 3: revenue math")
    df = add_revenue(df)
    if "revenue" in df.columns:
        print(f"  total revenue: {df['revenue'].sum():,.2f}")
    else:
        print("  (implement add_revenue() to see the total)")

    print("\nStep 4: the five answers")
    answer_questions(df)

    clean_up()
    print("\n(sample files cleaned up -- every run starts fresh)")


if __name__ == "__main__":
    main()
