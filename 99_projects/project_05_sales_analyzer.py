"""
=====================================================================
PROJECT: Sales Data Analyzer  (Difficulty: capstone)
=====================================================================
SCENARIO
--------
You just joined a two-person online shop as "the data person". The
orders live in a plain CSV export and the founders want answers on
one screen: how much did we sell, which category carries the shop,
and what were the biggest single orders? On the first run your
program even creates its own sample data.

WHAT YOU WILL PRACTICE
----------------------
- CSV reading and writing, and the Sale dataclass
- A generator that reads one row at a time
- Writing a decorator
- Counter, defaultdict and sorting with key=

YOUR TASKS
----------
1. Finish the Sale dataclass: give it its five fields and a revenue
   property (quantity * unit_price).
2. Turn timing() into a decorator that prints how long each call took.
3. Write generate_csv() and read_sales(): create the sample CSV once,
   then a generator that yields one Sale per row.
4. Write the report numbers: total revenue, revenue per category, the
   best-selling product, the top 3 sales and the average order value.
(Optional stretch: make print_report() lay the numbers out like a
tidy report.)

STARTER CODE
------------
Run with: python 99_projects/project_05_sales_analyzer.py
A full solution is in answers/projects/.
=====================================================================
"""

from __future__ import annotations

import csv
import random
import time
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Iterator

DATA_DIR = Path(__file__).parent / "sample_data"
SALES_FILE = DATA_DIR / "sales.csv"

PRODUCTS: list[tuple[str, str, float]] = [
    ("Laptop", "electronics", 999.00),
    ("Headphones", "electronics", 149.50),
    ("Desk Chair", "furniture", 175.00),
    ("Bookshelf", "furniture", 89.99),
    ("Notebook", "stationery", 3.50),
    ("Fancy Pen", "stationery", 12.25),
    ("Coffee Mug", "kitchen", 9.99),
    ("French Press", "kitchen", 42.00),
]


def timing(func):
    """TODO 2: time the call, print "[timing] name: 0.0000s", return
    the result. (A pass-through until you write the real decorator.)"""
    return func


@dataclass
class Sale:
    """One row of the sales file."""
    # TODO 1: date: str, product: str, category: str,
    #         quantity: int, unit_price: float

    @property
    def revenue(self) -> float:
        """TODO 1: quantity * unit_price."""
        print("TODO: implement Sale.revenue")
        return 0.0


def generate_csv(rows: int = 50, path: Path = SALES_FILE) -> None:
    """TODO 3a: skip when the file exists; otherwise create the folder
    and write a header plus `rows` random rows (product choice, a day
    in the last 60 days, quantity 1-5, price with two decimals)."""
    print("TODO: implement generate_csv()")


def read_sales(path: Path = SALES_FILE) -> Iterator[Sale]:
    """TODO 3b: a GENERATOR. Open the file with `with`, use
    csv.DictReader, and yield one Sale per row (cast the numbers).
    Lazy: one row in memory at a time."""
    print("TODO: implement read_sales()")
    return iter(())  # empty until you make this a real generator


@timing
def total_revenue(sales: list[Sale]) -> float:
    """TODO 4: one sum() over the sale revenues."""
    print("TODO: implement total_revenue()")
    return 0.0


@timing
def revenue_by_category(sales: list[Sale]) -> dict[str, float]:
    """TODO 4: a defaultdict(float), sorted biggest first."""
    print("TODO: implement revenue_by_category()")
    return {}


@timing
def best_selling_product(sales: list[Sale]) -> tuple[str, int]:
    """TODO 4: a Counter of units per product, then most_common(1)."""
    print("TODO: implement best_selling_product()")
    return ("nobody", 0)


@timing
def top_sales(sales: list[Sale], n: int = 3) -> list[Sale]:
    """TODO 4: the n sales with the biggest revenue."""
    print("TODO: implement top_sales()")
    return []


@timing
def average_order_value(sales: list[Sale]) -> float:
    """TODO 4: total revenue / number of sales (0.0 when empty)."""
    print("TODO: implement average_order_value()")
    return 0.0


def print_report(sales: list[Sale]) -> None:
    """Stretch: print the numbers like a tidy report."""
    print("TODO: implement print_report()")


def clean_up():
    """Given: delete the sample file, so every run regenerates it."""
    if SALES_FILE.exists():
        SALES_FILE.unlink()
    if DATA_DIR.exists() and not any(DATA_DIR.iterdir()):
        DATA_DIR.rmdir()


def main():
    print("=" * 52)
    print("  SALES DATA ANALYZER -- starter")
    print("  Fill in the TODOs to turn this into a real report.")
    print("=" * 52)
    print("(timing() is a pass-through for now -- that is task 2)")

    print("\nStep 1: data file")
    generate_csv()

    print("\nStep 2: reading rows")
    sales = list(read_sales())  # a generator can be walked only once
    print(f"  Loaded {len(sales)} row(s).")

    print("\nStep 3: the numbers")
    print(f"  total revenue       : {total_revenue(sales)}")
    print(f"  revenue by category : {revenue_by_category(sales)}")
    print(f"  best-selling product: {best_selling_product(sales)}")
    print(f"  top 3 sales         : {top_sales(sales)}")
    print(f"  average order value : {average_order_value(sales)}")

    print("\nStep 4: the report")
    print_report(sales)

    clean_up()
    print("\n(sample file cleaned up -- every run starts fresh)")


if __name__ == "__main__":
    main()
