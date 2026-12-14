side1 = int(input("Enter side one: "))
side2 = int(input("Enter side two: "))
side3 = int(input("Enter side three: "))

if(side1+side2>side3 and side2+side3>side1 and side1+side3>side2):
    print("It is a triangle")
