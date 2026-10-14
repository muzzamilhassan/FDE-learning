

course = "python"

def show_course_name():
    print(f"Course name is {course}")

show_course_name()

def show_other_course():
    course = "AI course"
    print(f"Course name inside the function {course}")

show_other_course()
print(f"outside: {course}")