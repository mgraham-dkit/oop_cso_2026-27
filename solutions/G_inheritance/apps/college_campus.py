from solutions.G_inheritance.entities.people import Person, Student
from datetime import date, datetime
import random


def create_person() -> Person:
    name = input("Enter name: ")

    date_text = input("Enter date of birth (in format DD/MM/YYYY): ")
    date_format = "%d/%m/%Y"
    # Extract the day, month and year data from the string (using the specified format)
    # create a datetime object and convert it to a date object
    dob = datetime.strptime(date_text, date_format).date()

    return Person(name, dob)


def create_student() -> Student:
    temp_person = create_person()
    course = input("Enter course name: ")
    year = int(input("Enter course year: "))

    return Student(temp_person.name, temp_person.dob, course, year)


def display_people(people: list[Person]) -> None:
    if not people:
        return

    for person in people:
        print(person)


def count_students(people_list: list[Person]) -> int:
    if not people_list:
        return 0

    student_count = 0
    for p in people_list:
        if isinstance(p, Student):
            student_count+=1

    return student_count


def generate_default_list() -> list[Person]:
    person1 = Person("Fred", date(2006, 7, 23))
    person2 = Person("George", date(2006, 7, 23))
    person3 = Person("Percy", date(2003, 4, 12))
    student1 = Student("Ginny", date(2012, 5, 30), "DevOps", 1)
    student2 = Student("Ron", date(2010, 9, 1), "Computing", 2)
    student3 = Student("Charlie", date(1998, 3, 16), "Development Operations Engineering", 4)

    return [person1, person2, person3, student1, student2]


if __name__ == "__main__":
    people = generate_default_list()

    keep_running = True
    while keep_running:
        print("1) Create a Person")
        print("2) Create a Student")
        print("Any other key: Stop")

        choice = input("Enter choice: ")
        match choice:
            case "1":
                person = create_person()
                people.append(person)
            case "2":
                student = create_student()
                people.append(student)
            case _:
                print("Halting data entry")
                keep_running = False

    random.shuffle(people)

    display_people(people)

    print(f"The number of students stored is {count_students(people)}")
