"""TOPIC: Exceptions
=====================================================================
SCENARIO
--------
You are building a bill-splitting feature for a dinner-club app.
Users type how many people to split a bill between, and sometimes
they type "0" - or even the word "four". Your program must survive
the bad input, print a friendly message, and keep running.

TOPIC
-----
- Put risky code in try:. If an error happens there, Python jumps
  to a matching except block instead of crashing.
- except SomeError as err: handles one error type; err holds the
  details.
- else: runs only when NOTHING failed. finally: runs ALWAYS - the
  usual spot for cleanup.
- Gotcha: a variable set inside try: may not exist in except: -
  the line that creates it may never have run.

QUESTIONS
---------
Q1. (predict) Which lines print, in what order?
        try:
            items = ["a", "b"]
            print(items[5])
        except IndexError:
            print("bad index")
        else:
            print("all good")
        finally:
            print("done")

Q2. (bug spot) This should print a friendly message. Why does it
    crash with a NameError instead?
        try:
            price = int("abc")
        except ValueError:
            print(price)

Q3. (write code) Write parse_count(text): return int(text), or -1
    if the text is not a valid number ("7" -> 7, "seven" -> -1).

Run: python 06_errors/exceptions.py
Answers: answers/06_errors.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

def split_bill(total, people):
    try:
        share = total / people           # risky: crashes if people is 0
    except ZeroDivisionError:
        print("  Cannot split between zero people.")
        return None
    except TypeError as err:             # wrong type, e.g. people="four"
        print(f"  Bad types: {err}")
        return None
    else:
        # only reached when NOTHING in the try failed
        print(f"  Each person pays: {share:.2f}")
        return share
    finally:
        # ALWAYS runs: success, error, even the returns above
        print("  (attempt finished)")


print("Splitting 80.0 between 4 people:")
split_bill(80.0, 4)
print("Splitting 80.0 between 0 people:")
split_bill(80.0, 0)
print("Splitting 80.0 between 'four' people:")
split_bill(80.0, "four")

# finally even runs when the error escapes upward:
try:
    try:
        raise ValueError("bad value found")
    finally:
        print("  cleanup ran, even though we raised")
except ValueError as err:
    print(f"  caught outside: {err}")
