p = float(input('Enter the principle here: '))
r = float(input('Enter rate of interest: '))
y = int(input('Enter duration of year: '))

total_intt = 0
for i in range(1, y+1):
    intt = p * r / 100
    total_intt = total_intt + intt
    amount = p + intt
    p = amount

print("Total interest:", total_intt)    
print("Total amount:",amount)

# Formula
# a = p*(1+r/100)**y
# print("Amount:",a)
# print("Interest:",a-p)