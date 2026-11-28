def greet_student(name,course="Python"):
    """Greet a student with their name and course."""
    return f"welcome {name}  to the {course} class!"
name=input("Enter your name: ")
course=input("Enter your course: ")
print(greet_student(name))
print(greet_student(name,course))