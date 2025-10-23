from typing import List
from student import Student

def class_average(students: List[Student]) -> float:
    """Returnerar klassens medelbetyg."""
    if not students:
        return 0.0
    total = sum([s.average() for s in students])
    return total / len(students)
