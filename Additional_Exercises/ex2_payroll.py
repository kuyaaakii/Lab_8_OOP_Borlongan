REGULAR_HOURS = 160
OVERTIME_MULTIPLIER = 1.5


class Employee:
    def __init__(self, name, hourly_rate, hours_worked):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def base_salary(self):
        regular = min(self.hours_worked, REGULAR_HOURS)
        return self.hourly_rate * regular

    def overtime_hours(self):
        return max(0, self.hours_worked - REGULAR_HOURS)

    def overtime_pay(self):
        return self.overtime_hours() * self.hourly_rate * OVERTIME_MULTIPLIER

    def total_salary(self):
        return self.base_salary() + self.overtime_pay()


def read_name(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Name cannot be empty.")


def read_positive_float(prompt, label):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if value < 0:
            print(f"{label} cannot be negative.")
            continue
        return value


def read_employee_count():
    while True:
        try:
            n = int(input("Enter the number of employees: "))
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if n < 1:
            print("At least one employee must be entered.")
            continue
        return n


def main():
    n = read_employee_count()
    employees = []

    for i in range(n):
        print(f"\nEmployee {i + 1}:")
        name = read_name("  Name: ")
        wage = read_positive_float("  Hourly wage: ", "Wage")
        hours = read_positive_float("  Total hours worked: ", "Hours")
        employees.append(Employee(name, wage, hours))

    print("\n" + "=" * 70)
    print(f"{'Name':<15}{'Hours':>10}{'Base Salary':>16}{'Overtime Pay':>16}{'Total':>12}")
    print("=" * 70)
    for e in employees:
        ot = f"{e.overtime_pay():,.2f}" if e.overtime_hours() > 0 else "-"
        print(f"{e.name:<15}{e.hours_worked:>10.1f}{e.base_salary():>16,.2f}{ot:>16}{e.total_salary():>12,.2f}")
    print("=" * 70)


main()
