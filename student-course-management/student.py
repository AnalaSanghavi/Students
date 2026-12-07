students = []

def add_student(student_id, name, age):
    students.append({"id": student_id, "name": name, "age": age})
    print(f"Student {name} added successfully.")

def view_students():
    for student in students:
        print(student)