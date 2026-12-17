# University Employee & Payroll System

# Base Class
class Employee:

    def __init__(self, name, department, base_salary):
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_details(self):
        print("Name:", self.name)
        print("Department:", self.department)


# Subclass 1: Full-Time Employee
class FullTimeEmployee(Employee):

    def __init__(self, name, department, base_salary,
                 hra, da, bonus):

        super().__init__(name, department, base_salary)

        self.hra = hra
        self.da = da
        self.bonus = bonus

    # Method Overriding
    def calculate_salary(self):

        return (self.base_salary + self.hra +
                self.da + self.bonus)


# Subclass 2: Part-Time Employee
class PartTimeEmployee(Employee):

    def __init__(self, name, department, hourly_rate,
                 hours_worked):

        super().__init__(name, department, 0)

        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    # Method Overriding
    def calculate_salary(self):

        return self.hourly_rate * self.hours_worked


# Subclass 3: Intern
class Intern(Employee):

    def __init__(self, name, department, stipend,
                 attendance_factor):

        super().__init__(name, department, 0)

        self.stipend = stipend
        self.attendance_factor = attendance_factor

    # Method Overriding
    def calculate_salary(self):

        return self.stipend * self.attendance_factor


# List to store different employee objects
employees = []


# Main Menu
while True:

    print("\n===== UNIVERSITY PAYROLL SYSTEM =====")
    print("1. Add Full-Time Employee")
    print("2. Add Part-Time Employee")
    print("3. Add Intern")
    print("4. Generate Payroll Report")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Please enter a valid number!")
        continue

    # Add Full-Time Employee
    if choice == 1:

        name = input("Enter employee name: ")
        department = input("Enter department: ")

        try:
            salary = float(input("Enter basic salary: "))
            hra = float(input("Enter HRA: "))
            da = float(input("Enter DA: "))
            bonus = float(input("Enter bonus: "))

            if min(salary, hra, da, bonus) < 0:
                print("Salary components cannot be negative!")
                continue

        except ValueError:
            print("Enter valid numeric values!")
            continue

        emp = FullTimeEmployee(
            name, department, salary, hra, da, bonus
        )

        employees.append(emp)

        print("Full-Time Employee added successfully!")

    # Add Part-Time Employee
    elif choice == 2:

        name = input("Enter employee name: ")
        department = input("Enter department: ")

        try:
            rate = float(input("Enter hourly rate: "))
            hours = float(input("Enter hours worked: "))

            if rate < 0 or hours < 0:
                print("Values cannot be negative!")
                continue

        except ValueError:
            print("Enter valid numeric values!")
            continue

        emp = PartTimeEmployee(
            name, department, rate, hours
        )

        employees.append(emp)

        print("Part-Time Employee added successfully!")

    # Add Intern
    elif choice == 3:

        name = input("Enter intern name: ")
        department = input("Enter department: ")

        try:
            stipend = float(input("Enter fixed stipend: "))
            attendance = float(input(
                "Enter attendance factor (0 to 1): "
            ))

            if stipend < 0 or not 0 <= attendance <= 1:
                print("Invalid stipend or attendance factor!")
                continue

        except ValueError:
            print("Enter valid numeric values!")
            continue

        emp = Intern(
            name, department, stipend, attendance
        )

        employees.append(emp)

        print("Intern added successfully!")

    # Generate Payroll Report
    elif choice == 4:

        if len(employees) == 0:
            print("No employee records found!")

        else:

            print("\n========== MONTHLY PAYROLL REPORT ==========")

            total_expenditure = 0

            for emp in employees:

                print("\n--------------------------------")
                emp.display_details()

                # Polymorphism
                salary = emp.calculate_salary()

                print("Monthly Salary: Rs.", round(salary, 2))

                total_expenditure += salary

            print("\n================================")
            print("Total Employees:", len(employees))
            print("Total Payroll Expenditure: Rs.",
                  round(total_expenditure, 2))
            print("================================")

    # Exit
    elif choice == 5:

        print("Thank you for using Payroll System!")
        break

    else:
        print("Invalid choice! Try again.")
