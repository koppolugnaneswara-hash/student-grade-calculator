class Student:
    """Represents a student with name, subject marks, average, and grade."""
 
    GRADE_SCALE = [
        (90, "A+", "Outstanding"),
        (80, "A",  "Excellent"),
        (70, "B",  "Good"),
        (60, "C",  "Average"),
        (50, "D",  "Below Average"),
        (0,  "F",  "Fail"),
    ]
 
    def __init__(self, name: str, marks: list[float]):
        self.name = name
        self.marks = marks
        self.average = self._compute_average()
        self.grade, self.remarks = self._compute_grade()
 
    # ------------------------------------------------------------------ #
    #  Private helpers                                                     #
    # ------------------------------------------------------------------ #
 
    def _compute_average(self) -> float:
        if not self.marks:
            return 0.0
        return round(sum(self.marks) / len(self.marks), 2)
 
    def _compute_grade(self) -> tuple[str, str]:
        for threshold, grade, remarks in self.GRADE_SCALE:
            if self.average >= threshold:
                return grade, remarks
        return "F", "Fail"
 
    # ------------------------------------------------------------------ #
    #  Public methods                                                      #
    # ------------------------------------------------------------------ #
 
    def display_report(self) -> None:
        """Pretty-print this student's result card."""
        width = 45
        print("\n" + "=" * width)
        print(f"  STUDENT REPORT CARD")
        print("=" * width)
        print(f"  Name    : {self.name}")
        print(f"  Marks   : {', '.join(str(m) for m in self.marks)}")
        print(f"  Average : {self.average}")
        print(f"  Grade   : {self.grade}  ({self.remarks})")
        print("=" * width)
 
    def to_dict(self) -> dict:
        """Return a flat dict suitable for CSV serialisation."""
        return {
            "name": self.name,
            "marks": ";".join(str(m) for m in self.marks),
            "average": self.average,
            "grade": self.grade,
            "remarks": self.remarks,
        }
 
    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        """Reconstruct a Student from a CSV row dict."""
        name = data["name"]
        marks = [float(m) for m in data["marks"].split(";") if m]
        return cls(name, marks)
 
    def __repr__(self) -> str:
        return f"Student(name={self.name!r}, avg={self.average}, grade={self.grade!r})"