name = input("enter employee name:\n")
wages = int(input("enter hourly wages:"))
hours = int(input("enter regular working hours:"))
employee_id = int(input("enter employee ID :"))
total = wages * hours
print("Regular working wages amount :",total)
amount = total * 1.5
print("employee name:",name)
print("employeeID:",employee_id)
print("Hourly wages:",wages)
print("working hours:",hours)
print("Total overtime amount:",amount)
