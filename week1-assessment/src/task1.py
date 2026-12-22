
import csv

def bonus(salary, rate=0.1, *extras, **options):
    total = salary * rate + sum(extras)

    if "cap" in options:
        total = min(total, options["cap"])

    return total

class InvalidSalaryError(Exception):
    pass


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(
                f"Invalid salary: {salary}"
            )

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Name: {self.name}, "
            f"Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


from pathlib import Path

file_path = Path(__file__).resolve().parent.parent / "data/employees.csv"

with open(file_path, "r") as file:
    reader = csv.DictReader(file)
    employees = list(reader)

for emp in employees:
    emp["id"] = int(emp["id"])
    emp["salary"] = int(emp["salary"])


high_salary = [
    emp["name"]
    for emp in employees
    if emp["salary"] > 50000
]

print("\nAbove 50000:", high_salary)

updated_salaries = list(
    map(
        lambda emp: emp["salary"] * 1.10,
        employees
    )
)

print("Updated Salaries:", updated_salaries)

chennai_employees = list(
    filter(
        lambda emp: emp["city"] == "Chennai",
        employees
    )
)

print("Chennai:", [emp["name"] for emp in chennai_employees])


try:
    invalid_employee = Employee("Test", -500)

except InvalidSalaryError as e:
    print("Error:", e)

finally:
    print("Transaction finished")


print("\nLOOP EXAMPLE:")

for emp in employees:

    if emp["salary"] == 0:
        continue

    if emp["salary"] > 85000:
        break

    print(emp["name"], emp["salary"])

