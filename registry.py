from typing import List, Optional
from student import Student

class StudentRegistry:
    """Hantera en lista av studenter."""
    def __init__(self) -> None:
        self.students: List[Student] = []

    def add_student(self, student: Student) -> None:
        self.students.append(student)

    def get_student(self, name: str) -> Optional[Student]:
        for s in self.students:
            if s.name == name:
                return s
        return None

    def all_students(self) -> List[Student]:
        return self.students
