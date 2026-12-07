courses = []

def add_course(course_code, title, credits):
    courses.append({"code": course_code, "title": title, "credits": credits})
    print(f"Course {title} added Successfully.")

def view_courses():
    for course in courses:
        print(course)