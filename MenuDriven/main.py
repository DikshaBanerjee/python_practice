user_input = input('''
Hi! 
Welcome to my page.
What you want to do?
1. Convert cm to inchs
2. Convert km to miles
3. Convert usd to inr
4. Exit 
Option: ''')

if user_input == '1':
    cm = float(input("Enter value in cm: "))
    inch = cm * 0.394
    print(inch,"inch")
elif user_input == '2':
    km = float(input("Enter value in km: "))
    miles = km * 0.621
    print(miles,"mile")
elif user_input == '3':
    usd = float(input("Enter value in usd: "))
    inr = usd * 92.51
    print(inr,"rs")  
else:
    print("Exit")

