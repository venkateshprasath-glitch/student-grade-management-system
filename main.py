
import json
import os

FILE_NAME = "students.json"

SUBJECTS = [
    "Tamil",
    "English",
    "Maths",
    "Science",
    "Computer Science"
]


# ---------------------------------------
# 1. LOAD STUDENT RECORDS
# ---------------------------------------
def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)

        except (json.JSONDecodeError, OSError):
            print("Unable to read saved records.")
            return {}

    return {}


# ---------------------------------------
# 2. SAVE STUDENT RECORDS
# ---------------------------------------
def save_students(students):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(students, file, indent=4)

    except OSError:
        print("Error saving student records.")


# ---------------------------------------
# 3. CALCULATE GRADE
# ---------------------------------------
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# ---------------------------------------
# 4. ADD STUDENT
# ---------------------------------------
def add_student(students):

    roll_no = input("Enter Roll Number: ").strip()

    if not roll_no:
        print("Roll number cannot be empty.")
        return

    if roll_no in students:
        print("Student already exists!")
        return

    name = input("Enter Student Name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return

    marks = []

    for subject in SUBJECTS:

        while True:
            try:
                mark = float(
                    input(f"Enter {subject} mark (0-100): ")
                )

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break

                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks)
    average = total / len(SUBJECTS)
    grade = calculate_grade(average)

    students[roll_no] = {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade
    }

    save_students(students)

    print("\nStudent added successfully!")
    print("Total:", total)
    print("Average:", round(average, 2))
    print("Grade:", grade)


# ---------------------------------------
# 5. VIEW INDIVIDUAL STUDENT
# ---------------------------------------
def display_student(students):

    roll_no = input("Enter Roll Number: ").strip()

    if roll_no not in students:
        print("Student not found!")
        return

    student = students[roll_no]

    print("\n========== STUDENT RESULT ==========")
    print("Roll Number:", roll_no)
    print("Name:", student["name"])

    for i in range(len(SUBJECTS)):
        print(
            SUBJECTS[i],
            ":",
            student["marks"][i]
        )

    print("----------------------------------")
    print("Total:", student["total"])
    print("Average:", round(student["average"], 2))
    print("Grade:", student["grade"])


# ---------------------------------------
# 6. VIEW ALL STUDENTS
# ---------------------------------------
def display_all_students(students):

    if not students:
        print("No student records available.")
        return

    print("\n========== ALL STUDENTS ==========")

    print(
        f"{'Roll No':<12}"
        f"{'Name':<20}"
        f"{'Total':<10}"
        f"{'Average':<12}"
        f"{'Grade'}"
    )

    print("-" * 65)

    for roll_no, student in students.items():

        print(
            f"{roll_no:<12}"
            f"{student['name']:<20}"
            f"{student['total']:<10.1f}"
            f"{student['average']:<12.2f}"
            f"{student['grade']}"
        )


# ---------------------------------------
# 7. CLASS STATISTICS
# ---------------------------------------
def class_statistics(students):

    if not students:
        print("No student records available.")
        return

    averages = [
        student["average"]
        for student in students.values()
    ]

    highest = max(averages)
    lowest = min(averages)

    class_average = sum(averages) / len(averages)

    topper = max(
        students.items(),
        key=lambda item: item[1]["average"]
    )

    passed = sum(
        1 for average in averages
        if average >= 50
    )

    failed = len(averages) - passed

    print("\n========== CLASS STATISTICS ==========")

    print("Total Students:", len(students))
    print("Class Average:", round(class_average, 2))
    print("Highest Average:", round(highest, 2))
    print("Lowest Average:", round(lowest, 2))
    print("Class Topper:", topper[1]["name"])
    print("Pass Count:", passed)
    print("Fail Count:", failed)


# ---------------------------------------
# 8. UPDATE STUDENT MARKS
# ---------------------------------------
def update_student(students):

    roll_no = input("Enter Roll Number to update: ").strip()

    if roll_no not in students:
        print("Student not found!")
        return

    student = students[roll_no]

    print("\nUpdating marks for:", student["name"])

    marks = []

    for subject in SUBJECTS:

        while True:
            try:
                mark = float(
                    input(f"Enter new {subject} mark (0-100): ")
                )

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break

                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks)
    average = total / len(SUBJECTS)
    grade = calculate_grade(average)

    student["marks"] = marks
    student["total"] = total
    student["average"] = average
    student["grade"] = grade

    save_students(students)

    print("\nStudent marks updated successfully!")
    print("New Total:", total)
    print("New Average:", round(average, 2))
    print("New Grade:", grade)


# ---------------------------------------
# 9. DELETE STUDENT
# ---------------------------------------
def delete_student(students):

    roll_no = input("Enter Roll Number to delete: ").strip()

    if roll_no not in students:
        print("Student not found!")
        return

    name = students[roll_no]["name"]

    confirm = input(
        f"Are you sure you want to delete {name}? (yes/no): "
    ).strip().lower()

    if confirm == "yes":

        del students[roll_no]

        save_students(students)

        print("Student record deleted successfully!")

    else:
        print("Deletion cancelled.")


# ---------------------------------------
# 10. STUDENT RANKING
# ---------------------------------------
def student_ranking(students):

    if not students:
        print("No student records available.")
        return

    ranked_students = sorted(
        students.items(),
        key=lambda item: item[1]["average"],
        reverse=True
    )

    print("\n========== STUDENT RANKING ==========")

    print(
        f"{'Rank':<8}"
        f"{'Roll No':<12}"
        f"{'Name':<20}"
        f"{'Average':<12}"
        f"{'Grade'}"
    )

    print("-" * 65)

    for rank, (roll_no, student) in enumerate(
        ranked_students, start=1
    ):

        print(
            f"{rank:<8}"
            f"{roll_no:<12}"
            f"{student['name']:<20}"
            f"{student['average']:<12.2f}"
            f"{student['grade']}"
        )


# ---------------------------------------
# 11. MAIN MENU
# ---------------------------------------
def main():

    students = load_students()

    while True:

        print("\n========================================")
        print("   STUDENT GRADE MANAGEMENT SYSTEM")
        print("========================================")

        print("1. Add Student")
        print("2. View Student Result")
        print("3. View All Students")
        print("4. Class Statistics")
        print("5. Update Student Marks")
        print("6. Delete Student")
        print("7. Student Ranking")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_student(students)

        elif choice == "3":
            display_all_students(students)

        elif choice == "4":
            class_statistics(students)

        elif choice == "5":
            update_student(students)

        elif choice == "6":
            delete_student(students)

        elif choice == "7":
            student_ranking(students)

        elif choice == "8":
            save_students(students)
            print("\nRecords saved successfully!")
            print("Thank you for using the system.")
            break

        else:
            print("Invalid choice! Please enter 1 to 8.")


# ---------------------------------------
# 12. START THE PROGRAM
# ---------------------------------------
if __name__ == "__main__":
    main()
