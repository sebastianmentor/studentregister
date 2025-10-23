from student import Student
from registry import StudentRegistry
from statistics2 import class_average


def main() -> None:
    registry = StudentRegistry()
    registry.add_student(Student("Anna", [4.0, 3.5, 5.0]))
    registry.add_student(Student("Björn", [2.0, 3.0, 4.0]))
    registry.add_student(Student("Cecilia", [5.0, 5.0, 4.5]))

    print("Alla studenter:")
    for s in registry.all_students():
        print(f" - {s.name}: {s.grades} (snitt {s.average():.2f})")

    avg = class_average(registry.all_students())
    print(f"\nKlassens genomsnitt: {avg:.2f}")


if __name__ == "__main__":
    main()
