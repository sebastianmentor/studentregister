from student import Student
from statistics2 import class_average

def test_class_average():
    students = [
        Student("Anna", [4, 5]),
        Student("Björn", [2, 3])
    ]
    assert class_average(students) == 3.5

def test_empty_class():
    assert class_average([]) == 0.0
