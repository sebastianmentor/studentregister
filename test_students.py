from student import Student

def test_average():
    s = Student("Test", [3, 4, 5])
    assert s.average() == 4.0

def test_average_empty():
    s = Student("Empty", [])
    assert s.average() == 0.0
