age = int(input("Enter the age: "))

if(age <= 0 or age >= 120):
    print("Enter a valid age number")

elif(age>=18):
    print("you can vote")
else:
    print("you can't vote")

