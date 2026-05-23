"""
file_handler.py
---------------
Handles saving and loading student records using:
  • Plain text (.txt)  — human-readable report cards
  • CSV       (.csv)   — structured, reloadable data
"""
 
import csv
import os
from datetime import datetime
 
from student import Student
 
TXT_FILE = "students.txt"
CSV_FILE = "students.csv"
 
CSV_FIELDNAMES = ["name", "marks", "average", "grade", "remarks"]
 
 
# ------------------------------------------------------------------ #
#  TXT  –  human-readable report                                       #
# ------------------------------------------------------------------ #
 
def save_to_txt(students: list[Student]) -> None:
    """Append all student report cards to the TXT file."""
    with open(TXT_FILE, "a", encoding="utf-8") as f:
        f.write(f"\n{'='*45}\n")
        f.write(f"  Saved on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"{'='*45}\n")
        for s in students:
            f.write(f"\n  Name    : {s.name}\n")
            f.write(f"  Marks   : {', '.join(str(m) for m in s.marks)}\n")
            f.write(f"  Average : {s.average}\n")
            f.write(f"  Grade   : {s.grade}  ({s.remarks})\n")
        f.write("\n")
    print(f"  ✅  Report saved to '{TXT_FILE}'")
 
 
# ------------------------------------------------------------------ #
#  CSV  –  structured read/write                                       #
# ------------------------------------------------------------------ #
 
def save_to_csv(students: list[Student]) -> None:
    """
    Write all students to CSV.
    Creates the file with a header row if it does not exist yet;
    otherwise appends without repeating the header.
    """
    file_exists = os.path.isfile(CSV_FILE)
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDNAMES)
        if not file_exists:
            writer.writeheader()
        for s in students:
            writer.writerow(s.to_dict())
    print(f"  ✅  Records saved to '{CSV_FILE}'")
 
 
def load_from_csv() -> list[Student]:
    """Read student records from CSV and return a list of Student objects."""
    if not os.path.isfile(CSV_FILE):
        print(f"  ⚠️   '{CSV_FILE}' not found. No records loaded.")
        return []
 
    students = []
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                students.append(Student.from_dict(row))
            except (KeyError, ValueError) as e:
                print(f"  ⚠️   Skipping malformed row: {e}")
 
    print(f"  ✅  Loaded {len(students)} record(s) from '{CSV_FILE}'")
    return students
 
 
# ------------------------------------------------------------------ #
#  Utility                                                             #
# ------------------------------------------------------------------ #
 
def file_exists(path: str) -> bool:
    return os.path.isfile(path)