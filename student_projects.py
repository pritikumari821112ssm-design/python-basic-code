# -------------------------------
# STUDENT MANAGEMENT SYSTEM
# -------------------------------

students = {}

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # ADD STUDENT
    if choice == '1':
        name = input("Enter student name: ")
        marks = input("Enter marks: ")
        students[name] = marks
        print("Student added successfully")

    # VIEW STUDENTS
    elif choice == '2':
        if students:
            print("\nStudent List:")
            for name, marks in students.items():
                print(name, ":", marks)
        else:
            print("No students found")

    # SEARCH STUDENT
    elif choice == '3':
        name = input("Enter name to search: ")
        if name in students:
            print(name, "marks:", students[name])
        else:
            print("Student not found")

    # DELETE STUDENT
    elif choice == '4':
        name = input("Enter name to delete: ")
        if name in students:
            del students[name]
            print("Student deleted")
        else:
            print("Student not found")

    # EXIT
    elif choice == '5':
        print("Exiting system...")
        break

    else:
        print("Invalid choice")