"""
Answers for 06_errors - try the questions first!
"""

# ------------------------------------------------------------------
# exceptions.py
# ------------------------------------------------------------------

# Q1: "bad index" then "done" - never "all good".
# Why: items[5] raises IndexError, so Python jumps straight to except
# (skipping else). finally ALWAYS runs, error or not.
try:
    items = ["a", "b"]
    print(items[5])
except IndexError:
    print("bad index")                 # printed
else:
    print("all good")                  # skipped: an error DID happen
finally:
    print("done")                      # printed

# Q2: NameError. int("abc") raised BEFORE price was ever assigned, so
#     in the except block `price` does not exist. Fix: print a plain
#     message, or give price a default value first.
try:
    price = int("abc")
except ValueError:
    print("invalid input")             # fixed: no longer reads price

# Q3: parse_count returns the int, or -1 for bad text.
def parse_count(text):
    try:
        return int(text)
    except ValueError:
        return -1


print(parse_count("7"))                # 7
print(parse_count("seven"))            # -1

# ------------------------------------------------------------------
# custom_exceptions.py
# ------------------------------------------------------------------

# Q1: "caught: Cart is empty - add something first"
# Why: EmptyCartError IS a ShopError (it inherits from it), so the
# base-class except catches it, and err holds its message.
class ShopError(Exception):
    pass


class EmptyCartError(ShopError):
    pass


class PaymentDeclinedError(ShopError):
    def __init__(self, code, amount):
        super().__init__(f"Card declined (code {code}) for ${amount:.2f}")
        self.code = code
        self.amount = amount


def checkout(cart, amount):
    if not cart:
        raise EmptyCartError("Cart is empty - add something first")
    if amount > 100:
        raise PaymentDeclinedError("limit-exceeded", amount)
    return "paid"


try:
    checkout([], 20.0)
except ShopError as err:
    print("caught:", err)              # caught: Cart is empty - ...

# Q2: only "shop problem" prints.
# Why: Python uses the FIRST matching except. PaymentDeclinedError is
# also a ShopError, so the broad block wins. Specific excepts must
# come first:
try:
    checkout(["mug"], 250.0)
except PaymentDeclinedError as err:    # specific first...
    print("declined:", err.amount)     # declined: 250.0
except ShopError:                      # ...broad last
    print("shop problem")              # never reached for this error

# Q3: OutOfStockError stores the item; reserve() raises it at zero.
class OutOfStockError(Exception):
    def __init__(self, item):
        super().__init__(f"'{item}' is out of stock")
        self.item = item               # the useful detail


def reserve(item, stock):
    if stock == 0:
        raise OutOfStockError(item)
    return f"{item} reserved"


print(reserve("mug", 3))               # mug reserved
try:
    reserve("mug", 0)
except OutOfStockError as err:
    print(err, "| item =", err.item)   # 'mug' is out of stock | item = mug

# ------------------------------------------------------------------
# Run: python answers/06_errors.py
# ------------------------------------------------------------------
