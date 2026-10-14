

import csv

students = [
    {
        "name" : "Sangam", "score": 80
    },
    {
            "name" : "Alex", "score": 30
        },
        {
                "name" : "John", "score": 99
            }
]


with open("scores.csv","w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["name","score"]
    )

    writer.writeheader()

    writer.writerows(students)


with open("scores.csv","r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["name"], row["score"])