import json
import os


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Student(Person):

    def __init__(self, name, age, marks):
        super().__init__(name, age)
        self.marks = marks

    def calculate_average(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)

    def assign_grade(self):
        average = self.calculate_average()

        if average >= 90:
            return "A+"
        elif average >= 80:
            return "A"
        elif average >= 70:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 50:
            return "D"
        else:
            return "F"

    def display(self):
        print("\nStudent Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)
        print("Average:", round(self.calculate_average(), 2))
        print("Grade:", self.assign_grade())

    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "marks": self.marks
        }


class StudentManagementSystem:

    def __init__(self):
        self.students = []
        self.filename = "students.json"
        self.load_students()

    def add_student(self):
        try:
            name = input("Enter student name: ")
            age = int(input("Enter age: "))

            marks = []

            for i in range(3):
                mark = float(input(f"Enter subject {i+1} marks: "))

                if mark < 0 or mark > 100:
                    print("Marks must be between 0 and 100.")
                    return

                marks.append(mark)

            student = Student(name, age, marks)
            self.students.append(student)

            self.save_students()

            print("Student added successfully!")

        except ValueError:
            print("Please enter valid numbers.")

    def display_students(self):
        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.display()

    def search_student(self):
        name = input("Enter student name to search: ")

        for student in self.students:
            if student.name.lower() == name.lower():
                student.display()
                return

        print("Student not found.")

    def update_student(self):
        name = input("Enter student name to update: ")

        for student in self.students:
            if student.name.lower() == name.lower():

                print("1. Update name")
                print("2. Update age")
                print("3. Update marks")

                choice = input("Choose option: ")

                try:
                    if choice == "1":
                        student.name = input("New name: ")

                    elif choice == "2":
                        student.age = int(input("New age: "))

                    elif choice == "3":
                        new_marks = []

                        for i in range(3):
                            mark = float(input(f"Subject {i+1}: "))

                            if mark < 0 or mark > 100:
                                print("Marks must be between 0 and 100.")
                                return

                            new_marks.append(mark)

                        student.marks = new_marks

                    else:
                        print("Invalid choice.")
                        return

                    self.save_students()
                    print("Student updated successfully!")
                    return

                except ValueError:
                    print("Invalid input.")
                    return

        print("Student not found.")

    def delete_student(self):
        name = input("Enter student name to delete: ")

        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                self.save_students()
                print("Student deleted successfully!")
                return

        print("Student not found.")

    def highest_scoring_student(self):
        if not self.students:
            print("No students available.")
            return

        highest = max(
            self.students,
            key=lambda student: student.calculate_average()
        )

        print("Highest scoring student:")
        highest.display()

    def save_students(self):
        data = [student.to_dict() for student in self.students]

        try:
            with open(self.filename, "w") as file:
                json.dump(data, file, indent=4)

        except OSError:
            print("Error saving student records.")

    def load_students(self):
        if not os.path.exists(self.filename):
            return

        try:
            with open(self.filename, "r") as file:
                data = json.load(file)

            self.students = [
                Student(item["name"], item["age"], item["marks"])
                for item in data
            ]

        except (OSError, json.JSONDecodeError, KeyError, TypeError):
            print("Could not load student records.")

    def menu(self):

        while True:
            print("\n===== STUDENT MANAGEMENT SYSTEM =====")
            print("1. Add Student")
            print("2. Display Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Highest Scoring Student")
            print("7. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.display_students()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.update_student()

            elif choice == "5":
                self.delete_student()

            elif choice == "6":
                self.highest_scoring_student()

            elif choice == "7":
                self.save_students()
                print("Goodbye!")
                break

            else:
                print("Invalid choice. Try again.")


system = StudentManagementSystem()
system.menu()
