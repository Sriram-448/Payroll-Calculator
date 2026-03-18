from enum import Enum

# Define different types of employees
class EmployeeType(Enum):
    FULL_TIME = 1
    PART_TIME = 2
    CONTRACTOR = 3


# Store employee details like id, name, salary type
class Employee:
    def __init__(self, emp_id, name, emp_type, pay_rate, is_union, has_retirement):
        self.id = emp_id
        self.name = name
        self.employeeType = emp_type
        self.payRate = pay_rate
        self.isUnionMember = is_union
        self.hasRetirement = has_retirement


# This class stores final salary breakdown
class PaySlip:
    def __init__(self, employee, gross, tax, deductions, net):
        self.employee = employee
        self.grossPay = round(gross, 2)
        self.taxAmount = round(tax, 2)
        self.deductions = deductions
        self.netPay = round(net, 2)

    # Print payslip in readable format
    def display(self):
        print("\nEmployee ID:", self.employee.id)
        print("Name:", self.employee.name)
        print("Employee Type:", self.employee.employeeType.name)
        print("Gross Pay:", self.grossPay)
        print("Tax Amount:", self.taxAmount)
        print("Deductions Applied:", self.deductions)
        print("Final Net Pay:", self.netPay)


# This class contains all payroll related logic
class PayrollProcessor:

    # Step 1 -> calculate gross salary
    def calculateGrossPay(self, employee, work_units):

        # FULL_TIME -> fixed monthly salary
        if employee.employeeType == EmployeeType.FULL_TIME:
            return employee.payRate

        # PART_TIME -> hourly rate * hours worked
        # Example -> rate = 300, hours = 100 -> 30000
        # Max hours allowed -> 120
        elif employee.employeeType == EmployeeType.PART_TIME:
            hours = min(work_units, 120)
            return employee.payRate * hours

        # CONTRACTOR -> daily rate * days worked
        # Example -> rate = 2000, days = 20 -> 40000
        elif employee.employeeType == EmployeeType.CONTRACTOR:
            return employee.payRate * work_units


    # Step 2 -> calculate tax using slab system
    def calculateTax(self, gross):
        tax = 0

        # Example -> salary = 60000
        # first 1000 -> 0%
        # next 2000 -> 10%
        # next 2000 -> 20%
        # remaining -> 30%

        if gross > 5000:
            tax += (gross - 5000) * 0.30
            gross = 5000

        if gross > 3000:
            tax += (gross - 3000) * 0.20
            gross = 3000

        if gross > 1000:
            tax += (gross - 1000) * 0.10

        return tax


    # Step 3 -> calculate deductions
    def calculateDeductions(self, employee, gross):
        deductions = {}

        # FULL_TIME -> health insurance is fixed
        if employee.employeeType == EmployeeType.FULL_TIME:
            deductions["Health Insurance"] = 150

        # Retirement -> 5% of gross salary
        # Example -> gross = 40000 -> 5% = 2000
        if employee.hasRetirement:
            deductions["Retirement"] = 0.05 * gross

        # Union member -> fixed deduction
        if employee.isUnionMember:
            deductions["Union Dues"] = 50

        return deductions


    # Step 4 -> generate full payslip
    def generatePaySlip(self, employee, work_units):
        gross = self.calculateGrossPay(employee, work_units)
        tax = self.calculateTax(gross)
        deductions = self.calculateDeductions(employee, gross)

        total_deductions = sum(deductions.values())

        # Final salary calculation
        # net -> gross - tax - deductions
        net = gross - tax - total_deductions

        return PaySlip(employee, gross, tax, deductions, net)


    # Step 5 -> process salary for all employees
    def processMonthlyPayroll(self, employees, work_data):
        for emp in employees:
            slip = self.generatePaySlip(emp, work_data[emp.id])
            slip.display()


# Create processor object
processor = PayrollProcessor()


# Example employees covering all scenarios
employees = [

    # FULL_TIME -> with all deductions
    Employee(1, "Rohit Sharma", EmployeeType.FULL_TIME, 60000, True, True),

    # FULL_TIME -> no union, no retirement
    Employee(2, "Siddharth Chopra", EmployeeType.FULL_TIME, 40000, False, False),

    # PART_TIME -> normal hours
    Employee(3, "Amit Kumar", EmployeeType.PART_TIME, 300, True, False),

    # PART_TIME -> exceeds 120 hours -> should be capped
    Employee(4, "Neha Singh", EmployeeType.PART_TIME, 250, False, True),

    # CONTRACTOR -> with union
    Employee(5, "Rajesh Chowdary", EmployeeType.CONTRACTOR, 2000, True, False),

    # CONTRACTOR -> no deductions
    Employee(6, "Sneha Reddy", EmployeeType.CONTRACTOR, 1500, False, False)
]


# Work input -> hours for part-time, days for contractor
work_data = {
    1: 0,
    2: 0,
    3: 100,   # normal case
    4: 130,   # will be treated as 120
    5: 20,
    6: 15
}


# Run payroll
processor.processMonthlyPayroll(employees, work_data)
