"""
grade_calculator.py
-------------------
Manages a collection of Student objects and provides
class-level analytics (top scorer, pass/fail counts, etc.).
"""
 
from student import Student
 
 
class GradeCalculator:
    """Holds all students added during a session and computes class stats."""
 
    def __init__(self):
        self._students: list[Student] = []
 
    # ------------------------------------------------------------------ #
    #  Collection management                                              #
    # ------------------------------------------------------------------ #
 
    def add_student(self, student: Student) -> None:
        self._students.append(student)
 
    def add_students(self, students: list[Student]) -> None:
        self._students.extend(students)
 
    def get_students(self) -> list[Student]:
        return list(self._students)
 
    def clear(self) -> None:
        self._students.clear()
 
    def is_empty(self) -> bool:
        return len(self._students) == 0
 
    # ------------------------------------------------------------------ #
    #  Display                                                            #
    # ------------------------------------------------------------------ #
 
    def display_all(self) -> None:
        if self.is_empty():
            print("\n  ⚠️   No student records to display.")
            return
        for s in self._students:
            s.display_report()
 
    def display_summary(self) -> None:
        """Print a compact table of all students."""
        if self.is_empty():
            print("\n  ⚠️   No student records available.")
            return
 
        header = f"\n  {'No.':<5} {'Name':<20} {'Average':<10} {'Grade':<6} Remarks"
        print(header)
        print("  " + "-" * 55)
        for i, s in enumerate(self._students, start=1):
            print(f"  {i:<5} {s.name:<20} {s.average:<10} {s.grade:<6} {s.remarks}")
        print("  " + "-" * 55)
 
    # ------------------------------------------------------------------ #
    #  Analytics                                                          #
    # ------------------------------------------------------------------ #
 
    def class_average(self) -> float:
        if self.is_empty():
            return 0.0
        return round(sum(s.average for s in self._students) / len(self._students), 2)
 
    def top_scorer(self) -> Student | None:
        if self.is_empty():
            return None
        return max(self._students, key=lambda s: s.average)
 
    def lowest_scorer(self) -> Student | None:
        if self.is_empty():
            return None
        return min(self._students, key=lambda s: s.average)
 
    def pass_fail_count(self) -> dict[str, int]:
        passed = sum(1 for s in self._students if s.grade != "F")
        failed = len(self._students) - passed
        return {"passed": passed, "failed": failed, "total": len(self._students)}
 
    def display_analytics(self) -> None:
        if self.is_empty():
            print("\n  ⚠️   No data for analytics.")
            return
 
        pf = self.pass_fail_count()
        top = self.top_scorer()
        low = self.lowest_scorer()
 
        print("\n" + "=" * 45)
        print("  CLASS ANALYTICS")
        print("=" * 45)
        print(f"  Total students : {pf['total']}")
        print(f"  Class average  : {self.class_average()}")
        print(f"  Passed         : {pf['passed']}")
        print(f"  Failed         : {pf['failed']}")
        if top:
            print(f"  Top scorer     : {top.name}  ({top.average})")
        if low:
            print(f"  Lowest scorer  : {low.name}  ({low.average})")
        print("=" * 45)