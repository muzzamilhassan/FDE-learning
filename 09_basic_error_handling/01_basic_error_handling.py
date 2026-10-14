



try:
    age = int(input("Enter your age: "))

    if age < 0:
        raise ValueError("Age can not be negative")

    print(f"Your age is {age}")

except ValueError as error:
    print(f"Invalid input: {error}")