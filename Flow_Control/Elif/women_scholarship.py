age=int(input("Enter your age: "))
gender=int(input("Enter your gender if your male type 0 and if you are female type 1: "))
if gender==1 and age>=18 and age<=25:
    print("You are eligible for women scholarship")
elif gender==0:
    print("Not eligible for women scholarship")

else:
    print("not eligible")