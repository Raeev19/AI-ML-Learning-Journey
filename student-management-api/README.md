# Student Management API

A beginner-friendly Python project that implements CRUD (Create, Read, Update, Delete) operations for managing student records using JSON file storage.

## Features

- **Create:** Add a new student.
- **Read:** Retrieve all students or search by student ID.
- **Update (PUT):** Replace a student's complete record.
- **Update (PATCH):** Modify selected student details.
- **Delete:** Remove a student by ID.
- **JSON Storage:** Store and persist student records in a JSON file.
- **Error Handling:** Handle duplicate IDs and students that do not exist.

## Tech Stack

- Python
- JSON
- pathlib

## Project Structure

```text
student-management-api/
│
├── main.py
│
└── data/
    └── students.json
```

## Student Data Example

```json
{
    "1": {
        "name": "Rahul",
        "department": "CSE",
        "year": 2
    },
    "2": {
        "name": "Aman",
        "department": "ECE",
        "year": 2
    }
}
```

## How to Run

**1. Clone the repository**

```bash
git clone <your-repository-url>
```

**2. Navigate into the project**

```bash
cd student-management-api
```

**3. Run the application**

```bash
python main.py
```

## CRUD Operations

| Operation | Function | Description |
|---|---|---|
| Create | `add_student()` | Adds a new student |
| Read | `get_students()` | Retrieves all students |
| Read | `get_student_by_id()` | Retrieves a student by ID |
| Update | `replace_student()` | Replaces the complete student record |
| Update | `update_student()` | Updates selected student fields |
| Delete | `delete_student()` | Deletes a student |

## Learning Outcomes

Through this project, I practised:

- Python dictionaries and functions.
- Reading and writing JSON files.
- Working with file paths using `pathlib`.
- Implementing CRUD operations.
- Understanding HTTP methods and REST API concepts.
- Persisting application data.

## Future Improvements

- Convert the project into a REST API using FastAPI.
- Add Pydantic data validation.
- Integrate PostgreSQL.
- Add automated tests using pytest.
- Implement proper HTTP status codes and error responses.

---

**Project Status:** Completed — Python CRUD implementation with JSON file storage.

*Part of my AI/ML Engineering learning journey.*