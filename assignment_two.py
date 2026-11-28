
# Exercise 3: Employee Payroll

# Store employees in a list of tuples
employees = [
    ("Ali", 20.0, 45),
    ("Sara", 25.0, 38),
    ("Omar", 18.5, 50)
]

# 1. Ask for an employee number
number = int(input("Enter employee number (0 to 2): "))

# Check employee number
if 0 <= number < len(employees):

    # 2. Unpack employee information
    name, rate, hours = employees[number]

    # 3. Calculate weekly pay
    if hours > 40:
        regular_pay = 40 * rate
        overtime_pay = (hours - 40) * rate * 1.5
        weekly_pay = regular_pay + overtime_pay
    else:
        weekly_pay = hours * rate

    # 4. Print employee name and weekly pay
    print("Employee:", name)
    print("Weekly pay: $", round(weekly_pay, 2))

else:
    print("Invalid employee number!")

# 5. Add a new employee
new_name = input("\nEnter new employee name: ")
new_rate = float(input("Enter hourly rate: "))
new_hours = float(input("Enter hours worked: "))

new_employee = (new_name, new_rate, new_hours)
employees.append(new_employee)

# 6. Print the number of employees
print("New employee added successfully!")
print("Total number of employees:", len(employees))
