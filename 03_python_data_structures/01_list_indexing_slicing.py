
fruits = ["apple","banana","mango","banana"]
# print(len(fruits))

# print(fruits[-5])

# [start:stop]
# print(fruits[3:4])

fruits[0] = "orange"
fruits.append("grape")
fruits.insert(1, "pear") # add one item before index 1
# fruits.remove("banana")
last_fruit = fruits.pop()
# print(last_fruit)
# print(fruits)


print(fruits.count("banana"))
fruits.sort()
print(fruits)








