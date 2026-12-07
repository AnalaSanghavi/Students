import student
import course
import fees

def main():
    student.add_student(101, "Aarav", 12)
    course.add_course("CS101", "Python Programming", 4)
    fees.record_fee(101, 15000, 25000)

    print("\n----Students-----")
    student.view_students()
    print("\n----Courses-----")
    course.view_courses()
    print("\n-----Fee Status------")
    print(fees.check_fee_status(101))

if __name__ == "__main__":
    main()