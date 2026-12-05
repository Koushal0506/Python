temp=int(input("enter any number: "))
if temp==0:
    print("Zero")
elif temp>=0:
    if temp%2==0:
        print("Positive even")
    else:
        print("Positive odd")
else:
    if temp%2==0:
        print("Negative even")
    else:
        print("Negative odd")