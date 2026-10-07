"""
=====================================================================
PROJECT: Contact Book  (Difficulty: intermediate)
=====================================================================
SCENARIO
--------
A friend runs a small tutoring side hustle and still tracks clients
in a battered paper notebook. You build her a contact book: find any
client in a second, keep the list sorted by name, and never lose data
when the program closes.

WHAT YOU WILL PRACTICE
----------------------
- Dictionaries of dictionaries, sorted() with key=
- **kwargs and dict comprehensions
- try/except and a custom exception
- Saving and loading JSON files

YOUR TASKS
----------
1. Write add_contact() and find_contact(): build the book (keyed by
   lowercase name) and raise ContactError for duplicates and unknown
   names.
2. Write list_contacts() and delete_contact(): a name-sorted listing,
   and a delete that returns True or False.
3. Write update_contact(**fields) and category_stats(): change only
   the fields that were passed in, and count contacts per category.
4. Write save_contacts() and load_contacts(): the JSON round trip,
   surviving a missing or broken file.
(Optional stretch: wrap the features in a while-loop menu like
project 02.)

STARTER CODE
------------
Run with: python 99_projects/project_03_contact_book.py
A full solution is in answers/projects/.
=====================================================================
"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("contacts.json")


class ContactError(Exception):
    """Raised when a contact operation cannot be completed."""


def add_contact(book, name, phone, email="", category="friend"):
    """Add a contact dict to the book; its key is name.strip().lower()."""
    print("TODO: implement add_contact()")
    return None


def find_contact(book, name):
    """Case-insensitive lookup; raise ContactError when unknown."""
    print("TODO: implement find_contact()")
    return None


def list_contacts(book):
    """The contact dicts, sorted by name."""
    print("TODO: implement list_contacts()")
    return None


def delete_contact(book, name):
    """Remove the contact and return True; False when unknown."""
    print("TODO: implement delete_contact()")
    return False


def update_contact(book, name, **fields):
    """Update only the fields that were passed in, e.g. phone="...". """
    print("TODO: implement update_contact()")
    return None


def category_stats(book):
    """{category: how_many_contacts}, e.g. {"work": 2, "friend": 1}."""
    print("TODO: implement category_stats()")
    return {}


def save_contacts(book, path=DATA_FILE):
    """Write the contacts as a JSON list to `path`."""
    print("TODO: implement save_contacts()")


def load_contacts(path=DATA_FILE):
    """Rebuild the book from JSON; a missing file means an empty dict."""
    print("TODO: implement load_contacts()")
    return {}


def main():
    print("=" * 50)
    print("  CONTACT BOOK -- starter demo")
    print("  Each 'TODO: implement ...' line marks a function you")
    print("  still need to write. None means 'no result yet'.")
    print("=" * 50)

    book = load_contacts()
    book.clear()  # demo only: start from scratch so every run is the same

    add_contact(book, "Ada Lovelace", "555-0101", "ada@example.com",
                category="work")
    add_contact(book, "Grace Hopper", "555-0102", category="work")
    add_contact(book, "Alan Turing", "555-0103")
    print(f"\n1) the book now holds {len(book)} contact(s)")

    print("\n2) find_contact('ada lovelace') ->",
          find_contact(book, "ada lovelace"))

    print("\n3) list_contacts ->", list_contacts(book))

    print("\n4) update_contact('Alan Turing', phone=...) ->",
          update_contact(book, "Alan Turing", phone="555-9999"))

    print("\n5) category_stats ->", category_stats(book))

    print("\n6) delete_contact('Grace Hopper') ->",
          delete_contact(book, "Grace Hopper"))

    save_contacts(book)
    print(f"\n7) book saved to {DATA_FILE.name}")

    print("\nEvery None replaced by real data? Your contact book works!")


if __name__ == "__main__":
    main()
