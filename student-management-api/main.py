import json
from pathlib import Path

# File paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_FILE = DATA_DIR / "students.json"

# Load student data
def load_students():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        students = json.load(f)

    return students


# Save student data
def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, indent=4, ensure_ascii=False)


# GET: Retrieve all students
def get_students():
    return students


# GET: Retrieve student by ID
def get_student_by_id(student_id):
    return students.get(str(student_id), "Student not found")


# Load existing data
students = load_students()

# POST: Add a new student
def add_student(student_id, student_data):
    if str(student_id) in students:
        return "Student ID already exists"

    students[str(student_id)] = student_data
    save_students(students)
    return "Student added successfully"

new_student = {
    "name" : "Aliya",
    "department" : "Computer Science",
    "year" : 2,
}

add_student(3, new_student)

# PUT: Update an existing student
def update_student(student_id, **updates):
    student_id = str(student_id)

    if student_id not in students:
        return "Student not found"

    allowed_fields = {"name", "department", "year"}

    if not updates or not updates.keys() <= allowed_fields:
        return "Invalid update fields"

    students[student_id].update(updates)
    save_students(students)

    return "Student updated successfully"

update_student(1, name="Rahul Sharma", department="CSE-AI", year=3)

# DELETE: Remove a student
def delete_student(student_id):
    student_id = str(student_id)

    if student_id not in students:
        return "Student not found"

    del students[student_id]
    save_students(students)

    return "Student deleted successfully"

delete_student(2)

print("===================================")
print("Student Management System")
print("===================================")
print("1. Add students")
print("2. Update students")
print("3. Delete students")
print("4. View all students")   
option = input("Enter your choice (1-4): ")
if option == "1":
    student_id = input("Enter student ID: ")
    name = input("Enter student name: ")
    department = input("Enter student department: ")
    year = input("Enter student year: ")

    new_student = {
        "name": name,
        "department": department,
        "year": int(year),
    }

    result = add_student(student_id, new_student)
    print(result)

elif option == "2":
    student_id = input("Enter student ID to update: ")
    name = input("Enter new name (leave blank to skip): ")
    department = input("Enter new department (leave blank to skip): ")
    year = input("Enter new year (leave blank to skip): ")

    updates = {}
    if name:
        updates["name"] = name
    if department:
        updates["department"] = department
    if year:
        updates["year"] = int(year)

    result = update_student(student_id, **updates)
    print(result)

elif option == "3":
    student_id = input("Enter student ID to delete: ")
    result = delete_student(student_id)
    print(result)

elif option == "4":
    all_students = get_students()
    print("All Students:")
    for student_id, student_data in all_students.items():
        print(f"ID: {student_id}, Name: {student_data['name']}, Department: {student_data['department']}, Year: {student_data['year']}")

else:
    print("Invalid option. Please choose a valid option (1-4).")