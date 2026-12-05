c_unit=int(input("Enter your unit"))
if c_unit<=100:
    bill=c_unit*5
    print("Your bill is:",bill)
else:
    bill=(100*5)+((c_unit-100)*8)
    print("your bill is:",bill)