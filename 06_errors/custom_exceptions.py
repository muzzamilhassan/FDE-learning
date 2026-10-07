"""TOPIC: Custom Exceptions
=====================================================================
SCENARIO
--------
You are writing the checkout flow for a small online shop. When a
cart is empty or a card is declined, a generic ValueError tells the
caller nothing. You want errors with real names that carry details.

TOPIC
-----
- Make your own error by subclassing Exception. Name it PascalCase
  ending in Error, like PaymentDeclinedError.
- Add attributes in __init__ so the error carries useful data.
- A shared base class lets callers catch ALL your errors with one
  except line.
- Gotcha: Python uses the FIRST matching except - put specific ones
  before broad ones, or they never run.

QUESTIONS
---------
Q1. (predict) checkout is defined below; an empty cart raises
    EmptyCartError. What does this print?
        try:
            checkout([], 20.0)
        except ShopError as err:
            print("caught:", err)

Q2. (bug spot) The second message never prints. Why?
        try:
            checkout(["mug"], 250.0)     # raises PaymentDeclinedError
        except ShopError:
            print("shop problem")
        except PaymentDeclinedError:
            print("declined")

Q3. (write code) Write an OutOfStockError class that stores the
    item name, and a reserve(item, stock) function that raises it
    when stock is 0.

Run: python 06_errors/custom_exceptions.py
Answers: answers/06_errors.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

class ShopError(Exception):
    """Base class: every error this shop raises inherits from it."""


class EmptyCartError(ShopError):
    """Raised when checkout is called with no items."""


class PaymentDeclinedError(ShopError):
    def __init__(self, code, amount):
        # super().__init__ stores the message that print(err) shows
        super().__init__(f"Card declined (code {code}) for ${amount:.2f}")
        self.code = code              # extra details for the caller
        self.amount = amount


def checkout(cart, amount):
    if not cart:
        raise EmptyCartError("Cart is empty - add something first")
    if amount > 100:
        raise PaymentDeclinedError("limit-exceeded", amount)
    return "paid"


# Catching the BASE class catches every subclass too
try:
    checkout([], 20.0)
except ShopError as err:
    print(f"Shop problem: {err} ({type(err).__name__})")

# Catch the SPECIFIC error to read its extra attributes
try:
    checkout(["mug"], 250.0)
except PaymentDeclinedError as err:
    print(f"Declined! code={err.code}, amount={err.amount}")
