


from pathlib import Path

file_path = Path("notes.txt")


with open(file_path, "w", encoding="utf-8") as file:
    file.write("I am learing python.\n")

with open(file_path, "a", encoding="utf-8") as file:
    file.write("Python can work with files.\n")

with open(file_path, 'r', encoding="utf-8") as file:
     text = file.read()

print(text)
