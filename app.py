# Initialising dictionary
student_grades = { }

# Add a new student
def add_student(name, grade):
    student_grades[name] = grade
    # [boomi] = 100
    print(f"Added student {name} with grade {grade}.")
    # Added student boomi with grade 100.

# Update an existing student's grade
def update_student(name, grade):
    if name in student_grades:
        student_grades[name]=grade
        # Boomi = 200
        print(f"{name} with marks are updated {grade}.")
        # Updated grade for student Boomi to 200.
    else:
        print(f"Student {name} not found.")
        # Student Boomi not found.  

# Delete a student
def delete_student(name):
    if name in student_grades:
        del student_grades[name]
        print(f"Student {name} has been successfully deleted.")
    else:
        print(f"Student {name} not found.")

# View all students and their grades
def view_students():
    if not student_grades:
        for name, grade in student_grades.items():
            print(f"{name}: {grade}")
    else:
        print("No students found.")


def main():
    while True:
        print("\n Student Grades Management System")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. View Students")
        print("5. Exit")

        choice = int(input("Enter your choice: "))
        if choice == 1:
            name = input("Enter student name: ")
            grade = int(input("Enter student grade: "))
            add_student(name, grade)

        elif choice == 2:
            name = input("Enter student name: ")
            grade = int(input("Enter new grade: "))
            update_student(name, grade)

        elif choice == 3:
            name = input("Enter student name: ")
            delete_student(name)

        elif choice == 4:
            view_students()

        elif choice == 5:
            print("Exiting the system.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
