"""
main.py
-------
Entry point for the Student Grade Calculator CLI app.

Run with:
    python main.py
"""

from grade_calculator import GradeCalculator
from student import Student
from input_validator import (
    get_student_name,
    get_number_of_subjects,
    get_marks,
    get_menu_choice,
    confirm,
)
import file_handler as fh

MENU_OPTIONS = [
    "Add a new student",
    "View all students (detailed)",
    "View summary table",
    "Show class analytics",
    "Save records to TXT + CSV",
    "Load records from CSV",
    "Clear current session",
    "Exit",
]


def banner() -> None:
    print("\n" + "=" * 45)
    print("   STUDENT GRADE CALCULATOR")
    print("   Python CLI Application")
    print("=" * 45)


def add_student(calc: GradeCalculator) -> None:
    print("\n--- Add New Student ---")
    name = get_student_name()
    num = get_number_of_subjects()
    marks = get_marks(num)
    student = Student(name, marks)
    calc.add_student(student)
    student.display_report()
    print("  ✅  Student added to session.")


def save_records(calc: GradeCalculator) -> None:
    if calc.is_empty():
        print("\n  ⚠️   No records in session to save.")
        return
    students = calc.get_students()
    fh.save_to_txt(students)
    fh.save_to_csv(students)


def load_records(calc: GradeCalculator) -> None:
    if not calc.is_empty():
        if not confirm("This will ADD loaded records to the current session. Continue?"):
            return
    students = fh.load_from_csv()
    if students:
        calc.add_students(students)


def clear_session(calc: GradeCalculator) -> None:
    if calc.is_empty():
        print("\n  ⚠️   Session is already empty.")
        return
    if confirm(f"Clear all {len(calc.get_students())} record(s) from this session?"):
        calc.clear()
        print("  ✅  Session cleared.")


def main() -> None:
    banner()
    calc = GradeCalculator()

    while True:
        print("\n--- MAIN MENU ---")
        choice = get_menu_choice(MENU_OPTIONS)

        if choice == 1:
            add_student(calc)
        elif choice == 2:
            calc.display_all()
        elif choice == 3:
            calc.display_summary()
        elif choice == 4:
            calc.display_analytics()
        elif choice == 5:
            save_records(calc)
        elif choice == 6:
            load_records(calc)
        elif choice == 7:
            clear_session(calc)
        elif choice == 8:
            if confirm("Exit the application?"):
                print("\n  Goodbye! 👋\n")
                break


if __name__ == "__main__":
    main()