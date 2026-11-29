a = int(input('Enter 1st number: '))
b = int(input('Enter 2nd number: '))

num1 = a
num2 = b
while num1 % num2 != 0:
    rem = num1 % num2
    num1 = num2
    num2 = rem 
hcf = num2
lcm = (a * b)/hcf
print("LCM is:",lcm)


