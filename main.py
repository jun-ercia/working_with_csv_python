import csv
import os

FILE_NAME = "students.csv"
student_list = []


def load_students():
    """
    Load the contents of the CSV file into student_list
    at the start of the program.
    """
    global student_list
    student_list.clear()

    if not os.path.exists(FILE_NAME):
        return

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)  # Skip header

        for row in reader:
            if len(row) == 4:
                student_list.append(row)


def save_students():
    """
    Write the contents of student_list back to the CSV file
    when the user exits the program.
    """
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["id", "name", "course", "year_level"])
        writer.writerows(student_list)


def add_student():
    print("\nADD NEW STUDENT")
    student_id = input("Enter ID: ").strip()
    name = input("Enter Name: ").strip()
    course = input("Enter Course: ").strip()
    year_level = input("Enter Year Level: ").strip()

    for student in student_list:
        if student[0] == student_id:
            print("Student ID already exists.")
            return

    new_student = [student_id, name, course, year_level]
    student_list.append(new_student)
    print("Student added successfully.")


def view_students():
    print("\nVIEW ALL STUDENTS")

    if not student_list:
        print("No student records found.")
        return

    for student in student_list:
        print(
            f"ID: {student[0]} | "
            f"Name: {student[1]} | "
            f"Course: {student[2]} | "
            f"Year: {student[3]}"
        )


def search_student():
    print("\nSEARCH STUDENT")
    keyword = input("Enter student ID or name to search: ").strip().lower()
    found = False

    for student in student_list:
        if student[0].lower() == keyword or keyword in student[1].lower():
            print(
                f"ID: {student[0]} | "
                f"Name: {student[1]} | "
                f"Course: {student[2]} | "
                f"Year: {student[3]}"
            )
            found = True

    if not found:
        print("Student not found.")


def display_menu():
    print("\n===== STUDENT RECORD SYSTEM =====")
    print("1. Add New Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Exit")
    print("=================================")


def main():
    load_students()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            save_students()
            print("Student records saved successfully.")
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

