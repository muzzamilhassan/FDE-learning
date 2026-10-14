
# person = ("Sangam", 35)

# # name = person[0]
# # age= person[1]

# name, age = person

# print(name)
# print(age)

# starred unpacking

# numbers = [1,2,3,4,5]

# first, *remaining = numbers

# print(first)
# print(remaining)

# enumerate

# fruits = ["apple","banana","orange"]

# for position, fruit in enumerate(fruits):
#     print(position, fruit)



# zip 
names = ["John", "Sangam", "Maya"]
scores = [100, 35, 73]

# John -> 100
# Sangam -> 35
# Maya -> 73

for student, score in zip(names, scores):
    print(f"{student}: {score}")
      

