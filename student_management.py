
import json
import os

FILE = "students.json"


# Load student records
def load_students():
    if os.path.exists(FILE):
        with open(FILE, "r") as file:
            return json.load(file)
    return {}


# Save student records
def save_students(students):
    with open(FILE, "w") as file:
        json.dump(students, file, indent=4)


# Add a student
def add_student(students):
    roll = input("Enter roll number: ")

    if roll in students:
        print("Student already exists!")
        return

    name = input("Enter student name: ")
    course = input("Enter course: ")

    students[roll] = {
        "name": name,
        "course": course
    }

    save_students(students)
    print("Student added successfully!")


# View all students
def view_students(students):
    if not students:
        print("No student records found.")
        return

    for roll, details in students.items():
        print("\nRoll Number:", roll)
        print("Name:", details["name"])
        print("Course:", details["course"])


# Search for a student
def search_student(students):
    roll = input("Enter roll number to search: ")

    if roll in students:
        print("Name:", students[roll]["name"])
        print("Course:", students[roll]["course"])
    else:
        print("Student not found!")


# Update student details
def update_student(students):
    roll = input("Enter roll number to update: ")

    if roll in students:
        students[roll]["name"] = input("Enter new name: ")
        students[roll]["course"] = input("Enter new course: ")

        save_students(students)
        print("Student updated successfully!")
    else:
        print("Student not found!")


# Delete a student
def delete_student(students):
    roll = input("Enter roll number to delete: ")

    if roll in students:
        del students[roll]
        save_students(students)
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# Main program
students = load_students()

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student(students)

    elif choice == "2":
        view_students(students)

    elif choice == "3":
        search_student(students)

    elif choice == "4":
        update_student(students)

    elif choice == "5":
        delete_student(students)

    elif choice == "6":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Try again.")

