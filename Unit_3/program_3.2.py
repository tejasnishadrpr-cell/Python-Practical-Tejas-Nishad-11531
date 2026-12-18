class Employee:
    def __init__(self, emp_id, name, dept, salary):
        self.emp_id = emp_id
        self.name = name
        self.dept = dept
        self.salary = salary

    def calculate_salary(self):
        return self.salary

    def display_info(self):
        print(self.name, self.dept, self.calculate_salary())


class FullTimeEmployee(Employee):
    def calculate_salary(self):
        return self.salary + self.salary*0.20 + self.salary*0.10 + 2000


class PartTimeEmployee(Employee):
    def __init__(self, *args, rate, hours):
        super().__init__(*args)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, *args, attendance):
        super().__init__(*args)
        self.attendance = attendance

    def calculate_salary(self):
        return self.salary * self.attendance / 100


employees = [
    FullTimeEmployee(1, "Amit", "IT", 30000),
    PartTimeEmployee(2, "Ravi", "HR", 0, rate=200, hours=50),
    Intern(3, "Neha", "IT", 10000, attendance=90)
]

total = 0

for e in employees:
    e.display_info()
    total += e.calculate_salary()

print("Total Payroll:", total)