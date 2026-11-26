user = int(input("Enter the number here: "))
num = user
add = 0

while num > 0:
    new_num = num % 10
    add = add + new_num**3
    num = num // 10

if add == user:
    print("Armstrong number")
else:
    print("Not an Armstrong number")    