# ---------------- Sum of First 25 odd numbers ----------------     

num = 1
sum = 0
count = 0
while count < 25:
    if num % 2 != 0:
        sum = sum + num
        num += 1
        count += 1
    else:
        num += 1  

print(sum)