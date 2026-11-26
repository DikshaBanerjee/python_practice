r = float(input("Enter the radius: "))
h = float(input("Enter the height: "))

volume = 3.14*(r**2)*h
print("Volume of Cylinder:",volume)

cost = volume/1000*40
print("Your cost is: Rs",cost)
