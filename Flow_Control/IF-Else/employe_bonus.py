salary=int(input("Enter your salary"))
service_year=int(input("Enter your exprience year"))
if(service_year<=5):
    bonus=salary*5/100
    final_salary=salary+bonus
    print(f"bonus:{bonus}\nfinal salary:{final_salary}")
else:
    bonus=salary*12/100
    final_salary=salary+bonus
    print(f"bonus:{bonus}\n final salary:{final_salary}")
