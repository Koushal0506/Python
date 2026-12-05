side1=int(input("Enter triangle side 1: "))
side2=int(input("Enter triangle side 2: "))
side3=int(input("Enter triangle side 3: "))
if side1==side2==side3:
    print("Equilateral triangle")
elif side1==side2!=side3 or side1==side3!=side2 or side2==side3!=side1:
    print("Isosceles triangle")
else:
    print("Scalene")