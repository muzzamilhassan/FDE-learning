"""
=====================================================================
PROJECT: Bank Account System  (Difficulty: intermediate-advanced)
=====================================================================
SCENARIO
--------
A coding-bootcamp friend wants a tiny teaching bank for her students:
real accounts, a savings account that pays interest, helpful error
messages when someone overdrafts, and a transaction history per
account. You build the engine behind it with classes.

WHAT YOU WILL PRACTICE
----------------------
- Classes, __init__, self and @property
- Dunder methods: __str__, __repr__, __eq__, __len__
- Inheritance and class variables
- A custom exception

YOUR TASKS
----------
1. Finish Account.__init__: refuse a negative starting balance, then
   store owner, a hidden _balance and an empty history list. Make
   balance a read-only @property.
2. Write deposit() and withdraw(): validate the amount, raise
   InsufficientFundsError before overdrawing, and record every
   transaction with self._record().
3. Add __str__, __repr__ and __eq__ to Account.
4. Write SavingsAccount.add_interest() and finish the Bank class:
   add_account, get_account, total_holdings and __len__.
(Optional stretch: a class variable account_count that counts every
account ever created.)

STARTER CODE
------------
Run with: python 99_projects/project_04_bank_system.py
A full solution is in answers/projects/.
=====================================================================
"""


class InsufficientFundsError(Exception):
    """Raised when a withdrawal would overdraw an account."""


class Account:
    """A single bank account with a validated balance and a history."""

    # Stretch: add `account_count = 0` here and raise it in __init__.

    def __init__(self, owner, balance=0.0):
        # TODO 1: raise ValueError for a negative balance, then store
        # self.owner, self._balance and an empty self.history list.
        print(f"TODO: flesh out Account.__init__ for {owner!r}")
        self.owner = owner
        self._balance = balance
        self.history = []

    @property
    def balance(self):
        """The only public way to read the balance (read-only on purpose)."""
        print("TODO: implement the balance property")
        return self._balance

    def deposit(self, amount):
        """TODO 2: amount <= 0 -> ValueError; else add, record, return."""
        print("TODO: implement Account.deposit()")
        return self._balance

    def withdraw(self, amount):
        """TODO 2: amount <= 0 -> ValueError; too big -> raise
        InsufficientFundsError with a helpful message; else subtract,
        record, return."""
        print("TODO: implement Account.withdraw()")
        return self._balance

    def _record(self, kind, amount):
        """Given: appends one line to the transaction history."""
        self.history.append({"kind": kind, "amount": amount,
                             "balance": self._balance})

    def __str__(self):
        """TODO 3: friendly, like "Alice: $150.00"."""
        print("TODO: implement Account.__str__()")
        return f"<Account {self.owner!r}>"

    def __repr__(self):
        """TODO 3: for debugging, like Account(owner='Alice', balance=150.00)."""
        print("TODO: implement Account.__repr__()")
        return f"Account({self.owner!r})"

    def __eq__(self, other):
        """TODO 3: equal when owner AND balance match."""
        print("TODO: implement Account.__eq__()")
        return self is other


class SavingsAccount(Account):
    """An Account that grows: it pays interest."""

    interest_rate = 0.03  # class variable: 3 percent for every savings account

    def add_interest(self):
        """TODO 4: add balance * interest_rate, record it, return it."""
        print("TODO: implement SavingsAccount.add_interest()")
        return 0.0


class Bank:
    """Manages many accounts in a dict keyed by owner name."""

    def __init__(self):
        self.accounts = {}  # "alice" -> Account(...)

    def add_account(self, account):
        """TODO 4: store the account under its lowercased owner name."""
        print("TODO: implement Bank.add_account()")

    def get_account(self, name):
        """TODO 4: return the account, or raise KeyError with a nice
        message when it is missing."""
        print("TODO: implement Bank.get_account()")
        return None

    def total_holdings(self):
        """TODO 4: the sum of every account's balance."""
        print("TODO: implement Bank.total_holdings()")
        return 0.0

    def __len__(self):
        """TODO 4: len(bank) -> how many accounts the bank manages."""
        return len(self.accounts)


def main():
    print("=" * 50)
    print("  BANK ACCOUNT SYSTEM -- starter demo")
    print("  Fill in the TODOs and this demo really banks.")
    print("=" * 50)

    bank = Bank()
    alice = Account("Alice", 100)
    bob = SavingsAccount("Bob", 250)
    bank.add_account(alice)
    bank.add_account(bob)

    print(f"\n1) accounts in the bank: {len(bank)}")
    print("   repr(alice) ->", repr(alice))
    print("   str(alice)  ->", alice)

    print("\n2) money movement:")
    print("   Alice deposits 50 ->", alice.deposit(50))
    print("   Bob withdraws 50  ->", bob.withdraw(50))

    print("\n3) overdrawing must raise InsufficientFundsError:")
    try:
        alice.withdraw(10_000)
    except InsufficientFundsError as exc:
        print("   caught:", exc)
    else:
        print("   (no exception yet -- implement Account.withdraw!)")

    print("\n4) savings interest:")
    print("   Bob earns interest ->", bob.add_interest())

    print("\n5) equality compares owner AND balance:")
    print("   alice == Account('Alice', 150) ->",
          alice == Account("Alice", 150))

    print("\n6) bank totals:")
    print("   total holdings ->", bank.total_holdings())

    print("\nWork through the TODOs top to bottom and rerun often.")


if __name__ == "__main__":
    main()
