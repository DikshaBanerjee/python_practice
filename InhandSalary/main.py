user_input = float(input("Enter your annual salary: "))

if user_input >= 500000 and user_input < 1000000:
    tax = (10/100)*user_input
    temp_salary = user_input-tax
elif user_input >= 1000000 and user_input < 2000000:
    tax = (20/100)*user_input
    temp_salary = user_input-tax
else:
    tax = (30/100)*user_input
    temp_salary = user_input-tax

print("Salary after tax reduction:",temp_salary)     

hra = (10/100)*temp_salary
da = (5/100)*temp_salary
pf = (3/100)*temp_salary

inhand_salary = (temp_salary - hra - da - pf)/12

if inhand_salary <= 999:
    print("Inhand Salary:",inhand_salary)
elif inhand_salary >= 1000 and inhand_salary <= 99999:
    print("Inhand Salary:",inhand_salary/1000,"K")
elif inhand_salary >= 100000 and inhand_salary <= 9999999:
    print("Inhand Salary:",inhand_salary/100000, "Lakh")
else:
    print("Inhand Salary:",inhand_salary/10000000, "Cr")



