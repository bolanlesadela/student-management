import sqlite3

# Connect to database (creates it if it doesn't exist)
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        course TEXT,
        gpa REAL
    )
""")
conn.commit()

# Add a student
def add_student(name, age, course, gpa):
    cursor.execute("INSERT INTO students (name, age, course, gpa) VALUES (?, ?, ?, ?)",
                   (name, age, course, gpa))
    conn.commit()
    print(f"Student {name} added.")

# Get all students
def get_all_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    print("\n--- All Students ---")
    for s in students:
        print(f"ID: {s[0]} | {s[1]} | Age: {s[2]} | {s[3]} | GPA: {s[4]}")

# Update GPA
def update_gpa(student_id, new_gpa):
    cursor.execute("UPDATE students SET gpa = ? WHERE id = ?", (new_gpa, student_id))
    conn.commit()
    print(f"GPA updated for student ID {student_id}.")

# Delete student
def delete_student(student_id):
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    print(f"Student ID {student_id} deleted.")

# Test it
add_student("Bolzy", 21, "Computer Engineering", 4.5)
add_student("Wisdom", 22, "Computer Science", 3.8)
add_student("Tolu", 20, "Electrical Engineering", 4.1)

get_all_students()

update_gpa(1, 4.7)
get_all_students()

delete_student(2)
get_all_students()

conn.close()