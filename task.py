
class Employee:

    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

    def calculate_annual_salary(self):
        return self.salary * 12

    def display_details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)

    def show_role(self):
        print(self.name, "is an Employee.")


class Manager(Employee):

    def __init__(self, name, salary, department, bonus):

        super().__init__(name, salary, department)

        self.bonus = bonus

    def calculate_bonus(self):
        return self.bonus

    def display_details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)
        print("Bonus:", self.bonus)
        print("Annual Salary:", self.calculate_annual_salary())
        print("Total Annual Income:", self.calculate_annual_salary() + self.bonus)

    def show_role(self):
        print(self.name, "is a Manager.")


employee1 = Employee(
    "Ali",
    50000,
    "IT"
)

manager1 = Manager(
    "Ahmed",
    100000,
    "Software Development",
    200000
)


employee1.display_details()
print("Annual Salary:", employee1.calculate_annual_salary())
employee1.show_role()


manager1.display_details()
manager1.show_role()
