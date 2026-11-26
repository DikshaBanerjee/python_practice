num = 123
rev_num = 0

while num > 0:
    disit = num % 10
    rev_num = rev_num * 10 + disit
    num = num // 10

print(rev_num)    


