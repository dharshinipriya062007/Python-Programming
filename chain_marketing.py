n=input()
s=input()
name=[]
if s=="Y":
    name=input().split(",")
tot=1+len(name)
if tot>1: 
    print(f"TOTAL MEMBERS:{tot}")
    print("COMISSION DETAILS")
else:
    print(f"Total Members: {tot}")
    print(f"Comission Details")
com1=0
if s=="Y":
    for i in range(0,len(name)):
        com1+=5000*10/100
    print(f"{n}: {int(com1)} INR")
    for child in name:
         print(f"{child}: 250 INR")
else:
    print(f"{n}: 250 INR")
    
    
    
