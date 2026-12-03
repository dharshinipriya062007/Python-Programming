a=int(input())
b=int(input())
c=int(input())
if a<0 or b<0 and c<0:
    print("Input is Invalid")
elif a==b==c:
    print("None of the department has got the highest placement")
else:
    print("Highest Placement:")
    if a==b:
        print("CSE")
        print("ECE")
    elif b==c:
        print("ECE")
        print("MECH")
    elif a==c:
        print("CSE")
        print("MECH")
    
    elif a>b and a>c:
        
        print("CSE")
        
    elif b>a and b>c:
       
        print("ECE")
        
    else:
       
        print("MECH")
