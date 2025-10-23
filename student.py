from typing import List

class Student:
    def __init__(self, name: str, grades: List[float]):
        self.name = name
        self.grades = grades

    def average(self) -> float:
        """Beräknar medelbetyget för studenten."""
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def __repr__(self) -> str:
        return f"Student({self.name!r}, {self.grades!r})"
