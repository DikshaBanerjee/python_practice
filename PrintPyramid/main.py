r = int(input('Enter number of rows: '))

for i in range(0, r):
    for j in range(0, r-i-1):
        print(end=' ')
    for k in range(0,i+1):
        print('*', end=' ')
    print()
    
            
