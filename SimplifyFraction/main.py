a = int(input('Enter 1st numbere here: '))
num1 = a
b = int(input('Enter 2nd numbere here: '))
num2 = b

while num1 % num2 != 0:
    rem = num1 % num2
    num1 = num2
    num2 = rem
hcf = num2
a = a/hcf
b = b/hcf
print(a/b)
    
