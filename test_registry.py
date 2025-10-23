from student import Student
from registry import StudentRegistry

def test_add_and_get_student():
    registry = StudentRegistry()
    student = Student("Anna", [5])
    registry.add_student(student)
    assert registry.get_student("Anna") == student
    assert registry.get_student("Saknas") is None
