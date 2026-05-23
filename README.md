Student Grade Calculator
A Python CLI application built with OOP, input validation, and file handling.
Project Structure
student_grade_calculator/
├── main.py              # Entry point — CLI menu loop
├── student.py           # Student class (data + grade logic)
├── grade_calculator.py  # GradeCalculator class (session + analytics)
├── input_validator.py   # All user input with validation
├── file_handler.py      # Save/load TXT and CSV
└── README.md
How to Run
bashpython main.py
Requires Python 3.10+
Features
FeatureDetailsOOPStudent, GradeCalculator classes with methodsInput validationType checks, range 0–100, non-empty nameFile handlingSave to .txt (report) and .csv (data)Load from CSVReconstruct Student objects from fileAnalyticsClass average, top/lowest scorer, pass/fail count
Grade Scale
AverageGradeRemarks90–100A+Outstanding80–89AExcellent70–79BGood60–69CAverage50–59DBelow Average0–49FFail
OOP Concepts Used

Classes & Objects — Student, GradeCalculator
Encapsulation — private _students list, public methods
Class methods — Student.from_dict() for CSV loading
__repr__ — clean string representation of Student