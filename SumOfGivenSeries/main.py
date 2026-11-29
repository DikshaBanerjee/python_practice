# Given Series = 1/1! + 2/2! + 3/3! + ..... + n/n!

n = int(input('Enter the Number: '))
fact = 1
result = 0 

for i in range(1, n+1):
    fact = fact * i
    result = result + (i/fact)
print(result)    

# Given Series = 1 + x**2/2 + x**3/3 + ..... + x**n/n

x = int(input('Enter the number here: '))
n = int(input('Enter nth value here: '))
sum = 1

for i in range(2, n+1):
    sum = sum + ((x**i)/i)
print(sum)


