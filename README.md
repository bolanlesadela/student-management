# Student Management System

A Python CRUD application built with SQLite. Manage student records — add, view, update, and delete using raw SQL through Python's built-in sqlite3 library.

## What it does

- Add students with name, age, course and GPA
- View all student records
- Update a student's GPA
- Delete a student record
- Data persists in a local SQLite database file

## Tech Stack

- Python 3
- sqlite3 — Python's built-in database library, no installation needed

## Running Locally
```bash
python app.py
```

## Sample Output
```
Student Bola added.
Student Tope added.

--- All Students ---
ID: 1 | Bola | Age: 21 | Computer Engineering | GPA: 4.5
ID: 2 | Tope | Age: 20 | Electrical Engineering | GPA: 4.1

GPA updated for student ID 1.
Student ID 2 deleted.
```

## Key Concepts

- **SQLite** — lightweight file-based database, no server needed
- **CRUD operations** — Create, Read, Update, Delete
- **Parameterized queries** — using `?` placeholders to prevent SQL injection
- **`conn.commit()`** — persists changes to the database
- **Cursor** — executes SQL commands and fetches results

## Author

**Omobolanle Sadela**  
[GitHub](https://github.com/bolanlesadela) · [LinkedIn](https://www.linkedin.com/in/omobolanle-sadela-7a486a1b4/)
