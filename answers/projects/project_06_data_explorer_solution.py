"""
Solution for Project 06 - Data Explorer (pandas).

Same functions and demo as the starter in 99_projects/, fully
implemented. The cafe CSV is created, used and cleaned up on every
run. Run it with:
    python answers/projects/project_06_data_explorer_solution.py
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
    """Given: create a messy-but-realistic cafe_orders.csv once."""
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
    """Read the CSV; parse_dates turns date strings into datetimes."""
    return pd.read_csv(path, parse_dates=["date"])


def first_look(df: pd.DataFrame) -> None:
    """The ritual: head, info, describe -- never skip it."""
    print("\n  --- head() ---")
    print(df.head().to_string(index=False))
    print("\n  --- info() ---")
    df.info()
    print("\n  --- describe() ---")
    print(df.describe().round(2).to_string())


def missing_report(df: pd.DataFrame) -> pd.Series:
    """Count missing values per column; show only the dirty ones."""
    report = df.isna().sum()
    holes = report[report > 0]
    if holes.empty:
        print("  no missing values -- suspiciously clean data")
    else:
        for column, count in holes.items():
            share = count / len(df) * 100
            print(f"  missing: {column:<16} {count:>3} ({share:.1f}% of rows)")
    return report


def clean_ratings(df: pd.DataFrame) -> pd.DataFrame:
    """On a copy, fill missing ratings with the median.

    Median, not mean: the odd harsh rating drags the mean but barely
    moves the median.
    """
    cleaned = df.copy()
    median = cleaned["customer_rating"].median()
    filled = int(cleaned["customer_rating"].isna().sum())
    cleaned["customer_rating"] = cleaned["customer_rating"].fillna(median)
    print(f"  filled {filled} missing ratings with the median ({median:.2f}).")
    return cleaned


def add_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """Revenue = quantity * unit_price, as a new column (on a copy)."""
    result = df.copy()
    result["revenue"] = result["quantity"] * result["unit_price"]
    return result


def revenue_by_category(df: pd.DataFrame) -> pd.Series:
    """Total revenue per category, biggest first."""
    return df.groupby("category")["revenue"].sum().sort_values(ascending=False)


def top_products(df: pd.DataFrame, n: int = 3) -> pd.Series:
    """Products ranked by total revenue, top n."""
    return df.groupby("product")["revenue"].sum().nlargest(n)


def answer_questions(df: pd.DataFrame) -> None:
    """One printed line per question, then save the category summary."""
    by_cat = revenue_by_category(df)

    print(f"\n  Q1. {by_cat.idxmax()} earns more "
          f"({by_cat.iloc[0]:,.2f} vs {by_cat.iloc[1]:,.2f}).")

    print("  Q2. top 3 products by revenue:")
    for product, revenue in top_products(df).items():
        print(f"      {product:<18} {revenue:>9,.2f}")

    print("  Q3. average customer rating per category (after cleaning):")
    for category, rating in df.groupby("category")["customer_rating"].mean().items():
        print(f"      {category:<10} {rating:.2f} / 5.0")

    by_day = df.groupby(df["date"].dt.day_name())["revenue"].sum()
    print(f"  Q4. best weekday: {by_day.idxmax()} ({by_day.max():,.2f}).")

    total = df["revenue"].sum()
    big = df.loc[df["quantity"] >= 3, "revenue"].sum()
    print(f"  Q5. orders of 3+ items = {big / total:.1%} of revenue.")

    # groupby keeps the group names in the INDEX: reset_index() promotes
    # them to a real column before writing, otherwise they are lost.
    by_cat.reset_index().to_csv(SUMMARY_FILE, index=False)
    print(f"  summary saved to {SUMMARY_FILE}")


def clean_up():
    """Delete the sample files, so every run regenerates them."""
    for path in (DATA_FILE, SUMMARY_FILE):
        if path.exists():
            path.unlink()
    if SAMPLE_DIR.exists() and not any(SAMPLE_DIR.iterdir()):
        SAMPLE_DIR.rmdir()


def main() -> None:
    print("DATA EXPLORER -- solution")

    print("\nStep 0: sample data")
    generate_cafe_data()

    print("\nStep 1: load + first look")
    df = load_cafe_data()
    print(f"  loaded {len(df)} rows x {len(df.columns)} columns")
    first_look(df)

    print("\nStep 2: data quality")
    missing_report(df)
    df = clean_ratings(df)

    print("\nStep 3: revenue math")
    df = add_revenue(df)
    print(f"  total revenue: {df['revenue'].sum():,.2f}")

    print("\nStep 4: the cafe's five questions")
    answer_questions(df)

    clean_up()
    print("\n(sample files cleaned up -- every run starts fresh)")


if __name__ == "__main__":
    main()
