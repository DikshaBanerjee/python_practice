user = int(input("Enter the number here: "))
num = user
add = 0
power = len(str(user))

while num > 0:
    new_num = num % 10
    add = add + new_num**power
    num = num // 10

if user == add:
    print("Narciassictic number")
else:
    print("Not a Narciassictic number")

