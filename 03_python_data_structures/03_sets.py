
colors = {"red", "blue", "red"}
# print(colors)
# print(len(colors))

# empty_colors = set()
# print(empty_colors)

colors.add("green")
colors.add("red")
colors.discard("blue")
colors.discard("black")

# print("black" in colors)
# print(colors)
# print(len(colors))

first = {1,2}
second = {2,3}
print(first.union(second)) # 1,2,3
print(first.intersection(second))
print(first.difference(second))
