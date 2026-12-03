a=int(input())
b=int(input())

    
if a<1 or a>20:
    print("Invalid Input")
elif b<1 or b>20:
    print("Invalid Input")
else:
    x=0
    y=1
    count=1
    total=0
    while count<=b:
       if count>=a:
           total+=x
       z=x+y
       x=y
       y=z
       count+=1
    print(f"The Sum of Fibonacci value is {total:.1f}")
        
        
        
        
