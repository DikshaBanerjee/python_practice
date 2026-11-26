# year = int(input("Enter year: "));

# if (year % 400 == 0) or (year % 4 == 0) and (year % 100 != 0):
#     print(year,"is a leap year.");
# else:
#     print(year, "is not a leap year.");



year1 = 2026
leap_year = []
count = 0

while count < 10:
    if (year1 % 400 == 0) or (year1 % 4 == 0) and (year1 % 100 != 0):
        leap_year.append(year1)
        year1 = year1 + 1
        count = count + 1
    else:
        year1 = year1 + 1

print(leap_year)    

