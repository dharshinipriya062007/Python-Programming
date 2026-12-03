a=int(input())
b=int(input())
div_a=0
div_b=0
for i in range(1,a+1):
    if a%i==0:
        div_a+=i
        
for i in range(1,b+1):
    if b%i==0:
        div_b+=i
if div_a/a==div_b/b:
    print(f"The Given Number {a} and {b} are Friendly Pairs.")
else:
    
    print(f"The Given Number {a} and {b} are Not Friendly Pairs.")
