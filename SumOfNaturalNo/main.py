num = int(input("Enter a number here: "));

if num < 0:
    print("Enter a positive number!");
else:
    sum = 0
    while num > 0:
        sum += num
        num -= 1;
    print("Sum of given natural number is:", sum);

# Through Formula -------------

num1 = int(input("Enter an integer here: "))
sum1 = num1 * (num1 + 1)/2
print("Sum of given natural number is:", int(sum1))

    