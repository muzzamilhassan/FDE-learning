# {key:value}

student = {"name": "Sangam", "age" :50}
# print(student["age"])

# print(student.get("city"))
# print(student.get("city", "Unknown"))
# print(student.get("name"))
# print(student.get("age"))


# student["age"] = 55
# student["city"] = "Delhi"

# student.update({"age": 65, "pinCode": "786435"})
# city = student.pop("city")
# print(city)

# print(student)

# print("firstName" in student)
# print(len(student))
# print(student.keys())
# print(student.values())

for key, value in student.items():
    print(f"{key}: {value}")


