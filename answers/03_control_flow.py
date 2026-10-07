"""
Answers for 03_control_flow - try the questions first!
"""

# ------------------------------------------------------------------
# conditions.py
# ------------------------------------------------------------------

# Q1: "True Hot". 10 < 25 < 30 is a True chained comparison, and
#     temp > 20 picks the "Hot" branch of the conditional.
temp = 25
label = "Hot" if temp > 20 else "Cold"
print(10 < temp < 30, label)   # True Hot

# Q2: Conditions are checked top to bottom, and 95 is >= 60, so
#     the first branch wins and the elif is never reached. Put
#     the most specific check first.
score = 95
if score >= 90:
    grade = "Distinction"
elif score >= 60:
    grade = "Pass"
else:
    grade = "Fail"
print(grade)                   # Distinction

# Q3: A conditional expression returns the value in one line.
def shipping_cost(total):
    return 0 if total >= 50 else 4.99

print(shipping_cost(75), shipping_cost(30))    # 0 4.99

# ------------------------------------------------------------------
# truthy_falsy.py
# ------------------------------------------------------------------

# Q1: "True True False False". "0" is a non-empty string and [0]
#     a non-empty list (both truthy); "" and set() are empty.
print(bool("0"), bool([0]), bool(""), bool(set()))

# Q2: 0 is a falsy value, so the if treats a real zero as
#     "nothing to show". Use `is not None` when zero matters.
items_left = 0
if items_left is not None:
    print(f"{items_left} items left")    # 0 items left

# Q3: An empty cart is falsy, so truthiness replaces a length
#     check: `if cart:` is True only when there is an item.
def first_item(cart):
    if cart:
        return cart[0]
    return "Cart is empty"

print(first_item(["apple"]))   # apple
print(first_item([]))          # Cart is empty

# ------------------------------------------------------------------
# loops.py
# ------------------------------------------------------------------

# Q1: 7. range(1, 5) gives 1, 2, 3, 4; continue skips 3, so
#     1 + 2 + 4 = 7.
total = 0
for num in range(1, 5):
    if num == 3:
        continue
    total += num
print(total)                   # 7

# Q2: Nothing inside the loop ever decreases count, so
#     "count > 0" stays True forever. Subtract 1 each round.
count = 3
while count > 0:
    print(count)
    count -= 1                 # the missing line

# Q3: enumerate hands you the position and the dish together;
#     start=1 makes the numbering human-friendly.
dishes = ["Pizza", "Salad", "Soup"]
for number, dish in enumerate(dishes, start=1):
    print(f"{number}. {dish}")

# ------------------------------------------------------------------
# match.py
# ------------------------------------------------------------------

# Q1: "small medium large". 2 matches the or-pattern; 5 fails it
#     but passes the guard <= 6; 9 only fits the wildcard.
def size(value):
    match value:
        case 1 | 2 | 3:
            return "small"
        case checked if checked <= 6:
            return "medium"
        case _:
            return "large"

print(size(2), size(5), size(9))    # small medium large

# Q2: "case OFF:" is a capture pattern - a bare name matches ANY
#     value and binds it, so it never compares with OFF. Compare
#     inside a guard instead.
OFF = "off"
command = "off"
match command:
    case checked if checked == OFF:    # guard compares for real
        print("Powering down")         # prints now

# Q3: The wildcard case _ is the catch-all for unknown commands;
#     match always picks the first matching case.
def respond(command):
    match command:
        case "start":
            return "Running"
        case "stop":
            return "Stopped"
        case _:
            return "Unknown command"

print(respond("start"))        # Running
print(respond("stop"))         # Stopped
print(respond("dance"))        # Unknown command

# ------------------------------------------------------------------
# Run: python answers/03_control_flow.py
# ------------------------------------------------------------------
