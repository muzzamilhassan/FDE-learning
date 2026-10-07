"""
Solution for Project 04 - Bank Account System (OOP).

Same classes, functions and demo as the starter in 99_projects/,
fully implemented. Run it with:
    python answers/projects/project_04_bank_system_solution.py
"""

from __future__ import annotations


class InsufficientFundsError(Exception):
    """Raised when a withdrawal would overdraw an account."""


class Account:
    """A single bank account with a validated balance and a history."""

    account_count = 0  # stretch: every account ever created

    def __init__(self, owner: str, balance: float = 0.0):
        if balance < 0:
            raise ValueError("Starting balance cannot be negative.")
        self.owner = owner
        self._balance = float(balance)  # hidden: read it via .balance
        self.history: list[dict] = []
        Account.account_count += 1

    @property
    def balance(self) -> float:
        """Read-only view of the money in the account."""
        return self._balance

    def deposit(self, amount: float) -> float:
        """Add money; returns the new balance."""
        if amount <= 0:
            raise ValueError("Deposit must be a positive amount.")
        self._balance += amount
        self._record("deposit", amount)
        return self._balance

    def withdraw(self, amount: float) -> float:
        """Take money out; refuses to overdraw the account."""
        if amount <= 0:
            raise ValueError("Withdrawal must be a positive amount.")
        if amount > self._balance:
            raise InsufficientFundsError(
                f"Cannot withdraw ${amount:,.2f}: "
                f"the balance is only ${self._balance:,.2f}."
            )
        self._balance -= amount
        self._record("withdraw", amount)
        return self._balance

    def _record(self, kind: str, amount: float) -> None:
        """Given: appends one line to the transaction history."""
        self.history.append({"kind": kind, "amount": amount,
                             "balance": self._balance})

    def __str__(self) -> str:
        return f"{self.owner}: ${self._balance:,.2f}"

    def __repr__(self) -> str:
        return f"Account(owner={self.owner!r}, balance={self._balance:.2f})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Account):
            return NotImplemented
        return self.owner == other.owner and self._balance == other._balance


class SavingsAccount(Account):
    """An Account that grows: it pays interest."""

    interest_rate = 0.03  # class variable: 3 percent

    def add_interest(self) -> float:
        """Add balance * interest_rate, record it, return the interest."""
        interest = self._balance * self.interest_rate
        self._balance += interest
        self._record("interest", interest)
        return interest


class Bank:
    """Manages many accounts in a dict keyed by owner name."""

    def __init__(self) -> None:
        self.accounts: dict[str, Account] = {}

    def add_account(self, account: Account) -> Account:
        """Store the account under its lowercased owner name."""
        self.accounts[account.owner.lower()] = account
        return account

    def get_account(self, name: str) -> Account:
        """Return the account, or raise KeyError when it is missing."""
        key = name.strip().lower()
        if key not in self.accounts:
            raise KeyError(f"No account for '{name}'.")
        return self.accounts[key]

    def total_holdings(self) -> float:
        """The sum of every account's balance."""
        return sum(account.balance for account in self.accounts.values())

    def __len__(self) -> int:
        return len(self.accounts)


def main():
    print("=" * 50)
    print("  BANK ACCOUNT SYSTEM -- solution demo")
    print("=" * 50)

    bank = Bank()
    alice = bank.add_account(Account("Alice", 100))
    bob = bank.add_account(SavingsAccount("Bob", 250))

    print(f"\n1) accounts in the bank: {len(bank)}")
    print("   repr(alice) ->", repr(alice))
    print("   str(alice)  ->", alice)

    print("\n2) money movement:")
    print("   Alice deposits 50 ->", alice.deposit(50))
    print("   Bob withdraws 50  ->", bob.withdraw(50))

    print("\n3) overdrawing raises the custom exception:")
    try:
        alice.withdraw(10_000)
    except InsufficientFundsError as exc:
        print("   caught:", exc)

    print("\n4) bad amounts raise ValueError:")
    try:
        bob.deposit(-20)
    except ValueError as exc:
        print("   caught:", exc)

    print(f"\n5) savings interest ({SavingsAccount.interest_rate:.0%}):")
    earned = bob.add_interest()
    print(f"   Bob earned ${earned:.2f} -> {bob}")

    print("\n6) equality compares owner AND balance:")
    print("   alice == Account('Alice', 150) ->",
          alice == Account("Alice", 150))
    print("   alice == bob                   ->", alice == bob)

    print("\n7) bank totals:")
    print(f"   total holdings -> ${bank.total_holdings():,.2f}")
    print(f"   accounts ever opened -> {Account.account_count}")

    print("\n8) transaction history for Alice:")
    for number, entry in enumerate(alice.history, start=1):
        print(f"   {number}. {entry['kind']:<8} ${entry['amount']:>7,.2f}"
              f"  balance ${entry['balance']:>8,.2f}")

    try:
        bank.get_account("Carol")
    except KeyError as exc:
        print("\n9) unknown customer:", exc)


if __name__ == "__main__":
    main()
