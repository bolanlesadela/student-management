import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password123"
)

cursor = conn.cursor()

# Create database
cursor.execute("CREATE DATABASE IF NOT EXISTS school")
cursor.execute("USE school")

# Create table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        age INT,
        course VARCHAR(100),
        gpa FLOAT
    )
""")
conn.commit()

# Add student
def add_student(name, age, course, gpa):
    cursor.execute("INSERT INTO students (name, age, course, gpa) VALUES (%s, %s, %s, %s)",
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
    cursor.execute("UPDATE students SET gpa = %s WHERE id = %s", (new_gpa, student_id))
    conn.commit()
    print(f"GPA updated for student ID {student_id}.")

# Delete student
def delete_student(student_id):
    cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
    conn.commit()
    print(f"Student ID {student_id} deleted.")

# Test
add_student("Bolzy", 21, "Computer Engineering", 4.5)
add_student("Tolu", 20, "Electrical Engineering", 4.1)
add_student("Kemi", 22, "Computer Science", 3.9)

get_all_students()
update_gpa(1, 4.8)
get_all_students()
delete_student(2)
get_all_students()

conn.close()