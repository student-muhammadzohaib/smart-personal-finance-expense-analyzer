print("=== Smart Personal Finance System ===")
name = input("Enter your name : ")
income = float(input("Enter your monthly income : "))

food = float(input("\nEnter food expenses : "))
transport = float(input("Enter transport expenses : "))
education = float(input("Enter education expenses : "))
shopping = float(input("Enter shopping expenses : "))

total_expenses = food + transport + education + shopping

saving = income - total_expenses

print ("\n\n=====Financial Report=====")

print("Name: ",name)
print("Monthly Income: ",income)
print("Food Expenses: ",food)
print("Transport Expenses: ",transport)
print("Education Expenses: ",education)
print("Shopping Expenses: ",shopping)

print("\n\nTotal Expenses: ",total_expenses)
print("Remaining Savings: ",saving)
