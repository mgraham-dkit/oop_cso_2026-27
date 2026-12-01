from datetime import date
from types import NotImplementedType


class Person:
    def __init__(self, name: str, dob: date):
        if not name:
            name = "DEFAULT NAME"
        if not dob:
            dob = date.today()

        self.name = name
        self.dob = dob

    def calc_age(self) -> int:
        today = date.today()
        difference = today - self.dob
        return difference.days // 365

    def __str__(self) -> str:
        return f"{self.name} was born on {self.dob}"

    def display(self) -> None:
        print(f"{self.name} is {self.calc_age()} now (born on {self.dob})")


class Student(Person):
    _valid_courses = ["computing", "development operations", "development operations engineering", "devops", "dev ops"]
    _student_count  = 0

    def __init__(self, name: str, dob: date, course: str = None, year: int|float = 1):
        super().__init__(name, dob)

        if not course:
            course = Student._valid_courses[0]
        elif course.lower() not in Student._valid_courses:
            course = Student._valid_courses[0]

        if year <= 0:
            year = 1

        Student._student_count += 1
        self._student_num = Student._student_count

        self._student_course = course
        self._student_course_year = year

    @classmethod
    def get_valid_courses(cls) -> list[str]:
        return list(cls._valid_courses)

    @classmethod
    def add_course(cls, course: str) -> bool:
        if not course:
            return False

        course = course.lower()
        if course in cls._valid_courses:
            return False

        cls._valid_courses.append(course)
        return True

    def __str__(self) -> str:
        return f"{self.name} was born on {self.dob} and is currently enrolled in year {self._student_course_year} of {self._student_course}"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name}, dob={self.dob}, _student_num={self._student_num}, _student_course={self._student_course}, _student_course_year={self._student_course_year})"

    def __eq__(self, other: object) -> NotImplementedType | bool:
        if not isinstance(other, Student):
            return NotImplemented

        if self._student_num != other._student_num:
            return False

        return True