num = int(input('Enter a number here: '))
sum = 0
avg = 0
count = 0

while True:
    if num != 0:
        sum = sum + num
        count += 1
        avg = sum/count
        num = int(input('Another number please: '))
    else:
        print('Thankyou!')
        break
    
print('Sum is:',sum)        
print('Average is:',avg)        

 