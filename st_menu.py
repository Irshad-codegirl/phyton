import sqlite3

connection = sqlite3.connect('student_management.db')
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        rollno TEXT,
        marks INTEGER,
        grade TEXT
    )
""")
connection.commit()
def add_student():
    name = input("Enter student name: ")
    rollno = input("Enter student roll number: ")
    marks = int(input("Enter student marks: "))
    grade = input("Enter student grade: ")
    cursor.execute("""
        INSERT INTO students (name, rollno, marks, grade) 
        VALUES (?, ?, ?, ?)
    """, (name, rollno, marks, grade))
    connection.commit()
    print("Student added successfully.")

def view_all_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    if students:
        for student in students:
            print(f"ID: {student[0]}, Name: {student[1]}, Roll No: {student[2]}, Marks: {student[3]}, Grade: {student[4]}")
    else:
        print("No students found.")


def search_student_by_name():
    name = input("Enter student name to search: ")
    cursor.execute("SELECT * FROM students WHERE name = ?", (name,))
    student = cursor.fetchone()
    if student:
        print(f"ID: {student[0]}, Name: {student[1]}, Roll No: {student[2]}, Marks: {student[3]}, Grade: {student[4]}")
    else:
        print("Student not found.")
        
def update_student():
    id = input("Enter student ID to update: ")
    name = input("Enter new student name: ")
    rollno = input("Enter new roll number: ")
    marks = int(input("Enter new marks: "))
    grade = input("Enter new grade: ")
    cursor.execute("""
        UPDATE students 
        SET name = ?, rollno = ?, marks = ?, grade = ?
        WHERE id = ?
    """, (name, rollno, marks, grade,id))
    connection.commit()
    print("Student updated successfully.")


def delete_student():
    id = input("Enter student ID to delete: ")
    cursor.execute("SELECT * FROM students WHERE id = ?", (id,))
    student = cursor.fetchone()
    if student:
        cursor.execute("DELETE FROM students WHERE id = ?", (id,))
        connection.commit()
        print("Student deleted successfully.")
    else:
        print("Student not found.")

while True:
    print("\n")
    print("1.Add new student")
    print("2.View all students")
    print("3.Search student by name")
    print("4.Update student ")
    print("5.Delete student")
    print("6.Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_all_students()
    elif choice == "3":
        search_student_by_name()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")


connection.close()










