# Name: Himanshu Kumar
# Roll Number: RU-25-10585
# Unit: 3
# Question Number: 3.2 - University Employee & Payroll System

class Employee:
    """Base class for all university employees."""

    def __init__(self, emp_id: str, name: str, department: str, base_salary: float):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self) -> float:
        return self.base_salary

    def display_info(self) -> str:
        return (
            f"[{self.emp_id}] {self.name:<18} | {self.department:<12} | "
            f"Type: {self.__class__.__name__:<16} | Net Pay: Rs.{self.calculate_salary():>10,.2f}"
        )


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=0.20, da_pct=0.10, bonus=5000):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self) -> float:
        hra = self.base_salary * self.hra_pct
        da = self.base_salary * self.da_pct
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, base_salary=0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, base_salary=stipend)
        self.attendance_factor = max(0.0, min(1.0, attendance_factor))

    def calculate_salary(self) -> float:
        return self.base_salary * self.attendance_factor


def main():
    employees = [
        FullTimeEmployee("E101", "Dr. Naina Singh", "CSE", 75000, bonus=8000),
        FullTimeEmployee("E102", "Prof. R. Mehta", "Mathematics", 68000, bonus=5000),
        PartTimeEmployee("E201", "Ananya Joshi", "AI Lab", hourly_rate=850, hours_worked=48),
        PartTimeEmployee("E202", "Vikram Nair", "Robotics", hourly_rate=750, hours_worked=36),
        Intern("E301", "Himanshu Kumar", "CSE", stipend=15000, attendance_factor=0.95),
        Intern("E302", "Priya Sharma", "Data Science", stipend=14000, attendance_factor=0.90),
    ]

    print("=" * 88)
    print("  UNIVERSITY MONTHLY PAYROLL REPORT (POLYMORPHIC)")
    print("=" * 88)

    total_expenditure = 0.0
    for emp in employees:
        print(emp.display_info())
        total_expenditure += emp.calculate_salary()

    print("-" * 88)
    print(f"Total Employees      : {len(employees)}")
    print(f"Total Monthly Payout : Rs.{total_expenditure:,.2f}")
    print("=" * 88)


if __name__ == "__main__":
    main()
