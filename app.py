import sqlite3


conn = sqlite3.connect("students.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    score INTEGER
)
""")

conn.commit()



def create_student():
    name = input("Enter name: ")
    score = int(input("Enter score: "))

    cursor.execute(
        "INSERT INTO students (name, score) VALUES (?, ?)",
        (name, score)
    )

    conn.commit()
    print("Student added successfully")



def read_students():

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("\nStudents List")
    for student in students:
        print(student)

    return students



def update_student():

    student_id = int(input("Enter student ID: "))
    new_score = int(input("Enter new score: "))

    cursor.execute(
        "UPDATE students SET score = ? WHERE id = ?",
        (new_score, student_id)
    )

    conn.commit()
    print("Student updated successfully")


def delete_student():

    student_id = int(input("Enter student ID: "))

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    print("Student deleted successfully")



def bubble_sort(data):

    data = list(data)
    n = len(data)

    for i in range(n):
        for j in range(0, n - i - 1):

            if data[j][2] > data[j+1][2]:
                data[j], data[j+1] = data[j+1], data[j]

    return data


def sort_students():

    students = read_students()

    sorted_students = bubble_sort(students)

    print("\nStudents Sorted by Score")

    for student in sorted_students:
        print(student)


while True:

    print("\n===== MENU =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student Score")
    print("4. Delete Student")
    print("5. Sort Students (Bubble Sort)")
    print("6. Exit")

    choice = input("Select option: ")

    if choice == "1":
        create_student()

    elif choice == "2":
        read_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        sort_students()

    elif choice == "6":
        break

    else:
        print("Invalid choice")

conn.close()