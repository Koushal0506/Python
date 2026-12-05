temp=int(input("Enter a temperature:"))
if temp<=0:
    print("Freezing weather")
elif temp>0 and temp<=10:
    print("Very cold weather")
elif temp>10 and temp<=20:
    print("cold weather")
elif temp>20 and temp<=30:
    print("normal")
elif temp>30 and temp>40:
    print("hot")
else :
    print("very hot")
