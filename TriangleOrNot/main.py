angle1 = int(input("Enter the 1st angle here: "))
angle2 = int(input("Enter the 2nd angle here: "))
angle3 = int(input("Enter the 3rd angle here: "))

if angle1+angle2+angle3 == 180 and angle1!=0 and angle2!=0 and angle3!=0:
    print("Possible")
else:
    print("Not Possible")    

    