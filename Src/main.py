
from student import Student


def main():

    student = Student()

    while True:

        print("\n================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ")

        try:

            if choice == "1":
                student.add_student()

            elif choice == "2":
                student.view_students()

            elif choice == "3":
                student.search_student()

            elif choice == "4":
                student.update_student()

            elif choice == "5":
                student.delete_student()

            elif choice == "6":
                student.close()
                print("Thank you for using Student Management System!")
                break

            else:
                print("Invalid choice! Please try again.")

        except ValueError:
            print("Please enter valid numeric values.")

        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
