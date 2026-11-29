num = input('Enter a number here: ')
total_digits = len(num)
print('Total number of digits:',total_digits)

num1 = int(input('Enter a number here: '))
count = 0
while num1 > 0:
    num1 = num1 // 10
    count += 1
print('Total number of digits:', count)
