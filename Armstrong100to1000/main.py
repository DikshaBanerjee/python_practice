arm = []

for i in range(100,1001):
    num = i
    add = 0
    while num > 0:
        new_num = num % 10
        add = add + new_num**3
        num = num // 10
    if i == add:
        arm.append(add)
print(arm)  

