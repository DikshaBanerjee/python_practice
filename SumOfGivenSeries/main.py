# Given Series = 1/1! + 2/2! + 3/3! + ..... + n/n!

n = int(input('Enter the Number: '))
fact = 1
result = 0 

for i in range(1, n+1):
    fact = fact * i
    result = result + (i/fact)
print(result)    

