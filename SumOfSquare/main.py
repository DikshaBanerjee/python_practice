num = int(input("Enter the number here: "))
add = 0

while num > 0:
    new_num = num % 10
    add = add + new_num**2
    num = num // 10
print("Sum of the square of the given number:", add)    

