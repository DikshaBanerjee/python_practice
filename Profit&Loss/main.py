cp = float(input("Enter your cost price here: "))
sp = float(input("Enter your selling price here: "))

if cp > sp:
    amount = (cp-sp) / cp * 100
    print("Loss:", amount,"%")
else:
    amount = (sp-cp) / cp * 100
    print("Profit:", amount,"%")

        