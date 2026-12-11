
from database import Database


class Student:

    def __init__(self):
        self.db = Database()

    # Add Student
    def add_student(self):

        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        gender = input("Enter gender: ")
        email = input("Enter email: ")
        course = input("Enter course: ")
        city = input("Enter city: ")

        query = """
        INSERT INTO students
        (name, age, gender, email, course, city)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (name, age, gender, email, course, city)

        self.db.cursor.execute(query, values)
        self.db.connection.commit()

        print("Student added successfully!")

    # View Students
    def view_students(self):

        self.db.cursor.execute("SELECT * FROM students")

        records = self.db.cursor.fetchall()

        for student in records:
            print(student)

    # Search Student
    def search_student(self):

        student_id = int(input("Enter student ID: "))

        query = "SELECT * FROM students WHERE student_id = %s"

        self.db.cursor.execute(query, (student_id,))

        record = self.db.cursor.fetchone()

        if record:
            print(record)
        else:
            print("Student not found!")

    # Update Student
    def update_student(self):

        student_id = int(input("Enter student ID: "))
        name = input("Enter updated name: ")
        age = int(input("Enter updated age: "))
        course = input("Enter updated course: ")

        query = """
        UPDATE students
        SET name=%s, age=%s, course=%s
        WHERE student_id=%s
        """

        self.db.cursor.execute(
            query, (name, age, course, student_id)
        )

        self.db.connection.commit()

        print("Student updated successfully!")

    # Delete Student
    def delete_student(self):

        student_id = int(input("Enter student ID: "))

        query = "DELETE FROM students WHERE student_id = %s"

        self.db.cursor.execute(query, (student_id,))

        self.db.connection.commit()

        if self.db.cursor.rowcount > 0:
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    def close(self):
        self.db.close()
