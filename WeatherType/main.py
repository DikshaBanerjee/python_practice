temp = int(input("Enter the Temperature(Celcius): "))
hum = int(input("Enter the Humidity %: "))

if (temp>=30) and (hum>=90):
    print("Hot & Humid")
elif (temp>=30) and (hum<90):
    print("Hot")
elif (temp<30) and (hum>=90):
    print("Cold and Humid")
else:
    print("Cold")            