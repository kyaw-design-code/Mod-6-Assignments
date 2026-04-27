class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name

    def calculate_deductions(self, gross_pay):
        # Aassuming a standard flat-rate tax deduction is 15%
        tax_rate = 0.15
        return gross_pay * tax_rate

class HourlyEmployee(Employee):
    def __init__(self, emp_id, name, hourly_rate):
        super().__init__(emp_id, name)
        self.hourly_rate = hourly_rate

    def calculate_pay(self, hours_worked):
        if hours_worked > 40:
            regular_pay = 40 * self.hourly_rate
            overtime_hours = hours_worked - 40
            overtime_pay = overtime_hours * (self.hourly_rate * 1.5)
            gross_pay = regular_pay + overtime_pay
        else:
            gross_pay = hours_worked * self.hourly_rate
            
        deductions = self.calculate_deductions(gross_pay)
        net_pay = gross_pay - deductions
        return gross_pay, deductions, net_pay
    
class SalariedEmployee(Employee):
    def __init__(self, emp_id, name, weekly_salary):
        super().__init__(emp_id, name)
        self.weekly_salary = weekly_salary

    def calculate_pay(self):
        gross_pay = self.weekly_salary
        deductions = self.calculate_deductions(gross_pay)
        net_pay = gross_pay - deductions
        return gross_pay, deductions, net_pay

# Create an empty dictionary to store our workforce
employee_database = {}
# Example of how we will add an employee later:
# new_employee = HourlyEmployee("101", "Jane Doe", 20.00)
# employee_database["101"] = new_employee

import tkinter as tk
from tkinter import messagebox

# Create the main window
root = tk.Tk()
root.title("Warehouse Payroll Management System")
root.geometry("600x800")

tk.Label(root, text="Employee ID:").pack(pady=2)
entry_id = tk.Entry(root)
entry_id.pack(pady=2)

tk.Label(root, text="Hours Worked:").pack(pady=2)
entry_hours = tk.Entry(root)
entry_hours.pack(pady=2)

# Display box for the Pay Stub
tk.Label(root, text="Pay Stub Output:").pack(pady=5)
text_output = tk.Text(root, height=12, width=40)
text_output.pack(pady=5)

# To attach functionality to this button in Step 4
calc_button = tk.Button(root, text="Calculate Pay Stub", bg="lightblue")
calc_button.pack(pady=10)

# Adding a dummy employee to our database for testing
employee_database["101"] = HourlyEmployee("101", "Jane Doe", 20.00)
def generate_pay_stub():
    # 1. Get data from the UI fields
    emp_id = entry_id.get()
    hours_str = entry_hours.get()

    # 2. Check if the employee exists
    if emp_id not in employee_database:
        messagebox.showerror("Error", "Employee ID not found.")
        return
    
    # 3. Input Validation: Ensure hours are a number using try/except
    try:
        hours_worked = float(hours_str)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for hours.")
        return

    # 4. Calculate Pay
    employee = employee_database[emp_id]
    gross, deductions, net = employee.calculate_pay(hours_worked)

    # 5. Format the output using a list for temporary holding
    stub_lines = [
        f"--- Pay Stub for {employee.name} ---",
        f"Hours Worked: {hours_worked}",
        f"Pay Rate: ${employee.hourly_rate:.2f}/hr",
        f"Gross Pay: ${gross:.2f}",
        f"Deductions: ${deductions:.2f}",
        f"Net Pay: ${net:.2f}",
        "--------------------------------"
    ]
    # 6. Display to user
    text_output.delete(1.0, tk.END) # Clear old text
    for line in stub_lines:
        text_output.insert(tk.END, line + "\n")

# Attach the function to the button
calc_button.config(command=generate_pay_stub)

# Start the application!
root.mainloop()

