# Name: Busra Khatun
# ERP Number: RU-25-10416
# Unit: 3
# Question Number: 3.2
# University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id} | {self.name} | {self.department} | "
              f"Monthly Salary: Rs. {self.calculate_salary():.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


employees = [
    FullTimeEmployee("E101", "Asha", "IT", 30000, 6000, 3000, 2000),
    PartTimeEmployee("E102", "Rahul", "Library", 250, 60),
    Intern("E103", "Neha", "Computer Science", 12000, 0.90)
]

print("========== MONTHLY PAYROLL REPORT ==========")
total_expenditure = 0
for employee in employees:
    employee.display_info()
    total_expenditure += employee.calculate_salary()

print("--------------------------------------------")
print(f"Total monthly expenditure: Rs. {total_expenditure:.2f}")
