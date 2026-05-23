"""
input_validator.py
------------------
All user-input collection with validation lives here.
Every function loops until the user provides valid data.
"""
 
 
def get_student_name() -> str:
    """Prompt for a non-empty student name."""
    while True:
        name = input("  Enter student name : ").strip()
        if not name:
            print("  ❌  Name cannot be empty. Please try again.")
            continue
        if not all(c.isalpha() or c.isspace() for c in name):
            print("  ❌  Name should contain letters and spaces only.")
            continue
        return name.title()
 
 
def get_number_of_subjects() -> int:
    """Prompt for the number of subjects (1–10)."""
    while True:
        raw = input("  How many subjects?  (1–10) : ").strip()
        try:
            n = int(raw)
            if not 1 <= n <= 10:
                raise ValueError
            return n
        except ValueError:
            print("  ❌  Please enter a whole number between 1 and 10.")
 
 
def get_mark(subject_number: int) -> float:
    """Prompt for a single mark in the range 0–100."""
    while True:
        raw = input(f"  Mark for subject {subject_number} (0–100) : ").strip()
        try:
            mark = float(raw)
            if not 0 <= mark <= 100:
                raise ValueError
            return mark
        except ValueError:
            print("  ❌  Mark must be a number between 0 and 100.")
 
 
def get_marks(num_subjects: int) -> list[float]:
    """Collect marks for all subjects."""
    marks = []
    for i in range(1, num_subjects + 1):
        marks.append(get_mark(i))
    return marks
 
 
def get_menu_choice(options: list[str]) -> int:
    """
    Display a numbered menu and return the 1-based user choice.
    `options` is a list of label strings.
    """
    print()
    for idx, label in enumerate(options, start=1):
        print(f"  [{idx}] {label}")
    print()
    while True:
        raw = input("  Your choice : ").strip()
        try:
            choice = int(raw)
            if not 1 <= choice <= len(options):
                raise ValueError
            return choice
        except ValueError:
            print(f"  ❌  Enter a number between 1 and {len(options)}.")
 
 
def confirm(prompt: str) -> bool:
    """Ask a yes/no question and return True for 'y'."""
    while True:
        answer = input(f"  {prompt} (y/n) : ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  ❌  Please type y or n.")