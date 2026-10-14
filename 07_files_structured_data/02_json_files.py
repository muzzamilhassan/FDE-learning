

import json

student = {
    "name" :"sangam",
    "scores": [85,90],
    "is_active" : True
}

with open("student.json", "w", encoding="utf-8") as file:
     json.dump(student, file, indent=2)


with open("student.json", "r", encoding="utf-8") as file:
     loaded_student_result = json.load(file)

print(loaded_student_result)