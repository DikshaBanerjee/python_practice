p = float(input("Enter the principal amount: "))
i = float(input("Enter the rate of interest: "))
y = int(input("Enter the duaration in year: "))

si = (p * i * y)/100
total_amount = p + si
print("Total interest:", si)
print("Total Amount:", total_amount)